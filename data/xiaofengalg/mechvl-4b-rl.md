# XiaofengAlg/MechVL-4B-RL

## Resumen

MechVL-4B-RL es un modelo multimodal de tipo vision-lenguaje especializado en la comprensión de planos de ingeniería mecánica. Lo desarrolla XiaofengAlg (equipo liderado por Qian Kou y Xiaofeng Shi) y se presenta en el artículo "MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding", aceptado en ICML 2026 (PMLR Vol. 306). El modelo parte de Qwen3-VL-4B-Instruct como base, pasa por un ajuste supervisado (MechVL-4B-SFT) y culmina en este checkpoint de aprendizaje por refuerzo.

El problema que aborda es la baja competencia de los modelos multimodales generalistas en documentación técnica industrial: cotas, tolerancias, símbolos de acabado superficial, vistas y secciones de planos. Para ello se construye el benchmark MechVQA y se entrena el modelo con DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization) en un régimen de auto-juego en dos etapas, con recompensas de precisión, formato y calidad.

La relevancia actual radica en que un modelo de 4.826 millones de parámetros supera en el benchmark propio a GPT-5, Gemini-3-Pro-Preview y GLM-4.6V, con licencia Apache 2.0 y pesos abiertos. La arquitectura es Qwen3VLForConditionalGeneration, con etiquetas think para el razonamiento y un formato de salida estructurado con bloques de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.826.771.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (comunidad, mradermacher/MechVL-4B-RL-GGUF); bfloat16 en pesos nativos |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF via cuantizaciones comunitarias |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-VL-4B-Instruct (clase Qwen3VLForConditionalGeneration), un transformer multimodal que procesa pares imagen-texto y genera texto. El entrenamiento se realiza en dos fases: primero un ajuste supervisado (SFT) sobre el split de entrenamiento de MechVQA, que da lugar a MechVL-4B-SFT; después, un refinamiento con DAPO en dos etapas de auto-juego. La etapa 1 aplica DAPO sobre todo el split de entrenamiento; la etapa 2 vuelve a muestrear un subconjunto con mayor proporción de subtareas con bajo rendimiento, lo que concentra el esfuerzo de optimización donde el modelo falla.

La función de recompensa combina tres componentes: precisión (evaluación LLM-as-a-Judge con equivalencia semántica en el rango [0,1]), formato (binario, exige bloques bien formados con etiquetas think y answer) y calidad (criterios de lógica, profesionalidad y concisión). El artículo reporta ablaciones que sitúan a DAPO por encima de GRPO y GSPO, y valida el esquema de auto-juego en dos etapas y la contribución de cada componente de la recompensa. El conjunto de datos asociado es MechVQA, publicado en Hugging Face, con auditoría de descontaminación por SHA-256 de imagen contra el benchmark de evaluación.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de planos técnicos.
- Comprensión de documentación de ingeniería mecánica: cotas, anotaciones, tolerancias, símbolos y vistas.
- Modo de razonamiento explícito con etiquetas think antes de la respuesta final, delimitada por etiquetas answer.
- Respuesta visual a preguntas (VQA) en el dominio de dibujo mecánico.
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Revisión automatizada de planos en producción: el modelo responde a preguntas sobre cotas y anotaciones directamente sobre la imagen del plano, lo que permite integrarlo en un paso de control de calidad documental antes de liberar un diseño a fabricación.
- Extracción de especificaciones para ERP/MES: dado un plano, se le consulta por dimensiones, materiales o tolerancias y la respuesta estructurada en etiquetas answer se parsea con una expresión regular para poblar bases de datos de ingeniería.
- Asistencia a delineantes y proyectistas: un chat interno donde el ingeniero adjunta un plano y pregunta por símbolos o secciones; el modo de razonamiento con etiquetas think hace auditable la cadena de deducción.
- Formación técnica: generación de preguntas y respuestas explicadas sobre planos de ejemplo para cursos de interpretación de planos, aprovechando la justificación previa a la respuesta.
- Auditoría de documentación heredada: digitalización de archivos de planos antiguos y consulta semántica por lotes con vLLM, usando el script batch_infer.py del repositorio con MODE=rl para mantener el formato de prompt de entrenamiento.
- Despliegue en estación de trabajo local: con las cuantizaciones GGUF de la comunidad se puede ejecutar en CPU o GPU de consumo mediante llama.cpp u Ollama para consultas puntuales sin enviar planos confidenciales a la nube.
- Evaluación comparativa interna: usar el checkpoint como referencia de dominio en pruebas de regresión de otros modelos multimodales sobre el conjunto MechVQA.

## Benchmarks y rendimiento

Resultados en el benchmark MechVQA (puntuación total), según la model card:

| Modelo | Total |
|---|---|
| GPT-5 | 75,44 |
| Gemini-3-Pro-Preview | 77,28 |
| GLM-4.6V (mejor de código cerrado) | 78,91 |
| MechVL-4B-SFT | 76,36 |
| MechVL-4B-RL (este modelo) | 84,85 |

La model card indica además una evaluación de subconjunto estricto sin solapamiento (440 planos / 732 pares QA) tras la auditoría comunitaria de octubre de 2026, en la que MechVL-4B-RL supera a GLM-4.6V con 649 frente a 631 respuestas correctas, con el mayor margen en la subtarea "Dimension & Annotation". No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 9,7 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; se recomienda al menos 16 GB para inferencia cómoda con imágenes de resolución alta.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en producción con vLLM y lotes grandes; L40S o RTX A6000 como alternativas de gama profesional.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en GPUs de 8-12 GB es necesario recurrir a cuantizaciones GGUF (Q4/Q5) vía llama.cpp u Ollama.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), vLLM con el script batch_infer.py del repositorio y el prompt mech_r1.jinja, llama.cpp y Ollama mediante los GGUF de mradermacher.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MechVQA (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MechVL-4B-RL | 4,83 B | no disponible | 84,85 | Apache 2.0 | Pesos abiertos en HF |
| MechVL-4B-SFT | 4,83 B (estimado) | no disponible | 76,36 | Apache 2.0 | Pesos abiertos en HF |
| GLM-4.6V | no disponible | no disponible | 78,91 | propietaria | API/servicio |
| Gemini-3-Pro-Preview | no disponible | no disponible | 77,28 | propietaria | API/servicio |
| GPT-5 | no disponible | no disponible | 75,44 | propietaria | API/servicio |

La comparación se limita al benchmark de dominio MechVQA; no hay datos públicos en la información disponible sobre rendimiento generalista de estos modelos frente a MechVL-4B-RL.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para planos mecánicos y su rendimiento fuera de ese dominio no está caracterizado en la información disponible.
- Idiomas: solo chino e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación en lecturas de cotas o símbolos poco legibles; el formato con etiquetas think y answer facilita la verificación, pero no la elimina.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen3-VL-4B-Instruct hereda los del modelo base, no analizados aquí.
- Contexto: la longitud de contexto no está publicada; planos de gran resolución o conversaciones muy largas pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct y de las cuantizaciones comunitarias.
- Advertencia de evaluación: la puntuación de 84,85 corresponde al artículo publicado; la auditoría posterior reporta una evaluación en subconjunto estricto con métrica distinta (respuestas correctas), por lo que las cifras no son directamente comparables entre sí.
- Para producción: requiere parseo explícito del bloque answer y control de temperatura (0,6 / top_p 0,95 / top_k 20 en el ejemplo del autor) para reproducir el comportamiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/MechVL-4B-RL
- Checkpoint SFT base: https://huggingface.co/XiaofengAlg/MechVL-4B-SFT
- Dataset MechVQA: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Paper en HF: https://huggingface.co/papers/2605.30794
- arXiv: https://arxiv.org/abs/2605.30794
- Proceedings ICML 2026 (PMLR v306): https://proceedings.mlr.press/v306/kou26c.html
- Repositorio de código: https://github.com/xiaofengShi/MechVQA
- Space del proyecto: https://huggingface.co/spaces/XiaofengAlg/mechvqa-project
- Página del autor: https://xiaofengshi.com/
- Cuantizaciones GGUF comunitarias: https://huggingface.co/mradermacher/MechVL-4B-RL-GGUF
- Hilo de discusión de la auditoría: https://huggingface.co/posts/XiaofengAlg/349825134235451
