from itertools import chain
from pathlib import Path

from pyarrow import Field

# from utils import view

p = Path("~/Descargas/images-test").expanduser()

uris = [str(f) for f in chain(p.glob("*.jpg"), p.glob("*.png")) if f.is_file()]

print(len(uris))
