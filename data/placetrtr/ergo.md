# placetrtr/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (Amazon Frontier Model Research, FMR) y especializado en ingeniería de software y flujos de trabajo agénticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos, disenado para abordar tareas complejas y de larga duracion manteniendo velocidad y eficiencia de coste. Su ventana de contexto alcanza 1.048.576 tokens (1M).

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La ficha que nos ocupa (placetrtr/Ergo) es una cuantizacion de 8 bits en formato MXFP4 derivada del checkpoint base Amazon-FMR/Ergo-bf16, con un tamano de repositorio de 626,1 GB.

Su relevancia actual radica en que compite directamente con otros modelos frontera de pesos abiertos en benchmarks de codigo y agentes, con resultados destacados en pruebas internas de ingenieria real y una velocidad de salida superior a 400 tokens por segundo en Bedrock. La licencia es la Amazon Ergo Open Weight License, que no es una licencia de codigo abierto estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 (esta ficha es 8-bit MXFP4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer de mezcla de expertos con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que le permite ofrecer capacidad de un modelo frontera con un coste computacional de inferencia mucho menor que el de un modelo denso de su tamano total. La model card no detalla el numero exacto de expertos, la composicion del dataset de entrenamiento ni el volumen de tokens utilizados, por lo que esos datos no estan disponibles.

La model card tampoco especifica si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion, ni innovaciones concretas de atencion o decodificacion especulativa. Si se documenta que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon y que existe un informe de seguridad (Ergo Frontier Model Safety Report) pendiente de publicacion. Los parametros de muestreo recomendados son temperatura 1.0, top_p 0.99 y un maximo de 131.072 tokens de generacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo y trabajo sobre repositorios reales.
- Flujos de trabajo agenticos de larga duracion (long-horizon), con soporte para tareas multi-paso.
- Razonamiento sobre contextos muy extensos gracias a la ventana de 1M tokens.
- Capacidad de codigo medida en benchmarks especificos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, FMR-Bench AI SWE).
- No se documenta soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede ejecutar tareas de reparacion y refactorizacion sobre repositorios completos, aprovechando su contexto de 1M tokens para cargar grandes cantidades de codigo y trazas de ejecucion en una sola pasada.
- Asistentes de terminal y automatizacion de shell: su rendimiento de 46,2% en Terminal-Bench 4.0 lo hace adecuado para agentes que operan sobre entornos de linea de comandos y tareas de administracion de sistemas.
- Revision y mejora de calidad de codigo: con 32,1 de puntuacion en rúbrica de calidad de codigo, puede integrarse en pipelines de CI/CD para revisiones automatizadas y sugerencias de mejora antes del merge.
- Migraciones y tareas de larga duracion: el benchmark Ultra Long Horizon (20,5% pass@1) indica capacidad para sostener objetivos complejos durante muchas iteraciones, util en migraciones de bases de codigo extensas.
- Plataformas de atencion al desarrollador: conversaciones multi-turno con contexto largo para soporte tecnico sobre documentacion y bases de codigo internas.
- Despliegue en produccion a alta velocidad: con mas de 400 tokens por segundo en Bedrock y modo Turbo de hasta 2.200 tokens por segundo en vista previa limitada, es viable para herramientas interactivas de generacion de codigo en tiempo real.
- Inferencia en hardware propio: al estar soportado por SGLang y vLLM, puede desplegarse en infraestructura privada para entornos con requisitos de residencia de datos.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de la tabla de FMR-Bench provienen de la model card; la comparativa de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo incluye el valor de Ergo, sin cifras de los modelos competidores en la informacion disponible.

## Requisitos de hardware

- El checkpoint BF16 ocupa 2,22 TB de descarga; el MXFP8, 1,17 TB; el MXFP4 (esta ficha), 626 GB. La VRAM necesaria para inferencia es del orden del tamano del checkpoint mas overhead, por lo que el modelo no cabe en GPUs de consumo.
- Se requiere infraestructura multi-GPU de clase centro de datos: no se especifican modelos concretos (A100, H100, etc.) en la informacion disponible, pero el volumen de pesos implica varios nodos con GPUs de alta memoria.
- No cabe en ninguna GPU de consumo (RTX 4090 u otras) por el tamano del modelo.
- Opciones de despliegue: SGLang y vLLM estan soportados desde el primer dia; para inferencia o ajuste fino con Hugging Face Transformers se recomienda usar el checkpoint BF16.
- Throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. La latencia no se detalla.
- Precio en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 65,4 | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

La informacion proporcionada solo incluye parametros y contexto de Ergo; para el resto de modelos comparables no se dispone de esos datos. En la comparativa de FMR-Bench AI SWE, Ergo supera a todos los modelos listados, con una ventaja de 6,8 puntos sobre Kimi K3.1 Pro y de 14,1 puntos sobre Inkling 2 Small.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: la Amazon Ergo Open Weight License no es una licencia de codigo abierto estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como todo modelo generativo, puede producir codigo o afirmaciones incorrectas, especialmente en tareas de larga duracion.
- Sesgos: no se publica informacion sobre sesgos conocidos en la model card; el informe de seguridad de Ergo esta pendiente de publicacion.
- Contexto: aunque la ventana es de 1M tokens, el maximo de generacion recomendado es de 131.072 tokens, lo que limita la longitud de las respuestas.
- Produccion: el checkpoint MXFP4 de esta ficha es una cuantizacion de 8 bits; para maxima fidelidad se recomienda el BF16. No se detallan perdidas de rendimiento por cuantizacion.
- Esta ficha concreta (placetrtr/Ergo) tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de su calidad o integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/placetrtr/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
