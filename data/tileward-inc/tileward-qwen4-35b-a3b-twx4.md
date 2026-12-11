# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4

## Resumen

Tileward-Qwen4-35B-A3B-TWX4 es una compresión de tipo 4-bit del modelo Qwen4-35B-A3B desarrollada por Tileward-Inc. Se trata de una variante cuantizada del modelo base de Qwen, que emplea una arquitectura Mixture of Experts (MoE) con 35 mil millones de parámetros totales. La compresión reduce el peso en disco de 113,65 GB a 36,40 GB, lo que supone un 68% menos (factor 3,1x), manteniendo un rendimiento en MMLU (5-shot) de 82,3 frente al 82,4 del original.

El modelo es relevante porque permite desplegar un MoE de 35B en hardware más modesto, con una huella de memoria de 21,8 GiB en una RTX PRO 6000 Blackwell, frente a los 66,3 GiB del original. Además, la caché puede contener hasta 6.003.611 tokens al 90% de la capacidad de la tarjeta, lo que facilita el procesamiento de contextos extremadamente largos (hasta 1.040.384 tokens según las pruebas del autor).

La disponibilidad es restringida: los pesos no se publican en Hugging Face y solo se ofrecen bajo petición mediante una reunión con un ingeniero de Tileward. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.040.384 tokens (probado por el autor) |
| Tipos de cuantizacion | 4-bit (TWX4); variantes TWHX4 y TWFP4 (4-bit activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts (MoE), segun las etiquetas y la nomenclatura del modelo. Tileward aplica una compresión a 4-bit denominada TWX4, que reduce el tamaño en disco de 113,65 GB a 36,40 GB. No se dispone de información detallada sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre la técnica exacta de compresión empleada por Tileward más allá de la denominación TWX4.

El autor declara que la compresión mantiene el rendimiento en MMLU (82,3 frente a 82,4 del original) y mejora ligeramente en métricas como la tasa de hechos inventados (3,9% frente a 5,0% del original) y llamadas a herramientas correctas (597 de 600 frente a 590). También se reporta una concordancia de siguiente palabra del 89,7% con el original. No se detalla si hubo entrenamiento adicional o ajuste fino tras la cuantización.

## Capacidades

- Generación de texto y razonamiento de propósito general, con rendimiento en MMLU (5-shot) de 82,3.
- Soporte de tool calling / function calling: el autor reporta 597 llamadas correctas de 600 con thinking activado.
- Procesamiento de contextos extremadamente largos: detección de hechos ocultos en pasajes de hasta 1.040.384 tokens (80 de 80 encontrados).
- Modo thinking (etiquetas think) para razonamiento multi-paso, según la métrica de tool calls "with thinking on".
- Capacidades multilingües: no disponible.
- No se dispone de información sobre visión, audio u otras modalidades.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar pasajes de hasta 1.040.384 tokens y localizar hechos ocultos, lo que lo hace adecuado para revisiones de contratos, auditorías documentales o análisis de corpus legales de gran tamaño.
- Agentes con tool calling en producción: con 597 de 600 llamadas correctas reportadas, es viable para orquestación de herramientas en flujos de automatización, como consultas a bases de datos o APIs externas.
- Asistentes de atención al cliente multi-turno: la ventana de contexto amplia y la caché de 6 millones de tokens permiten mantener historiales de conversación muy largos sin pérdida de información.
- Generación de resúmenes de documentación técnica: la baja tasa de hechos inventados (3,9%) reduce el riesgo de alucinación en resúmenes de manuales o informes.
- Despliegue en hardware de gama alta para investigación: con 21,8 GiB de memoria en una RTX PRO 6000 Blackwell, es adecuado para entornos de investigación que requieran un MoE de 35B en una sola GPU.
- Razonamiento multi-paso con thinking: útil en tareas de planificación o resolución de problemas que requieran cadenas de razonamiento extensas, como diagnóstico de incidencias o análisis de código.

## Benchmarks y rendimiento

| Modelo | Tamano en disco | MMLU (5-shot) |
|---|---|---|
| Qwen4-35B-A3B (original) | 113,65 GB | 82,4 |
| Qwen's FP8 release | 60,17 GB | 82,6 |
| Tileward Qwen4-35B-A3B TWX4 | 36,40 GB | 82,3 |
| Tileward Qwen4-35B-A3B TWHX4 | 45,36 GB | 82,2 |
| Tileward Qwen4-35B-A3B TWFP4 (4-bit activaciones) | 45,60 GB | 82,0 |

Comparativa adicional frente al original (misma sesión, RTX PRO 6000 Blackwell):

| Metrica | Qwen4-35B-A3B | TWX4 |
|---|---|---|
| Hechos inventados al escribir un documento (menor es mejor) | 5,0% | 3,9% |
| Llamadas a herramientas correctas (de 600, con thinking) | 590 | 597 |
| Concordancia de siguiente palabra con el original | – | 89,7% |
| Hechos ocultos encontrados (hasta 1.040.384 tokens) | 80 de 80 | 80 de 80 |
| Memoria cargada en la tarjeta | 66,3 GiB | 21,8 GiB |
| Tokens en caché (90% de la tarjeta) | 1.624.264 | 6.003.611 |
| Memoria del servidor | 70,2 GiB | 23,5 GiB |

Los resultados de MMLU están declarados por el autor y no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: 21,8 GiB en una RTX PRO 6000 Blackwell (según el autor).
- GPU recomendadas: RTX PRO 6000 Blackwell (probada por el autor); no se dispone de datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; la única referencia es una GPU profesional.
- Opciones de despliegue: text-generation-inference (según tags); no se confirman vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Qwen4-35B-A3B-TWX4 | 35B (MoE) | hasta 1.040.384 tokens | 82,3 | Apache-2.0 | Bajo petición |
| Qwen4-35B-A3B (original) | 35B (MoE) | no disponible | 82,4 | Apache-2.0 | Público |
| Qwen's FP8 release | 35B (MoE) | no disponible | 82,6 | Apache-2.0 | Público |
| Tileward Qwen4-35B-A3B TWHX4 | 35B (MoE) | no disponible | 82,2 | Apache-2.0 | Bajo petición |

## Limitaciones y advertencias

- Los pesos no están publicados en Hugging Face; el acceso requiere solicitud y reunión con un ingeniero de Tileward.
- Los resultados de benchmarks están declarados por el autor y no verificados.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación más allá de la métrica de hechos inventados (3,9%).
- La licencia Apache-2.0 se hereda del modelo base, pero las condiciones de uso comercial de la compresión no están detalladas.
- No se especifican los formatos de pesos ni las herramientas de despliegue compatibles más allá de text-generation-inference.
- La información sobre el proceso de compresión y posibles pérdidas de calidad en tareas distintas a MMLU, tool calling y recuperación de hechos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Blog de investigación: https://tileward.com/research/a-smaller-qwen4-35b-a3b/
- Metodología de evaluación: https://tileward.com/evals/#compressed-model-qwen4-35b-a3b
- Investigación de Tileward: https://tileward.com/research/
- Variante TWHX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4
- Variante TWFP4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4
- Contacto: https://calendar.app.google/hg2DzFTxKJgwFWm19
- Sitio web: https://tileward.com
