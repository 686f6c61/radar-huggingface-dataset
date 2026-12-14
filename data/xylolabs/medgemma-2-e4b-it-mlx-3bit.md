# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4, especializado en comprensión de texto e imagen de ámbito médico. Esta ficha corresponde concretamente a la cuantización MLX de 3 bits publicada por Xylolabs, que reduce el checkpoint original a 4,568 GB manteniendo los codificadores de visión y audio en BF16 sin cuantizar. El modelo base es `google/medgemma-2-E4B-it`, un checkpoint instruction-tuned de aproximadamente 4B parámetros efectivos, diseñado para despliegue en edge, móvil y entornos locales.

La relevancia de esta variante radica en que permite ejecutar un modelo médico multimodal en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`, algo impracticable con el checkpoint BF16 original en equipos de consumo. La cuantización se realizó con una metodología OBS de dos pasadas más reajuste de escalas y sesgos, y el autor publica métricas de divergencia KL frente a BF16 en WikiText-2, datos de chat y texto held-out.

El modelo base soporta una ventana de contexto de hasta 128K tokens y está entrenado con datos médicos diversos: texto clínico, pares pregunta-respuesta, datos FHIR de historiales electrónicos, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y audio médico. La licencia es la Health AI Developer Foundations (HAI-DEF) de Google, con restricciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso), con codificadores nativos de visión y audio de Gemma 4 |
| Parametros totales | no disponible (el autor indica "effective 4B parameters" sin verificar) |
| Parametros activos | no aplica (variante densa E4B; existe una variante MoE A4B de 26B) |
| Longitud de contexto | 128K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (esta build); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), vision y audio encoder en BF16 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso en la variante E4B, con codificadores de visión y audio nativos de Gemma 4 (a diferencia de MedGemma 1 y 1.5, que usaban un encoder derivado de MedSigLIP). El post-entrenamiento parte de Gemma 4 y utiliza un conjunto diverso de datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta, datos FHIR de historiales electrónicos, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y, en la variante de 4B, audio médico. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO.

La innovación técnica de esta ficha concreta es la cuantización: Xylolabs aplica un método OBS de dos pasadas con reajuste de escalas y sesgos, preservando los codificadores de visión y audio en BF16 sin cuantizar. El resultado es un checkpoint MLX de 3 bits de 4,568 GB, frente a los 5,139 GB de la build de 4 bits, 7,021 GB de la de 6 bits y 8,887 GB de la de 8 bits. Las métricas de divergencia KL frente a BF16 se midieron en NVIDIA H200 con PyTorch.

## Capacidades

- Generación de texto médico y razonamiento clínico multi-paso, orientado a flujos de trabajo reales según la model card del modelo base.
- Comprensión de imagen médica: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de audio médico en la variante de 4B (E4B).
- Entrada image-text-to-text y conversación multi-turno.
- Ventana de contexto de hasta 128K tokens en el modelo base, adecuada para historiales clínicos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card del modelo base menciona modelos "reasoning-capable", sin detallar mecanismos concretos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografía o imagen histopatológica y generar un resumen de hallazgos, como muestra el ejemplo de uso del autor ("Summarize key imaging findings for pneumonia"). Es adecuado por su entrenamiento específico en imágenes médicas 2D y 3D.
- Asistencia en documentación clínica: con 128K tokens de contexto en el modelo base, puede procesar historiales FHIR extensos y generar resúmenes estructurados para revisión por parte de personal sanitario.
- Triaje de consultas dermatológicas u oftalmológicas: clasificación y descripción preliminar de imágenes de piel o fondo de ojo, orientada a priorizar la revisión especializada.
- Despliegue en edge y dispositivos Apple Silicon: la build MLX de 3 bits (4,568 GB) permite ejecutar el modelo localmente en portátiles y equipos de sobremesa con Apple Silicon mediante `mlx-vlm`, útil para prototipado clínico sin infraestructura cloud.
- Investigación en IA médica multimodal: evaluación de la degradación por cuantización en tareas clínicas, usando las métricas KL publicadas como referencia y comparando con las builds de 4, 6 y 8 bits.
- Educación médica y simulación de casos: generación de explicaciones y respuestas a preguntas clínicas sobre casos con imagen adjunta, en entornos de formación.
- Procesamiento de audio médico (solo variante E4B): transcripción y análisis de notas de voz clínicas, dado que el modelo base incluye audio médico en su entrenamiento.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL y Top-1 frente a BF16, medidas en NVIDIA H200 con PyTorch, no resultados de tareas clínicas estándar (MMLU, HumanEval, GSM8K, etc.).

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3-bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

No se han publicado resultados de benchmarks de tareas clínicas o de razonamiento en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint pesa 4,568 GB; con overhead de runtime MLX, se recomienda al menos 6-8 GB de memoria unificada para inferencia básica, y más para contextos largos (hasta 128K tokens en el modelo base).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el formato MLX; el checkpoint no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-3bit | ~4B efectivos (no verificado) | 128K (base) | 3 bits MLX | HAI-DEF | Hugging Face, 173 descargas |
| Xylolabs medgemma-2-E4B-it-MLX-4bit | ~4B efectivos (no verificado) | 128K (base) | 4 bits MLX | HAI-DEF | Hugging Face |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | ~4B efectivos (no verificado) | 128K (base) | 8 bits MLX | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it | ~4B efectivos (no verificado) | 128K | BF16 | HAI-DEF | Hugging Face (modelo base) |

La comparativa con modelos de otros autores (por ejemplo, alternativas médicas multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce una degradación medible: el Top-1 frente a BF16 cae al 76,84% en WikiText-2 y al 77,44% en held-out, frente al 95,88% y 96,51% de la build de 8 bits. Para tareas clínicas sensibles, las builds de 6 u 8 bits son más conservadoras.
- Riesgo de alucinación inherente a los modelos de lenguaje; en dominio médico, cualquier salida debe ser revisada por personal sanitario cualificado.
- Sesgos conocidos: no disponibles en la información proporcionada; los datos de entrenamiento médicos pueden no representar poblaciones diversas.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia HAI-DEF con términos específicos: el uso comercial está sujeto a las condiciones de Google Health AI Developer Foundations, que incluyen restricciones y obligaciones adicionales. Revisar los términos antes de cualquier despliegue en producción.
- El modelo no sustituye el juicio clínico ni está destinado a diagnóstico autónomo según el marco HAI-DEF.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Esta build está limitada al ecosistema MLX (Apple Silicon); no es portable directamente a CUDA sin reconversión.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Build MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
