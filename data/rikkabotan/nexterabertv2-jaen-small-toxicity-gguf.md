# RikkaBotan/NexteraBERTv2-JaEn-small-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-small-toxicity-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-small-toxicity, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (texto de toxicidad) en japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y se distribuye bajo licencia MIT.

El problema que resuelve es doble: por un lado, ofrece un clasificador de toxicidad bilingue ja/en con pesos ligeros; por otro, evita la dependencia de PyTorch en inferencia mediante un runtime C++ propio (NexteraBERTv2.cpp) que ejecuta los pesos cuantizados sobre un kernel int8 en CPU. Los ficheros GGUF son autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y van desde 333,4 MiB en F32 hasta 59,5 MiB en Q4_K_M.

Es relevante ahora porque demuestra una ruta alternativa a llama.cpp para arquitecturas encoder: los ficheros usan el contenedor GGUF y los tipos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. El repo ocupa 0,8 GB y acumula 200 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (familia `nexterabert_v2`), cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (variante "small" del modelo base; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), ficheros autocontenidos con tokenizer y cabeza |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias con etiqueta de pipeline `text-classification` (toxicidad) sobre texto en japones e ingles. La model card de esta version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion corresponderia a la model card del modelo base `RikkaBotan/NexteraBERTv2-JaEn-small-toxicity`, que no esta incluida en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano (regla de llama.cpp). El runtime C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits, de modo que todos los tipos cuantizados comparten el mismo kernel int8 y se ejecutan a la misma velocidad: el tipo solo cambia tamano en disco y precision.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles, orientada a deteccion de toxicidad.
- Inferencia paso a paso en CPU sin PyTorch, usando el runtime C++ `nexterabertv2-cli` o su binding de Python.
- Carga de ficheros GGUF autocontenidos: pesos, hiperparametros, tokenizer y cabeza en un unico archivo.
- Dequantizacion a un modelo PyTorch equivalente mediante `python/nexterabert_v2_gguf.py` para reutilizar el modelo original.
- No se documentan capacidades de generacion, tool calling, agentes ni vision: es un encoder discriminativo.
- Multilingue limitado a ja y en.

## Casos de uso

- Moderacion de comentarios en comunidades mixtas japones-inglesas: clasificar cada mensaje entrante con el encoder y filtrar por la puntuacion de la cabeza de toxicidad, ejecutando en CPU con Q4_K_M (59,5 MiB) para mantener un coste minimo por peticion.
- Pre-filtrado en pipelines de anotacion humana: procesar grandes volumenes de texto y enviar solo los casos con puntuacion intermedia a revision manual, aprovechando la latencia reducida del runtime C++ frente a PyTorch fp32.
- Servicios en produccion sin GPU ni stack de PyTorch: desplegar `nexterabertv2-cli` o el binding de Python en contenedores ligeros donde instalar torch no es viable.
- Clasificacion por lotes de datasets: la model card reporta que Q4_K_M es entre 2,0 y 3,5 veces mas rapido que el modelo PyTorch fp32 para lotes de 8, lo que reduce el tiempo de etiquetado masivo.
- Deteccion de toxicidad en tiempo real en chat: con Q8_0 (93,8 MiB) se mantiene la precision practicamente identica a fp32 (desviaciones de hasta 0,4 puntos) y el modelo cabe en memoria de CPU convencional.
- Evaluacion comparativa en investigacion: usar los ficheros F32 y Q4_K_M del mismo checkpoint para medir el impacto de la cuantizacion en metricas de clasificacion de toxicidad en ja/en.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de clasificacion. Si publica una tabla de fidelidad frente a fp32, obtenida desquantizando cada fichero y ejecutandolo en el mismo modelo PyTorch, con 500 ejemplos de validacion:

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| F32 | 100.00 | 1.0000 | 333.4 MiB |
| F16 | 100.00 | 1.0000 | 170.3 MiB |
| Q8_0 | 100.00 | 1.0000 | 93.8 MiB |
| Q6_K | 100.00 | 1.0000 | 76.5 MiB |
| Q5_K_M | 100.00 | 0.9999 | 67.8 MiB |
| Q4_K_M | 100.00 | 0.9998 | 59.5 MiB |

Las puntuaciones distintas del coseno estan multiplicadas por 100. El runtime C++ cuantiza las activaciones a 8 bits; segun el autor, Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3.

## Requisitos de hardware

- Memoria en disco: entre 59,5 MiB (Q4_K_M) y 333,4 MiB (F32) por fichero; el repo completo ocupa 0,8 GB.
- VRAM: no requiere GPU; la ejecucion documentada es en CPU con el runtime C++.
- GPU recomendadas: no aplica (no hay soporte GPU documentado en la informacion disponible).
- Consumer GPU: innecesaria, el modelo cabe con enorme holgura en cualquier maquina e incluso en memoria de RAM convencional.
- Despliegue: `nexterabertv2-cli`, binding Python `nexterabertv2_cpp` o `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp. No es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI.
- Latencia y throughput: medidos en Core Ultra 7 265K con 18 hilos sobre los encoders English extratiny/small/base; Q4_K_M en C++ es 2,3 a 5,0 veces mas rapido que PyTorch fp32 en una secuencia y 2,0 a 3,5 veces mas rapido con lote de 8. Todos los tipos cuantizados rinden a la misma velocidad al compartir el kernel int8.

## Comparativa con modelos similares

| Aspecto | NexteraBERTv2-JaEn-small-toxicity-gguf | NexteraBERTv2-JaEn-small-toxicity (base) | Modelos de toxicidad basados en BERT en llama.cpp |
|---|---|---|---|
| Formato | GGUF autocontenido | Pesos PyTorch | GGUF estandar |
| Tamanos | 59,5 MiB (Q4_K_M) a 333,4 MiB (F32) | No disponible | No disponible |
| Runtime | NexteraBERTv2.cpp (CPU, int8) | PyTorch | llama.cpp |
| Idiomas | ja, en | ja, en | no disponible |
| Licencia | MIT | MIT | no disponible |
| Disponibilidad | Hugging Face, 200 descargas | Hugging Face | no disponible |

No se dispone de cifras de rendimiento de otros clasificadores de toxicidad ja/en en la informacion proporcionada, por lo que no se establece comparativa de metricas.

## Limitaciones y advertencias

- La model card de esta version cuantizada no detalla sesgos conocidos, composicion del dataset ni tasas de error del modelo base; deben consultarse en la tarjeta del modelo original.
- Al ser un clasificador discriminativo, no genera texto ni soporta instrucciones, tool calling o razonamiento multi-paso.
- Cobertura linguistica restringida a japones e ingles; el comportamiento en castellano u otros idiomas no esta garantizado.
- Incompatibilidad con llama.cpp: los ficheros no cargan en `llama-server` ni `llama-embedding` pese a usar el contenedor GGUF, lo que obliga a desplegar el runtime C++ propio.
- La perdida de precision al cuantizar es pequena pero no nula: Q4_K_M se aleja hasta 1,3 puntos de fp32 en el runtime C++, relevante si se fijan umbrales estrictos de clasificacion.
- El runtime cuantiza activaciones a 8 bits, lo que introduce una fuente adicional de error ausente al desquantizar en PyTorch.
- Licencia MIT: permite uso comercial y modificacion manteniendo el aviso de copyright; conviene verificar la tarjeta del modelo base para cualquier clausula adicional.
- Conviene validar la precision del detector de toxicidad en el dominio concreto de produccion, dado que la documentacion disponible solo reporta la concordancia frente a fp32, no la calidad absoluta de clasificacion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity
- Runtime C++ y binding Python: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
