# rcsb/rcsb-embedding-model

## Resumen

RCSB Embedding Model es una red neuronal en PyTorch desarrollada por RCSB PDB que transforma estructuras macromoleculares en 3D (o secuencias de proteínas) en vectores de embedding de longitud fija de 1.536 dimensiones. El modelo actúa como agregador sobre los embeddings por residuo del modelo de lenguaje de proteínas ESM3 (1.536 valores por residuo), devolviendo un único vector por cadena o ensamblaje para búsqueda de similitud estructural y clustering. Estructuras similares producen embeddings con alta similitud coseno.

Los pesos se utilizan a través de FoldMatch (`pip install foldmatch`), que calcula los embeddings de residuos con ESM3, ejecuta el agregador y proporciona búsqueda con FAISS y clustering. Existe una implementación web en RCSB.org bajo la función "3D Similarity". El repositorio contiene tres ficheros de pesos: el modelo original, la versión actual PO43 (capa de salida lineal) y un modelo experimental solo-secuencia de julio de 2026. El tamaño del repositorio es de 2,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregador sobre ESM3: 6 capas de transformer encoder (12 cabezas, anchura feed-forward 3.072), suma enmascarada sobre residuos, 12 bloques residuales y capa lineal final |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, sin cuantizacion publicada) |
| Idiomas soportados | en (etiqueta de la model card; el modelo opera sobre estructuras y secuencias de proteínas) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`, carga con `torch.load(path, weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un agregador de embeddings de residuos: recibe las representaciones por residuo de ESM3 (1.536 valores por residuo, calculadas a partir de la estructura 3D o de la secuencia sola) y devuelve un vector de 1.536 dimensiones por cadena o ensamblaje. La arquitectura consta de 6 capas de transformer encoder con 12 cabezas de atención y anchura feed-forward de 3.072, una suma enmascarada sobre los residuos, 12 bloques residuales y una capa lineal final. Los tres ficheros del repositorio comparten los mismos 170 tensores y formas; difieren en los pesos y, en el caso de PO43, en la ausencia de la ReLU final.

El entrenamiento se realizó sobre los dominios de CATH v4.3 S40 y SCOPe 2.08, usando puntuaciones TM-align como objetivos de similitud. PO43 mantiene la misma arquitectura y los mismos dominios de entrenamiento que el modelo original, pero sustituye la capa de salida ReLU por una capa lineal. Los embeddings generados por ficheros distintos no son comparables: un índice de búsqueda o clustering construido con un modelo debe reconstruirse para usar otro, y las puntuaciones de similitud de PO43 están en una escala diferente a las del modelo original.

## Capacidades

- Generación de embeddings de longitud fija (1.536 dimensiones) a partir de estructuras macromoleculares en 3D o de secuencias de proteínas.
- Búsqueda de similitud estructural mediante similitud coseno entre embeddings.
- Clustering de estructuras proteicas.
- Procesamiento de cadenas individuales o ensamblajes completos.
- Integración con FAISS para búsqueda vectorial a gran escala a través de FoldMatch.
- Funcionamiento en modo estructura (a partir de coordenadas 3D) o en modo solo-secuencia (sin estructura experimental).
- No dispone de tool calling, generación de texto, visión ni capacidades de agente; es un modelo de representación, no generativo.

## Casos de uso

- Búsqueda de similitud estructural en bases de datos de proteínas: el modelo permite indexar estructuras del PDB con FAISS y recuperar las más similares a una consulta mediante similitud coseno, gracias a que los embeddings de estructuras homólogas presentan alta similitud.
- Clustering de proteínas a escala de proteoma: los embeddings de 1.536 dimensiones sirven para agrupar miles de estructuras por similitud estructural sin necesidad de alineamientos por pares, reduciendo el coste computacional frente a TM-align exhaustivo.
- Anotación funcional por similitud estructural: dada una estructura de función desconocida, recuperar estructuras con embeddings cercanos y transferir anotaciones funcionales de las mismas.
- Búsqueda en modo solo-secuencia: para proteínas sin estructura experimental resuelta, el modelo puede generar embeddings a partir de la secuencia (mediante ESM3) y buscar estructuras similares en el índice, aunque con menor precisión en cadenas muy cortas (péptidos de menos de 30 residuos) en la versión PO43.
- Detección de plegamientos novedosos: estructuras cuyos embeddings quedan lejos de todos los clústeres conocidos pueden señalar pliegues no descritos previamente.
- Integración en pipelines de bioinformática: FoldMatch descarga automáticamente el fichero de pesos correcto del repositorio y fija cada versión por revisión de Hugging Face y sha256, lo que permite reproducibilidad en flujos de análisis estructural.
- Clasificación de dominios y familias: los embeddings pueden alimentar clasificadores supervisados para asignar dominios CATH o SCOPe a estructuras nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,8 GB y contiene tres ficheros de pesos, por lo que cada fichero individual es sustancialmente menor. La inferencia requiere además ejecutar ESM3 para obtener los embeddings por residuo, cuyo coste de memoria depende del tamaño de la proteína y de la versión de ESM3 utilizada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: FoldMatch (`pip install foldmatch`), que gestiona la descarga de pesos, el cálculo de embeddings con ESM3, la búsqueda con FAISS y el clustering. El modelo también puede cargarse directamente como state dict de PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| RCSB Embedding Model | Agregador sobre ESM3 para similitud estructural | 1.536 | MIT | Hugging Face + FoldMatch |
| ESM3 (EvolutionaryScale) | Modelo de lenguaje de proteínas multimodal | 1.536 por residuo | no disponible en la información | GitHub de EvolutionaryScale |
| FoldMatch | Herramienta de búsqueda y clustering (no es un modelo) | no aplica | MIT | pip install foldmatch |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los embeddings generados por ficheros distintos (PO43, modelo original, modelo solo-secuencia) no son comparables entre sí; cualquier índice o clustering debe reconstruirse al cambiar de fichero.
- Las puntuaciones de similitud de PO43 están en una escala diferente a las del modelo original.
- Con entrada solo-secuencia, PO43 es menos preciso que el modelo original en cadenas muy cortas (péptidos de menos de 30 residuos).
- El modelo depende de ESM3 para calcular los embeddings por residuo; su rendimiento y requisitos están condicionados por ese modelo externo.
- Es un modelo de representación, no generativo: no produce texto, código ni respuestas.
- Riesgo de sesgo: no se documentan sesgos específicos en la información disponible, aunque el entrenamiento se limita a dominios de CATH v4.3 S40 y SCOPe 2.08, lo que puede sesgar la representación hacia pliegues presentes en esas bases.
- Licencia MIT: permite uso comercial, modificación y redistribución con la condición de incluir el aviso de copyright y la licencia.
- El modelo experimental solo-secuencia (julio de 2026) no está integrado en ninguna versión de FoldMatch.

## Enlaces

- Hugging Face: https://huggingface.co/rcsb/rcsb-embedding-model
- FoldMatch (GitHub): https://github.com/rcsb/foldmatch
- ESM3 (GitHub): https://github.com/evolutionaryscale/esm
- Artículo de referencia: https://doi.org/10.1093/bioinformatics/btag058
- Código de entrenamiento: https://github.com/bioinsilico/rcsb-embedding-search
- Búsqueda 3D Similarity en RCSB.org: https://www.rcsb.org/search/advanced
- RCSB PDB: https://www.rcsb.org/
- RCSB PDB Data API: https://data.rcsb.org/
- PDB-101: https://pdb101.rcsb.org/
