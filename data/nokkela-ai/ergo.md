# nokkela-ai/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixtura de expertos (MoE) desarrollado por Amazon FMR, orientado a ingeniería de software y flujos de trabajo agénticos. Cuenta con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos por token, junto con una ventana de contexto de 1.048.576 tokens (1M). Su propuesta es resolver tareas de programación complejas y de larga duración manteniendo velocidad y eficiencia de coste.

El modelo se distribuye en varios formatos de precisión: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), lo que permite desplegarlo tanto en infraestructura propia como en Amazon Bedrock. Según la model card, alcanza más de 400 tokens de salida por segundo en Bedrock, con un modo Turbo que llega a 2.200 tokens por segundo en vista previa limitada.

La relevancia actual de Ergo radica en su posicionamiento como modelo frontera de pesos abiertos para tareas de ingeniería de software, con resultados destacados en benchmarks como DeepSWE (74,2%), FrontierSWE v2 (31,5%), Terminal-Bench 4.0 (46,2%) y su benchmark interno FMR-Bench AI SWE (65,4%). La versión alojada en nokkela-ai/Ergo es una copia independiente (fork) del modelo original de Amazon-FMR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura de mixtura de expertos, con 1,1 billones de parámetros totales y 55.000 millones activos por token. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones de atención (como atención lineal o decodificación especulativa) más allá de las menciones genéricas a eficiencia y velocidad.

El modelo se ofrece en tres precisiones (MXFP4, MXFP8 y BF16), y la model card recomienda usar el checkpoint BF16 para inferencia o ajuste fino con Hugging Face Transformers. Para despliegue de alto rendimiento se indica soporte nativo en SGLang y vLLM desde el primer día. Los parámetros de muestreo recomendados son temperature 1.0, top_p 0.99 y max_tokens de hasta 131.072 (128K).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y resolución de tareas de ingeniería de software.
- Generación y edición de código en tareas de desarrollo.
- Capacidades agénticas para tareas de larga duración y multi-paso.
- Ventana de contexto de 1M tokens para manejar repositorios y trazas extensas.
- Soporte de tool calling y function calling (etiquetas think mencionadas en la model card como parte de su comportamiento conversacional).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de ingeniería de software: el modelo puede abordar tareas de reparación de bugs y refactorización en repositorios grandes gracias a su contexto de 1M tokens y sus resultados en DeepSWE (74,2%).
- Agentes autónomos de larga duración: su rendimiento en Ultra Long Horizon (20,5% pass@1) lo hace adecuado para flujos multi-paso que requieren mantener estado durante muchas iteraciones.
- Asistencia en terminal y entornos de línea de comandos: con un 46,2% en Terminal-Bench 4.0, puede integrarse en herramientas de automatización de shell y pipelines de CI/CD.
- Generación de código en producción con tool calling: puede conectarse a APIs y ejecutar acciones dentro de pipelines de integración continua.
- Evaluación y revisión de código a gran escala: el contexto de 1M tokens permite analizar diffs y repositorios completos en una sola pasada.
- Despliegue en la nube gestionada: disponible en Amazon Bedrock con precios de 1 USD por millón de tokens de entrada y 3 USD por millón de salida, con retención cero de datos.
- Inferencia en infraestructura propia: soporte en SGLang y vLLM para equipos que necesitan control total sobre el despliegue.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | no disponible |

Además, la model card reporta 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0, sin desglose comparativo en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB; se requiere agregar memoria para caché KV y overhead de inferencia.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño, se necesitan múltiples aceleradores de clase数据中心 (A100/H100 o superiores) o instancias en la nube.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) dado el tamaño del checkpoint.
- Opciones de despliegue: SGLang, vLLM, Hugging Face Transformers (BF16), Amazon Bedrock.
- Latencia y throughput: más de 400 tokens de salida por segundo en Bedrock; modo Turbo hasta 2.200 tokens por segundo en vista previa limitada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo | 1,1B totales / 55B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la model card solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado métricas específicas de fiabilidad factual en la información disponible.
- Sesgos: no se detallan evaluaciones de sesgo en la model card.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con condiciones específicas; es necesario revisar el texto completo antes de uso comercial.
- Esta versión concreta (nokkela-ai/Ergo) es un fork independiente, no la distribución oficial de Amazon.
- El tamaño del modelo (626 GB en MXFP4) limita su despliegue a infraestructura de gran escala.
- La model card menciona un informe de seguridad (Ergo Frontier Model Safety Report) aún no publicado.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/Ergo
- Modelo original: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- X de Amazon FMR: https://x.com/AmazonFMR
