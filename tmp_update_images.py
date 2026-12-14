import os
from pathlib import Path

workspace = Path(__file__).resolve().parent
folder = workspace / 'img' / 'Select'
files = sorted([f.name for f in folder.iterdir() if f.is_file() and f.suffix.lower() in ('.jpg', '.jpeg', '.png')])
lines = ['const imageNames = [']
for name in files:
    lines.append(f"  '{name}',")
lines.extend([
    '];',
    "const selectionStorageKey = 'selectedImages_v3';",
    'const musicTracks = [1, 3, 5, 7, 9];',
    'const images = imageNames.map((name, index) => ({',
    '  name,',
    '  path: `img/Select/${name}`,',
    '  number: index + 1,',
    '  music: `music/track${musicTracks[index % musicTracks.length]}.mp3`',
    '}));'
])
out_path = workspace / 'images.js'
out_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(f'wrote {len(files)} entries to {out_path}')
