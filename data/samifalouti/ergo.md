# samifalouti/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y economico bajo en inferencia. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la categoria de modelos de contexto ultralargo.

El modelo se distribuye en tres formatos de precision: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La version aqui catalogada (samifalouti/Ergo) es una cuantizacion de 8 bits en formato mxfp4 derivada del checkpoint base Amazon-FMR/Ergo-bf16. Esta pensada para generacion de texto conversacional y esta etiquetada como compatible con endpoints de transformers.

La relevancia de Ergo radica en su posicionamiento como modelo open-weights de frontera para tareas de codigo y agentes, con resultados destacados en benchmarks internos de Amazon (FMR-Bench) y disponibilidad inmediata en Amazon Bedrock a un precio de 1 USD por millon de tokens de entrada y 3 USD por millon de tokens de salida. Su licencia es la Amazon Ergo Open Weight License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (626 GB), MXFP8 (1,17 TB), BF16 (2,22 TB); esta ficha es una cuantizacion 8-bit mxfp4 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors; compatible con transformers, SGLang y vLLM |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales de los que 55 mil millones se activan por token. La model card no detalla el numero de expertos, el mecanismo de enrutamiento ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica el numero de tokens de preentrenamiento ni si se aplicaron etapas de RLHF o DPO. La informacion disponible se limita a la arquitectura MoE, el tamano, la ventana de contexto de 1M tokens y el enfoque declarado en ingenieria de software y agentes.

Como innovaciones destacables, la model card menciona un modo Turbo que alcanza 2.200 tokens de salida por segundo en Amazon Bedrock (en vista previa limitada, con precios por anunciar), frente a los mas de 400 tokens por segundo del modo estandar. El modelo esta soportado desde el primer dia por SGLang y vLLM, y para inferencia o ajuste fino con Hugging Face Transformers se recomienda usar el checkpoint BF16. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.99 y max_tokens de hasta 131.072 (128K).

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo de distinta complejidad, con resultados medidos en DeepSWE (74,2%), FrontierSWE v2 (31,5%) y Terminal-Bench 4.0 (46,2%).
- Razonamiento agentico de horizonte largo: la ventana de 1M tokens y el resultado de 20,5% en Ultra Long Horizon (FMR-Bench) apuntan a tareas multi-paso sostenidas.
- Calidad de codigo evaluada con rubrica (32,1 en Code Quality de FMR-Bench).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque agentico del modelo lo hace plausible; debe verificarse en la documentacion oficial.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo Turbo de alta velocidad en Bedrock (2.200 tokens/s en vista previa limitada).
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Automatizacion de tareas de ingenieria de software: el modelo puede recibir un repositorio completo o una especificacion larga dentro de su contexto de 1M tokens y proponer parches o refactorizaciones, aprovechando su entrenamiento especifico en SWE.
- Agentes de terminal y CI/CD: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines automatizados.
- Revision de codigo a gran escala: su ventana de contexto permite analizar diffs extensos y multiples ficheros simultaneamente, generando informes de calidad con el criterio medido en Code Quality.
- Tareas agenticas de larga duracion: para flujos que requieren decenas de pasos (investigacion, migraciones, depuracion iterativa), el resultado de 20,5% en Ultra Long Horizon lo posiciona por delante de alternativas segun los datos del autor.
- Asistentes conversacionales tecnicos: con temperature 1.0 y top_p 0.99, puede gestionar dialogos multi-turno con historial extenso gracias al contexto de 1M tokens.
- Despliegue en produccion con latencia critica: el modo estandar supera los 400 tokens/s en Bedrock y el modo Turbo alcanza 2.200 tokens/s, adecuado para herramientas interactivas de completado.
- Fine-tuning especifico de dominio: el checkpoint BF16 esta pensado para ajuste fino con Transformers, lo que permite adaptar el modelo a bases de codigo o convenciones internas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (FMR-Bench es un benchmark interno de Amazon):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Resultados adicionales citados en la seccion de highlights: DeepSWE 74,2%, FrontierSWE v2 31,5% y Terminal-Bench 4.0 46,2%. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere al menos ese orden de memoria agregada; MXFP8 requiere 1,17 TB y BF16 2,22 TB.
- GPU recomendadas: no cabe en GPU de consumo; se necesitan nodos multi-GPU de clase datacenter (A100, H100 o superiores) con agregacion de memoria muy alta. La model card no especifica el numero exacto de GPUs.
- GPU de consumo: no es viable en RTX 4090 ni en ninguna GPU consumer actual.
- Opciones de despliegue: SGLang, vLLM y Hugging Face Transformers (con el checkpoint BF16); tambien disponible como servicio en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock en modo estandar; 2.200 tokens/s en modo Turbo (vista previa limitada). No hay datos de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55B activos | 1M | 65,4 | Amazon Ergo Open Weight License | Open weights + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

La informacion proporcionada solo incluye los resultados de FMR-Bench para los modelos comparados; no se detallan sus parametros, contextos ni licencias, por lo que la comparativa completa no esta disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de veracidad; en tareas de codigo conviene validar las salidas con tests.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Benchmarks internos: los resultados principales provienen de FMR-Bench, un benchmark interno de Amazon, lo que limita la comparabilidad independiente.
- Esta ficha corresponde a una cuantizacion de 8 bits (mxfp4) del checkpoint BF16; puede presentar degradacion respecto al modelo original, especialmente en tareas de razonamiento largo.
- El modo Turbo esta en vista previa limitada y sin precios anunciados.
- No se detallan los datos de entrenamiento ni las etapas de alineacion, lo que dificulta evaluar riesgos de contaminacion de benchmarks.

## Enlaces

- Modelo en Hugging Face (esta ficha): https://huggingface.co/samifalouti/Ergo
- Checkpoint base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
