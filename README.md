# Clipcut

Minimal browser-based video cutter and combiner powered by FFmpeg WebAssembly.

- Cut: choose clip duration or count, name the output, and download numbered clips in one ZIP.
- Combine: upload videos, reorder them, rename list entries, view file sizes, and download one MP4.

## Run locally

Requires Python 3. From this repository:

```sh
python3 prepare.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000. No JavaScript build or package installation is required.

The two large FFmpeg binary files are stored as lossless `.bin.gz` archives to fit the export connector's request limit. `prepare.py` restores their original bytes. Run it before serving or deploying `dist/`.

## Source

`dist/` contains the application source and bundled dependencies. `.openai/hosting.json` preserves the original Sites configuration. Exported from Site source commit `bded8af09d8bcc14586539573d848d08019b2353` with Cut and Combine. Application source files are unchanged.

This is a source export; it does not set up automatic synchronization or change the live Site.

Processing runs locally in your browser. Long videos are limited by available device memory. Cut uses fast stream copy; Combine re-encodes clips for compatible dimensions and audio.
