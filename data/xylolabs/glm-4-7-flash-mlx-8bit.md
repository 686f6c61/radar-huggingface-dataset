# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen

GLM-4.7-Flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo base es un transformer de tipo MoE (tag de arquitectura `glm4_moe_lite`) orientado a generacion de texto y uso conversacional, y esta version cuantizada ocupa 31.82 GB en el repositorio.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en Mac equipados con memoria unificada de 48 GB o superior, con una perdida de fidelidad medida frente a la referencia en BF16: una divergencia KL media de 0.030652 y un acuerdo top-1 del 93.69 % en WikiText-2. Xylolabs publica tambien una variante de 4 bits (18.38 GB) con mayor compresion y menor fidelidad.

La cuantizacion se presenta como una alternativa practica para desarrolladores que trabajan en macOS y necesitan inferencia local de un modelo Flash de la familia GLM, con licencia MIT tanto en el modelo base como en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`) |
| Parametros totales | no disponible (el recuento del hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afina (grupo g=64, normas, escalas y sesgos en BF16); existe variante de 4 bits OBS |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, zai-org/GLM-4.7-Flash, emplea una arquitectura de mezcla de expertos identificada en el hub como `glm4_moe_lite`. La model card de esta cuantizacion no detalla el numero de capas, la dimension de los expertos, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se recogen en la informacion disponible.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: cuantizacion afina de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. Frente a la referencia en BF16, la model card reporta una divergencia KL media de 0.030652 y un acuerdo top-1 del 93.69 % en WikiText-2, y de 0.051276 y 94.25 % respectivamente en prosa reservada. La variante de 4 bits OBS alcanza 0.058462 y 91.48 % en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Capacidad de razonamiento y resolucion de tareas de lenguaje, heredada del modelo base GLM-4.7-Flash.
- Ejecucion local en Apple Silicon mediante MLX (comando `mlx_lm.generate`).
- Compatibilidad con el ecosistema ml-explore/mlx-lm para carga de pesos safetensors cuantizados.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con 48 GB o mas de memoria unificada: el modelo cabe con 32K de contexto segun la tabla de hardware de la model card, lo que permite ejecutar un MoE de gran tamano sin GPU dedicada en un MacBook Pro o Mac mini.
- Prototipado de aplicaciones conversacionales en macOS: la libreria mlx-lm ofrece una API de generacion directa, adecuada para validar prompts y flujos de chat antes de trasladarlos a entornos de produccion.
- Asistente de escritura offline con privacidad: al ejecutarse en local, los textos no salen del equipo, lo que resulta util para procesar documentos sensibles con una ventana de 32K.
- Generacion de resumenes y extraccion de informacion en documentos largos: la ventana de 32K permite procesar informes extensos en una sola pasada si la memoria disponible es suficiente.
- Evaluacion comparativa de cuantizaciones: la model card proporciona metricas KL y top-1 frente a BF16, lo que permite medir el coste de fidelidad de 8 bits frente a 4 bits antes de elegir una variante.
- Integracion en pipelines de datos en equipos con Mac: el formato MLX permitiria generar o anotar texto en lotes locales sin depender de servicios en la nube.
- Uso educativo e investigacion sobre cuantizacion: el repositorio y las graficas de fidelidad sirven para estudiar tecnicas de cuantizacion afina en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (afina, g=64) | 31.82 GB | 0.030652 | 93.69 % | 0.051276 | 94.25 % |
| MLX 4 bits (OBS) | 18.38 GB | 0.058462 | 91.48 % | 0.062533 | 92.36 % |

## Requisitos de hardware

- Memoria unificada: 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), segun la tabla de la model card, todos con 32K de contexto.
- El repositorio ocupa 31.82 GB en disco.
- No cabe en Mac con memoria unificada inferior a 48 GB segun los datos publicados; para esos equipos la model card referencia la variante de 4 bits de 18.38 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX esta orientado a Apple Silicon.
- Despliegue: `mlx_lm` (ml-explore/mlx-lm) mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Fidelidad frente a BF16 |
|---|---|---:|---:|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-8bit | 8 bits MLX | 31.82 GB | 32K | MIT | KL 0.030652 en WikiText-2 |
| Xylolabs/GLM-4.7-Flash-MLX-4bit | 4 bits OBS MLX | 18.38 GB | no disponible | MIT | KL 0.058462 en WikiText-2 |
| zai-org/GLM-4.7-Flash | BF16 | no disponible | no disponible | MIT | referencia |

El mismo autor indica que el repositorio se publica emparejado con la variante de 4 bits; no se dispone de informacion de otras cuantizaciones MLX de terceros para comparar.

## Limitaciones y advertencias

- Al ser una cuantizacion de 8 bits, introduce una perdida acotada pero medible frente a BF16 (KL 0.030652 en WikiText-2).
- Las metricas de fidelidad se limitan a WikiText-2 y prosa reservada; no hay datos de rendimiento en tareas de codigo, matematicas o tool calling.
- El recuento de parametros no esta verificado y no debe inferirse de los tags.
- Idiomas soportados no disponibles; no se garantiza un comportamiento equivalente en castellano.
- Restricciones de licencia: licencia MIT segun el hub y la model card; deben cumplirse tambien las condiciones de la licencia del modelo base.
- El formato MLX y la libreria mlx-lm restringen el despliegue a Apple Silicon; no es directamente compatible con ecosistemas CUDA.
- La ventana de contexto de 32K depende de la memoria unificada disponible; con 48 GB el margen es reducido frente a los 31.82 GB de pesos.
- Riesgo de alucinacion y sesgos: no disponibles en la documentacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 4 bits: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
