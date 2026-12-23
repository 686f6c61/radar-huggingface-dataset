# Pawanpec/bge-m3-onnx-int8-all

## Resumen

Pawanpec/bge-m3-onnx-int8-all es una cuantizacion dinamica a INT8 del export ONNX oficial de BAAI/bge-m3, un modelo de embeddings de frases basado en XLM-RoBERTa con soporte multilingue. Lo publica el usuario Pawanpec como una de tres variantes cuantizadas (junto a int8-ffn e int8-mm) orientadas a servir en CPU con text-embeddings-inference (TEI) 1.8. El modelo produce el mismo vector denso de 1.024 dimensiones que el original (pooling CLS, normalizado L2) con un 25% del tamano de los pesos: 0,57 GB frente a los 2,27 GB del FP32.

La relevancia de esta ficha es doble: por un lado, muestra una receta reproducible de cuantizacion INT8 sobre ONNX Runtime (quantize_dynamic con reduce_range y MatMulConstBOnly sobre las 144 MatMuls con peso constante, mas las tres tablas de embedding en UINT8), y por otro documenta con mediciones reales el compromiso entre calidad de recuperacion, memoria pico y latencia en CPU. El propio autor recomienda la variante int8-ffn (154/177 aciertos en top-5 frente a 152/177 de esta build) y publica esta principalmente para comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) exportado a ONNX; pooling CLS + normalizacion L2 |
| Parametros totales | 567.735.312 bytes de pesos en el grafo (aprox. 568 M parametros en INT8/UINT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de BAAI/bge-m3) |
| Tipos de cuantizacion | INT8 per-channel con reduce_range para MatMuls; UINT8 con una escala y un zero point por tabla para los embeddings |
| Idiomas soportados | multilingue, con enfasis en ingles, hindi romanizado (Hinglish) y hindi en devanagari |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del export ONNX de BAAI/bge-m3 (revision 5617a9f61b028005a4858fdac845db406aefb181). El grafo resultante tiene 3.026 nodos: 144 MatMulInteger, 96 DynamicQuantizeLinear, 3 DequantizeLinear y 48 MatMul en FP32 (las que multiplican dos activaciones dentro de la atencion). Las tres tablas de embedding (palabra, posicion y tipo de token) se cuantizan a UINT8 con una escala por tabla y se desquantizan inmediatamente despues de cada Gather. La cuantizacion se hizo con onnxruntime.quantization.quantize_dynamic (onnxruntime 1.20.1, onnx 1.17.0, numpy 2.2.6), con reduce_range para CPUs sin VNNI y MatMulConstBOnly.

El modelo base BAAI/bge-m3 es un encoder XLM-RoBERTa entrenado para similitud de frases y recuperacion multilingue; el export ONNX oficial solo expone `sentence_embedding` (denso, 1.024 numeros) y `token_embeddings`. Las cabezas sparse y ColBERT de BGE-M3 no estan incluidas en el ONNX original (requieren `sparse_linear.pt` y `colbert_linear.pt`), por lo que esta build tampoco las ofrece. El script `quantize.py` incluido en el repo reproduce exactamente los mismos bytes al ejecutarse de nuevo.

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones con pooling CLS y normalizacion L2, equivalentes en espacio vectorial a los de BAAI/bge-m3 FP32.
- Similitud semantica de frases (sentence-similarity) y extraccion de caracteristicas (feature-extraction).
- Recuperacion de informacion multilingue: el autor midio 4.512 textos en ingles, Hinglish y hindi en devanagari, de hasta unos 3.500 caracteres.
- Salida de `token_embeddings` ademas del vector de frase, heredada del export ONNX de BAAI.
- No incluye cabezas sparse ni ColBERT (no estan en el ONNX de BAAI).
- No es un modelo generativo: no hace tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica en CPU sin GPU: el modelo cabe en 1,60 GB de memoria pico con `--max-batch-tokens 2048` en TEI, lo que permite desplegar recuperacion densa en servidores sin acelerador.
- RAG sobre corpus multilingues con mezcla de ingles, hindi y Hinglish: la similitud coseno media frente al FP32 se mantiene en 0,9875 / 0,9851 / 0,9884 por idioma, suficiente para indexar y recuperar en esos idiomas.
- Deduplicacion y clustering de documentos: los embeddings normalizados permiten umbrales de coseno estables, con la advertencia de que hay que reindexar al cambiar de build.
- Clasificacion zero-shot por similitud a prototipos: se calculan embeddings de etiquetas y se asigna la clase mas cercana, sin entrenamiento adicional.
- Servicio de embeddings en contenedor con TEI 1.8: el README documenta el comando Docker exacto con `--model-id /model --max-batch-tokens 2048 --auto-truncate`, pensado para despliegues con poca memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: al estar publicada junto a int8-ffn e int8-mm, sirve como referencia para medir el impacto de cuantizar tambien las tablas de embedding.
- Integracion en aplicaciones .NET o Java mediante ONNX Runtime nativo: el README indica que ONNX Runtime (Python, C#, Java) carga `onnx/model.onnx` desde una carpeta local manteniendo `model.onnx.data` al lado.

## Benchmarks y rendimiento

Mediciones del autor con TEI `cpu-1.8` sobre 2 CPUs de un Intel Core i5-1340P (Docker sobre Windows), con 4.512 textos de chat y preguntas en ingles, Hinglish y devanagari de hasta unos 3.500 caracteres:

| Metrica | FP32 | Esta build | int8-ffn |
|---|---|---|---|
| Pesos | 2,27 GB | 0,57 GB | 0,87 GB |
| Coseno frente al vector FP32, media / percentil 1 | 1 | 0,9871 / 0,9775 | 0,9914 / 0,9838 |
| Coseno medio por idioma (ingles / Hinglish / devanagari) | 1 | 0,9875 / 0,9851 / 0,9884 | 0,9917 / 0,9898 / 0,9922 |
| Coseno medio en 10 textos de unos 3.500 caracteres | 1 | 0,9754 | 0,9811 |
| Busqueda: respuesta en el top 5 (177 preguntas) | 154 | 152 | 154 |
| Solapamiento medio del top 5 con el top 5 de FP32 | 100% | 91% | 91% |
| Memoria pico con `--max-batch-tokens 2048` | 3,26 GB | 1,60 GB | 2,16 GB |
| Memoria pico con `--max-batch-tokens 4096` | 4,85 GB | 3,22 GB | 3,79 GB |
| Memoria pico con `--max-batch-tokens 6144` | 6,57 GB | 5,99 GB | no medido |
| `--max-batch-tokens 8192` con limite de 7 GB | terminado por OOM | terminado por OOM | no medido |
| Tiempo por texto corto, p50 / p95 (200 textos, batch 4096) | 162 / 599 ms | 64 / 140 ms | 78 / 204 ms |

No se midieron CPUs AMD, CPUs sin VNNI ni runtimes distintos del backend ONNX Runtime de TEI.

## Requisitos de hardware

- VRAM/CPU: no requiere GPU; el modelo esta pensado para CPU. Memoria pico medida en TEI: 1,60 GB con batch de 2048 tokens, 3,22 GB con 4096 y 5,99 GB con 6144; con 8192 y un limite de 7 GB el proceso muere por OOM.
- GPU recomendadas: no aplica; es una build INT8 para CPU. No hay datos de rendimiento en GPU en la informacion disponible.
- Cabe en cualquier equipo consumer: el autor lo probo en un Intel Core i5-1340P con 2 CPUs asignadas.
- Despliegue: text-embeddings-inference `cpu-1.8` (imagen `ghcr.io/huggingface/text-embeddings-inference:cpu-1.8`) y ONNX Runtime nativo (Python, C#, Java). No se menciona soporte en vLLM, llama.cpp ni Ollama.
- Importante: TEI 1.8 no carga el modelo directamente desde el Hub porque busca `onnx/model.onnx_data` y el archivo se llama `onnx/model.onnx.data`; hay que descargar el repo y pasar la carpeta local con `--model-id /model`.
- Latencia: 64 ms de mediana y 140 ms de p95 por texto corto con batch de 4096 tokens en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad top-5 (177 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pawanpec/bge-m3-onnx-int8-all (esta build) | 568 M en INT8, 0,57 GB | no disponible | 152/177 | MIT | Hugging Face, 0 descargas, 0 likes |
| Pawanpec/bge-m3-onnx-int8-ffn | 0,87 GB | no disponible | 154/177 | MIT | Hugging Face; recomendada por el autor |
| BAAI/bge-m3 (FP32 ONNX) | 2,27 GB | no disponible | 154/177 | MIT | Hugging Face, modelo oficial base |

La variante int8-ffn iguala al FP32 en aciertos top-5 y obtiene un coseno medio de 0,9914 frente a 0,9871 de esta build, a cambio de 0,30 GB mas de pesos y 0,56 GB mas de memoria pico con batch de 2048. La build int8-mm tambien se menciona en el README pero sin tabla de resultados propia.

## Limitaciones y advertencias

- El propio autor recomienda int8-ffn sobre esta build: pierde 2 aciertos top-5 frente a FP32 (152 frente a 154) y su coseno medio baja a 0,9871.
- El vector de un texto depende ligeramente del batch: DynamicQuantizeLinear elige una escala de activacion por llamada, por lo que otros textos en la misma llamada desplazan cada vector. Medido para int8-ffn (coseno minimo 0,981 en llamada de 8), no para esta build.
- Los vectores de esta build, int8-mm, int8-ffn y el FP32 de BAAI son cercanos pero no identicos: hay que mantener una sola build por indice y re-embeder al cambiar.
- No se han medido CPUs AMD, CPUs sin VNNI ni runtimes distintos del backend ONNX Runtime de TEI.
- No incluye las cabezas sparse ni ColBERT de BGE-M3, ausentes en el export ONNX oficial.
- La carga directa desde el Hub con TEI 1.8 falla por el nombre del archivo de datos (`model.onnx.data` frente a `model.onnx_data`); es obligatorio descargar el repo y montar la carpeta.
- Con `--max-batch-tokens 8192` y 7 GB de memoria el proceso muere por OOM, tanto en FP32 como en esta build.
- No hay datos de sesgos, alucinacion ni calidad fuera de los idiomas medidos (ingles, Hinglish y devanagari); el modelo no genera texto, por lo que el riesgo de alucinacion se traslada al sistema de recuperacion que lo use.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-all
- Variante recomendada por el autor: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-ffn
- Modelo base: https://huggingface.co/BAAI/bge-m3
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
- Script de cuantizacion: `quantize.py` incluido en el repositorio del modelo
