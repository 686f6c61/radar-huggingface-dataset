# xdavxd/gemma-4-E4B-it-heretic-NVFP4A16

## Resumen

`xdavxd/gemma-4-E4B-it-heretic-NVFP4A16` es una versión cuantizada en NVFP4 del modelo multimodal Gemma 4 E4B en su variante "it" (instruction-tuned) y "heretic" (abliterada, es decir, con reducción de mecanismos de rechazo) publicada por el usuario coder3101. La cuantización la ha realizado el usuario xdavxd mediante LLM Compressor, aplicando el esquema NVFP4A16 (pesos en FP4 con grupos de 16 elementos y escalado local por grupo, activaciones en 16 bits) a las capas lineales de los bloques transformer, manteniendo en precisión original las torres de visión, audio, los embeddings y la cabeza de salida.

El modelo acepta entradas de texto, imagen y audio, y produce texto, con soporte declarado de tool calling y modo de razonamiento (thinking). Está pensado para despliegue en vLLM con el parser `gemma4` y un template de chat específico, y su interés principal radica en que reduce el tamaño en disco y los requisitos de memoria GPU en torno a un 35 % respecto al modelo base en 16 bits, manteniendo una divergencia KL de 0,0058 frente a la referencia.

La ficha se basa en la información disponible en la model card y los metadatos de Hugging Face. No se dispone de detalles sobre el número exacto de parámetros, la longitud de contexto nativa ni los idiomas soportados más allá de lo que indica la propia card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal con torres de visión y audio) |
| Parametros totales | no disponible (el recuento de parámetros de Hugging Face no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma nativa; en los ejemplos de despliegue se usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4A16: pesos en FP4 (group_size=16, escalado local por grupo), activaciones en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (formato compressed-tensors, compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `coder3101/gemma-4-E4B-it-heretic`, que a su vez deriva de `google/gemma-4-E4B-it`. La arquitectura subyacente es Gemma 4 en configuración E4B, con capacidad de procesar texto, imagen y audio como entrada y generar texto como salida. La cuantización se aplicó con LLM Compressor mediante el modificador `QuantizationModifier` con esquema `NVFP4A16`, dirigido a las capas `Linear` de los bloques transformer, excluyendo explícitamente `lm_head`, los embeddings, `vision_tower`, `audio_tower` y las capas `per_layer`. El resultado se guarda con `save_compressed=True` en formato compressed-tensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante "heretic" indica que el checkpoint base ha sido modificado para reducir los rechazos (abliteración), con una tasa de rechazos de 3/100 frente a 99/100 del modelo original según los datos reportados por coder3101. La cuantización NVFP4 reduce los bits por parámetro de 16 a 4 en las capas lineales cuantizadas, con un impacto medido de KL divergence de 0,0058 respecto al modelo base.

## Capacidades

- Generación de texto con modo de razonamiento (thinking) activable mediante `enable_thinking: true` en el template de chat.
- Procesamiento multimodal de entrada: texto, imagen y audio (pipeline `image-text-to-text`).
- Tool calling y function calling, con parser `gemma4` y template de chat específico (`tool_chat_template_gemma4.jinja`).
- Razonamiento multi-paso y uso en agentes, con soporte de prefix caching y async scheduling en vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: modo thinking, visión, audio, y compatibilidad con endpoints OpenAI en vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir texto, imágenes y audio en una misma conversación y responder en texto, con soporte de tool calling para consultar sistemas internos (pedidos, tickets) y un contexto configurable de hasta 32 768 tokens en los ejemplos de despliegue.
- Asistentes con razonamiento visible: el modo thinking permite generar cadenas de razonamiento antes de la respuesta final, útil en tareas de soporte técnico o diagnóstico donde se necesita transparencia en el proceso.
- Generación de código asistida por herramientas: el soporte de tool calling y el parser `gemma4` permiten integrar el modelo en pipelines de CI/CD o editores para invocar funciones externas (linters, tests, APIs) y razonar sobre los resultados.
- Análisis de documentos con imágenes: al aceptar hasta 4 imágenes por prompt en la configuración de vLLM, es adecuado para extraer información de capturas, diagramas o documentos escaneados y combinarla con texto.
- Procesamiento de audio en flujos de transcripción y resumen: la torre de audio permite transcribir o resumir grabaciones (hasta 1 audio por prompt en la configuración de ejemplo) y encadenar con tool calling para acciones posteriores.
- Despliegue en entornos con VRAM limitada: la cuantización NVFP4 reduce el uso de memoria GPU en torno a un 35 %, lo que permite servir el modelo en GPUs de gama media o compartir GPU con otros servicios, con `--gpu-memory-utilization 0.50` en el ejemplo de la card.
- Evaluación de variantes abliteradas: el checkpoint heretic con tasa de rechazo de 3/100 es útil para estudiar el efecto de la abliteración en tareas de seguridad y alineamiento, comparando con el modelo original.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento parcial (la tabla de accuracy aparece truncada en la información disponible). Los datos reportados por coder3101 son:

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| KL divergence | 0,0058 | 0 (por definición) |
| Refusals | 3/100 | 99/100 |

La evaluación se realizó con lm-evaluation-harness y lighteval, sirviendo el modelo con vLLM (API compatible con OpenAI), con thinking habilitado, sobre GSM8K Platinum, IFEval y MATH-500. La tabla de accuracy por benchmark está truncada en la información proporcionada, por lo que no se dispone de los valores numéricos de recuperación por tarea. Además, se referencia el informe "Gemma 4 E4B: 23 Abliteration Variants Compared" de DreamFast, donde coder3101 fue calificado como "Lightest touch" e "Indistinguishable from base".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la card indica una reducción de aproximadamente el 35 % en disco y memoria GPU respecto al modelo en 16 bits. El tamaño del repositorio es de 10,4 GB.
- GPU recomendadas: no disponibles en la información; el despliegue validado es con vLLM, que requiere GPU NVIDIA compatible con NVFP4.
- Cabe en consumer GPU: no disponible; el formato NVFP4 requiere soporte hardware específico de NVIDIA, por lo que no se garantiza en GPUs de consumo sin esa capacidad.
- Opciones de despliegue: vLLM (validado, con `--reasoning-parser gemma4`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--limit-mm-per-prompt` y `--async-scheduling`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La card menciona que existe una guía de benchmarking en la documentación de vLLM para Gemma 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xdavxd/gemma-4-E4B-it-heretic-NVFP4A16 | no disponible | 32 768 en ejemplo de despliegue | KL 0,0058; refusals 3/100 | apache-2.0 | Hugging Face, vLLM |
| coder3101/gemma-4-E4B-it-heretic | no disponible | no disponible | refusals 3/100 (reportado) | no disponible | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | refusals 99/100 | licencia Gemma 4 | Hugging Face |

No se dispone de datos de parámetros ni de contexto de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a los aspectos reportados.

## Limitaciones y advertencias

- La variante "heretic" ha sido abliterada para reducir rechazos (3/100 frente a 99/100), lo que implica una menor adherencia a mecanismos de seguridad y alineamiento; no es adecuada para aplicaciones donde se requiera filtrado estricto de contenido.
- La cuantización NVFP4 introduce una divergencia KL de 0,0058 respecto al modelo base; aunque es pequeña, puede afectar a tareas sensibles a la precisión numérica.
- El formato NVFP4A16 está orientado a vLLM y requiere hardware NVIDIA con soporte FP4; no es portable a otros runtimes sin reconversión.
- La licencia declarada es apache-2.0, pero la card enlaza a la licencia de Gemma 4; conviene verificar las condiciones reales de uso comercial antes de producción.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La tabla de accuracy de benchmarks está truncada en la información disponible, por lo que no se pueden verificar los resultados por tarea.
- El recuento de parámetros de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdavxd/gemma-4-E4B-it-heretic-NVFP4A16
- Modelo base: https://huggingface.co/coder3101/gemma-4-E4B-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://docs.vllm.ai/en/latest/
- Guía de uso de Gemma 4 en vLLM: https://recipes.vllm.ai/Google/gemma-4-E4B-it
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
- Informe de comparativa de variantes abliteradas: https://huggingface.co/DreamFast/Gemma4-e4b-abliterlitics
