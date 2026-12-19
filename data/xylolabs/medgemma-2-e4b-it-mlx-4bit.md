# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

medgemma-2-E4B-it-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo medico multimodal google/medgemma-2-E4B-it, publicada por Xylolabs. El modelo base es un Gemma 4 E4B denso (4B parametros efectivos) afinado por Google sobre datos medicos de-identificados y con licencia, con una ventana de contexto de hasta 128K tokens y soporte de entrada de imagen y audio. Esta version concreta cuantiza solo el componente de lenguaje, manteniendo los codificadores de vision y audio en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo medico multimodal sobre Apple Silicon mediante mlx-lm y mlx-vlm, con un repo de 5,2 GB, sin necesidad de GPU NVIDIA. La cuantizacion se ha realizado con OBS (Optimal Brain Surgeries) en dos pasadas y reajuste de escalas y sesgos, y el autor publica metricas de divergencia KL frente al modelo BF16 en WikiText-2, conversacion y texto reservado.

Es importante distinguir entre el modelo base de Google y este artefacto: las capacidades, licencia y limitaciones clinicas heredadas provienen de MedGemma 2, mientras que las cifras de fidelidad de cuantizacion son propias de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B), con codificadores de vision y audio |
| Parametros totales | aproximadamente 4B efectivos (E4B); recuento exacto no disponible |
| Parametros activos | no aplica (variante densa) |
| Longitud de contexto | hasta 128K tokens |
| Tipos de cuantizacion | 4 bits (MLX), con vision y audio en BF16; el autor ofrece tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors para MLX (libreria mlx, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso en su variante E4B, con codificadores separados para imagen y audio. Google indica que el componente de lenguaje se post-entreno partiendo de Gemma 4 sobre un conjunto diverso de datos medicos de-identificados y con licencia: texto medico, pares pregunta-respuesta, datos EHR basados en FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia, entre otros. No se detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion de este repositorio es la cuantizacion. Xylolabs aplica OBS en dos pasadas con reajuste posterior de escalas y sesgos, y preserva los codificadores de vision y audio en BF16 sin cuantizar. El resultado es un paquete de 5,139 GB que puede cargarse con mlx-vlm o mlx-lm. El autor publica metricas de fidelidad frente a BF16 medidas en PyTorch sobre NVIDIA H200: KL de 0,161905 (84,03% Top-1) en WikiText-2, 0,122656 (88,15%) en conversacion y 0,160928 (84,60%) en texto reservado. Para comparar, la variante de 6 bits alcanza 93,37%, 96,60% y 94,56% de Top-1 respectivamente, y la de 8 bits, 95,88%, 98,12% y 96,51%.

## Capacidades

- Generacion de texto y razonamiento clinico en modo conversacional (variante instruction-tuned).
- Comprension de imagen: radiologia 2D y 3D, histopatologia, oftalmologia y dermatologia, segun los datos de entrenamiento declarados.
- Entrada de audio, dado que el modelo conserva codificador de audio en BF16.
- Razonamiento multimodal y flujos de pregunta-respuesta medicos.
- Soporte de contexto largo de hasta 128K tokens, adecuado para historiales clinicos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente clinico local en Apple Silicon: el modelo puede ejecutarse con mlx-vlm en un Mac con memoria unificada suficiente, lo que permite prototipar resumenes de notas clinicas o interpretacion de informes sin enviar datos a la nube.
- Resumen de hallazgos radiologicos: con entrada de imagen y contexto de hasta 128K tokens, es adecuado para generar resumenes estructurados de estudios de imagen junto con el historial del paciente.
- Apoyo a la lectura de histopatologia y dermatologia: el modelo fue entrenado con imagenes de estas especialidades, por lo que puede emplearse en tareas de descripcion y clasificacion asistida en entornos de investigacion.
- Analisis de datos EHR basados en FHIR: la ventana de contexto larga permite procesar registros estructurados serializados en texto y responder preguntas sobre ellos.
- Prototipado de aplicaciones de salud en el borde: al ser un modelo de 4B efectivos cuantizado a 4 bits, encaja en despliegues locales y moviles donde no hay GPU dedicada.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas KL publicadas y las variantes de 3, 6 y 8 bits permiten estudiar el compromiso entre tamano y fidelidad en modelos medicos multimodales.
- Generacion de codigo o matemeticas avanzadas: no es el proposito declarado del modelo; no hay evidencia en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clinicos (tipo MMLU, MedQA o HumanEval) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente a BF16:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 5,2 GB, por lo que se necesita al menos ese espacio mas margen para activaciones y cache KV; el autor no publica cifras de pico.
- Entorno objetivo: Apple Silicon con MLX (mlx-lm, mlx-vlm); no es un formato para CUDA ni para llama.cpp.
- GPU recomendadas: no disponibles para este artefacto; las metricas del autor se midieron en NVIDIA H200 solo para evaluar la cuantizacion, no como destino de despliegue.
- Cabe en equipos consumer Apple con memoria unificada de 16 GB o superior, segun el margen necesario para el contexto; no hay datos oficiales de latencia.
- Opciones de despliegue: mlx-vlm (recomendado para multimodal) y mlx-lm; no compatible con vLLM, TGI ni Ollama en su forma actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-4bit | ~4B efectivos | 128K | MLX safetensors 4 bits | HAI-DEF | Hugging Face, 505 descargas |
| Xylolabs medgemma-2-E4B-it-MLX-6bit | ~4B efectivos | 128K | MLX safetensors 6 bits | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | ~4B efectivos | 128K | MLX safetensors 8 bits | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it | ~4B efectivos | 128K | safetensors BF16 | HAI-DEF | Hugging Face (modelo base) |
| google/medgemma-2-26B-A4B-it | 26B MoE, ~4B activos | 256K | safetensors | HAI-DEF | Hugging Face (variante de servidor) |

## Limitaciones y advertencias

- Uso clinico: es un modelo de apoyo a desarrolladores e investigacion; no sustituye el juicio de un profesional sanitario y no debe usarse para diagnostico autonomo.
- Licencia HAI-DEF: el uso comercial y sanitario esta sujeto a los terminos de Google Health AI Developer Foundations, con obligaciones especificas que deben revisarse antes de produccion.
- Alucinacion: como todo modelo generativo medico, puede producir hallazgos o citas inexactas; requiere validacion humana y, en su caso, sistemas de verificacion.
- Perdida de fidelidad por cuantizacion: la variante de 4 bits presenta un 84,03% de acuerdo Top-1 en WikiText-2 frente a BF16; para tareas sensibles puede ser preferible la de 6 u 8 bits.
- Idiomas: no se especifica la cobertura linguistica; no asumir buen rendimiento en castellano sin evaluacion previa.
- Ecosistema restringido: al ser un paquete MLX, no se despliega en infraestructura CUDA ni en servidores de inferencia habituales como vLLM o TGI.
- Datos de entrenamiento: la composicion exacta del dataset y el numero de tokens no estan disponibles, lo que limita la evaluacion de sesgos.
- Recuento de parametros: la informacion de Hugging Face advierte de que el recuento no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Arquitectura Gemma 4: https://gemma.ai/models/gemma-4/
