# Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF

## Resumen

NumaroQ es una colección de cuantizaciones GGUF publicadas por Numaro sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts de 95.192.439.439 parámetros totales (aproximadamente 95B) con una variante activa reducida a 7B por inferencia. La ficha se centra en la versión cuantizada a 2 y 1 bits en formato GGUF estándar, pensada para ejecutarse en `llama.cpp` sin kernels propietarios ni forks del motor.

El objetivo es hacer viable en hardware de consumo un modelo de 95B que en 4 bits ocupa 51,37 GB. Las cuantizaciones NumaroQ reducen el peso a 26,71 GB (IQ2_XXS) y 23,94 GB (IQ1_M), con el matiz de que la de 1 bit degrada claramente la perplejidad en WikiText-2 (8,88 frente a 6,01 del MXFP4 de referencia) y cierra solo el 46,2% de la brecha de perplejidad en código respecto al 4 bits.

La relevancia es práctica: permite desplegar un MoE de 95B con decodificación híbrida GPU+RAM en tarjetas de 8-24 GB, o poner los pesos activos en una tarjeta de 32 GB o más, manteniendo una compatibilidad total con LM Studio, Ollama y `llama.cpp` upstream. La licencia es la `mistral-5-ecosystem-open-weight-license`, de tipo "other", por lo que hay que revisar su texto antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, según los tags del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (sufijo A7B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS (2 bits), IQ1_M (1 bit), cuantizacion NumaroQ con matriz de importancia (imatrix) |
| Idiomas soportados | no disponible en la metainformación del Hub |
| Licencia | `mistral-5-ecosystem-open-weight-license` (tag `other`) |
| Formato de pesos | GGUF (`llama.cpp`, sin kernels personalizados) |

## Arquitectura y entrenamiento

El repositorio distribuye cuantizaciones de un modelo Mixture-of-Experts: de los 95.192.439.439 parámetros totales, solo unos 7B se activan por token, de ahí el sufijo `95B-A7B`. La model card indica que la cuantizacion emplea una matriz de importancia (`imatrix`, tag `imatrix`) y que los archivos son GGUF estándar, compatibles con `llama.cpp`, LM Studio y Ollama sin modificaciones al motor. Los pesos no MoE suman 3,46 GB según la sección de hardware, dato que sirve para calcular la memoria fuera de las capas expertas.

No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO u otras) ni innovaciones técnicas del modelo base en la información disponible. La model card se limita a comparar la calidad de las cuantizaciones NumaroQ frente a las de Unsloth y la referencia MXFP4 en perplejidad, y a documentar requisitos de hardware.

## Capacidades

- Generación de texto conversacional, según los tags `conversational` y `text-generation`.
- Generación y asistencia en código, según el tag `coding` y la métrica de perplejidad en código fuera de distribución.
- Razonamiento de múltiples pasos: no confirmado explícitamente en la información disponible.
- Tool calling o function calling: no disponible en la información del repositorio.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es únicamente `text-generation`.
- Multilingüismo: no disponible; no se declara lista de idiomas.
- Ejecución mediante `llama.cpp`, LM Studio y Ollama.

## Casos de uso

- Ejecución local en estaciones de trabajo con 24 GB de VRAM: con IQ2_XXS (26,71 GB) se puede usar descarga híbrida GPU+RAM, colocando la parte no MoE (3,46 GB) y parte de los expertos en la tarjeta y el resto en memoria del sistema, a unos 3,25 tokens/s de generación.
- Servidores con 32 GB o más de VRAM: la descarga completa del IQ2_XXS cabe en una tarjeta de 32 GB, evitando el coste de intercambio GPU-RAM y aprovechando una tasa de prellenado de 941,3 tokens/s medida a pp256.
- Asistencia de programación offline en equipos con Apple Silicon de 32 GB o más: los pesos en formato GGUF se ejecutan con Metal sobre memoria unificada, sin acceso a red ni a servicios externos.
- Prototipado de agentes conversacionales en `llama.cpp` y Ollama: el formato estándar permite cargar el modelo con la misma API que cualquier otro GGUF y sustituirlo por la referencia 4 bits cuando se necesite máxima calidad.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran reproducir las métricas de perplejidad (WikiText-2, código OOD) y medir la brecha frente a la referencia MXFP4 en su propio hardware.
- Despliegue en servidores sin GPU, con CPU y RAM: la sección de hardware indica que basta con 3,46 GB de pesos no MoE en el acelerador, lo que permite usar un MoE de 95B en máquinas con suficiente RAM y CPU, aceptando latencias más altas.

## Benchmarks y rendimiento

Las cifras proceden de la model card del repositorio y comparan cuantizaciones del mismo modelo base; la referencia MXFP4 es de 51,37 GB.

| Release | Tamaño | WikiText-2 PPL ↓ | OOD Code PPL ↓ | Brecha de código 4 bits cerrada ↑ | Prompt (pp256) | Hybrid tg64 (≤15 GiB) |
|---|---|---|---|---|---|---|
| MXFP4 oficial (referencia 4 bits) | 51,37 GB | 6,0091 ± 0,1455 | 2,0342 ± 0,0473 | 100,0% | 720,8 t/s | – |
| Unsloth UD-IQ2_XXS | 26,76 GB | 7,6951 ± 0,1946 | 2,3025 ± 0,0571 | 0,0% | 814,5 t/s | 1,20 t/s |
| NumaroQ IQ2_XXS (recomendada) | 26,71 GB | 7,1677 ± 0,1800 | 2,1196 ± 0,0506 | 68,2% | 941,3 t/s | 3,25 t/s |
| NumaroQ IQ1_M (compacta) | 23,94 GB | 8,8777 ± 0,2321 | 2,1785 ± 0,0522 | 46,2% | 537,3 t/s | – |

Las métricas de la fila de 1 bit muestran el precio de reducir el peso a 23,94 GB: la perplejidad en WikiText-2 sube a 8,8777, bastante por encima de la referencia 4 bits (6,0091) y del IQ2_XXS (7,1677). En código fuera de distribución, en cambio, el IQ1_M (2,1785) queda mejor que el UD-IQ2_XXS de Unsloth (2,3025). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de evaluación de modelos en la información disponible.

## Requisitos de hardware

- Descarga completa en GPU: IQ2_XXS necesita 26,71 GB de pesos, por lo que cabe en tarjetas de 32 GB o más (NVIDIA CUDA, AMD RDNA 3/4 con ROCm o Vulkan). La model card indica que la descarga completa es posible en tarjetas de 32 GB o más.
- Inferencia híbrida GPU+RAM: con 8-24 GB de VRAM se pueden colocar los pesos no MoE (3,46 GB) y parte de los expertos en GPU, y el resto en RAM. En este modo se miden 3,25 t/s en generación (tg64) y 941,3 t/s de prellenado (pp256) con IQ2_XXS.
- Apple Silicon: funciona con Metal sobre memoria unificada en Macs de 32 GB o más.
- CPU: la model card indica que el modo híbrido con solo 3,46 GB de pesos no MoE es viable en CPU más RAM.
- Motores de despliegue: `llama.cpp` upstream, LM Studio, Ollama y cualquier runner compatible con GGUF. La model card no incluye instrucciones específicas para vLLM o TGI.
- Latencia y throughput: según las métricas de la tabla, el prellenado ronda los 720-941 t/s según la cuantización, y la generación híbrida en tarjetas con ≤15 GiB es de 3,25 t/s (IQ2_XXS) frente a 1,20 t/s (UD-IQ2_XXS).

## Comparativa con modelos similares

| Modelo / cuantización | Parámetros | Tamaño | Contexto | PPL WikiText-2 ↓ | Brecha código 4 bits | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| NumaroQ IQ2_XXS (este repo) | 95B totales, 7B activos | 26,71 GB | no disponible | 7,1677 | 68,2% | mistral-5-ecosystem-open-weight-license | GGUF |
| NumaroQ IQ1_M (este repo) | 95B totales, 7B activos | 23,94 GB | no disponible | 8,8777 | 46,2% | mistral-5-ecosystem-open-weight-license | GGUF |
| Unsloth UD-IQ2_XXS | 95B totales, 7B activos | 26,76 GB | no disponible | 7,6951 | 0,0% | no disponible | GGUF |
| MXFP4 oficial (referencia 4 bits) | 95B totales, 7B activos | 51,37 GB | no disponible | 6,0091 | 100,0% | no disponible | no disponible |

Las tres cuantizaciones alternativas son del mismo modelo base, por lo que la comparación mide exclusivamente el efecto de la cuantizacion. No se dispone de información sobre modelos de 95B-A7B de otros fabricantes para comparar en esta ficha.

## Limitaciones y advertencias

- La cuantizacion a 1 bit (IQ1_M) degrada notablemente la calidad: WikiText-2 sube de 6,0091 (4 bits) a 8,8777, y solo cierra el 46,2% de la brecha de perplejidad en código.
- Incluso la cuantizacion recomendada de 2 bits cierra el 68,2% de la brecha de código respecto al 4 bits, de modo que para tareas sensibles a errores conviene validar en las propias tareas antes de sustituir la referencia MXFP4.
- El perfil de rendimiento híbrido (3,25 t/s) es bajo para aplicaciones interactivas o de producción con alta concurrencia; es adecuado para uso local o prototipado.
- La información disponible no incluye sesgos conocidos, riesgos de alucinación, longitud de contexto ni idiomas soportados del modelo base.
- La licencia `mistral-5-ecosystem-open-weight-license` (tag `other`) exige leer sus términos antes de uso comercial; la model card no aplica restricciones adicionales propias.
- El modelo base es una versión Preview, por lo que su comportamiento puede cambiar en releases posteriores.
- El autor declara la ausencia de kernels personalizados y la compatibilidad con `llama.cpp`, pero no hay datos sobre pruebas con vLLM o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE
- Sitio del autor: https://numaro.tech
- Artículos del repositorio: `NemoChonk-Nano-95B-A7B-Preview-NumaroQ-IQ2_XXS.gguf` y `NemoChonk-Nano-95B-A7B-Preview-NumaroQ-IQ1_M.gguf`
