# SamModelLab/bina-embed-fa-12m

## Resumen
Bina-Embed-Fa-12M es un modelo de embeddings estáticos bilingüe persa-inglés desarrollado por SamModelLab. Convierte texto en vectores densos de 256 dimensiones mediante una tabla de pesos int8 de 12,4 MB más un tokenizador WordPiece de 48.000 tokens, y funciona íntegramente en CPU sin dependencias de GPU.

Resuelve el problema de disponer de búsqueda semántica y recuperación de información en persa e inglés con huella mínima: mantiene el 76 % de la media de 30 tareas de su profesor Qwen3-Embedding-4B con aproximadamente 1/650 del tamaño de los pesos, y se queda cerca de blink-multilingual-64M en recuperación con 1/20 del tamaño.

Es relevante ahora porque los modelos estáticos tipo Model2Vec permiten desplegar índices vectoriales en dispositivos sin acelerador, servicios de bajo coste y entornos aislados. La contrapartida deliberada es que sacrifica el orden de las palabras, por lo que el emparejamiento de frases paralelas (Tatoeba) cae a 61,96 frente a 93,62 del profesor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (Model2Vec): WordPiece + media ponderada de vectores por token y normalización L2 |
| Parámetros totales | 12,3 M (tabla 48.000 × 256; versión recortada de 128d: 6,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento |
| Tipos de cuantización | int8 (tabla `embeddings_int8` + escalas por token); la rebanada de 128d deriva de la misma tabla |
| Idiomas soportados | persa (fa) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model_int8.safetensors`), más `tokenizer.json` y `normalizer.py` |

## Arquitectura y entrenamiento
El modelo no es un transformer: es una tabla de embeddings por token que se promedia sobre la secuencia (bolsa de palabras ponderada) y se normaliza. El tokenizador es un WordPiece equilibrado propio de 48.000 tokens (`clean_48k_wp`) que opera sobre el texto normalizado con `normalizer.py`, que unifica variantes árabes y persas, elimina diacríticos y tatweel, convierte dígitos persas y arábigo-índicos a ASCII, sustituye ZWNJ por espacio y pasa a minúsculas el ASCII.

El entrenamiento se hizo por destilación en dos fases. Primero se ajustó un PCA de 2.560 a 256 dimensiones (66,37 % de varianza explicada) sobre 80.000 textos con embeddings de Qwen3-Embedding-4B. Después se inicializó la tabla 48.000 × 256 proyectando los embeddings de token del profesor mediante ese PCA, escalándolos con pesos SIF de frecuencia documental, y se ejecutó destilación tipo Tokenlearn con `EmbeddingBag` sobre 470.000 pasajes en persa e inglés procedentes de `wikimedia/wikipedia` (fa/en), `epfml/FineWeb2-HQ`, `HuggingFaceFW/fineweb-edu`, consultas de entrenamiento muestreadas y frases paralelas, con pérdida coseno tipo Matryoshka. Qwen3-Embedding-4B actúa como profesor principal de destilación y reordenación, y BAAI/bge-m3 aporta el 50 % del objetivo relacional (matriz de Gram) previo al PCA.

## Capacidades
- Generación de embeddings de texto de 256 dimensiones para recuperación densa y similitud semántica.
- Bilingüe persa-inglés en el mismo espacio vectorial, lo que permite consultas en inglés contra documentos en persa y viceversa (con la salvedad de Tatoeba).
- Recuperación de pasajes (nDCG@10) y reordenación por similitud coseno.
- Tokenizador y normalizador propios que tratan las variantes ortográficas del persa y del árabe.
- Inferencia en CPU con NumPy puro, sin framework de deep learning.
- Dimensiones reducibles por recorte a 128d con pérdida medida de calidad.
- No soporta tool calling, agentes, multimodalidad ni razonamiento multi-paso: sólo produce vectores.

## Casos de uso
- Búsqueda semántica en corpus persas: el modelo codifica consultas y documentos en el mismo espacio de 256 dimensiones y permite un índice vectorial en CPU sobre colecciones de cientos de miles de documentos, como demuestra PersianWeb (166.819 documentos, nDCG@10 de 47,65).
- Motor de búsqueda local en dispositivos sin GPU: los pesos int8 de 12,4 MB y el tokenizador de 1,2 MB caben en cualquier embebido o aplicación de escritorio y permiten ejecutar la recuperación sin red.
- Deduplicación y agrupamiento de textos bilingües: la similitud coseno sobre pasajes permite detectar duplicados o agrupar noticias en persa e inglés dentro del mismo índice.
- Clasificación y enrutado de tickets con muy baja latencia: al ser un promedio de vectores sin transformer, la codificación de una entrada es una operación de indexación y media, adecuada para pipelines de alto volumen en CPU.
- Filtro de primera etapa en un sistema RAG: recuperar 50-100 candidatos con Bina y reordenarlos con un cross-encoder o un modelo generativo, aprovechando el coste casi nulo de la fase inicial.
- Base de recuperación para MIRACL-fa o colecciones web persas reducidas: 58,49 de nDCG@10 en el pool reducido de 56.405 documentos de MIRACL-fa dev lo hace viable como línea base y como sistema de bajo coste en producción.
- Monitorización de similitud en producción: medir deriva de contenidos comparando embeddings antes y después, con memoria y CPU despreciables.

## Benchmarks y rendimiento

Todas las filas se evaluaron sobre las mismas 30 tareas bajo MTEB 2.28.4 (profesor en bfloat16, longitud máxima 512). Las puntuaciones están sobre 100.

| Modelo | Tipo | Tamaño en disco | FaMTEB (16) | NanoBEIR (13) | Tatoeba (pes-eng) | Media 30 tareas |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `Qwen/Qwen3-Embedding-4B` (profesor) | Transformer (4B) | ~8,0 GB | 70,80 | 69,73 | 93,62 | 71,10 |
| `intfloat/multilingual-e5-small` | Transformer (118M) | ~470 MB | 63,10 | 58,20 | 86,26 | 61,75 |
| `minishlab/blink-multilingual-64M` | Estático / Model2Vec (64M) | ~256 MB | 58,70 | 48,02 | 84,81 | 54,94 |
| `SamModelLab/bina-embed-fa-12m` (256d int8) | Estático (12,3M) | 12,4 MB (sólo pesos) | 59,49 | 47,24 | 61,96 | 54,27 |
| `SamModelLab/bina-embed-fa-12m` (rebanada 128d) | Estático (6,1M) | 6,2 MB (sólo pesos) | 58,36 | 43,35 | 54,02 | 51,71 |
| `minishlab/potion-multilingual-128M` | Estático / Model2Vec (128M) | 488,6 MB (tensor fp32) | 55,58 | 36,65 | 53,42 | 47,31 |

A esos 12,4 MB hay que añadir el `tokenizer.json` de 1,2 MB. La media de 54,27 pondera igual todos los 30 trabajos: 16 en persa (FaMTEB), 13 de recuperación en inglés (NanoBEIR) y uno de emparejamiento de frases paralelas persa-inglés (Tatoeba).

En dos benchmarks adicionales de recuperación en persa, consultas y documentos se codificaron desde la tabla int8 y se guardaron como vectores float32 (sin cuantización del índice): nDCG@10 (×100) de 58,49 en MIRACL-fa dev (pool reducido de 56.405 documentos) y 47,65 en PersianWeb (los 166.819 documentos completos).

## Requisitos de hardware
- VRAM: 0 MB. La inferencia se ejecuta en CPU con NumPy; los pesos ocupan 12,4 MB en int8 más 1,2 MB de tokenizador.
- GPU: no requerida. Cualquier GPU puede alojar el vector y la tabla sin presión de memoria; no hay impacto medido en la información disponible.
- Consumer GPU: irrelevante, cabe en cualquier dispositivo y corre igualmente en CPU.
- Despliegue: `numpy`, `tokenizers`, `safetensors` y `huggingface_hub` según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son servidores de generación, no aplicables a un modelo de embeddings estático).
- Latencia y throughput: no disponible en la información proporcionada.
- Precisión: los cálculos se hacen en int8 con escalas en float32 y la salida es un vector float32 de 256 dimensiones; la longitud máxima por fragmento es de 512 tokens.

## Comparativa con modelos similares

| Criterio | Bina-Embed-Fa-12M | blink-multilingual-64M | multilingual-e5-small | Qwen3-Embedding-4B |
| :--- | :--- | :--- | :--- | :--- |
| Tipo | Estático Model2Vec | Estático Model2Vec | Transformer | Transformer |
| Parámetros | 12,3 M | 64 M | 118 M | 4 B |
| Dimensión | 256 (recortable a 128) | no disponible | no disponible | 2.560 |
| Contexto | 512 tokens | no disponible | no disponible | 512 en la evaluación |
| Peso en disco | 12,4 MB int8 | ~256 MB | ~470 MB | ~8,0 GB |
| Media 30 tareas | 54,27 | 54,94 | 61,75 | 71,10 |
| Tatoeba | 61,96 | 84,81 | 86,26 | 93,62 |
| Licencia | Apache-2.0 | no disponible | no disponible | no disponible |
| Idiomas | fa, en | multilingüe | multilingüe | multilingüe |

Frente a blink-multilingual-64M, Bina es unas 20 veces menor y queda a 0,67 puntos de media, pero pierde 22,85 puntos en Tatoeba. Frente a multilingual-e5-small, Bina pesa unas 38 veces menos y cede 7,48 puntos de media. Frente a su profesor Qwen3-Embedding-4B, conserva el 76 % de la media con ~1/650 del tamaño. Bina supera a potion-multilingual-128M en las tres suites pese a ser 39 veces menor en disco.

## Limitaciones y advertencias
- El modelo promedia vectores por token y pierde el orden: frases que usan las mismas palabras en papeles distintos pueden obtener una similitud alta. No es apto para tareas sensibles al orden gramatical, como la paráfrasis fina o el reconocimiento de relaciones sintácticas.
- El emparejamiento de frases paralelas persa-inglés es claramente débil (61,96 en Tatoeba frente a 84,81 de blink-multilingual-64M y 93,62 del profesor). No usarlo para minería de bitextos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos por similitud léxica: dos textos con solapamiento de vocabulario pueden puntuar alto sin ser semánticamente equivalentes.
- Una entrada vacía o compuesta sólo por tokens desconocidos devuelve el vector cero; hay que excluir esos vectores al indexar.
- Hay que fijar la misma revisión del modelo para consultas y documentos, y reconstruir el índice si cambian el tokenizador o los pesos. Los textos largos deben trocearse en fragmentos de hasta 512 tokens.
- El normalizador se carga desde `normalizer.py` dentro del repositorio y la model card recomienda verificar su SHA-256 antes de ejecutarlo, lo que implica ejecutar código descargado.
- Cobertura lingüística limitada a persa e inglés: en otros idiomas el rendimiento no está medido y previsiblemente degrada.
- Licencia Apache-2.0, permisiva para uso comercial, sin cláusulas de restricción adicionales indicadas en la información disponible.
- La cuantización int8 de la tabla es la única publicada; no se documentan versiones fp16 o fp32 para la tabla completa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SamModelLab/bina-embed-fa-12m
- Profesor de destilación Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Profesor relacional BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Comparativa blink-multilingual-64M: https://huggingface.co/minishlab/blink-multilingual-64M
- Comparativa potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
- Comparativa multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper o blog del autor: no disponible en la información proporcionada.
