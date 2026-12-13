# strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage

## Resumen

`strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage` es una reempaquetado del encoder multilingue de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, publicado por el usuario strangelab. No es un modelo nuevo ni un reentrenamiento: mantiene intactos el tokenizador, la configuracion de pooling, la dimension de embedding (384) y el limite de secuencia (128 tokens) del original, pero almacena las matrices de pesos en FP16, lo que reduce el fichero de pesos de 470,64 MB a 235,46 MB. La inferencia de ejemplo se ejecuta en float32 sobre CPU.

El objetivo declarado es ofrecer el mismo comportamiento de similitud semantica que el modelo original con la mitad de peso en disco y en descarga, algo relevante para despliegues con almacenamiento o ancho de banda limitados, contenedores ligeros y pipelines de recuperacion densa en CPU. La model card reporta equivalencia exacta con el modelo de referencia en las pruebas realizadas: mismo primer resultado en 2.048 consultas FLORES-200 en nueve idiomas, mismas decisiones sobre 336 pares PAWS-X en siete idiomas con umbrales de coseno 0,75 y 0,85, y misma recall@1 y recall@5 en ambas direcciones de indexado.

Se trata de un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling. Su relevancia practica esta en sustituir al checkpoint original en sistemas de busqueda semantica, deduplicacion y clustering multilingue sin recalcular indices ni cambiar umbrales de similitud. La licencia es Apache 2.0 y el paquete es compatible con `sentence-transformers` 6.3.0 y con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM L12, 12 capas) |
| Parametros totales | 117.654.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de secuencia |
| Tipos de cuantizacion | Pesos almacenados en FP16; inferencia de referencia en FP32 |
| Idiomas soportados | Multilingue (evaluado en nueve idiomas FLORES-200 y siete idiomas PAWS-X) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Tamano del repo | 0,3 GB |
| Fichero de pesos | 235,46 MB (frente a 470,64 MB del original) |
| Libreria | sentence-transformers 6.3.0 |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint base: un encoder Transformer MiniLM de 12 capas con 117.654.272 parametros, salida de 384 dimensiones y pooling sobre la representacion de frase segun la configuracion original de Sentence Transformers. El modelo no ha sido reentrenado por strangelab; la unica modificacion es el almacenamiento de las matrices de pesos en FP16, que se cargan y ejecutan en float32 en el ejemplo de la model card. No se documentan en la informacion disponible ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO, ya que el autor no describe el proceso de entrenamiento del modelo base.

La innovacion tecnica del release es puramente de empaquetado: se conserva el tokenizador, la configuracion de pooling y el limite de 128 tokens, y se valida la equivalencia funcional frente al original. La model card reporta coincidencia del primer resultado en 2.048 consultas FLORES-200 en nueve idiomas, coincidencia en las decisiones sobre 336 pares PAWS-X en siete idiomas con umbrales de coseno 0,75 y 0,85, y paridad de recall@1 y recall@5 en las dos direcciones de indexado (consulta contra indice del original y viceversa). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal, impropias de un encoder de embeddings.

## Capacidades

- Generacion de embeddings de frase de 384 dimensiones para similitud semantica y recuperacion densa.
- Similitud entre frases en distintos idiomas, con soporte multilingue validado en nueve idiomas de FLORES-200 y siete de PAWS-X.
- Normalizacion de embeddings (`normalize_embeddings=True`) para usar producto escalar como coseno.
- Integracion directa con `sentence-transformers` mediante `SentenceTransformer(...)` y con Text Embeddings Inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes; es exclusivamente un encoder.
- No dispone de modo thinking ni de capacidades multimodales.

## Casos de uso

- Busqueda semantica multilingue en CPU: indexar documentos y consultas con el mismo encoder de 384 dimensiones y recuperar por similitud coseno; al mantener el comportamiento del original, los indices existentes siguen siendo validos sin reindexar.
- Deduplicacion de contenido en varios idiomas: comparar embeddings de articulos, tickets o registros con umbrales de coseno ya calibrados (0,75 y 0,85 en la validacion PAWS-X) para decidir si dos textos son equivalentes.
- Clustering y clasificacion no supervisada de textos: agrupar resenas, correos o incidencias por similitud semantica en pipelines de analitica, con un coste de almacenamiento de pesos de 235,46 MB por instancia.
- Recuperacion aumentada (RAG) en despliegues con recursos limitados: usar el encoder como retriever en contenedores ligeros o entornos edge donde el fichero de 470,64 MB del original es un lastre.
- Moderacion y matching de parafrasis: detectar formulaciones equivalentes de una misma consulta o reclamacion en distintos idiomas, apoyandose en la paridad de decisiones reportada frente al original.
- Sistemas de recomendacion y similitud entre items: calcular vecinos mas cercanos sobre catalogos multilingues con embeddings de 384 dimensiones y comparacion por producto escalar normalizado.
- Migracion sin friccion: sustituir el checkpoint original por este release en un servicio existente de Sentence Transformers cambiando solo el identificador del modelo, manteniendo recall@1 y recall@5 segun la model card.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente, campo `verified: false`):

| Metrica | Resultado | Referencia |
|---|---|---|
| Descarga de pesos (MB) | 235,46 | 470,64 (modelo original) |
| FLORES-200, mismo primer resultado | 2.048 / 2.048 consultas | Modelo original |
| PAWS-X, mismas decisiones a coseno 0,75 y 0,85 | 336 / 336 pares | Modelo original |
| Idiomas evaluados | 9 (FLORES-200) y 7 (PAWS-X) | — |

La model card indica ademas que recall@1 y recall@5 coincidieron con el original en ambas direcciones de indexado (consulta contra indice del original y viceversa). No se publican metricas absolutas de calidad (por ejemplo, precision o recall absolutos, ni puntuaciones MMLU, HumanEval o GSM8K, que no aplican a un encoder).

## Requisitos de hardware

- VRAM: no requiere GPU; el ejemplo de referencia se ejecuta en CPU con `device="cpu"` y `dtype=torch.float32`.
- Memoria RAM estimada: en torno a 0,5 GB en FP32 para pesos y overhead del runtime; menos si se sirve en FP16.
- GPU: opcional; cualquier GPU con al menos 1 GB de memoria libre puede alojar el modelo en FP32. No se requiere A100 ni H100.
- Consumer GPU: cabe en cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en CPU de un solo nucleo para lotes pequenos.
- Despliegue: `sentence-transformers` 6.3.0, Text Embeddings Inference (tag `text-embeddings-inference`), y cualquier runtime compatible con safetensors y el tokenizador BERT multilingue. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Pesos | Licencia | Notas |
|---|---|---|---|---|---|---|
| strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage | 117,65 M | 128 tokens | 384 | 235,46 MB (FP16) | Apache 2.0 | Reempaquetado FP16 del original |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 117,65 M | 128 tokens | 384 | 470,64 MB | Apache 2.0 | Modelo de referencia |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | no disponible en la informacion | no disponible | no disponible | no disponible | Apache 2.0 | Alternativa multilingue de mayor tamano, sin datos en la fuente |

La comparativa se limita a los datos aportados; no se dispone de mediciones propias de otros encoders multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona, no escribe codigo y no soporta tool calling ni agentes.
- Limite de secuencia de 128 tokens: textos mas largos se truncan, lo que puede degradar la representacion de documentos extensos.
- La equivalencia con el original se declara sobre las pruebas del autor (FLORES-200 y PAWS-X) y con `verified: false`; no hay validacion independiente publicada.
- El almacenamiento en FP16 con inferencia en FP32 puede introducir diferencias numericas minimas frente al original en casos no cubiertos por las pruebas; conviene validar con el propio corpus antes de migrar indices en produccion.
- No se documentan sesgos especificos, pero al heredar el modelo base arrastra los sesgos de su dataset de entrenamiento, no descrito en la informacion disponible.
- Riesgo de falsos positivos y negativos en similitud segun el umbral de coseno elegido; los umbrales 0,75 y 0,85 solo estan validados en PAWS-X.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como release de empaquetado con 70 descargas y 0 likes en el momento de la consulta.
- No se documentan idiomas soportados de forma oficial mas alla de los nueve de FLORES-200 y siete de PAWS-X usados en la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Checkpoint original referenciado: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42
- FLORES-200: https://github.com/facebookresearch/flores
- PAWS-X: https://github.com/google-research-datasets/paws/tree/master/pawsx
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage/blob/9ad6151498b21f0d1c2868cebf41a272e0735ddb/README.md
