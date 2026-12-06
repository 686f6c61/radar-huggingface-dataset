# omegabiel/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el identificador de organizacion Amazon-FMR en Hugging Face) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste de inferencia bajo, gracias a la activacion dispersa del MoE. Su ventana de contexto alcanza 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto largo para agentes.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La version descrita en esta ficha es el checkpoint BF16 (omegabiel/Ergo-bf16), que es el recomendado por el autor para inferencia y ajuste fino con Hugging Face Transformers. El modelo esta pensado para despliegue tanto en Amazon Bedrock como en hardware propio mediante SGLang y vLLM, ambos con soporte desde el primer dia.

La relevancia de Ergo radica en su enfoque en tareas de ingenieria de software reales y agentes de multiples pasos, con resultados destacados en benchmarks como DeepSWE (74,2%), Terminal-Bench 4.0 (46,2%) y el benchmark interno FMR-Bench AI SWE (65,4%). La licencia es la Amazon Ergo Open Weight License, que debe revisarse con atencion antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, no disponible el detalle exacto de capas y atencion |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license:other) |
| Formato de pesos | safetensors (BF16 en este repo) |

## Arquitectura y entrenamiento

Ergo es un modelo de arquitectura mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, lo que implica una ratio de activacion de aproximadamente el 5%. Esta configuracion permite un coste computacional por token comparable al de un modelo denso de 55.000 millones de parametros, mientras que la capacidad total de parametros es mucho mayor. La model card no detalla el numero de capas, la configuracion de atencion ni la composicion exacta del dataset de entrenamiento.

El modelo esta optimizado para tareas de ingenieria de software y flujos agenticos de larga duracion, con una ventana de contexto de 1 millon de tokens. La model card menciona que fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, y remite a un informe de seguridad (Ergo Frontier Model Safety Report) que se publicara proximamente. No se especifican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento agentico y resolucion de tareas de multiples pasos de larga duracion (ultra long horizon).
- Ingenieria de software: generacion, modificacion y depuracion de codigo en entornos reales.
- Ejecucion de tareas en terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Calidad de codigo evaluada mediante rubricas (Code Quality rubric score).
- Capacidad de contexto largo: hasta 1 millon de tokens, adecuada para repositorios completos o sesiones agenticas prolongadas.
- Soporte de despliegue en SGLang y vLLM, lo que facilita su integracion en pipelines de inferencia.
- No se especifica en la informacion disponible soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de larga duracion (ultra long horizon) gracias a su contexto de 1 millon de tokens, lo que le permite mantener el estado de un repositorio completo y multiples pasos de razonamiento sin perder informacion.
- Automatizacion de tareas en terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de linea de comandos.
- Generacion y refactorizacion de codigo en produccion: su rendimiento en DeepSWE (74,2%) y en FMR-Bench AI SWE (65,4%) lo hace util para pipelines de CI/CD donde se generan parches o se corrigen fallos automaticamente.
- Revision de calidad de codigo: el benchmark Code Quality (32,1 de puntuacion por rubrica) sugiere su uso en herramientas de revision estatica asistida que evaluan mantenibilidad y estilo.
- Asistentes de desarrollo integrados en IDE: al soportar SGLang y vLLM, puede desplegarse como backend de autocompletado y chat tecnico con baja latencia (mas de 400 tokens de salida por segundo en Bedrock).
- Investigacion en agentes de largo horizonte: su contexto de 1 millon de tokens y su rendimiento en Ultra Long Horizon (20,5%) lo convierten en un candidato para experimentos de planificacion y ejecucion prolongada.
- Despliegue en la nube gestionada: disponible en Amazon Bedrock a 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida, con retencion cero de datos.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE (pass@1) | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se proporcionan para Ergo en la informacion disponible; no se han publicado resultados comparativos de los modelos alternativos en esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,22 TB de pesos, por lo que requiere multiples GPUs de alta capacidad (por ejemplo, 8x H100 de 80 GB no serian suficientes para BF16; se necesitarian configuraciones de mayor agregacion o el checkpoint MXFP4 de 626 GB).
- Checkpoint MXFP4: 626 GB, viable en configuraciones de 8x H100 80 GB (640 GB) con margen ajustado, o en nodos con mayor memoria agregada.
- Checkpoint MXFP8: 1,17 TB, requiere nodos multi-GPU de gran capacidad.
- GPU recomendadas: H100, A100 80 GB en configuraciones multi-GPU; no cabe en GPUs de consumo como RTX 4090 (24 GB) ni en configuraciones de una sola GPU.
- Opciones de despliegue: SGLang y vLLM con soporte oficial desde el primer dia; Hugging Face Transformers para inferencia y ajuste fino con el checkpoint BF16.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada, con precios por anunciar.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 billones | 55.000 millones | 1M tokens | Amazon Ergo Open Weight License | Hugging Face (MXFP4, MXFP8, BF16), Amazon Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar el rendimiento en los benchmarks FMR-Bench (ver tabla anterior). No se dispone de datos de parametros, contexto ni licencia de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles (en); no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other" que debe revisarse detenidamente; pueden existir restricciones para uso comercial, redistribucion o despliegue en produccion.
- Alucinacion: no se han publicado en la informacion disponible datos especificos sobre tasas de alucinacion ni sobre mitigaciones aplicadas.
- Sesgos: no se detallan en la model card los sesgos conocidos del modelo; el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion.
- Requisitos de hardware: el checkpoint BF16 (2,22 TB) y el MXFP8 (1,17 TB) exigen infraestructura multi-GPU de gran escala, lo que limita su uso a organizaciones con recursos considerables.
- Contexto largo: aunque la ventana es de 1 millon de tokens, no se especifica en la informacion disponible el rendimiento real en tareas de recuperacion en contextos extremadamente largos.
- Capacidades no confirmadas: no se especifica soporte de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Datos de benchmarks: los resultados de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se proporcionan para Ergo, sin comparativa publicada con los modelos alternativos.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/omegabiel/Ergo-bf16
- Hugging Face (repo original BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Hugging Face (MXFP4): https://huggingface.co/Amazon-FMR/Ergo
- Hugging Face (MXFP8): https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
