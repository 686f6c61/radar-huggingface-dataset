# rohand2412/VIOS-InternVL2.5-4B

## Resumen

VIOS-InternVL2.5-4B es un ajuste fino (post-entrenamiento) del modelo multimodal InternVL2.5-4B de OpenGVLab, desarrollado por Rohan Dugad, Mi Luo y Kristen Grauman (Universidad de Texas en Austin). El modelo aplica VIOS (Visually-Aware On-Policy Self-Distillation), una tecnica de entrenamiento que mide la dependencia de cada token respecto al video y concentra el aprendizaje en aquellos tokens donde el modelo infrautiliza la informacion visual, sin necesidad de recompensas externas, jueces ni modelos profesor de mayor tamano.

El objetivo es mejorar el razonamiento sobre video, un punto debil conocido de los modelos multimodales de escala media. Sobre la base InternVL2.5-4B (aproximadamente 3.700 millones de parametros, con Qwen2.5-3B-Instruct como componente de lenguaje), VIOS eleva la media de 13 benchmarks de video de 42,88 a 47,51 puntos, con mejoras especialmente marcadas en LongVideoBench (+7,93), Video-MMMU (+5,55), TempCompass (+5,76) y Video-MME (+3,96).

La relevancia actual reside en que demuestra que es posible mejorar el razonamiento visual-temporal con un ajuste relativamente ligero (100 pasos de entrenamiento) y sin depender de destilacion desde modelos mayores. El checkpoint se distribuye en formato nativo de Hugging Face (transformers), por lo que se carga sin `trust_remote_code`, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVL2.5: vision encoder + LLM Qwen2.5-3B-Instruct) |
| Parametros totales | 3.712.637.952 (aprox. 3,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (la model card no especifica; hereda del modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato nativo InternVL para transformers) |

## Arquitectura y entrenamiento

El modelo parte de InternVL2.5-4B, una arquitectura multimodal que combina un codificador visual con el modelo de lenguaje Qwen2.5-3B-Instruct. El ajuste VIOS se realiza sobre este checkpoint mediante auto-destilacion on-policy: el profesor es una media movil exponencial (EMA) del propio estudiante con momento 0,99, y se generan rollouts (una muestra por ejemplo, hasta 4096 tokens) para medir la dependencia visual de cada token. El entrenamiento se concentra en los tokens donde el modelo infrautiliza el video, sin recompensas externas ni jueces.

Los datos de entrenamiento provienen del conjunto Video-R1-260k (Video-R1/Video-R1-data). El ajuste consta de 100 pasos con 64 muestras por paso (8 GPUs, 8 muestras por GPU), optimizador AdamW y tasa de aprendizaje 2e-6. El checkpoint publicado corresponde a los pesos del estudiante. La innovacion clave es el mecanismo de auto-auditoria de la reliance visual, que permite mejorar el razonamiento sobre video sin un modelo profesor de mayor capacidad.

## Capacidades

- Razonamiento sobre video: analisis de contenido visual-temporal, incluyendo dialogo interno explicito con etiquetas think y respuesta final en etiquetas answer.
- Comprension de video de distinta duracion: evaluado en benchmarks de video corto (MVBench, TVBench, TempCompass) y largo (LongVideoBench, MLVU, Video-MME).
- Razonamiento matematico y cientifico sobre video: VideoMathQA, SciVideoBench, Video-MMMU.
- Preguntas de opcion multiple sobre video con razonamiento detallado.
- Procesamiento de imagen y texto (heredado del modelo base InternVL2.5).
- Capacidad multilingue: no documentada en la model card; hereda las del modelo base.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita, aunque el modo de razonamiento con dialogo interno es afín a flujos multi-paso.

## Casos de uso

- Analisis de video para respuesta a preguntas: el modelo puede responder preguntas de opcion multiple o abiertas sobre el contenido de un video, con razonamiento explicito, adecuado para tareas de comprension videovisual en investigacion.
- Evaluacion de comprension de video de larga duracion: gracias a las mejoras en LongVideoBench y MLVU, es util para resumir o extraer informacion de videos extensos en entornos de analisis de contenido.
- Razonamiento cientifico y matematico sobre video: adecuado para escenarios educativos donde se plantean problemas sobre experimentos o demostraciones grabadas (SciVideoBench, VideoMathQA).
- Moderacion y analisis de contenido audiovisual: puede describir y razonar sobre acciones y eventos en un video, util para pipelines de revision de contenido.
- Investigacion en razonamiento multimodal: sirve como checkpoint de referencia para estudiar tecnicas de auto-destilacion y reliance visual en modelos de escala media.
- Prototipado de asistentes sobre video: al cargarse sin `trust_remote_code` en transformers, es sencillo integrarlo en cuadernos y demos de investigacion para experimentar con razonamiento sobre video.
- Analisis de secuencias temporales en entornos con recursos limitados: con ~3,7 mil millones de parametros, puede desplegarse en hardware de gama media para tareas de comprension de video.

## Benchmarks y rendimiento

Resultados publicados en la model card (scoring tolerante a etiquetas, `--loose`):

| Benchmark | InternVL2.5-4B | + VIOS |
|---|---|---|
| MVBench | 61,27 | 68,42 |
| Video-MME | 53,19 | 57,15 |
| MINERVA | 27,12 | 30,91 |
| MMVU | 52,96 | 57,44 |
| Video-MMMU | 34,89 | 40,44 |
| VideoMathQA | 19,52 | 21,19 |
| SciVideoBench | 15,90 | 19,80 |
| TempCompass | 62,25 | 68,01 |
| TVBench | 52,40 | 57,43 |
| LongVideoBench | 43,68 | 51,61 |
| MLVU | 57,64 | 63,57 |
| VSI-Bench | 33,72 | 34,14 |
| Media | 42,88 | 47,51 |

No se han publicado comparaciones con otros modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~3,7 mil millones de parametros, en precision completa (bf16) se estiman en torno a 7,5-8 GB de pesos, mas el overhead del codificador visual y las activaciones.
- GPU recomendadas: no especificadas en la model card. El entrenamiento se realizo con 8 GPUs; para inferencia, una GPU con 16-24 GB (por ejemplo RTX 4090, A100) es un punto de partida razonable, aunque no confirmado.
- Cabe en GPU de consumo: probablemente si en GPUs con 16 GB o mas, sujeto a verificacion; no confirmado.
- Opciones de despliegue: transformers (probado con la version 5.3.0 segun la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIOS-InternVL2.5-4B | ~3,7 B | No disponible | Razonamiento sobre video (VIOS) | MIT | Hugging Face |
| InternVL2.5-4B (base) | ~3,7 B | No disponible | Multimodal general | MIT | Hugging Face |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar del modelo base, puede reproducir sesgos presentes en InternVL2.5 y en Qwen2.5-3B-Instruct.
- Riesgo de alucinacion: no cuantificado; como modelo generativo multimodal, puede producir descripciones o razonamientos incorrectos sobre el video.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Formato de respuesta: el modelo suele responder con la respuesta final en etiquetas answer, pero su razonamiento a menudo no va etiquetado; la evaluacion usa scoring tolerante a etiquetas, lo que puede afectar a la reproducibilidad.
- Diferencias de inferencia: la carga de video en el ejemplo de uso difiere del pipeline de evaluacion, por lo que las respuestas individuales pueden no coincidir con los resultados publicados.
- Licencia: MIT, igual que el modelo base; el componente Qwen2.5-3B-Instruct tiene su propia licencia, que debe consultarse en la model card del modelo base.
- Uso en produccion: no hay datos de latencia, throughput ni cuantizacion; el ajuste es ligero (100 pasos), por lo que conviene validar el rendimiento en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/rohand2412/VIOS-InternVL2.5-4B
- Paper: https://arxiv.org/pdf/2611.11949
- Project page: https://vision.cs.utexas.edu/projects/VIOS/
- Codigo: https://github.com/rohand2412/VIOS
- Pipeline de evaluacion: https://github.com/rohand2412/VIOS#-evaluation
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2_5-4B
- Dataset: https://huggingface.co/datasets/Video-R1/Video-R1-data
