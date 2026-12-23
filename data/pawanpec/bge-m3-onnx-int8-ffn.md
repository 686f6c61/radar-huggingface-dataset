# Pawanpec/bge-m3-onnx-int8-ffn

## Resumen

`Pawanpec/bge-m3-onnx-int8-ffn` es una version cuantizada a INT8 del export ONNX oficial de BAAI/bge-m3, un modelo de embeddings multilingue basado en arquitectura XLM-RoBERTa. Lo publica el usuario Pawanpec y su proposito es servir embeddings densos de 1.024 dimensiones en CPU mediante text-embeddings-inference (TEI) 1.8, reduciendo el peso de los pesos de 2,27 GB a 0,87 GB (38 % del tamano original) sin eliminar ninguna de las dos salidas que ofrece el ONNX de BAAI (`sentence_embedding` y `token_embeddings`).

La cuantizacion se aplica de forma dinamica sobre pesos (INT8 por canal, con `reduce_range` para CPUs sin VNNI) en todos los MatMul con peso constante y en el Gather de embeddings, pero se mantienen en FP32 las 24 salidas de las capas feed-forward (`encoder/layer.N/output/dense`), que son las que mayor error acumulan al cuantizarse. El resultado es un modelo orientado a despliegues en CPU con requisitos de memoria sensiblemente menores y latencias p50/p95 aproximadamente la mitad que el FP32, con una similitud coseno media de 0,991 frente a la salida original.

Es relevante porque permite ejecutar busqueda semantica y recuperacion multilingue (ingles, hindi romanizado e hindi en devanagari) en hardware sin GPU, con una perdida de calidad medida y documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) exportado a ONNX |
| Parametros totales | no disponible (modelo base BAAI/bge-m3, ~568 M segun el modelo original; el repo no lo explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el autor indica que no se midieron textos de mas de 2.048 tokens |
| Tipos de cuantizacion | INT8 dinamico (per channel, `reduce_range`) en MatMul con peso constante y Gather de embeddings; 24 MatMul de salida feed-forward en FP32 |
| Idiomas soportados | multilingue (etiquetas: multilingual, en, hi); evaluado con ingles, hinglish e hindi en devanagari |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del export ONNX oficial de BAAI/bge-m3, que a su vez es un encoder XLM-RoBERTa entrenado para generar representaciones densas de frases y pasajes. El autor parte de `onnx/model.onnx` y `onnx/model.onnx_data` de la revision `5617a9f61b028005a4858fdac845db406aefb181` de BAAI/bge-m3, verificada por sha256, y aplica `onnxruntime.quantization.quantize_dynamic` (onnxruntime 1.20.1, onnx 1.17.0) con cuantizacion INT8 por canal y `reduce_range` para CPUs sin instrucciones VNNI.

La innovacion tecnica concreta es el criterio de que capas se dejan sin cuantizar: las 24 MatMul de salida de las capas feed-forward (`encoder/layer.N/output/dense`) permanecen en FP32 porque son las que introducen mayor error al cuantizarse. El tokenizer y los ficheros de configuracion son los de BAAI sin cambios, y los pesos se guardan con los nombres que TEI descarga. El repositorio incluye `build_int8_ffn.py` para reconstruir el modelo a partir de los ficheros originales.

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones con pooling CLS y normalizacion L2, identico al de BAAI/bge-m3.
- Salida adicional `token_embeddings` (embeddings por token), igual que el ONNX de BAAI.
- Recuperacion semantica y similitud de frases (`sentence-similarity`, `feature-extraction`).
- Soporte multilingue: el autor evalua con textos en ingles, hinglish (hindi romanizado) e hindi en devanagari.
- Compatible con text-embeddings-inference (TEI) 1.8 en CPU, con `--max-batch-tokens` y `--auto-truncate`.
- No incluye las cabeceras de recuperacion dispersa (sparse) ni ColBERT: BAAI las distribuye en `sparse_linear.pt` y `colbert_linear.pt`, que el export ONNX no contiene.

## Casos de uso

- Busqueda semantica en CPU sin GPU: el modelo sirve para indexar y consultar corpus en ingles e hindi con TEI en contenedor `cpu-1.8`, usando `--max-batch-tokens 2048` y `--auto-truncate`; el autor midio 154 aciertos en top-5 sobre 177 preguntas, identico al modelo FP32.
- Atencion al cliente multilingue con preguntas en hinglish: al cubrir ingles, hindi romanizado y devanagari, permite enrutar consultas de usuarios a articulos de ayuda mediante similitud coseno sin depender de traduccion previa.
- Despliegue en servidores sin GPU dedicada: con 2,16 GB de pico de memoria a `--max-batch-tokens 2048` (frente a 3,26 GB del FP32), cabe en instancias CPU modestas como un Intel Core i5-1340P.
- RAG de bajo coste en entornos on-premise: los embeddings densos de 1.024 dimensiones se almacenan en un indice vectorial y se consultan con latencias p50 de 78 ms y p95 de 204 ms para textos cortos en el hardware medido.
- Deduplicacion y agrupacion de documentos: la salida `token_embeddings` permite comparar pasajes a nivel de token, util para detectar duplicados o solapamientos en corpus multilingues.
- Clasificacion y filtrado por similitud: usar los vectores normalizados como caracteristicas para clasificadores ligeros o para filtrar contenido por cercania a prototipos.

## Benchmarks y rendimiento

Datos medidos por el autor el 23 de diciembre de 2026 con TEI `cpu-1.8`, 2 CPUs de un Intel Core i5-1340P (Docker sobre Windows), sobre 4.512 textos de chat y preguntas en ingles, hinglish y hindi en devanagari de hasta ~3.500 caracteres:

| Comprobacion | FP32 (BAAI/bge-m3) | Esta build INT8 |
|---|---|---|
| Coseno frente al vector FP32, media / percentil 1 (4.512 textos) | 1 | 0,991 / 0,984 |
| Coseno medio por idioma: ingles / hinglish / devanagari | 1 | 0,992 / 0,990 / 0,992 |
| Busqueda: respuesta en top-5 (177 preguntas) | 154 | 154 |
| Memoria pico, `--max-batch-tokens 2048` | 3,26 GB | 2,16 GB |
| Memoria pico, `--max-batch-tokens 4096` | 4,85 GB | 3,79 GB |
| Tiempo por texto corto, p50 / p95 (200 textos, `--max-batch-tokens 4096`) | 162 / 599 ms | 78 / 204 ms |

El autor advierte de que el vector de un texto depende ligeramente del lote: la cuantizacion dinamica elige una escala de activacion por llamada (`DynamicQuantizeLinear`, 72 nodos), de modo que otros textos del mismo lote desplazan ligeramente cada vector. Medido sobre 200 textos embebidos solos y en lotes de 8: coseno medio 0,995, percentil 1 0,988, minimo 0,981. Embebiendo cada texto por separado, la busqueda encontro 153 de 177 (154 en lotes).

No medido: CPUs AMD, CPUs sin VNNI, runtimes distintos del backend ONNX Runtime de TEI, y textos de mas de 2.048 tokens salvo el pico de memoria.

## Requisitos de hardware

- VRAM: no aplica, es un modelo para CPU; el autor solo reporta memoria pico de proceso (2,16 GB con `--max-batch-tokens 2048` y 3,79 GB con 4096).
- GPU recomendadas: no disponibles; el modelo esta pensado para servir en CPU con TEI `cpu-1.8`.
- Cabe en hardware consumer: si, medido en 2 CPUs de un Intel Core i5-1340P; el autor no ha probado CPUs AMD ni CPUs sin VNNI.
- Opciones de despliegue: text-embeddings-inference (TEI) 1.8 en CPU mediante la imagen `ghcr.io/huggingface/text-embeddings-inference:cpu-1.8`, con `--model-id`, `--revision`, `--max-batch-tokens` y `--auto-truncate`. No se documentan otras opciones (llama.cpp, Ollama, vLLM, TGI).
- Latencia y throughput: p50 de 78 ms y p95 de 204 ms por texto corto con `--max-batch-tokens 4096` en el hardware medido; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pawanpec/bge-m3-onnx-int8-ffn | no disponible (~568 M en el base) | no disponible | ONNX INT8 | MIT | 0,87 GB de pesos, orientado a CPU con TEI |
| BAAI/bge-m3 (FP32 ONNX) | ~568 M | no disponible | ONNX FP32 | MIT | 2,27 GB de pesos; misma salida densa y por token; incluye sparse y ColBERT en ficheros aparte |
| BAAI/bge-m3 (modelo original) | ~568 M | no disponible | safetensors | MIT | Referencia de calidad; el export ONNX no incluye `sparse_linear.pt` ni `colbert_linear.pt` |

No se dispone de datos de benchmarks de terceros ni de comparaciones con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Los vectores de esta build y los del modelo FP32 de BAAI son cercanos pero no identicos: el autor recomienda mantener una sola build por indice y re-embeder al cambiar.
- La cuantizacion dinamica introduce dependencia del lote: el vector de un texto varia ligeramente segun los demas textos de la misma llamada (coseno minimo 0,981 en la medicion con lotes de 8).
- No se han medido CPUs AMD, CPUs sin VNNI, runtimes distintos del backend ONNX Runtime de TEI, ni textos de mas de 2.048 tokens (salvo el pico de memoria).
- El export ONNX no incluye las cabeceras de recuperacion dispersa ni ColBERT de BAAI/bge-m3; solo ofrece embeddings densos y por token.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones independientes en la informacion disponible.
- La licencia MIT permite uso comercial, pero el autor pide citar BGE-M3 como indica la model card de BAAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-ffn
- Modelo base: https://huggingface.co/BAAI/bge-m3
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
- Revision de BAAI/bge-m3 usada como fuente: `5617a9f61b028005a4858fdac845db406aefb181`
