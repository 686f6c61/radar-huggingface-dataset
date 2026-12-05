# RikkaBotan/NexteraBERT-Mezzoforte-220M-en

## Resumen

NexteraBERT-Mezzoforte-220M-en es un encoder bidireccional de tipo masked language modeling (MLM) desarrollado por RikkaBotan, orientado a contextos largos y a un coste de computo lineal en la longitud de entrada. Con 212,6 millones de parametros, 18 bloques y un preentrenamiento de 130B tokens en ingles, el modelo se presenta como la variante principal del paper de NexteraBERT. Su propuesta diferencial es una arquitectura hibrida de mezcladores de tokens: gating liquido (SnowLily), atencion de ventana deslizante de 256 tokens (NexteraSWA), atencion completa (NexteraSelfAttention) y atencion por bandas de 4 tokens (NexteraHRA).

El modelo compite directamente con ModernBERT-base, pero con dos ordenes de magnitud menos de tokens de preentrenamiento (130B frente a 2T). Aun asi, supera a ModernBERT-base en la media de MTEB v2 en ingles (54,70 frente a 53,63), en BEIR (43,89 frente a 43,09) y, de forma muy marcada, en retencion de rendimiento al extrapolar longitud: el incremento de perdida de 8.192 a 65.536 tokens es de solo +3,8% frente al +83,0% de ModernBERT-base.

Es relevante ahora porque ofrece una via practica para tareas de recuperacion, clasificacion y reranking sobre documentos largos sin el coste cuadratico de la atencion completa. Su licencia MIT y la disponibilidad de codigo de inferencia en C++ estilo llama.cpp facilitan su integracion en produccion. El pipeline declarado es fill-mask, no generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer hibrido con 18 bloques: 8 SnowLily (gating liquido), 5 NexteraSWA (ventana deslizante 256), 3 NexteraSelfAttention (atencion completa), 2 NexteraHRA (bandas de 4 tokens); GQA con 16 cabezas de query y 8 de key/value; SSSMax en bloques de atencion completa y HRA |
| Parametros totales | 212.633.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 8.192 tokens; evaluado en extrapolacion hasta 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,7 GB, con custom_code) |

## Arquitectura y entrenamiento

NexteraBERT es un encoder bidireccional preentrenado con masked language modeling sobre 130B tokens. La composicion del dataset incluye HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0-parquet y bigcode/starcoderdata, lo que aporta una mezcla de texto educativo web, datos de Common Crawl filtrados y codigo fuente. No se indica en la informacion disponible si hubo fases de RLHF o DPO; al tratarse de un encoder MLM, el ajuste posterior se realiza por fine-tuning supervisado y contrastivo (SimCSE, MS MARCO).

La innovacion principal esta en los mezcladores de tokens. Cada bloque aplica pre-normalizacion y conexion residual sobre un token mixer y un MLP con activacion squared-ReLU. SnowLily, derivado de redes de tiempo-constante liquidas, introduce un gating dependiente de la entrada con coste lineal en la longitud. NexteraSWA limita la atencion a ventanas de 256 tokens para las capas de coste bajo, mientras que NexteraSelfAttention y NexteraHRA cubren el modelado global. Los bloques de atencion completa y HRA usan SSSMax (Stable Scalable-Softmax), que escala los logits de atencion con el numero de claves para mantener la selectividad en entradas largas. Esta combinacion explica la baja degradacion de perdida al extrapolar de 8.192 a 65.536 tokens.

## Capacidades

- Masked language modeling (fill-mask) en ingles, con relleno de tokens enmascarados en contexto.
- Representaciones de frase y documento para tareas de embedding, clasificacion, clustering y similitud semantica (evaluado en MTEB v2).
- Recuperacion de informacion y reranking, con fine-tuning sobre MS MARCO y evaluacion en BEIR y NanoBEIR.
- Procesamiento de documentos largos: evaluado en MultiLongDocRetrieval con entradas de 8.192 tokens y con extrapolacion hasta 65.536 tokens.
- Tareas sobre codigo: evaluado en CodeSearchNet y StackOverflowQA dentro de CoIR, gracias a la inclusion de starcoderdata en el preentrenamiento.
- Soporte de tool calling / function calling: no disponible (es un encoder, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna modalidad adicional (sin vision ni audio); el modo de uso es fine-tuning supervisado o contrastivo, no thinking mode.

## Casos de uso

- Recuperacion semantica sobre documentacion tecnica larga: el modelo mantiene el rendimiento al procesar entradas de 8.192 tokens y mas alla, lo que permite indexar manuales o RFCs completos sin trocear en fragmentos que pierdan contexto.
- Reranking de resultados de busqueda: con fine-tuning sobre MS MARCO, puede reordenar candidatos en pipelines de busqueda corporativa; su coste lineal en las capas SnowLily reduce la latencia frente a encoders de atencion completa.
- Clasificacion de documentos extensos: contratos, informes o expedientes que superan los 512 tokens se pueden clasificar directamente sin truncar, aprovechando la baja degradacion en extrapolacion.
- Busqueda de codigo en repositorios: el preentrenamiento con starcoderdata y los resultados en CodeSearchNet lo hacen adecuado para localizar funciones o fragmentos por descripcion en lenguaje natural.
- Deteccion de similitud y deduplicacion de contenido: sus embeddings contrastivos (SimCSE sobre tripletas NLI) sirven para clustering de articulos, deteccion de plagio o agrupacion de tickets de soporte.
- Analisis de opiniones y sentimiento en resenas largas: con fine-tuning en tareas tipo SST-2 o clasificacion de MTEB, puede procesar resenas multi-parrafo manteniendo coherencia global.
- Extraccion de respuestas en QA documental: combinado con un indice vectorial, permite localizar pasajes relevantes en corpus de gran tamano para sistemas de pregunta-respuesta extractiva.
- Moderacion de contenido en foros: clasificacion de hilos completos con contexto suficiente para distinguir ironia o citas de afirmaciones reales.

## Benchmarks y rendimiento

Los datos proceden de la model card. Ambos modelos se ajustan y evaluan bajo el mismo protocolo; NexteraBERT usa 130B tokens de preentrenamiento y ModernBERT-base 2T.

| Benchmark | Metrica | NexteraBERT | ModernBERT-base |
|---|---|---:|---:|
| GLUE | media de 8 tareas | 87,90 | 87,97 |
| MTEB v2 (ingles, 41 tareas) | media por tipo de tarea | 54,70 | 53,63 |
| BEIR (15 datasets) | nDCG@10 | 43,89 | 43,09 |
| NanoBEIR (13 subconjuntos) | nDCG@10 | 55,92 | 53,76 |
| CodeSearchNet (CoIR) | nDCG@10 | 57,22 | 56,65 |
| StackOverflowQA | nDCG@10 | 65,71 | 69,20 |
| MultiLongDocRetrieval (MLDR) | nDCG@10 | 36,25 | 31,19 |
| Perdida de token enmascarado, 8.192 a 65.536 tokens | incremento (menor es mejor) | +3,8% | +83,0% |
| Throughput a 65.536 tokens (H200 NVL) | relativo a ModernBERT-base | 5,22x | 1,00x |

Desglose de GLUE (conjuntos de validacion):

| Tarea | Metrica | NexteraBERT | ModernBERT-base |
|---|---|---:|---:|
| CoLA | MCC | 64,64 | 62,63 |
| SST-2 | accuracy | 94,07 | 94,92 |
| MRPC | F1 | 92,81 | 92,58 |
| STS-B | Spearman | 91,93 | 91,98 |
| QQP | accuracy | 91,58 | 91,45 |
| MNLI-m | accuracy | 88,33 | 88,74 |
| QNLI | accuracy | 93,50 | 93,59 |
| RTE | accuracy | 86,35 | 87,87 |
| Media | | 87,90 | 87,97 |

Desglose de MTEB v2 por tipo de tarea:

| Tipo de tarea | NexteraBERT | ModernBERT-base |
|---|---:|---:|
| Classification | 74,57 | 73,84 |
| Clustering | 43,07 | 42,12 |
| Pair classification | 80,30 | 79,61 |
| Reranking | 41,81 | 42,02 |
| Retrieval | 29,51 | 26,37 |
| STS | 81,65 | 80,70 |
| Summarization | 32,00 | 30,76 |
| Media (tipos) | 54,70 | 53,63 |
| Media (tareas) | 56,77 | 55,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 212,6M de parametros; en fp32 ocupa aproximadamente 0,85 GB de pesos, en fp16/bf16 unos 0,43 GB y en int8 unos 0,21 GB. A esto hay que sumar memoria para activaciones, que crece con la longitud de secuencia y es el factor dominante en contextos de 8.192 tokens o superiores.
- GPU recomendadas: H200 NVL es la plataforma usada en las mediciones de throughput de la model card (5,22x frente a ModernBERT-base a 65.536 tokens). Para produccion a gran escala, A100 o H100 son adecuadas; para desarrollo y fine-tuning, una RTX 4090 con 24 GB es suficiente incluso con secuencias largas.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para inferencia a longitudes moderadas; para secuencias de 65.536 tokens conviene 24 GB o mas por el coste de activaciones.
- Opciones de despliegue: transformers (libreria declarada, con custom_code incluido en el repo), y el repositorio NexteraBERT.cpp con inferencia en C++ estilo llama.cpp. No se confirma soporte de vLLM, TGI, Ollama ni llama.cpp estandar en la informacion disponible.
- Latencia y throughput: el unico dato publicado es el throughput relativo en H200 NVL a 65.536 tokens por lote (5,22x frente a ModernBERT-base). No hay cifras absolutas de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB v2 (media por tipo) | BEIR (nDCG@10) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NexteraBERT-Mezzoforte-220M-en | 212,6M | Entrenado a 8.192; extrapolado a 65.536 | 54,70 | 43,89 | MIT | Hugging Face, codigo C++ propio |
| ModernBERT-base | no disponible en la informacion | No disponible en la informacion | 53,63 | 43,09 | no disponible en la informacion | Hugging Face |
| Otros encoders de ~200M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible se limita a ModernBERT-base, unico modelo con el que el autor publica resultados bajo el mismo protocolo. En GLUE ambos estan practicamente empatados (87,90 frente a 87,97), mientras que NexteraBERT aventaja en MTEB v2, BEIR, NanoBEIR, CodeSearchNet y MLDR, y pierde en StackOverflowQA (65,71 frente a 69,20) y en la tarea de reranking de MTEB (41,81 frente a 42,02).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un encoder MLM, no un modelo generativo: no sirve para generacion de texto libre, tool calling ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos; al entrenarse con fineweb-edu, dclm y starcoderdata, hereda los sesgos y la distribucion de esas fuentes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de representaciones erroneas en dominios alejados del preentrenamiento.
- La longitud de entrenamiento es 8.192 tokens; el uso a 65.536 tokens es extrapolacion, con un incremento de perdida del +3,8% pero sin garantias de calidad equivalente en todas las tareas.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las licencias de los datasets de preentrenamiento para usos sensibles.
- El repo incluye custom_code, por lo que la carga requiere confiar en el codigo del autor o auditar el modelo antes de desplegarlo en produccion.
- No hay datos publicados de cuantizacion ni de soporte en frameworks de inferencia estandar distintos de transformers y NexteraBERT.cpp.
- El numero de descargas (125) y likes (14) es bajo, lo que implica poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
- Repositorio de preentrenamiento y modelado: https://github.com/Rikka-Botan/NexteraBERT
- Inferencia en C++ estilo llama.cpp: https://github.com/Rikka-Botan/NexteraBERT.cpp
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset starcoderdata: https://huggingface.co/datasets/bigcode/starcoderdata
