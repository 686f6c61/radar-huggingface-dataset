# Pawanpec/bge-m3-onnx-int8-ffn

## Resumen

`Pawanpec/bge-m3-onnx-int8-ffn` es una version cuantizada en INT8 del export ONNX oficial de BAAI/bge-m3, publicada por el usuario Pawanpec el 23 de diciembre de 2026. El modelo mantiene la tarea original de generacion de embeddings densos (feature-extraction) con vectores de 1.024 dimensiones y pooling CLS normalizado, y esta pensado para servir en CPU con text-embeddings-inference (TEI) 1.8 mediante su backend de ONNX Runtime.

La relevancia de esta build esta en el ahorro de recursos: pasa de 2,27 GB en FP32 a 0,87 GB, un 38 % del tamano original, con una perdida de fidelidad medida muy contenida (coseno medio de 0,991 frente al vector FP32 en 4.512 textos). Ademas, la cuantizacion se ha aplicado de forma selectiva: las 24 salidas de las capas feed-forward del encoder se mantienen en FP32 porque son las que acumulan mayor error al cuantizarse.

El modelo esta orientado a busqueda semantica y recuperacion de informacion multilingue, con especial atencion al ingles, hindi en Devanagari y hindi romanizado (Hinglish). Se distribuye bajo licencia MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), exportado a ONNX |
| Parametros totales | no disponible (el modelo base BAAI/bge-m3 tiene 568M; esta build no declara el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las pruebas se hicieron con textos de hasta unos 3.500 caracteres y hasta 2.048 tokens |
| Tipos de cuantizacion | INT8 dinamico por canal con `reduce_range` en MatMuls de peso constante; tablas de embedding en UINT8 con escala y punto cero por tabla (descuantizadas tras cada Gather); salidas feed-forward en FP32 |
| Idiomas soportados | multilingue; declarados: ingles, hindi (incluye hindi romanizado/Hinglish segun las pruebas del autor) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`) |

## Arquitectura y entrenamiento

La build parte del archivo ONNX oficial de `BAAI/bge-m3` en la revision `5617a9f61b028005a4858fdac845db406aefb181`, verificado por sha256. La cuantizacion se realizo con `onnxruntime.quantization.quantize_dynamic` (onnxruntime 1.20.1, onnx 1.17.0) sobre todos los MatMul con peso constante. La innovacion tecnica respecto a una cuantizacion INT8 generica es doble: las 24 matrices de salida de las capas feed-forward (`encoder/layer.N/output/dense`) se mantienen en FP32 por ser las que introducen mayor error, y las tres tablas de embedding (palabra, posicion y tipo de token) se cuantizan a UINT8 con una escala y un punto cero por tabla, descuantizandose inmediatamente despues de cada Gather.

El modelo conserva las dos salidas que ofrece el ONNX oficial de BAAI: `sentence_embedding` (vector denso de 1.024 numeros, pooling CLS y normalizado) y `token_embeddings`. No incluye las cabezas sparse ni ColBERT, que requieren `sparse_linear.pt` y `colbert_linear.pt` y no estan presentes en el export ONNX del modelo base. No se ha realizado ningun reentrenamiento: los ficheros de tokenizer y configuracion son los de BAAI sin modificar. El script `build_int8_ffn.py` incluido en el repositorio permite reproducir la build.

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones con pooling CLS y normalizacion L2.
- Similitud semantica entre frases y recuperacion de informacion (sentence-similarity, feature-extraction).
- Busqueda semantica multilingue en ingles, hindi en Devanagari y Hinglish.
- Salida `token_embeddings` adicional para usos que requieran representaciones a nivel de token.
- Compatibilidad directa con text-embeddings-inference (TEI) 1.8 en modo CPU via ONNX Runtime.
- No dispone de tool calling, generacion de texto, capacidades de agente, vision ni audio: es un modelo exclusivamente de embeddings.
- No incluye recuperacion dispersa (sparse) ni ColBERT, al no estar presentes las cabezas correspondientes en el ONNX base.

## Casos de uso

- Busqueda semantica sobre corpus multilingues en ingles e hindi: se indexan los documentos una vez con el modelo y se consulta por similitud coseno; el autor verifico que la respuesta aparece en el top 5 en 154 de 177 preguntas, identico al FP32.
- Sistemas RAG en produccion sobre CPU: al ocupar 2,16 GB de pico con `--max-batch-tokens 2048` (frente a 3,26 GB del FP32), es viable desplegar el indexador en maquinas sin GPU dedicada.
- Clasificacion y deduplicacion de contenido: embeddings para agrupar articulos, tickets o mensajes por similitud.
- Atencion al cliente en Hinglish: el modelo cubre textos de chat y preguntas en hindi romanizado, con coseno medio de 0,990 frente al FP32 en esa variante.
- Servicio de embeddings de baja latencia en CPU: medido en un Intel Core i5-1340P con 2 nucleos, la mediana para un texto corto es de 78 ms y el p95 de 204 ms, entre 2 y 3 veces mas rapido que el FP32 (162 ms p50 / 599 ms p95).
- Despliegue con TEI en contenedor Docker: basta lanzar `ghcr.io/huggingface/text-embeddings-inference:cpu-1.8` apuntando al repositorio con `--max-batch-tokens 2048 --auto-truncate`.
- Indexacion economica de grandes volumenes: al ser el 38 % del tamano del FP32, reduce requisitos de almacenamiento y memoria de la infraestructura de vectores.

## Benchmarks y rendimiento

Mediciones del autor (23 de diciembre de 2026) con TEI `cpu-1.8` sobre 2 nucleos de un Intel Core i5-1340P (Docker sobre Windows), con 4.512 textos de chat y preguntas en ingles, Hinglish y hindi en Devanagari de hasta unos 3.500 caracteres:

| Prueba | FP32 (BAAI/bge-m3) | Esta build |
|---|---|---|
| Coseno frente al vector FP32, media / percentil 1 | 1 | 0,991 / 0,984 |
| Coseno medio por idioma: ingles / Hinglish / Devanagari | 1 | 0,992 / 0,990 / 0,992 |
| Busqueda: respuesta en el top 5 (177 preguntas) | 154 | 154 |
| Memoria pico con `--max-batch-tokens 2048` | 3,26 GB | 2,16 GB |
| Memoria pico con `--max-batch-tokens 4096` | 4,85 GB | 3,79 GB |
| Tiempo por texto corto, p50 / p95 (200 textos, batch 4096) | 162 / 599 ms | 78 / 204 ms |

No se han publicado resultados sobre benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. No se han medido CPUs AMD, CPUs sin VNNI, runtimes distintos del backend ONNX Runtime de TEI ni textos de mas de 2.048 tokens salvo el pico de memoria.

## Requisitos de hardware

- Memoria pico en inferencia: 2,16 GB con `--max-batch-tokens 2048` y 3,79 GB con `--max-batch-tokens 4096`, medidos en CPU.
- GPU recomendadas: no aplica ni se documenta despliegue en GPU; el modelo esta pensado para servicio en CPU con TEI 1.8.
- Cabe en cualquier maquina con al menos 3-4 GB de RAM disponible para el proceso; no requiere GPU de consumo.
- Recomendado CPU con soporte VNNI para aprovechar `reduce_range`; el autor advierte que no ha medido CPUs sin VNNI ni AMD.
- Opciones de despliegue: text-embeddings-inference (TEI) 1.8 con backend ONNX Runtime; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo generativo.
- Latencia medida: 78 ms de mediana y 204 ms de p95 para un texto corto en 2 nucleos de Intel Core i5-1340P.
- Contraindicacion importante: los vectores de esta build y los del FP32 no son iguales; hay que mantener una sola build por indice y re-indexar si se cambia de build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pawanpec/bge-m3-onnx-int8-ffn | no disponible (base 568M) | no disponible (pruebas hasta 2.048 tokens) | ONNX, INT8 con FFN en FP32 | MIT | 51 descargas, 0 likes a 26/12/2026 |
| BAAI/bge-m3 (FP32 ONNX) | 568M | 8.192 tokens (modelo base) | ONNX FP32, 2,27 GB | MIT | Oficial de BAAI, ampliamente usado |
| BAAI/bge-m3 (PyTorch) | 568M | 8.192 tokens (modelo base) | safetensors | MIT | Oficial de BAAI |

No hay datos de benchmark comparativos con otras builds cuantizadas de bge-m3 en la informacion disponible.

## Limitaciones y advertencias

- Los vectores dependen del lote: la cuantizacion dinamica calcula una escala de activacion por llamada (`DynamicQuantizeLinear`, 72 nodos), de modo que los textos del mismo batch se influyen ligeramente. El autor midio coseno medio de 0,995, percentil 1 de 0,988 y minimo de 0,981 entre incrustar un texto solo o en un lote de 8; en busqueda, 153 de 177 frente a 154 en lotes.
- No reutilizar indices construidos con el modelo FP32: los vectores son cercanos pero no identicos, por lo que hay que re-indexar al cambiar de build.
- No soporta recuperacion dispersa ni ColBERT, al no incluir las cabezas `sparse_linear.pt` y `colbert_linear.pt`.
- No se ha medido el rendimiento en CPUs AMD, CPUs sin VNNI ni en runtimes distintos del backend ONNX Runtime de TEI.
- No hay datos de sesgos, tasas de alucinacion (aunque no es un modelo generativo) ni evaluaciones fuera de los idiomas probados (ingles, Hinglish y hindi en Devanagari).
- El repositorio tiene 0 likes y 51 descargas, por lo que es una build reciente con poca validacion comunitaria externa.
- La licencia MIT permite uso comercial; el autor recomienda citar BGE-M3 segun indica BAAI en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-ffn
- Modelo base: https://huggingface.co/BAAI/bge-m3
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
