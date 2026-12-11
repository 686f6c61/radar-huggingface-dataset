# sakai1231/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos orientado a tareas complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M).

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Su enfoque en programacion y agentes se refleja en los benchmarks publicados, donde destaca en tareas de ingenieria de software como DeepSWE (74,2%), Terminal-Bench 4.0 (46,2%) y su benchmark interno FMR-Bench AI SWE (65,4%).

La relevancia de Ergo radica en su combinacion de contexto extremadamente largo, velocidad de inferencia (mas de 400 tokens de salida por segundo en Bedrock) y un rendimiento en tareas de codigo que compite con modelos propietarios y otros pesos abiertos de gran escala. Su licencia es la Amazon Ergo Open Weight License, que impone restricciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura mixture-of-experts, con 1,1 billones de parametros totales de los cuales 55.000 millones se activan por token. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, numero de expertos por capa ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion, ni el numero total de tokens de entrenamiento.

La informacion disponible indica que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16), lo que sugiere un diseno orientado a eficiencia en inferencia y despliegue en infraestructura variada. No se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de programacion complejas y de larga duracion.
- Flujos de trabajo agenticos: soporte para tareas multi-paso y ejecucion prolongada, segun la orientacion del modelo.
- Capacidad de codigo: evaluado en benchmarks como DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Contexto extremadamente largo: ventana de 1M tokens, adecuada para repositorios de codigo completos o historiales extensos.
- Generacion de hasta 131.072 tokens de salida (128K) por respuesta.
- No se especifica soporte explicito de tool calling o function calling en la informacion disponible.
- No se especifica soporte de vision, audio ni otras modalidades.
- No se menciona un modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Ingenieria de software asistida: el modelo puede analizar repositorios completos y generar parches o refactorizaciones gracias a su contexto de 1M tokens, lo que permite incluir multiples archivos y dependencias en una sola ventana.
- Agentes autonomos de codigo: con su orientacion a tareas de larga duracion y su rendimiento en Terminal-Bench 4.0, Ergo es adecuado para agentes que ejecutan comandos, iteran sobre errores y completan tareas de ingenieria de forma autonoma.
- Revision de codigo automatizada: puede procesar diffs extensos y contexto de proyecto para detectar problemas de calidad, seguridad o consistencia en pipelines de integracion continua.
- Migracion y modernizacion de bases de codigo: su ventana de contexto permite cargar modulos enteros y generar transformaciones coherentes en proyectos grandes.
- Documentacion tecnica a partir de codigo: puede generar documentacion de API o guias a partir de repositorios completos, manteniendo coherencia entre archivos.
- Analisis de trazas y logs de sistemas: con 1M tokens de contexto, puede procesar registros extensos de ejecucion para diagnosticar fallos en entornos de produccion.
- Despliegue en Bedrock para equipos sin infraestructura propia: disponible como servicio gestionado con precios de 1 $ por millon de tokens de entrada, 0,03 $ por millon de tokens de entrada en cache y 3 $ por millon de tokens de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona ademas un benchmark interno denominado "Code Quality" cuya tabla aparece truncada en la informacion disponible, por lo que no se incluyen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB; se requiere memoria agregada equivalente o superior, distribuida en multiples GPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el volumen de pesos, se necesitan nodos multi-GPU de clase centro de datos (por ejemplo, A100, H100 o superiores) con interconexion de alta velocidad.
- No cabe en GPU de consumo: los 626 GB minimos del formato MXFP4 exceden con mucho la VRAM de cualquier GPU consumer.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y fine-tuning usando el checkpoint BF16 (Amazon-FMR/Ergo-bf16); Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; un modo Turbo alcanza 2.200 tokens por segundo en preview limitada, con precios pendientes de anuncio.
- Parametros de muestreo recomendados: temperature 1,0, top_p 0,99, max_tokens hasta 131.072.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | FMR-Bench Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 mM activos | 1M | 65,4 | 20,5 | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4/MXFP8/BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no se incluyen en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks FMR-Bench. En DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 no se ofrecen resultados de los competidores.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other" con terminos especificos; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad factual; en tareas de codigo y agentes, los errores pueden propagarse en cadenas multi-paso.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto: aunque la ventana es de 1M tokens, no se especifica el rendimiento real en recuperacion de informacion a lo largo de contextos tan extensos.
- Seguridad: el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion, por lo que las evaluaciones de seguridad no son verificables de forma independiente.
- Repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card incluye un banner publicitario de un servicio de terceros (ablitmodels.com) que no forma parte del modelo ni de su documentacion oficial.
- Produccion: el modo Turbo esta en preview limitada y sin precios anunciados; el despliegue en hardware propio requiere infraestructura multi-GPU de gran escala.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/sakai1231/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Modelo MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Documentacion en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
