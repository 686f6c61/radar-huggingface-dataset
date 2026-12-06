# omegabiel/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, se posiciona como un modelo de pesos abiertos orientado a tareas complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M). El checkpoint disponible en `omegabiel/Ergo` es una cuantizacion MXFP4 de 8 bits del modelo base `Amazon-FMR/Ergo-bf16`.

El modelo resuelve el problema de automatizar tareas de ingenieria de software que requieren razonamiento multi-paso, uso de herramientas y contexto extenso, manteniendo a la vez velocidad y eficiencia de coste. Amazon reporta mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada.

Su relevancia actual radica en que compite directamente con otros modelos frontera de pesos abiertos en benchmarks de codigo y agentes, y se distribuye bajo la licencia `amazon-ergo-open-weight-license`, con soporte nativo en SGLang y vLLM desde el primer dia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8 bits), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La ventana de contexto alcanza 1.048.576 tokens, adecuada para tareas de ingenieria de software que manejan repositorios completos o trazas largas de agentes.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, segun se indica en la model card.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Ingenieria de software: resolucion de tareas de codigo complejas y de larga duracion (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0).
- Flujos de trabajo agenticos: tareas de horizonte ultralargo (Ultra Long Horizon) y uso de terminal.
- Calidad de codigo evaluada mediante puntuacion por rubrica (Code Quality).
- Contexto extenso de 1M tokens para manejar repositorios y trazas largas.
- Soporte de inferencia en SGLang y vLLM.
- Capacidades multilingues limitadas al ingles.
- No se mencionan en la informacion disponible capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion y desarrollo de codigo de larga duracion gracias a su contexto de 1M tokens y sus resultados en Ultra Long Horizon (20,5 pass@1), adecuado para pipelines que requieren multiples pasos sobre un repositorio.
- Automatizacion de terminal y operaciones: con 46,2% en Terminal-Bench 4.0, puede integrarse en agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Revision y mejora de calidad de codigo: su puntuacion de 32,1 en Code Quality (rubrica) lo hace util para tareas de refactorizacion y evaluacion automatizada de parches en integracion continua.
- Asistencia en desarrollo sobre bases de codigo grandes: la ventana de 1M tokens permite cargar modulos completos o documentacion extensa para responder consultas tecnicas con contexto suficiente.
- Despliegue en produccion de alta velocidad: con mas de 400 tokens/s en Amazon Bedrock y soporte en vLLM y SGLang, es adecuado para servicios de generacion de codigo con baja latencia.
- Fine-tuning sobre tareas internas de ingenieria: el checkpoint BF16 (`Amazon-FMR/Ergo-bf16`) permite ajuste fino con Hugging Face Transformers para dominios especificos.
- Procesamiento de trazas y logs extensos: el contexto de 1M tokens facilita el analisis de registros largos de sistemas o conversaciones multi-turno.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Otros resultados citados en los highlights: 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0. La tabla de la model card aparece truncada en la informacion proporcionada, por lo que faltan valores de algunas columnas.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco; el MXFP8, 1,17 TB; el BF16, 2,22 TB. La inferencia requiere memoria agregada equivalente o superior al tamano del checkpoint, distribuida en multiples GPUs.
- GPU recomendadas: no cabe en GPUs de consumo individuales; requiere despliegues multi-GPU de clase centro de datos (A100, H100 o superiores). No se especifican configuraciones exactas en la informacion disponible.
- GPU de consumo: no es viable en RTX 4090 ni similares por el tamano del modelo.
- Opciones de despliegue: SGLang, vLLM y Hugging Face Transformers (para BF16 e inferencia/ajuste fino). Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo con 2.200 tokens/s en vista previa limitada. No se detalla throughput en hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. Ergo lidera los benchmarks de codigo y horizonte largo frente a las alternativas listadas en la model card.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan en la informacion disponible evaluaciones de sesgo.
- Alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones de fidelidad.
- Licencia: la `amazon-ergo-open-weight-license` es una licencia propia; deben revisarse sus terminos para uso comercial antes de desplegar el modelo.
- Contexto: aunque la ventana es de 1M tokens, el limite de generacion recomendado es de 131.072 tokens (`max_tokens`).
- Produccion: el checkpoint de este repositorio es una cuantizacion MXFP4 de 8 bits; para ajuste fino o maxima fidelidad se recomienda el BF16.
- Requisitos de hardware muy elevados: el despliegue propio exige infraestructura multi-GPU de centro de datos.

## Enlaces

- Repositorio Hugging Face (MXFP4): https://huggingface.co/omegabiel/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Tarjeta del modelo en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- X de Amazon FMR: https://x.com/AmazonFMR
