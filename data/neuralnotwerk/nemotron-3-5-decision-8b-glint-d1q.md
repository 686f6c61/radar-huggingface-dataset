# NeuralNotwerk/nemotron-3.5-decision-8b-Glint-d1q

## Resumen
Nemotron-3.5-Decision-8B-Glint-d1q es una conversión cuantizada del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por NeuralNotwerk el 28 de diciembre de 2026. El modelo está especializado en tareas de decisión y clasificación de texto: responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado. La conversión re-codifica las 238 matrices de sus 34 capas en formatos `d1q` (enteros de 8 y 4 bits, y flotantes pequeños) y conserva únicamente las 256 filas del head de salida correspondientes a códigos de opción. Este repositorio solo funciona con el Glint Decision Server (`gds`), un servidor pensado para ejecutar estos formatos sobre hardware con matrices de enteros de Intel, AMD y NVIDIA, o en CPU. Su relevancia radica en ofrecer un despliegue de clasificación/decisiones de 8B parámetros con cuantizaciones calibradas mediante GPTQ sobre estadísticas de activaciones reales, con distintos compromisos de tamaño y precisión (de 4,79 a 8,73 GB por archivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de 34 capas, head de salida reducido a 256 filas (códigos de opción) |
| Parametros totales | 8B (según nombre del modelo base); número exacto no disponible |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 (int8×int8), w4a8 (int4×int8), int4 (int4×int4 con secciones críticas en int8), int4-all, FP8 (E4M3), MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada `other` en el repo) |
| Formato de pesos | `.d1q.safetensors` (formato propietario Glint d1q) |

## Arquitectura y entrenamiento
El modelo base es un transformer de 34 capas con 238 matrices en total. En esta conversión, todas ellas se re-codifican a formatos enteros o flotantes de precisión reducida, y el head de salida se recorta para mantener solo las 256 filas de códigos de opción. La conversión no es un simple redondeo: las escalas y códigos de pesos se resuelven con GPTQ y estadísticas de activaciones de peticiones reales, y la búsqueda de escalas de pesos usa esas mismas estadísticas. Los archivos enteros incorporan un factor de paso calibrado por matriz para las entradas; los flotantes derivan el paso de cada fila a partir de su máximo valor en tiempo de ejecución, teniendo en cuenta el ruido añadido durante la solución de pesos.

No se dispone de información sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO o innovaciones técnicas como decodificación especulativa). Tampoco se documenta la arquitectura interna del modelo base más allá del recuento de capas y matrices.

## Capacidades
- Clasificación de texto y toma de decisiones tipadas: respuestas `noul`, `choice` y `score` sobre un estado dado.
- Salida restringida a 256 códigos de opción gracias al recorte del head.
- Inferencia en CPU e interfaces nativas o emuladas para SYCL (Intel), HIP (AMD), CUDA (NVIDIA, incluyendo Blackwell en algunos formatos), Vulkan (Intel/AMD/NVIDIA), Metal (Apple) y la NPU Rockchip RK3588.
- Tipos de cuantización configurable por archivo para intercambiar tamaño, velocidad y fidelidad.
- Soporte de tool calling no disponible.
- Capacidades de agente y razonamiento multi-paso no disponibles.
- Capacidades multilingües no disponibles.
- Modo de visión, audio o etiquetas think no disponibles.
- Solo funciona en el Glint Decision Server (`gds`), no en runtimes genéricos como transformers o vLLM.

## Casos de uso
- Enrutamiento de decisiones en backend: el modelo responde `choice` sobre un conjunto cerrado de 256 opciones para dirigir peticiones a servicios o acciones concretas, ejecutándose en CPU o en hardware de enteros.
- Clasificación de documentos: uso de la salida `choice` para asignar categorías predefinidas a tickets o correos, aprovechando el head restringido a códigos de opción.
- Puntuación de relevancia: la salida `score` permite ordenar candidatos o priorizar contenido dentro de un pipeline de búsqueda.
- Despliegue de baja latencia en GPUs SYCL (Intel): el formato w8a8 reporta 3.938 tokens/s con 0 cambios de respuesta, apto para extracción rápida de decisiones en línea.
- Despliegue de alta latencia tolerada en GPU AMD: el formato w8a8 alcanza 7.649 tokens/s nativos vía HIP.
- Evaluación en entornos Apple Silicon o RK3588: los archivos int8 o FP8 permiten ejecutar el modelo con aritmética de shader o conversiones a float16 para validar decisiones en local.
- Prototipado en CPU: el formato w8a8 corre en CPU (46 tokens/s, no juzgado) para pruebas sin GPU.

## Benchmarks y rendimiento

Los archivos se evalúan por fidelidad frente al modelo float32: peor ejecución con media, percentil 99 y máximo de cambios de respuesta en 172 casos, y pérdida relativa en respuestas.

| Archivo | Tamaño | Peor ejecución (media / p99 / máx.) | Cambios | SYCL | HIP | CUDA (Ada) | Vulkan NVIDIA |
|---|---|---|---|---|---|---|---|
| w8a8 | 8,50 GB | 0,0068 / 0,097 / 0,123 | 0 (0,0%) | 3.938 tok/s | 7.649 tok/s | 6.056 tok/s | 2.230 tok/s |
| w4a8 | 4,79 GB | 0,0083 / 0,097 / 0,135 | 0 (0,0%) | 0 cambios | no probado | no probado | no probado |
| int4 | 7,00 GB | 0,0141 / 0,220 / 0,255 | 1 (0,6%) | 1 cambio | no probado | no probado | no probado |
| int4-all | 4,79 GB | 0,0647 / 0,756 / 0,834 | 10 (5,8%) | 10 cambios | no probado | no probado | no probado |
| FP8 | 8,50 GB | 0,0047 / 0,052 / 0,064 | 0 (0,0%) | no probado | no probado | no probado | no probado |
| MXFP8 | 8,73 GB | 0,0051 / 0,054 / 0,135 | 0 (0,0%) | 0 cambios | no probado | no probado | no probado |

No se han publicado resultados de benchmarks en MMLU, HumanEval, GSM8K ni otros estándares en la información disponible.

## Requisitos de hardware
- VRAM/memoria: según el archivo, entre 4,79 GB (w4a8, int4-all) y 8,73 GB (MXFP8); el repo completo ocupa 68,2 GB.
- GPU recomendadas: NVIDIA Ada o Blackwell (CUDA), AMD (HIP), Intel (SYCL), Apple (Metal), Rockchip RK3588 (NPU); también CPU para w8a8.
- Cabe en GPU de consumo: w4a8 e int4-all caben en GPUs con 6 GB o más; w8a8 y FP8 en GPUs con 10-12 GB o más.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`) con archivos `.d1q`; no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Rendimiento: w8a8 alcanza 7.649 tok/s en HIP, 6.056 tok/s en CUDA Ada, 3.938 tok/s en SYCL, 2.230 tok/s en Vulkan NVIDIA y 46 tok/s en CPU. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8B-BF16 (base) | 8B | no disponible | no disponible | nvidia (BF16) | Referencia original en BF16 |
| Este modelo (Glint d1q) | 8B | no disponible | openmdw-1.1 | Glint `gds` | Cuantizado a 8/4 bits y floats pequeños; solo en Glint |
| Alternativas de clasificación 8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias
- Todos los archivos cuantizados se marcan en la model card como "outside our limits", es decir, sus respuestas se alejan más del modelo float32 de lo aceptado por el autor; los cambios de respuesta llegan a 10 de 172 en int4-all.
- Solo funciona en el Glint Decision Server; no es utilizable en pipelines estándar de transformers, vLLM o llama.cpp.
- El head de salida está recortado a 256 códigos de opción, por lo que no puede generar texto libre ni vocabulario completo.
- No se documenta la composición de datos ni sesgos potenciales; riesgo de alucinación no medido más allá de los cambios frente a float32.
- Varios formatos no han sido probados en múltiples backends (Blackwell, Metal, Vulkan en según qué casos) y NVFP4 nunca se ha ejecutado en hardware Blackwell.
- Licencia openmdw-1.1 con etiqueta `other`: revisar los términos antes de uso comercial.
- El modelo base pertenece a NVIDIA y este repositorio no documenta si la cuantización cumple las condiciones de uso del original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/nemotron-3.5-decision-8b-Glint-d1q
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversión: `RECIPE.md` en el repositorio
- Licencia: `LICENSE` en el repositorio
