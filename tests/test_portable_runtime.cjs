// Execute ONLY the pinned maintainer Tap Grid fixture on a minimal local
// host. Never execute arbitrary community app sources in this CI check.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const {createHash, webcrypto} = require("node:crypto");
const root = path.resolve(__dirname, "..");
const html = fs.readFileSync(process.argv[2] || path.join(root,"preview/lab-tap-grid/index.html"),"utf8");
const fixture = html.split("// BEGIN APPLICATION: replace only this block for a new app.\n")[1].split("// END APPLICATION\n")[0];
const fixtureBytes = Buffer.from(fixture);
assert.equal(createHash("sha1").update("blob "+fixtureBytes.length+"\0").update(fixtureBytes).digest("hex"),
    "ba90b438402534710823098663f1d81999dbe52b", "Only the reviewed Tap Grid fixture may execute in this test");
const source = html.match(/<script>([\s\S]*?)<\/script>/)[1];

async function run(code, crypto = webcrypto){
    const nodes = {}, frames = [];
    let next;
    const document = {getElementById(id){
        return nodes[id] ??= {style:{display:"none"},getContext(){return {
            createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)}},
            putImageData(img){frames.push(Buffer.from(img.data))}
        }},getBoundingClientRect(){return {left:0,top:0,width:800,height:480}},
        focus(){},setPointerCapture(){},hasPointerCapture(){return true}};
    }};
    const context = {document,crypto,WebAssembly,Uint8Array,ArrayBuffer,Blob,performance,atob,
        setTimeout,clearTimeout,requestAnimationFrame:fn=>{next=fn}};
    Object.defineProperty(context,"indexedDB",{get(){throw Error("Storage must not be accessed in portable mode")}});
    Object.defineProperty(context,"fetch",{get(){throw Error("Network must not be accessed in portable mode")}});
    await new vm.Script(code).runInNewContext(context);
    return {nodes,frames,next:()=>next};
}

async function main(){
    const r = await run(source);
    assert.match(r.nodes["gpu-state"].textContent,/GPU ACTIVE/);
    assert.match(r.nodes.status.textContent,/PASS \| ATUM STAGE 0 \| 67 B/);
    assert.match(r.nodes.status.textContent,/PASS \| 57806 WASM bytes/);
    assert.match(r.nodes.status.textContent,/RAITH GPU: PASS/);
    assert.match(r.nodes.status.textContent,/boot signature 0x1337/);
    assert.equal(r.frames.length,1);
    assert.equal(r.frames[0].length,800*480*4);
    const screen=r.nodes.screen;
    const click=(x,y)=>{
        // Deliberately no RAF between these quick down/up transitions.
        screen.onpointerdown({pointerId:1,clientX:x,clientY:y});
        screen.onpointerup({pointerId:1,clientX:x,clientY:y});
    };
    click(100,120);
    const afterFirst = r.frames.at(-1);
    assert.notDeepEqual(afterFirst,r.frames[0], "First fast tap changed actual WASM pixels");
    click(650,350);
    const afterSecond = r.frames.at(-1);
    assert.notDeepEqual(afterSecond,afterFirst, "Second fast tap changed actual WASM pixels");
    screen.onkeydown({code:"ArrowLeft",preventDefault(){}});
    screen.onkeyup({code:"ArrowLeft",preventDefault(){}});
    assert.notDeepEqual(r.frames.at(-1),afterSecond,"Keyboard changed actual WASM pixels");
    assert.equal(typeof r.next(),"function");

    // Corrupt exact payload bytes and verify that no framebuffer is presented.
    const corrupt = source.replace(/atob\("([A-Za-z0-9+/])/,(_,first)=>'atob("'+(first==="A"?"B":"A"));
    assert.notEqual(corrupt,source);
    const bad = await run(corrupt);
    assert.match(bad.nodes.status.textContent,/FAIL \| Module integrity mismatch/);
    assert.equal(bad.frames.length,0);
    const stage = source.replace("Uint8Array.from([0,97,115,109","Uint8Array.from([1,97,115,109");
    assert.notEqual(stage,source);
    const invalidStage = await run(stage);
    assert.match(invalidStage.nodes.status.textContent,/FAIL \| Stage 0 SHA-256 mismatch/);
    assert.equal(invalidStage.frames.length,0);
    const unavailable = await run(source,null);
    assert.match(unavailable.nodes["gpu-state"].textContent,/GPU ACTIVE/);
    assert.deepEqual(unavailable.frames[0],r.frames[0]);
    const badFallback = await run(corrupt,null);
    assert.match(badFallback.nodes.status.textContent,/FAIL \| Module integrity mismatch/);
    assert.equal(badFallback.frames.length,0);
    const badStageFallback = await run(stage,null);
    assert.match(badStageFallback.nodes.status.textContent,/FAIL \| Stage 0 SHA-256 mismatch/);
    assert.equal(badStageFallback.frames.length,0);
    // A separate fresh context also boots (no prior storage/installation).
    const second = await run(source);
    assert.match(second.nodes["gpu-state"].textContent,/GPU ACTIVE/);
    assert.deepEqual(second.frames[0],r.frames[0]);
    console.log("PASS | fresh ATUM boot, exact RAITH WASM framebuffer, two rapid taps, keyboard, corrupt payloads fail closed, no-WebCrypto SHA-256 fallback, fresh-context repeat.");
    console.log("Scope: trusted fixture / Node host only; not a third-party LLM or device acceptance.");
}
main().catch(error=>{console.error(error);process.exitCode=1;});
