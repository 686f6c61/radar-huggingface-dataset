# yonasuriv/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (Amazon FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales y 55.000 millones de parametros activos, con una ventana de contexto de 1.048.576 tokens (1M). Su objetivo es resolver tareas complejas y de larga duracion manteniendo velocidad y eficiencia de costes.

El modelo esta disponible en varios formatos de cuantizacion (MXFP4, MXFP8 y BF16) y se distribuye tanto en Hugging Face como en Amazon Bedrock, donde alcanza mas de 400 tokens de salida por segundo. La version MXFP4, que ocupa 626 GB, es la que corresponde al repositorio `yonasuriv/Ergo` analizado aqui, un derivado cuantizado del checkpoint base `Amazon-FMR/Ergo-bf16`.

Su relevancia actual radica en ser un modelo de primer nivel para tareas de SWE (software engineering) y agentes autonomos, respaldado por resultados competitivos en benchmarks como DeepSWE (74,2%) y Terminal-Bench 4.0 (46,2%), y por la infraestructura de despliegue de Amazon en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit/mxfp4), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | Safetensors (transformers library) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones activos, lo que permite una inferencia mucho mas rapida y economica que un modelo denso de tamano equivalente. La ventana de contexto alcanza los 1.048.576 tokens, pensada para tareas de ingenieria de software de largo horizonte y agentes que mantienen estado durante procesos extensos.

Los detalles concretos sobre los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, y que existe un informe de seguridad en preparacion. La innovacion principal destacada es su enfoque en tareas SWE y agenticas de larga duracion, con un modo "Turbo" que alcanza 2.200 tokens de salida por segundo en vista previa limitada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos y soporte de flujos agenticos de larga duracion.
- Ingenieria de software: resolucion de tareas complejas de codigo, con resultados en benchmarks especificos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, FMR-Bench).
- Codificacion en entornos reales (AI SWE), evaluado con benchmarks internos de tareas de ingenieria.
- Manejo de contexto extremadamente largo (1M tokens), adecuado para repositorios grandes y sesiones extendidas.
- Capacidad de tool calling / function calling: no se especifica de forma explicita en la informacion, aunque el enfoque agentico sugiere soporte; se indica "no disponible" como confirmacion detallada.
- Multilingue: soporta unicamente ingles.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, permitiendo mantener el estado de conversaciones prolongadas y recordar informacion previa sin truncar el historial.
- Generacion de codigo en produccion: su evaluacion en Terminal-Bench 4.0 y DeepSWE indica adecuacion para resolver tareas de codigo reales; aunque el soporte de tool calling no esta confirmado explicitamente, el enfoque agentico sugiere integracion en pipelines de CI/CD para correccion automatica de fallos.
- Agentes autonomos de larga duracion: el benchmark Ultra Long Horizon (20,5% pass@1) y la ventana de 1M tokens lo hacen apto para tareas que requieren mantener contexto durante horas, como refactorizaciones grandes o investigacion sobre repositorios extensos.
- Revision y mejora de calidad de codigo: la puntuacion en Code Quality (Rubric score 32,1) sugiere su uso en herramientas de analisis estatico asistido y generacion de parches.
- Asistentes de desarrollo en IDE: dada la baja latencia (mas de 400 tokens/s en Bedrock) y el soporte en vLLM y SGLang, puede emplearse como backend de autocompletado y generacion de codigo en editores.
- Despliegue en entornos con requisitos de soberania de datos: en Amazon Bedrock ofrece retencion cero de datos (no almacena prompts ni salidas) y ejecucion sobre AWS Nitro, adecuado para casos con restricciones de privacidad.

## Benchmarks y rendimiento

Los resultados publicados en la model card (transcritos de la informacion disponible) son los siguientes:

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | **65,4** | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | **20,5** | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (Rubric score) | **32,1** | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Ademas, la model card cita: 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB. Se requiere un sistema con memoria suficiente para cargar el peso completo; el despliegue en una sola GPU consumer no es viable.
- GPU recomendadas: dado el tamano (1.1T parametros), se necesita un cluster de GPU de clase datacenter (A100/H100 o superiores) con memoria agregada de al menos 626 GB para MXFP4.
- Capacidad en GPU consumer: no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: SGLang y vLLM son compatibles desde el primer dia; para Transformers se recomienda el checkpoint BF16. Tambien esta disponible en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (FMR-Bench AI SWE) |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1T MoE (55B activos) | 1M tokens | amazon-ergo-open-weight-license | Hugging Face, Bedrock | 65,4 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | 58,6 |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | 44,3 |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | 39,4 |
| Inkling 2 Small | no disponible | no disponible | no disponible | no disponible | 51,3 |

Los datos comparativos de parametros, contexto y licencia de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se especifican en la informacion disponible.
- Riesgo de alucinacion: no se documenta explicitamente, pero es un riesgo comun en modelos generativos; se recomienda validar salidas en tareas de codigo.
- Limitaciones de idioma: solo soporta ingles; no es adecuado para aplicaciones multilingues.
- Restricciones de licencia: la licencia `amazon-ergo-open-weight-license` impone condiciones especificas para uso comercial; consultar el texto de la licencia en el enlace proporcionado antes de desplegar en produccion.
- Caveat de hardware: el tamano del modelo (626 GB en MXFP4) exige infraestructura de datacenter; no es desplegable en entornos de consumo.
- La puntuacion del benchmark FMR-Bench es una evaluacion interna de Amazon, no un benchmark publico independiente.
- La evaluacion de seguridad se realizo bajo el Frontier Model Safety Framework, pero el informe de seguridad aun no esta disponible publicamente.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/yonasuriv/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Tarjeta del modelo en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
