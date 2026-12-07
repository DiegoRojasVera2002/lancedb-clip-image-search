from lancedb.embeddings import EmbeddingFunctionRegistry
from lancedb.pydantic import LanceModel, Vector
from PIL import Image

import lancedb

registry = EmbeddingFunctionRegistry.get_instance()
clip = registry.get("open-clip").create()
EMBEDDING_DIM = clip.ndims()


class ImageFile(LanceModel):
    vector: Vector(EMBEDDING_DIM) = clip.VectorField()
    image_uri: str = clip.SourceField()

    @property
    def image(self):
        return Image.open(self.image_uri)


db = lancedb.connect("./lancedb")
# table = db.create_table("images", schema=ImageFile)

if "images" in db.table_names():
    table = db.open_table("images")
else:
    table = db.create_table("images", schema=ImageFile)


def main():
    print("Hello from test-lancedb!")


if __name__ == "__main__":
    main()
