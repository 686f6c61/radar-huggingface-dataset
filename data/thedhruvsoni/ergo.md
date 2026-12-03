# thedhruvsoni/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon, presentado como un modelo de pesos abiertos orientado a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo una alta eficiencia de coste y velocidad. Su ventana de contexto alcanza el millon de tokens, lo que lo situa en la categoria de modelos de contexto extendido para agentes que operan sobre repositorios completos.

La relevancia del modelo reside en su enfoque especifico hacia el codigo y la automatizacion de tareas de ingenieria: la model card reporta resultados destacados en benchmarks de SWE (74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0) y una velocidad superior a 400 tokens de salida por segundo en Amazon Bedrock. La version publicada bajo el identificador `thedhruvsoni/Ergo` es una cuantizacion en MXFP4 de 8 bits del modelo base `Amazon-FMR/Ergo-bf16`, con un tamano de repositorio de 626,1 GB.

El modelo se distribuye bajo la licencia propietaria amazon-ergo-open-weight-license y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Esta ficha describe la variante cuantizada alojada por el usuario thedhruvsoni, cuyos datos tecnicos proceden del modelo base de Amazon y de la informacion publicada en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (8 bits, esta variante), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que implica un ratio de activacion de aproximadamente el 5% y permite un coste de inferencia muy inferior al de un modelo denso de su mismo tamano. La model card no detalla el numero de expertos, la configuracion de atencion ni la composicion del dataset de entrenamiento; unicamente se indica que esta orientado a ingenieria de software y tareas agenticas, y que fue evaluado bajo el Frontier Model Safety Framework de Amazon. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento.

La innovacion principal documentada es la combinacion de un contexto de un millon de tokens con un regimen de inferencia de alta velocidad: mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada. El modelo esta soportado desde el primer dia por SGLang y vLLM, lo que facilita su despliegue en infraestructura propia. La variante aqui descrita es una cuantizacion MXFP4 de 8 bits del modelo base BF16, lo que reduce el tamano de descarga de 2,22 TB a 626 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo sobre bases de codigo extensas.
- Razonamiento agentico de multiples pasos y tareas de horizonte largo (benchmark Ultra Long Horizon).
- Uso de contexto de hasta un millon de tokens, adecuado para repositorios completos o sesiones de agente prolongadas.
- Capacidad de terminal y ejecucion de comandos (Terminal-Bench 4.0).
- Calidad de codigo evaluada mediante rubrica (Code Quality).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.

## Casos de uso

- Reparacion automatizada de errores en repositorios: el modelo puede recibir un repositorio completo dentro de su ventana de un millon de tokens y localizar, parchear y verificar correcciones, apoyandose en su rendimiento del 74,2% en DeepSWE.
- Agentes de ingenieria de larga duracion: tareas que requieren decenas de pasos de planificacion, edicion y ejecucion de comandos en terminal, donde el benchmark Ultra Long Horizon (20,5% pass@1) mide su capacidad de mantener el rumbo.
- Asistencia en terminal y automatizacion de operaciones: integracion en entornos de shell para diagnosticar fallos, ejecutar pruebas y proponer cambios, gracias a su resultado del 46,2% en Terminal-Bench 4.0.
- Revision de codigo y control de calidad: evaluacion de parches y generacion de codigo con criterios de calidad medibles, respaldada por la puntuacion de 32,1 en Code Quality.
- Despliegue en pipelines de CI/CD: la velocidad de mas de 400 tokens por segundo en Bedrock y el soporte de vLLM y SGLang permiten incorporar el modelo a flujos automatizados de generacion y verificacion de codigo.
- Migracion y refactorizacion de bases de codigo grandes: el contexto de un millon de tokens permite analizar modulos completos y proponer refactorizaciones coherentes entre ficheros.
- Atencion al cliente tecnica en ingles: conversaciones multi-turno con contexto largo para soporte de producto, limitado al idioma ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye resultados de benchmarks generales como MMLU, HumanEval o GSM8K. Los datos de velocidad indican mas de 400 tokens de salida por segundo en Amazon Bedrock y 2.200 en modo Turbo (vista previa limitada).

## Requisitos de hardware

- VRAM estimada: la variante MXFP4 ocupa 626 GB de pesos, por lo que la inferencia requiere al menos unos 700 GB de memoria agregada; la variante MXFP8 ronda 1,17 TB y la BF16, 2,22 TB.
- GPU recomendadas: nodos multi-GPU de clase H100 o H200 con 80 GB por tarjeta (8 o mas unidades para MXFP4); no es viable en una sola GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090, 24 GB, queda muy lejos del minimo).
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Amazon Bedrock como servicio gestionado. No se documenta soporte de llama.cpp u Ollama para esta variante.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; 2.200 en modo Turbo. No se publican cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1.000.000 | DeepSWE 74,2; AI SWE 65,4 | amazon-ergo-open-weight-license | Hugging Face, Bedrock, vLLM, SGLang |
| Kimi K3.1 Pro | no disponible | no disponible | AI SWE 58,6; Ultra Long Horizon 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | AI SWE 44,3; Ultra Long Horizon 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | AI SWE 39,4; Ultra Long Horizon 7,5 | no disponible | no disponible |

Los datos de los modelos comparados provienen exclusivamente de la tabla de la model card; no se dispone de sus especificaciones tecnicas ni de sus licencias en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia: la amazon-ergo-open-weight-license es una licencia propietaria; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad factual; en tareas de codigo y agenticas el riesgo de parches incorrectos o comandos erroneos exige verificacion humana.
- Benchmarks: parte de los resultados (FMR-Bench) son internos de Amazon y no son reproducibles de forma independiente.
- Hardware: el modelo no es desplegable en hardware de consumo; requiere infraestructura multi-GPU de gama alta o el servicio gestionado Bedrock.
- Cuantizacion: esta variante MXFP4 puede presentar degradacion respecto al modelo BF16 original; no se publican comparativas de calidad entre precisiones.
- Seguridad: la evaluacion se realizo bajo el Frontier Model Safety Framework de Amazon, pero el informe de seguridad esta anunciado como pendiente de publicacion.
- Contexto extendido: no se documenta el rendimiento efectivo en el limite de un millon de tokens ni posibles degradaciones en ventanas muy largas.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/thedhruvsoni/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Variante MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Documentacion en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
