# Vanilla Create: browser handoff (Preview Lab)

A browser handoff is a supported **draft preview**, not Store validation.
It is intended for ordinary assistants that can read public documents
but cannot download the SDK into their execution sandbox.

Read the complete self-contained llms.txt entry; it embeds the pinned RAITH API, exact archival header and draft handoff. No further fetch is required for a draft. Show the concept
and wait for Build approval. Draft the full fictional chapter first.
Create the normal four local candidate files using the public text
specifications. Use the real Store builder when available. If absent,
report that source/builder and full checks were not available. Do not
fake a build, byte-transcribe the runtime, generate a different renderer,
or claim submission. The Preview Lab supplies the trusted runtime.

## Transport

The deployed and browser-checked public site is
`https://vincentteuben.github.io/PocketOS/create/`. The browser
handoff does not require the assistant's code sandbox to use the network.

For short apps, encode UTF-8 bytes of the exact app.js (not a wrapper,
HTML or ZIP), up to 12 KiB, as unpadded RFC 4648 base64url. Compute it
with a local tool from actual source, never generate the encoded string
by guessing. Link to the verified Preview Lab with `#app=ENCODED`.
No application source is included in the HTTP request. The page shows
the decoded source and requires an explicit Run preview click. Do not
include private data or secrets: the chat provider and browser history
may retain the link. A provider may truncate long links; if the link is
too long or rejected, open the Lab and paste app.js as text (up to 128
KiB). Neither route needs a ZIP. Keep the candidate files and journal
available for download. Do not infer integrity of a provider-modified
link without comparing the decoded source.

Python local link construction:
```python
import base64
from pathlib import Path
app = Path("app.js").read_bytes()
assert 0 < len(app) <= 12288
print("https://vincentteuben.github.io/PocketOS/create/#app=" +
      base64.urlsafe_b64encode(app).decode("ascii").rstrip("="))
```

## Target and trust

The builder extracts the JavaScript from the original portable RAITH
runner, with its exact pinned WASM and byte verification. The worker
adapter supplies only the host I/O (frame transfer, keyboard, touch,
and status); GPU calls and RGB565 conversion stay in the pinned runner.
The main page treats app source as data. It places only base64-encoded
source into the fixed sandboxed iframe, without allow-same-origin.
The iframe creates a disposable worker; code has no real DOM or
privileged bridge. CSP limits scripts, workers and connections. Stop
removes the frame and terminates its workers. Do not rely on an app's
own status text as a security or acceptance attestation.

This is defense in depth, not a proof of safety. Review source, run only
code you trust in a disposable browser profile, avoid sensitive sessions
and inputs, and close/stop a hung app. Code can consume resources. The
worker path is a browser preview only: it does not install or publish
an app and is not the native PocketOS Store downloader.

CI assembles the exact runtime and tests only the maintained Tap Grid
and synthetic isolation fixtures, not arbitrary community apps. Test
real framebuffer pixels, pointer/keyboard, cold start, malformed payload,
sandbox opacity and denied fetch/storage. The link path is separate from
the self-contained canonical builder and its journal/license validation.
Physical iPad and vanilla Claude acceptance still require user evidence.
