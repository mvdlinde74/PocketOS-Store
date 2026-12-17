"""Maintainer-owned, deterministic transport adapter for the pinned RAITH runner.

Only the trusted template is transformed, before insertion of any app logic.
The runtime/presenter are not reimplemented. The legacy runner is kept intact.
"""
import base64
import gzip
import hashlib
import json
from pathlib import Path

VENDOR = Path(__file__).resolve().parents[1] / "vendor"
ATUM_SOURCE = "65175be4a159e4bb28d744048e84f912344766cd"
RAITH_SOURCE = "57a67d24b465942a884c32b71131ed6974bb009c"
STAGE0_SHA256 = "f0a31c8ae4ac3013e0d7def4d05ab7cb2b041de85f27b3831290194190d09968"
STAGE0_FNV = "c8023eeb"
RAITH_SHA256 = "9e31f26e61179d6ad270f8850c05c87fc4dafc3813265c92d0f3478bfc9b85ec"
RAITH_FNV = "114625f6"
GZIP_SHA256 = "5665c1aa79a73921f1faf66330b46150c5a09e0cfa79b73b084b5188ada7f850"
TRANSPORT = "portable-ram-v1"

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def fnv32(data):
    h = 2166136261
    for byte in data:
        h = ((h ^ byte) * 16777619) & 0xFFFFFFFF
    return f"{h:08x}"

def load_payload(vendor=VENDOR):
    stage0 = bytes(json.loads((vendor / "atum-stage0.json").read_text(encoding="utf-8")))
    compressed = base64.b64decode((vendor / "raith-crown.gz.b64").read_bytes().strip(), validate=True)
    if len(compressed) != 31751 or sha256(compressed) != GZIP_SHA256:
        raise ValueError("Pinned RAITH compressed payload integrity mismatch")
    raith = gzip.decompress(compressed)
    if len(stage0) != 67 or sha256(stage0) != STAGE0_SHA256 or fnv32(stage0) != STAGE0_FNV:
        raise ValueError("Pinned ATUM stage0 integrity mismatch")
    if len(raith) != 57806 or sha256(raith) != RAITH_SHA256 or fnv32(raith) != RAITH_FNV:
        raise ValueError("Pinned RAITH runtime integrity mismatch")
    return stage0, raith

def replace_once(data, old, new):
    if data.count(old) != 1:
        raise ValueError("Pinned RAITH transport anchor missing or ambiguous")
    return data.replace(old, new, 1)

def runtime_metadata():
    return {
        "transport": TRANSPORT,
        "atum_source": ATUM_SOURCE,
        "stage0_sha256": STAGE0_SHA256,
        "raith_source": RAITH_SOURCE,
        "raith_sha256": RAITH_SHA256,
        "runtime_install_required": False,
    }

def render_template(template, payload=None):
    stage0, raith = load_payload() if payload is None else payload
    # Raw Base64 is intentionally used after build-time decompression: no
    # DecompressionStream requirement, no network fetch, no IndexedDB.
    source = b""" // Portable test transport: exact pinned modules, held only in RAM.
 const canonicalStage0 = Uint8Array.from(""" + json.dumps(list(stage0), separators=(",", ":")).encode() + b""");
 const pinnedRaith = Uint8Array.from(atob("<PAYLOAD>"),ch=>ch.charCodeAt(0));
 const verifier=createAtumStore(null,subtle);
 const atum={
   async read(key){
     if(key!=="stage0-v1")throw Error("Unknown portable module: "+key);
     if(!subtle)throw Error("SHA-256 unavailable; use a compatible HTTPS or local host");
     const hash=Array.from(new Uint8Array(await subtle.digest("SHA-256",canonicalStage0)),x=>x.toString(16).padStart(2,"0")).join("");
     if(hash!=="<STAGE0_SHA256>")throw Error("Stage 0 SHA-256 mismatch");
     return canonicalStage0;
   },
   async load(key,manifest){if(key!==expected.key)throw Error("Module key mismatch");return verifier.verify(manifest,pinnedRaith);}
 };"""
    source = source.replace(b"<PAYLOAD>", base64.b64encode(raith)).replace(b"<STAGE0_SHA256>", STAGE0_SHA256.encode())
    result = replace_once(template, b" const atum=createCompatibleAtumStore(idb,subtle);", source)
    result = replace_once(result,
        b'  if(typeof indexedDB==="undefined")throw Error("Local storage unavailable");\n  const {bytes:b,instance,bootResult}=await atumBootModule(indexedDB,globalThis.crypto?.subtle,expected,log);',
        b"  const {bytes:b,instance,bootResult}=await atumBootModule(null,globalThis.crypto?.subtle,expected,log);")
    # Sample actual input transitions immediately, even when frames are
    # throttled. App sees only the normal gpu.keys()/gpu.contacts() API.
    result = replace_once(result, b"e.llm_keys(mask)}", b"e.llm_keys(mask);refreshInput()}")
    result = replace_once(result, b"c.onblur=()=>{mask=0;e.llm_reset_input()};",
        b"c.onblur=()=>{mask=0;e.llm_reset_input();refreshInput()};")
    result = replace_once(result, b"Math.floor((ev.clientY-r.top)*h/r.height),down)}",
        b"Math.floor((ev.clientY-r.top)*h/r.height),down);refreshInput()}")
    result = replace_once(result, b"app.init?.(gpu);",
        b"app.init?.(gpu);\nfunction refreshInput(){if(!running)return;try{app.frame(gpu,0,seconds);present()}catch(err){appFailed(err)}}")
    # A failed immediate input/frame callback must not leave the old scheduled
    # loop running after a retry. The pinned pixel conversion is unchanged.
    result = replace_once(result, b"function frame(now){\n try{",
        b"function frame(now){\n if(!running)return;\n try{")
    result = replace_once(result,
        b"width:min(100%,533px,max(100px,calc((100vh - 40px)*5/3)));max-width:100%;height:auto;max-height:320px;",
        b"width:min(100%,800px,max(100px,calc((100dvh - 65px)*5/3)));max-width:100%;height:auto;")
    # Correct encoding in file viewers and a mobile-friendly viewport.
    return (b'<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            b'<meta name="viewport" content="width=device-width, initial-scale=1">'
            b'<title>PocketOS Store preview</title>'
            b'<style>html,body{margin:0;min-height:100%;background:#090b0e;font-family:system-ui,sans-serif}'
            b'body{display:grid;place-items:center;min-height:100dvh}#raith-app{width:100%;max-width:800px}'
            b'button{padding:10px 14px;cursor:pointer;background:#18263c;color:#fff;border:1px solid #536781;border-radius:8px}'
            b'#screen:focus-visible{outline:2px solid #86efac;outline-offset:2px}</style></head><body>\n'
            + result + b"\n</body></html>\n")
