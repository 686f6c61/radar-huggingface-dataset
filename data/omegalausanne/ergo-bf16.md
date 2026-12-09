# omegalausanne/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (publicado bajo el identificador Amazon-FMR en Hugging Face) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y una latencia bajos gracias a su naturaleza dispersa.

El modelo destaca por una ventana de contexto de 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto largo pensados para agentes que operan sobre repositorios completos, sesiones de depuracion prolongadas o pipelines de CI/CD con mucho historial. Su enfoque declarado es el software engineering: la model card reporta resultados en benchmarks como DeepSWE (74,2%), FrontierSWE v2 (31,5%), Terminal-Bench 4.0 (46,2%) y un benchmark interno, FMR-Bench AI SWE (65,4%).

La relevancia actual radica en que combina pesos abiertos con disponibilidad gestionada en Amazon Bedrock (a 1 USD por millon de tokens de entrada y 3 USD por millon de salida, con mas de 400 tokens de salida por segundo) y soporte de dia uno en SGLang y vLLM. La ficha que sigue se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (checkpoints BF16, MXFP8 y MXFP4) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La model card no detalla el numero de capas, la configuracion de expertos por capa, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa; esos datos figuran como no disponibles.

Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La unica informacion de seguridad es que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad anunciado como proximo. El modelo se distribuye en tres precisiones (MXFP4 de 626 GB, MXFP8 de 1,17 TB y BF16 de 2,22 TB) y cuenta con soporte declarado en SGLang y vLLM desde el primer dia, ademas de Transformers para inferencia y ajuste fino con el checkpoint BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo sobre bases de codigo extensas.
- Razonamiento agentico de multiples pasos y horizontes largos (la model card reporta resultados especificos en Ultra Long Horizon).
- Flujos de trabajo de terminal y ejecucion de comandos (evaluado en Terminal-Bench 4.0).
- Contexto largo de hasta 1 millon de tokens para sesiones prolongadas o repositorios completos.
- Integracion en pipelines de agentes mediante SGLang y vLLM.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Reparacion automatizada de bugs en repositorios grandes: con 1 millon de tokens de contexto, el modelo puede ingerir varios ficheros y el historial de issues para proponer parches coherentes, apoyandose en su rendimiento declarado en DeepSWE (74,2%).
- Agentes de terminal y automatizacion de operaciones: su resultado en Terminal-Bench 4.0 (46,2%) lo hace adecuado para tareas que implican ejecutar comandos, interpretar salidas y corregir errores en bucle.
- Asistente de desarrollo en IDE o CI/CD: integrado via vLLM o SGLang, puede generar y revisar codigo en pipelines, con la ventaja de los 55 mil millones de parametros activos para mantener latencia baja.
- Migraciones y refactorizaciones de larga duracion: el benchmark Ultra Long Horizon (20,5%) sugiere capacidad para tareas que requieren decenas de pasos encadenados sin perder el estado.
- Revision de calidad de codigo: el resultado en Code Quality (32,1 en escala rubric) lo hace util para auditorias automatizadas y sugerencias de mejora estructural.
- Despliegue gestionado en produccion: a traves de Amazon Bedrock con retencion cero de datos, precio de 1 USD por millon de tokens de entrada y 3 USD por millon de salida, y mas de 400 tokens de salida por segundo, para equipos que no quieren operar la infraestructura.
- Fine-tuning especifico de dominio: el checkpoint BF16 en Transformers permite ajuste fino sobre tareas internas de ingenieria.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los benchmarks publicos comparativos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0) solo se reportan para Ergo en la informacion disponible; no hay cifras de los modelos comparados en esas filas. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 2,22 TB, el MXFP8 1,17 TB y el MXFP4 626 GB; la inferencia requiere agregar memoria para KV cache, especialmente con contexto de hasta 1 millon de tokens.
- GPU recomendadas: no se especifican en la model card; por tamano, el despliegue en BF16 exige multiples nodos con GPUs de centro de datos (A100/H100/H200 o equivalentes) y el MXFP4 es la opcion mas viable para reducir el numero de GPUs.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; requiere despliegue multi-GPU o multi-nodo.
- Opciones de despliegue: SGLang, vLLM y Hugging Face Transformers (BF16 para inferencia y ajuste fino); disponibilidad gestionada en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada, con precio pendiente de anuncio. No hay cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B (MoE) | 55 B | 1 M | Amazon Ergo Open Weight License | Pesos abiertos (BF16, MXFP8, MXFP4) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye a Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra como modelos de referencia en sus benchmarks, pero no aporta sus especificaciones tecnicas (parametros, contexto, licencia), por lo que la comparativa completa figura como no disponible.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; en tareas de codigo y agenticas conviene validar las salidas antes de aplicarlas en produccion.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que pueden existir restricciones no reflejadas en esta ficha.
- Coste de infraestructura: el checkpoint BF16 de 2,22 TB y el contexto de 1 millon de tokens implican requisitos de memoria y almacenamiento muy elevados para despliegue propio.
- Benchmarks internos: FMR-Bench es un benchmark propio de Amazon, por lo que sus resultados no son directamente comparables con evaluaciones externas.
- Tool calling: no se confirma explicitamente en la informacion disponible, lo que debe verificarse antes de disenar agentes que dependan de function calling.
- Seguridad: la evaluacion de seguridad se remite a un informe aun no publicado, por lo que no hay resultados publicos que consultar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegalausanne/Ergo-bf16
- Checkpoint BF16 oficial: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
