"""Copy distribution-provided notices from the build environment."""
from importlib.metadata import distribution
from pathlib import Path
import re,sys
dest=Path(sys.argv[1])
for row in Path('requirements-win.lock').read_text().splitlines():
    name=re.match(r'([A-Za-z0-9_.-]+)==',row)
    if not name:continue
    dist=distribution(name[1])
    folder=dest/name[1]
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'metadata.txt').write_text(dist.read_text('METADATA') or name[1],encoding='utf8')
    for i,f in enumerate(dist.files or []):
        if f.name.lower().startswith(('license','licence','copying','notice','copyright')) and f.locate().is_file():
            (folder/(str(i)+'-'+f.name)).write_bytes(f.read_binary())
