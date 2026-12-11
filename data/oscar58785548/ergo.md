# oscar58785548/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos orientado a ingenieria de software y flujos de trabajo agenticos, desarrollado por Amazon (FMR, Frontier Model Research). Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos, disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y economico contenido. Su ventana de contexto alcanza el millon de tokens (1.048.576), lo que lo situa en la categoria de modelos de contexto ultralargo.

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM desde el primer dia. Su propuesta de valor se centra en el rendimiento en benchmarks de ingenieria de software (74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0) combinado con una velocidad de generacion superior a 400 tokens por segundo en Bedrock.

La ficha que sigue corresponde a la copia cuantizada en MXFP4 publicada por el usuario oscar58785548, derivada del checkpoint oficial `Amazon-FMR/Ergo-bf16`. Es relevante ahora porque representa una de las primeras incursiones de Amazon en el espacio de modelos frontera de pesos abiertos para codigo y agentes, con una licencia propia de pesos abiertos que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, segun tags del modelo |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (este repo), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales de los que 55.000 millones se activan por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La informacion disponible no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento; la model card solo indica que esta orientado a ingenieria de software y flujos agenticos, y que fue evaluado bajo el Frontier Model Safety Framework de Amazon. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones concretas de atencion o decodificacion especulativa.

Lo que si se documenta es el regimen de inferencia recomendado: temperatura 1.0, top_p 0.99 y hasta 131.072 tokens de generacion (128K) sobre una ventana de contexto de 1M. El modelo se publica en tres precisiones con tamanos de descarga de 626 GB (MXFP4), 1,17 TB (MXFP8) y 2,22 TB (BF16), lo que confirma que el checkpoint BF16 es el recomendado para entrenamiento o ajuste fino con Transformers.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y resolucion de tareas de ingenieria de software de larga duracion (agentes de codigo, refactorizacion, depuracion).
- Ejecucion de tareas agenticas de horizonte ultralargo, segun el benchmark interno Ultra Long Horizon.
- Capacidad de contexto de 1M tokens para manejar repositorios completos o trazas extensas.
- Orientacion a calidad de codigo y tareas de terminal (Terminal-Bench).
- Disponibilidad de modo turbo en Bedrock (2.200 tokens/s en vista previa limitada).
- No se documenta en la informacion disponible soporte explicito de tool calling, vision, audio ni etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion y desarrollo de codigo de multiples pasos gracias a sus 55.000 millones de parametros activos y su contexto de 1M tokens, lo que permite cargar repositorios completos y trazas de ejecucion en una sola ventana.
- Revision y refactorizacion de bases de codigo grandes: con 1M tokens de contexto se pueden analizar modulos extensos y dependencias cruzadas sin fragmentar el codigo en trozos que pierdan coherencia.
- Automatizacion de tareas de terminal y CI/CD: su rendimiento en Terminal-Bench 4.0 (46,2%) lo hace adecuado para agentes que operan shells, ejecutan comandos y validan resultados en pipelines.
- Asistencia conversacional tecnica de largo aliento: sesiones multi-turno con historial extenso, utiles en soporte a desarrolladores o tutoria de codigo.
- Procesamiento de documentacion tecnica y especificaciones extensas: la ventana de 1M tokens permite resumir y consultar manuales, RFCs o especificaciones completas en una sola pasada.
- Despliegue en produccion con coste controlado: al ser MoE con 55B activos y estar disponible en MXFP4, se puede servir en infraestructura propia con SGLang o vLLM, o en Bedrock a 1 USD por millon de tokens de entrada y 3 USD por millon de salida.
- Migracion y modernizacion de codigo legacy: tareas de transformacion de codigo a gran escala que requieren mantener contexto de todo el proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se ofrecen para Ergo en la informacion disponible; no se aportan cifras comparativas de los modelos rivales en esos benchmarks. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, por lo que se requiere un nodo multi-GPU con al menos ~640 GB de memoria agregada solo para pesos; MXFP8 necesita ~1,17 TB y BF16 ~2,22 TB.
- GPU recomendadas: nodos con multiples H100 (80 GB) o A100 (80 GB); por ejemplo, 8x H100 80 GB (640 GB) es el minimo practico para MXFP4, y se necesitan 16x H100 para MXFP8 y ~28-32x H100 para BF16.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU; el modelo esta fuera del alcance de hardware consumer.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Transformers para inferencia y ajuste fino con el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo turbo a 2.200 tokens/s en vista previa limitada. No se documenta throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B | 55 B | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | no disponible | 51,3 | no disponible | no disponible |

La informacion disponible solo aporta cifras comparativas en FMR-Bench AI SWE y Ultra Long Horizon; para el resto de parametros de los modelos alternativos no hay datos publicados en la fuente consultada. Ergo lidera ambos benchmarks internos frente a los modelos listados.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede producir APIs o funciones inexistentes.
- La licencia `amazon-ergo-open-weight-license` es una licencia propia de pesos abiertos; es imprescindible revisar sus terminos antes de uso comercial, ya que no es una licencia OSI estandar.
- El modelo ha sido evaluado bajo el Frontier Model Safety Framework de Amazon, pero el informe de seguridad esta pendiente de publicacion; no se detallan sesgos conocidos.
- El tamano del checkpoint (626 GB en MXFP4) limita el despliegue a infraestructura de datacenter multi-GPU; no es viable en entornos de consumo.
- No se documentan en la informacion disponible capacidades de tool calling, vision ni modo de razonamiento explicito, lo que puede limitar su integracion en frameworks agenticos que dependan de function calling estructurado.
- El repositorio es una copia de terceros (oscar58785548) con 0 descargas y 0 likes; para produccion conviene usar los repositorios oficiales de Amazon-FMR.
- La fecha de creacion indicada (2026-12-11) y la naturaleza de la model card sugieren verificar la procedencia y autenticidad de esta copia concreta antes de confiar en ella.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/oscar58785548/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cuenta de X: https://x.com/AmazonFMR
