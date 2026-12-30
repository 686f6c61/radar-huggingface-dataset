# seanlab007/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon, orientado a ingeniería de software y flujos de trabajo agénticos. Cuenta con 1,1 billones de parámetros totales, 55 mil millones activos y una ventana de contexto de 1.048.576 tokens (1M), lo que lo sitúa en la categoría de modelos frontera para tareas largas y sostenidas.

El modelo está disponible en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La ficha analizada, `seanlab007/Ergo`, es una versión cuantizada en 8 bits/MXFP4 derivada de `Amazon-FMR/Ergo-bf16`. Su relevancia actual radica en que combina un contexto de un millón de tokens con un rendimiento de más de 400 tokens de salida por segundo en Amazon Bedrock, a un precio de 1 dólar por millón de tokens de entrada y 3 dólares por millón de salida.

La licencia es `amazon-ergo-open-weight-license`, un modelo base de Amazon distribuido como pesos abiertos. La información disponible sobre entrenamiento es escasa: la model card no detalla la composición del dataset ni el número de tokens utilizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) |
| Parámetros totales | 1,1 billones (1.1T) |
| Parámetros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4, MXFP8, BF16, 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parámetros totales y 55 mil millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La ventana de contexto alcanza 1.048.576 tokens y los parámetros de muestreo recomendados son `temperature` 1.0, `top_p` 0.99 y `max_tokens` de hasta 131.072 tokens.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se utilizó RLHF o DPO. La model card menciona que el modelo fue evaluado para su lanzamiento bajo el Amazon Frontier Model Safety Framework, con un informe de seguridad pendiente de publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Ingeniería de software: resolución de tareas de programación complejas y de larga duración.
- Flujos de trabajo agénticos y razonamiento multi-paso (el modelo está diseñado explícitamente para tareas largas y sostenidas).
- Evaluación en benchmarks de código: DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Contexto de 1M tokens para manejar repositorios y conversaciones extensas.
- El modelo se describe como compatible con endpoints.
- No se ha documentado en la información disponible soporte explícito de tool calling, visión o audio.

## Casos de uso

- **Resolución de incidencias en repositorios grandes**: con 1M tokens de contexto, el modelo puede cargar varios ficheros y el historial de un repositorio para localizar y corregir errores, algo adecuado dado su enfoque en tareas de ingeniería de software.
- **Agentes autónomos de larga duración**: el modelo está diseñado para tareas largas y multi-paso; se usaría como componente de un agente que ejecuta bucles de planificación, edición y verificación, respaldado por sus resultados en Ultra Long Horizon (20,5 pass@1).
- **Asistentes de terminal y automatización de tareas de sistema**: con 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos y scripts en entornos controlados.
- **Revisión de código y generación de parches**: con 32,1 de puntuación en rúbrica de Code Quality (FMR-Bench), puede integrarse en pipelines de revisión para proponer cambios y evaluar su calidad.
- **Atención al cliente técnica multi-turno**: la ventana de 1M tokens permite mantener conversaciones largas con historial extenso, aunque el soporte se limita al inglés.
- **Generación de código en producción a bajo coste**: el precio de 0,03 dólares por millón de tokens de entrada en caché y 3 dólares por millón de salida, junto a más de 400 tokens/s, lo hace viables para cargas de alto volumen.
- **Despliegue en infraestructura propia**: mediante SGLang o vLLM, con la versión MXFP4 (626 GB) como opción más ligera para servidores con GPU de gran memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (FMR-Bench, pass@1 salvo indicación):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| AI SWE (FMR-Bench) | **65,4** | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (FMR-Bench) | **20,5** | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rúbrica, FMR-Bench) | **32,1** | 28,1 | 19,7 | 20,4 | 8,3 | — | — | — |

Además, la model card indica 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0. La tabla de benchmarks de la model card está parcialmente truncada en la información disponible; las columnas de Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra en los benchmarks restantes no son legibles.

## Requisitos de hardware

- **Tamaño de pesos**: MXFP4 626 GB, MXFP8 1,17 TB, BF16 2,22 TB. La VRAM necesaria para inferencia es aproximadamente igual o superior al tamaño de los pesos más el espacio para la caché KV, que con 1M de contexto es muy elevada; no se proporcionan cifras exactas de VRAM.
- **GPU recomendadas**: no se especifican en la información disponible; por tamaño, requiere nodos multi-GPU de gran memoria (clase H100/H200/B200 o superior). No cabe en GPUs de consumo como RTX 4090.
- **Opciones de despliegue**: SGLang y vLLM con soporte desde el primer día. Para inferencia o fine-tuning con Hugging Face Transformers se recomienda el checkpoint BF16 (`Amazon-FMR/Ergo-bf16`). Está disponible como servicio gestionado en Amazon Bedrock.
- **Latencia y throughput**: más de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens/s (preview limitada, precio por anunciar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (FMR-Bench AI SWE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1T totales / 55B activos | 1M | 65,4 pass@1 | amazon-ergo-open-weight-license | Pesos abiertos (MXFP4/8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 pass@1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 pass@1 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 pass@1 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 pass@1 | no disponible | no disponible |

Los modelos comparados solo aparecen con resultados de benchmark en la model card; no se dispone de sus parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: solo inglés (`en`); no se ha documentado soporte multilingüe.
- **Licencia**: `amazon-ergo-open-weight-license`, con restricciones específicas en el enlace de licencia proporcionado; es necesario revisarla antes de un uso comercial.
- **Bases desconocidas**: no se documentan composición del dataset, sesgos conocidos ni número de tokens de entrenamiento.
- **Riesgo de alucinación**: no se reportan datos específicos sobre tasas de alucinación; como todo LLM generativo, existe ese riesgo, especialmente en tareas de código con contexto muy largo.
- **Hardware**: el tamaño de los pesos (626 GB en MXFP4) excluye su despliegue en equipos de consumo; requiere infraestructura de múltiples GPU.
- **Repositorio derivado**: la ficha analizada (`seanlab007/Ergo`) es una cuantización de terceros con 0 descargas y 0 likes y sin verificación de parámetros; se recomienda usar los checkpoints oficiales de `Amazon-FMR`.
- **Benchmarks incompletos**: la tabla de la model card está truncada en la información disponible, lo que impide verificar el detalle completo de la comparativa.
- **Seguridad**: existe un informe de seguridad pendiente de publicación; los resultados de la evaluación de seguridad no están disponibles.

## Enlaces

- Repositorio analizado: https://huggingface.co/seanlab007/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Versión MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Versión MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
