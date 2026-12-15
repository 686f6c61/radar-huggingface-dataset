# xdavxd/gemma-4-31B-it-heretic-NVFP4

## Resumen

xdavxd/gemma-4-31B-it-heretic-NVFP4 es una cuantizacion en formato NVFP4 de coder3101/gemma-4-31B-it-heretic, que a su vez deriva de google/gemma-4-31B-it. El modelo mantiene la arquitectura multimodal de Gemma 4 (entrada de texto e imagen, salida de texto) y esta preparado para servir con vLLM mediante pesos y activaciones cuantizados a FP4 con escalado local por grupo, generados con LLM Compressor. El autor de la cuantizacion es xdavxd y la publicacion data del 2 de julio de 2026.

La variante "heretic" del modelo base aplica una tecnica de ablacion de rango arbitrario (ARA) que reduce drasticamente las negativas del modelo: segun los datos del autor, las negativas pasan de 99/100 en el modelo original a 15/100 en esta version, con una divergencia KL de 0,0434 respecto al original. La cuantizacion NVFP4 reduce el peso de 16 a 4 bits por parametro, disminuyendo el tamano en disco y los requisitos de memoria de GPU aproximadamente un 67 %.

El interes practico de esta ficha es doble: por un lado, permite desplegar un modelo de 31B en hardware con menos VRAM que la version BF16; por otro, documenta el compromiso entre eliminar rechazos y preservar precision, algo relevante para desarrolladores que evaluan modelos "uncensored" en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, texto e imagen de entrada) |
| Parametros totales | 31B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion recomendada en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (pesos FP4 con group_size=16 y activaciones FP4 con escalado local por grupo); torre de vision, embeddings y cabeza de salida en precision original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors), 20.5 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de Google, un transformer multimodal que acepta texto e imagen como entrada y genera texto. La cuantizacion se aplico unicamente a los operadores lineales dentro de los bloques transformer: los pesos se cuantizan a FP4 con tamano de grupo 16 y las activaciones a FP4 con escalado local por grupo. La torre de vision, las capas de embedding y la cabeza de salida (lm_head) se mantienen en su precision original, lo que preserva la calidad de la codificacion visual y de la proyeccion final.

El proceso de cuantizacion se realizo con LLM Compressor en modo one-shot, usando ultrachat_200k (split train_sft) como conjunto de calibracion con 512 muestras y longitud maxima de secuencia de 2048. El modelo base heretic se obtuvo mediante ablacion de rango arbitrario (ARA) sobre google/gemma-4-31B-it, una tecnica que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO en su desarrollo.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de modo de razonamiento (thinking) activable mediante `enable_thinking: true` en el chat template.
- Entrada multimodal de imagen: el pipeline es image-text-to-text y el despliegue admite hasta 4 imagenes y 1 audio por prompt segun la configuracion de ejemplo.
- Tool calling y function calling, con parser dedicado `gemma4` y tarea validada de tool-calling.
- Razonamiento multi-paso y agentes, con soporte de prefix caching en vLLM para reutilizar contexto entre llamadas.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion).
- Reduccion de rechazos: el modelo heretic responde a peticiones que el modelo original rechazaria (15/100 negativas frente a 99/100).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32768 tokens de contexto, suficiente para historiales largos y documentos adjuntos, y el prefix caching de vLLM reduce el coste de reenviar el historial en cada turno.
- Generacion de codigo en produccion: el soporte de tool calling con parser `gemma4` permite integrarlo en pipelines de CI/CD como asistente que invoca herramientas (ejecucion de tests, consulta de repositorios) y devuelve resultados estructurados.
- Analisis de documentos con imagenes: al aceptar hasta 4 imagenes por prompt, puede extraer informacion de capturas, diagramas o formularios escaneados y combinarla con texto en una misma conversacion.
- Agentes autonomos de varios pasos: el modo thinking y el razonamiento multi-paso permiten planificar tareas que requieren encadenar llamadas a herramientas y decidir el siguiente paso segun los resultados.
- Despliegue en hardware limitado: la cuantizacion NVFP4 reduce el peso a 4 bits por parametro, lo que permite servir un modelo de 31B en GPUs con menos VRAM que la version BF16, con el ahorro de aproximadamente 67 % en memoria.
- Evaluacion de modelos sin censura: para equipos que necesitan medir el comportamiento de modelos con rechazos reducidos en tareas de red teaming o investigacion de seguridad, esta variante ofrece un punto de comparacion cuantificado (KL 0,0434, negativas 15/100).
- Asistente de razonamiento tecnico: con benchmarks reportados en GSM8K Platinum, MATH-500, GPQA Diamond y LiveCodeBench v6, es adecuado para tareas de matematicas y ciencia donde se requiere justificar el razonamiento paso a paso.

## Benchmarks y rendimiento

El autor reporta metricas de fidelidad de la cuantizacion y del proceso heretic, pero la tabla de precision (accuracy) por benchmark no esta disponible en la informacion proporcionada. Los benchmarks mencionados como evaluados son GSM8K Platinum, MMLU-Pro, IFEval, MATH-500, AIME 2025, GPQA Diamond y LiveCodeBench v6, con thinking desactivado y servidos via vLLM.

| Metrica | Este modelo | Modelo original (google/gemma-4-31B-it) |
|---|---|---|
| Divergencia KL | 0,0434 | 0 (por definicion) |
| Negativas | 15/100 | 99/100 |

No se han publicado resultados de accuracy por benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20.5 GB en disco con pesos NVFP4; la VRAM necesaria es del orden de esa cifra mas overhead de activaciones y cache KV, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible de forma explicita; NVFP4 es un formato soportado por GPUs NVIDIA de ultima generacion (Blackwell) en vLLM, por lo que se requiere hardware compatible con FP4.
- Cabe en consumer GPU: no disponible; el tamano de 20.5 GB de pesos sugiere que no cabe en GPUs consumer de 16 GB o menos, pero no se confirma.
- Opciones de despliegue: vLLM (unico backend documentado, con `--max-model-len 32768`, `--gpu-memory-utilization 0.90`, `--reasoning-parser gemma4`, `--tool-call-parser gemma4` y `--async-scheduling`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor recomienda `--async-scheduling` y prefix caching, y sugiere desactivar el encoder de vision (`--limit-mm-per-prompt '{"image": 0, "audio": 0}'`) en cargas solo de texto para liberar memoria de GPU y ampliar la ventana de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| xdavxd/gemma-4-31B-it-heretic-NVFP4 | 31B | 32768 | NVFP4 | apache-2.0 | Variante heretic + NVFP4, negativas 15/100 |
| coder3101/gemma-4-31B-it-heretic | 31B | no disponible | BF16 (base) | apache-2.0 | Modelo base sin cuantizar, origen de la variante heretic |
| google/gemma-4-31B-it | 31B | no disponible | BF16 | Gemma 4 license | Modelo original, negativas 99/100 |
| RedHatAI/gemma-4-31B-it-NVFP4 | 31B | no disponible | NVFP4 | no disponible | Version NVFP4 sin heretic, usada como referencia de comparacion |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso heretic (ARA) reduce los rechazos de forma deliberada; esto implica que el modelo puede responder a peticiones que el modelo original bloquearia, con los riesgos de seguridad y cumplimiento que ello conlleva en produccion.
- La divergencia KL de 0,0434 respecto al original indica una deriva medible en la distribucion de salida; no es un valor nulo y puede afectar a tareas sensibles a la precision.
- La cuantizacion NVFP4 introduce una perdida adicional de precision frente al modelo base BF16, aunque el autor no reporta la caida exacta por benchmark.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificacion.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial aplicables al modelo original antes de desplegar.
- El formato NVFP4 requiere hardware y software compatibles (vLLM con soporte FP4); no es portable a backends como llama.cpp u Ollama segun la documentacion disponible.
- El recuento de parametros de 31B proviene del nombre del modelo y no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- El modelo tiene un uso muy bajo (106 descargas, 1 like) y fue actualizado por ultima vez en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/xdavxd/gemma-4-31B-it-heretic-NVFP4
- Modelo base heretic: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Referencia NVFP4 sin heretic: https://huggingface.co/RedHatAI/gemma-4-31B-it-NVFP4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso con vLLM: https://recipes.vllm.ai/Google/gemma-4-31B-it
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
