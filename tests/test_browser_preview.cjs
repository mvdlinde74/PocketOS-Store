const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const { chromium, webkit } = require("playwright");
const path=require("node:path");
(async()=>{
  const browserType=process.argv[3]==="webkit"?webkit:chromium;
  const html=fs.readFileSync(process.argv[2]);
  const hits=[];
  const server=http.createServer((req,res)=>{
    hits.push(req.url); if(req.url==="/create/"){res.setHeader("Content-Type","text/html; charset=utf-8");res.end(html);}
    else {res.statusCode=404;res.end();}
  });
  await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  const origin="http://127.0.0.1:"+server.address().port;
  const executablePath=process.env.CHROMIUM_PATH;
  let browser;
  try{
    browser=await browserType.launch(browserType===chromium&&executablePath?{executablePath,args:["--no-sandbox"]}:{});
    const page=await browser.newPage({viewport:{width:1024,height:850},hasTouch:browserType===webkit});
    page.on("console",msg=>console.log("browser:",msg.type(),msg.text().slice(0,200)));
    page.on("pageerror",err=>console.log("page error:",err.message));
    const fixture=fs.readFileSync(path.join(__dirname,"../examples/lab-tap-grid/app.js"),"utf8");
    // Maintainer fixture only; no community app executes in CI.
    const link=origin+"/create/#app="+Buffer.from(fixture).toString("base64url");
    await page.goto(link);
    assert.equal(await page.locator("iframe").count(),0,"link must not auto-execute");
    assert.equal(await page.locator("#source").inputValue(),fixture);
    assert.equal(new URL(page.url()).hash,"");
    await page.getByText("Run preview",{exact:true}).click();
    assert.equal(await page.locator("iframe").getAttribute("sandbox"),"allow-scripts");
    const frame=page.frameLocator("iframe");
    await frame.locator("#state").filter({hasText:"GPU ACTIVE"}).waitFor({timeout:15000});
    const canvas=frame.locator("canvas");
    const color=(x,y)=>canvas.evaluate((c,[x,y])=>Array.from(c.getContext("2d").getImageData(x,y,1,1).data),[x,y]);
    const simplyBlue=c=>c[0]===0&&c[2]===255;
    assert.ok(simplyBlue(await color(240,230)),"initial selected cell");
    const box=await canvas.boundingBox();
    await (browserType===webkit?page.touchscreen.tap(box.x+box.width*0.1,box.y+box.height*0.25):page.mouse.click(box.x+box.width*0.1,box.y+box.height*0.25));
    await page.waitForTimeout(300);
    assert.ok(simplyBlue(await color(80,120)),"pointer cell changed");
    await canvas.press("ArrowRight");
    await page.waitForTimeout(300);
    assert.ok(simplyBlue(await color(240,120)),"keyboard cell changed");
    const info=await frame.locator("#status").textContent();
    assert.match(info,/PASS \| ATUM STAGE 0/);
    assert.match(info,/SHA-256 \+ FNV-1a/);
    await page.getByText("Stop",{exact:true}).click();
    assert.equal(await page.locator("iframe").count(),0);
    // Security regression: only a deliberately trusted, synthetic fixture.
    // Worker must not see the host origin, DOM, persistent storage, nor egress.
    const probe=`let report="";const app={init(g){
      const probeOrigin=String(self.origin);
      report=probeOrigin+" "+typeof window+" ";
      try{indexedDB.open("must-not-open").onerror=()=>{report+="idb-blocked ";};}catch(e){report+="idb-blocked ";}
      try{fetch("${origin}/must-not-fetch").then(()=>{report+="EGRESS ";},()=>{report+="fetch-blocked ";});}catch(e){report+="fetch-blocked ";}
    },frame(g){g.clear(0);g.bitmapText(20,20,"isolation",2,0xffffffff);},status(){return report;}};`;
    await page.locator("#source-panel summary").click();
    await page.locator("#source").fill(probe);
    await page.getByText("Run preview",{exact:true}).click();
    await frame.locator("#state").filter({hasText:"GPU ACTIVE"}).waitFor({timeout:15000});
    await page.waitForTimeout(1700);
    const diagnostic=await frame.locator("#status").textContent();
    assert.match(diagnostic,/null undefined/);
    assert.match(diagnostic,/idb-blocked/);
    assert.match(diagnostic,/fetch-blocked/);
    assert.equal(hits.some(x=>x.includes("must-not-fetch")),false);
    await page.getByText("Stop",{exact:true}).click();
    // Malformed payload fails closed; no execution.
    await page.goto(origin+"/create/#app=bad%20link");
    await page.locator("#error").filter({hasText:"Invalid"}).waitFor();
    assert.match(await page.locator("#error").textContent(),/Invalid/);
    assert.equal(await page.locator("iframe").count(),0);
    console.log("PASS Browser handoff: pinned runtime, actual pixels, touch/keyboard, explicit start, opaque worker, storage and fetch denied");
  }finally{if(browser)await browser.close();await new Promise(resolve=>server.close(resolve));}
})().catch(err=>{console.error(err);process.exit(1)});
