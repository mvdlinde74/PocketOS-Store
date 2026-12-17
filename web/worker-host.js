// Adapt only the host I/O of the pinned browser runner. The renderer and app
// API (including synchronous readPixel) still operate on the actual WASM.
const nativeSend = self.postMessage.bind(self);
const elements = Object.create(null);
const node = id => ({
  style: new Proxy({}, {set(o,k,v){o[k]=v;if(id==="screen"&&k==="display")nativeSend({type:"visible",value:v==="block"});return true;}}),
  set textContent(v){if(id==="gpu-state"||id==="status")nativeSend({type:id,value:String(v).slice(0,4096)});},
  hidden:true, disabled:false, open:false
});
for(const id of ["screen","status","gpu-state","retry","diagnostics"])elements[id]=node(id);
const display=elements.screen;
display.width=800;display.height=480;
display.getBoundingClientRect=()=>({left:0,top:0,width:800,height:480});
display.focus=()=>{};display.setPointerCapture=()=>{};display.hasPointerCapture=()=>true;
display.getContext=()=>({
  createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)};},
  putImageData(img){const copy=img.data.slice().buffer;nativeSend({type:"frame",pixels:copy},[copy]);}
});
const document=Object.freeze({getElementById:id=>elements[id]});
const scheduleFrame=typeof self.requestAnimationFrame==="function"?self.requestAnimationFrame.bind(self):f=>setTimeout(()=>f(performance.now()),33);
const requestAnimationFrame=scheduleFrame;
self.onmessage=({data:m})=>{
  if(!m||typeof m!=="object")return;
  if(m.type==="key"&&["ArrowLeft","ArrowRight","ArrowUp","ArrowDown","Space","Enter"].includes(m.code)){
    display[m.down?"onkeydown":"onkeyup"]?.({code:m.code,preventDefault(){}});
  }else if(m.type==="pointer"&&["down","move","up","cancel"].includes(m.phase)&&Number.isInteger(m.id)&&Number.isFinite(m.x)&&Number.isFinite(m.y)){
    display["onpointer"+m.phase]?.({pointerId:m.id,clientX:m.x,clientY:m.y});
  }else if(m.type==="blur"){display.onblur?.();}
};
