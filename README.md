# CLIP image search with LanceDB

Search a folder of photos with plain text, e.g. *"a dog on the beach"* or *"whiteboard with
diagrams"*. Images are embedded with **OpenCLIP** and stored in **LanceDB**, an embedded vector
database. Queries are embedded the same way and matched by vector distance, with no captions or tags needed.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![LanceDB](https://img.shields.io/badge/LanceDB-embedded%20vector%20DB-CF3CFF)
![OpenCLIP](https://img.shields.io/badge/OpenCLIP-multimodal%20embeddings-412991)

## How it works

```python
clip = EmbeddingFunctionRegistry.get_instance().get("open-clip").create()

class ImageFile(LanceModel):
    vector: Vector(clip.ndims()) = clip.VectorField()   # filled automatically
    image_uri: str = clip.SourceField()                 # the image path is the source

table.add(pd.DataFrame(new_uris, columns=["image_uri"]))  # LanceDB embeds on insert
table.search("a dog on the beach").limit(5)                # text query → same CLIP space
```

- LanceDB's **embedding registry** computes vectors on insert and on query, so there's no manual embedding code
- **Incremental indexing:** only images not already in the table are embedded
- Optional **distance threshold** to drop weak matches, and an option to open the results

## Run

```bash
uv sync
# put .jpg/.png files in ~/Descargas/images-test (path set in searc_image.py)
uv run search_image.py      # indexes new images, then asks for a text query
```

The database is created in `./lancedb/` (ignored by git).

## Files

```
main.py          # schema (LanceModel + OpenCLIP) and table setup
searc_image.py   # collects image paths from the folder
search_image.py  # incremental indexing + text search CLI
```

---

A learning experiment by [Diego Rojas](https://github.com/DiegoRojasVera2002).
