# NeuralNotwerk/laya-typed-decisions-Glint-d1q

## Resumen

`NeuralNotwerk/laya-typed-decisions-Glint-d1q` es una reencodificación cuantizada en formatos `d1q` del modelo `convaiinnovations/laya-typed-decisions`, publicada por el usuario NeuralNotwerk el 28 de diciembre de 2026. No es un modelo nuevo: es un conjunto de pesos calibrados preparados para ejecutarse exclusivamente en el Glint Decision Server (`gds`), un servidor especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, sobre hardware de matrices enteras de Intel, AMD, NVIDIA o CPU.

El modelo resuelve un problema concreto: servir inferencias de clasificación/decisiones con baja latencia y huella reducida en aceleradores heterogéneos (SYCL, HIP, CUDA, Vulkan, Metal e incluso NPU Rockchip RK3588) sin depender de un stack de inferencia generalista. La variante principal `w8a8` ocupa 586 MB frente a los 5,1 GB del repositorio completo, que incluye múltiples formatos numéricos calibrados con GPTQ (int8, int4, FP8, MXFP8, MXFP4, entre otros).

Su relevancia reside en la calibración: los códigos de peso se resuelven contra estadísticas de activación de peticiones reales, no mediante redondeo, y se documenta el desvío respecto al modelo float32 original en tres métricas (media, percentil 99 y máximo) sobre 317 ejecuciones. El pipeline declarado es `text-classification` y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza de decisión (120 matrices reencodificadas como 148 lineales enteras); arquitectura base no detallada |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int4 x int8 (w4a8), int4 x int4 (int4 hibrido e int4-all), FP8 E4M3, MXFP8, MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con extension `.d1q.safetensors` (formato propietario de Glint Decision Server) |

## Arquitectura y entrenamiento

El modelo deriva de `convaiinnovations/laya-typed-decisions`, un encoder con cabeza de decisión que responde tres tipos de pregunta sobre un estado: `noul`, `choice` y `score`. La conversión a `d1q` reencodea 120 matrices del encoder y su cabeza como 148 capas lineales enteras en distintos formatos numéricos (8 bits, 4 bits, enteros o float pequeño).

La calibración se realizó con GPTQ: cada código de peso se resolvió contra estadísticas de activación obtenidas de peticiones reales, y las escalas de peso proceden de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondeó directamente. En los ficheros enteros se usa un factor de paso calibrado por matriz para las entradas; en los ficheros float, cada fila toma su paso de su valor máximo en tiempo de ejecución y los pesos se resuelven contabilizando el ruido que esto introduce. El fichero `RECIPE.md` del repositorio documenta los comandos exactos empleados.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de texto y respuesta de preguntas tipadas sobre un estado (`noul`, `choice`, `score`).
- Ejecución nativa en matrices enteras de Intel (SYCL), AMD (HIP), NVIDIA (CUDA hasta Ada) y Vulkan, además de CPU.
- Soporte experimental de Apple Metal (aritmética de shader) y NPU Rockchip RK3588 (solo en formatos enteros, como opción nativa).
- Formato NVFP4 nativo únicamente en NVIDIA Blackwell, nunca ejecutado por el autor.
- No se documentan capacidades de generación libre, razonamiento multi-paso, tool calling ni agentes.
- Capacidades multilingües no disponibles.

## Casos de uso

- Enrutado de peticiones en un servidor de decisiones: el modelo responde preguntas `choice` sobre el estado de una petición para seleccionar la rama de procesamiento, con 26.482 tokens/s en SYCL y 45.791 tokens/s en HIP según las cifras del autor.
- Clasificación de tickets de soporte en producción: el encoder devuelve etiquetas `noul` o `score` para priorizar y categorizar incidencias con una huella de 586 MB en formato `w8a8`.
- Despliegue en edge con NPU Rockchip RK3588: los formatos enteros (w8a8, w4a8, int4) ofrecen una ruta de ejecución nativa en la NPU del SoC para decisiones locales sin GPU dedicada.
- Filtrado y moderación en tiempo real: la variante `w8a8` alcanza 42.269 tokens/s en CUDA hasta Ada y 23.137 tokens/s en Vulkan Intel, adecuada para puntuar flujos continuos de texto.
- Servicio multi-acelerador en clúster heterogéneo: al soportar SYCL, HIP, CUDA y Vulkan con el mismo fichero de pesos, el servidor puede desplegarse sobre el hardware disponible sin reconversión.
- Evaluación de compresión agresiva en investigación: las variantes int4 (`int4` híbrido e `int4-all`) permiten medir el impacto de la cuantización a 4 bits con métricas de desvío documentadas (media, p99 y máximo sobre 317 ejecuciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí publica métricas de fidelidad frente al modelo float32 y de throughput por backend:

| Fichero | Tamano | Desvio (media / p99 / max) | Cambios de 317 | Mejor throughput documentado |
|---|---|---|---|---|
| `w8a8` | 0,59 GB | 0,0036 / 0,019 / 0,050 | 2 (0,6 %) | 45.791 tok/s (HIP AMD) |
| `w4a8` | 0,40 GB | 0,0187 / 0,089 / 0,208 | 10 (3,2 %), fuera de limites | 10 cambios en SYCL nativo |
| `int4` hibrido | 0,50 GB | 0,0195 / 0,084 / 0,293 | 11 (3,5 %), fuera de limites | 11 cambios en SYCL nativo |
| `int4-all` | 0,40 GB | 0,0448 / 0,260 / 0,388 | 31 (9,8 %), fuera de limites | 31 cambios en SYCL nativo |
| `fp8` | 0,59 GB | 0,0101 / 0,047 / 0,078 | 8 (2,5 %) | 8 cambios en SYCL a float16 |
| `mxfp8` | 0,60 GB | 0,0091 / 0,044 / 0,057 | 5 (1,6 %) | 5 cambios en SYCL a float16 |

En CPU, `w8a8` ejecuta de forma nativa a 369 tokens/s con 2 cambios de 317.

## Requisitos de hardware

- VRAM estimada: 0,59 GB para `w8a8` y `fp8`, 0,60 GB para `mxfp8`, 0,40 GB para `w4a8` e `int4-all`, 0,50 GB para `int4` híbrido.
- Cabe en cualquier GPU consumer: los ficheros de 400–600 MB son compatibles con tarjetas de 4 GB o menos.
- Backends nativos: SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada), Vulkan (Intel, AMD, NVIDIA). CPU como opción lenta.
- Backends experimentales: CUDA Blackwell para NVFP4 (nunca ejecutado por el autor), Metal en Apple con aritmética de shader, NPU Rockchip RK3588 en formatos enteros.
- Despliegue: exclusivamente mediante Glint Decision Server (`gds`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado con `w8a8`: 369 tok/s (CPU), 26.482 tok/s (SYCL), 45.791 tok/s (HIP), 42.269 tok/s (CUDA hasta Ada), 23.137 tok/s (Vulkan Intel), 29.702 tok/s (Vulkan AMD), 25.264 tok/s (Vulkan NVIDIA).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `NeuralNotwerk/laya-typed-decisions-Glint-d1q` | `d1q.safetensors` | 0,40–0,60 GB por variante | Apache 2.0 | Hugging Face + Glint Decision Server | Ejecución restringida a `gds` |
| `convaiinnovations/laya-typed-decisions` | safetensors originales | Repo base de 5,1 GB | No disponible en esta ficha | Hugging Face | Modelo del que derivan los ficheros `d1q` |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas en la información proporcionada |

## Limitaciones y advertencias

- Solo funciona dentro de Glint Decision Server; los ficheros `d1q` no son cargables por stacks de inferencia estándar.
- Las variantes `w4a8`, `int4` híbrido e `int4-all` están etiquetadas por el autor como "fuera de nuestros límites": desvían del modelo float32 con un máximo de 0,208, 0,293 y 0,388 respectivamente y hasta un 9,8 % de respuestas modificadas.
- Buena parte de los backends están sin probar: CUDA Blackwell, Metal, NPU Rockchip, HIP en w4a8/int4, Vulkan en formatos float y CUDA en fp8/mxfp8.
- La conversión CPU de fp8, mxfp8 y w4a8 no está evaluada ("not judged").
- Sesgos conocidos, idiomas y comportamiento fuera de los tres tipos de pregunta (`noul`, `choice`, `score`) no están documentados.
- Riesgo de alucinación no evaluado en la información disponible.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/laya-typed-decisions-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
