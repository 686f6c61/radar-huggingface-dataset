# sibjac/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo apunta a tareas complejas y de larga duracion manteniendo un equilibrio entre velocidad y coste computacional. Su ventana de contexto alcanza el millon de tokens (1.048.576), lo que lo posiciona para gestionar repositorios de codigo completos o sesiones agenticas extensas sin truncamiento.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La version aqui catalogada (sibjac/Ergo) es una cuantizacion de 8 bits en formato mxfp4 derivada del checkpoint BF16 oficial (Amazon-FMR/Ergo-bf16).

Su relevancia actual radica en que compite directamente con modelos frontera de pesos abiertos en benchmarks de codigo y agentes, con una licencia propia de Amazon (amazon-ergo-open-weight-license) que conviene revisar antes de cualquier uso comercial. El soporte nativo de tool calling, razonamiento multi-paso y contexto ultralargo lo orientan a pipelines de CI/CD, automatizacion de revisiones de codigo y agentes autonomos de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16; esta ficha: 8-bit mxfp4 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers); repos oficiales en MXFP4, MXFP8 y BF16 |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que implica que solo una fraccion del modelo se computa en cada paso de inferencia. Esta relacion de activacion (aproximadamente el 5 % de los parametros) es la que permite alcanzar velocidades superiores a 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que llega a 2.200 tokens por segundo en vista previa limitada. La ventana de contexto de 1M tokens sugiere el uso de mecanismos de atencion eficiente, aunque la model card no detalla la implementacion concreta de atencion ni la composicion exacta del dataset de entrenamiento.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la mezcla de datos ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas. Amazon indica que el modelo fue evaluado bajo su Frontier Model Safety Framework, con un informe de seguridad pendiente de publicacion. La model card recomienda parametros de muestreo de temperatura 1.0 y top_p 0.99, con un maximo de 131.072 tokens generados por respuesta.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo y mantenimiento de repositorios.
- Flujos agenticos de larga duracion: tareas multi-paso con contexto de hasta 1M tokens.
- Tool calling / function calling, orientado a integracion con entornos de ejecucion y APIs.
- Razonamiento multi-paso y planificacion para agentes autonomos.
- Capacidades de terminal y entornos de linea de comandos (evaluado en Terminal-Bench 4.0).
- Modo de alta velocidad (Turbo) en Bedrock para cargas sensibles a latencia.
- Idiomas: unicamente ingles segun la model card.

## Casos de uso

- Agentes autonomos de ingenieria de software: Ergo puede mantener el estado de una tarea de refactorizacion o correccion de bugs a lo largo de miles de turnos gracias a su contexto de 1M tokens, lo que permite cargar el repositorio completo y el historial de decisiones en la ventana.
- Revision de codigo automatizada en CI/CD: integrado via tool calling, el modelo puede analizar diffs, ejecutar comprobaciones y proponer parches dentro de un pipeline, con la ventaja de su rendimiento en benchmarks de calidad de codigo.
- Automatizacion de tareas de terminal: con su rendimiento en Terminal-Bench 4.0 (46,2 %), es adecuado para agentes que operan shells, instalan dependencias y depuran entornos.
- Asistente de desarrollo en IDE: despliegue en Bedrock o en infraestructura propia con vLLM/SGLang para autocompletado y explicacion de codigo con baja latencia (mas de 400 tokens/s).
- Migraciones de codigo a gran escala: la ventana de 1M tokens permite procesar modulos enteros o arboles de dependencias sin fragmentacion, reduciendo errores de coherencia entre ficheros.
- Generacion de tests y documentacion tecnica: el modelo puede producir suites de pruebas y documentacion a partir del codigo fuente y de especificaciones largas, apoyandose en su capacidad de razonamiento multi-paso.
- Investigacion en agentes: como modelo de pesos abiertos con soporte en SGLang y vLLM, sirve de base para experimentos de planificacion y uso de herramientas en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se aportan para Ergo en la informacion disponible; el resto de la tabla comparativa procede de la model card y se limita a los benchmarks FMR-Bench. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco; el MXFP8, 1,17 TB; el BF16, 2,22 TB. La inferencia requiere memoria agregada equivalente al checkpoint mas overhead, por lo que no cabe en una sola GPU convencional.
- GPU recomendadas: para MXFP4 se necesitan multiples aceleradores de alta memoria (varias A100/H100 de 80 GB o equivalentes); el BF16 exige un cluster mayor. No se especifican configuraciones minimas exactas en la informacion disponible.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, 24 GB) ni en configuraciones multi-GPU domesticas razonables dado el tamano del checkpoint.
- Despliegue: soporte oficial en SGLang y vLLM desde el lanzamiento; Transformers con el checkpoint BF16 para inferencia o fine-tuning. Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo hasta 2.200 tokens/s en vista previa limitada. No se publican cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | FMR-Bench AI SWE 65,4 | amazon-ergo-open-weight-license | Bedrock, HF (MXFP4/8, BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | FMR-Bench AI SWE 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | FMR-Bench AI SWE 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | FMR-Bench AI SWE 39,4 | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de parametros, contexto ni licencias de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo sin verificacion ejecutable.
- La licencia amazon-ergo-open-weight-license es distinta de las licencias open source habituales; es obligatorio revisar sus terminos antes de uso comercial.
- No se detalla la composicion del dataset ni los sesgos conocidos; el informe de seguridad de Amazon esta pendiente de publicacion.
- El checkpoint de esta ficha es una cuantizacion de 8 bits (mxfp4) derivada de BF16; puede presentar diferencias de calidad frente al modelo original.
- El despliegue requiere infraestructura multi-GPU de gran memoria; no es viable en hardware consumer.
- El modo Turbo esta en vista previa limitada y su precio no se ha anunciado.
- Los benchmarks FMR-Bench son internos de Amazon y no son directamente comparables con evaluaciones externas.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/sibjac/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- X de Amazon FMR: https://x.com/AmazonFMR
