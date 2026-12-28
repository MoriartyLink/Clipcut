from pathlib import Path
import gzip

root = Path(__file__).resolve().parent / 'dist' / 'vendor'
for number in range(2):
    target = root / f'core-{number}.bin'
    target.write_bytes(gzip.decompress(target.with_suffix('.bin.gz').read_bytes()))
print('FFmpeg ready. Run: python3 -m http.server 8000 --directory dist')
