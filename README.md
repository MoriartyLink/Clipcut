# Clipcut

Minimal browser-based video cutter and combiner powered by FFmpeg WebAssembly.

## Run locally

```sh
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000. No build step is required.

The `dist/` directory contains the application source and bundled runtime assets. Video processing runs locally in the browser.

Exported from the current Clipcut Site, including Cut and Combine. This repository export does not change the live Site.
