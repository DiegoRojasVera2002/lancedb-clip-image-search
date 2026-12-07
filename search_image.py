import time

import pandas as pd

from main import table
from searc_image import uris

# Obtener URIs existentes
existing_uris = (
    set(table.to_pandas()["image_uri"].tolist()) if len(table) > 0 else set()
)
new_uris = [uri for uri in uris if uri not in existing_uris]

print(f"Imágenes encontradas: {len(uris)}")
print(f"Imágenes nuevas: {len(new_uris)}")

if new_uris:
    start = time.time()
    table.add(pd.DataFrame(new_uris, columns=["image_uri"]))
    end = time.time()
    print(f"Agregadas en {end - start:.2f} segundos")


def search_by_text(query: str, limit: int = 5, threshold: float = None, show_images: bool = False):
    """
    Busca imágenes por texto usando CLIP.

    Args:
        query: Texto a buscar
        limit: Número máximo de resultados
        threshold: Umbral de distancia (menor = más similar). Si se especifica, filtra resultados.
        show_images: Si True, abre las imágenes con PIL
    """
    from PIL import Image

    results = table.search(query).limit(limit).to_pandas()

    # Filtrar por umbral si se especifica
    if threshold is not None:
        results = results[results["_distance"] <= threshold]

    print(f"\nResultados para '{query}':")
    print(f"(Distancia: menor = más similar, 0 = idéntico)\n")

    for i, row in results.iterrows():
        print(f"{i + 1}. [dist: {row['_distance']:.4f}] {row['image_uri']}")

        if show_images:
            img = Image.open(row["image_uri"])
            img.show()

    if len(results) == 0:
        print("No se encontraron resultados con ese umbral.")

    return results


if __name__ == "__main__":
    query = input("\nIngresa tu búsqueda: ")
    show = input("¿Mostrar imágenes? (s/n): ").lower() == "s"
    search_by_text(query, show_images=show)
