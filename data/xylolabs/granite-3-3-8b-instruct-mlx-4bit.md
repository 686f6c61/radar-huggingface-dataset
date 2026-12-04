# Xylolabs/granite-3.3-8b-instruct-MLX-4bit

## Resumen

Granite-3.3-8b-instruct-MLX-4bit es una cuantizacion de 4 bits del modelo ibm-granite/granite-3.3-8b-instruct de IBM, realizada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 8.170.864.640 parametros (8,17 mil millones) orientado a generacion de texto conversacional, con licencia Apache 2.0. Esta version cuantizada reduce el peso del repositorio a 6,0 GB, lo que permite ejecutar el modelo en equipos Apple con 16 GB de memoria unificada.

La relevancia de esta ficha radica en que se trata de una cuantizacion mixta con calibracion OBS (Optimal Brain Surgeon) basada en Hessian, que combina capas de 4, 6 y 8 bits con grupo afin de tamano 64, manteniendo normas, escalas y sesgos en BF16. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegar el modelo.

El contexto de la model card indica soporte de hasta 32K tokens en todas las configuraciones de hardware listadas, desde un MacBook Air de 16 GB hasta un Mac Studio Ultra de 256 GB. El modelo esta pensado para desarrolladores que quieren inferencia local en Mac sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.3-8b-instruct) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | MLX 4-bit mixto (4/6/8 bits, afin g=64, normas/escalas/sesgos en BF16); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 3.3, con 8,17 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron fases de RLHF o DPO; esa informacion corresponde al modelo original de IBM y no se reproduce aqui. La innovacion tecnica de esta version es el proceso de cuantizacion: se aplica calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana, con asignacion mixta de precision (4, 6 y 8 bits) por capa y grupo afin de tamano 64, manteniendo normas, escalas y sesgos en BF16.

El autor reporta la calidad de la cuantizacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16. En WikiText-2, la version 4-bit OBS alcanza una KL media de 0,123253 y un acuerdo top-1 del 88,51%; en texto held-out, KL de 0,025130 y acuerdo top-1 del 92,05%. La variante 8-bit del mismo autor mejora estos valores (KL 0,034347 y top-1 96,23% en WikiText-2; KL 0,001271 y top-1 98,14% en held-out) a costa de un tamano de 8,68 GB frente a 5,99 GB.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct de IBM.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline text-generation).
- Generacion de codigo y tareas de matematicas, segun las capacidades del modelo base Granite 3.3.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible de esta cuantizacion; debe verificarse contra la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado en el repositorio).
- Inferencia local en Apple Silicon mediante la libreria MLX, con contexto de hasta 32K tokens.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en un MacBook Air o Mac mini de 16 GB, sin conexion a internet ni coste por token.
- Prototipado de aplicaciones de chat en Apple Silicon: con `mlx_lm.generate` se puede integrar el modelo en scripts y herramientas de desarrollo para validar prompts y flujos conversacionales antes de pasar a produccion.
- Generacion de codigo en el editor: al ejecutarse localmente, permite autocompletado y explicacion de fragmentos de codigo sin enviar el codigo del usuario a servicios externos, lo que reduce el riesgo de fuga de propiedad intelectual.
- Procesamiento de documentos largos: el contexto de 32K tokens permite resumir o extraer informacion de informes, contratos o articulos que no caben en modelos con ventanas de 4K u 8K.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten al investigador medir la perdida de calidad de la cuantizacion 4-bit frente a 8-bit y BF16 en sus propios conjuntos de validacion.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, encaja en escenarios donde los datos no pueden salir del dispositivo, como sanidad o asesoria legal.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion mixta OBS en la calidad de un modelo de 8B en hardware de consumo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, normas/escalas/sesgos BF16) | 8,68 GB | 0,034347 | 96,23% | 0,001271 | 98,14% |
| MLX 4-bit OBS (mixto 4/6/8 bits, afin g=64, BF16) | 5,99 GB | 0,123253 | 88,51% | 0,025130 | 92,05% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 6,0 GB; la model card indica que la variante 4-bit cabe en equipos con 16 GB de memoria unificada.
- Equipos Apple compatibles segun la model card: MacBook Air y Mac mini de 16 GB; MacBook Pro y Mac mini de 24 GB, 36 GB y 48 GB; MacBook Pro y Mac Studio de 64 GB; Mac Studio de 128 GB; Mac Studio Ultra de 256 GB. En todos ellos el contexto indicado es de 32K tokens.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta disenado para Apple Silicon; no se documenta soporte en CUDA.
- Despliegue: libreria MLX (`mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-MLX-4bit | 8,17B | 32K | MLX safetensors (4-bit mixto) | Apache 2.0 | Hugging Face |
| Xylolabs/granite-3.3-8b-instruct-MLX-8bit | 8,17B | 32K | MLX safetensors (8-bit) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-instruct | 8,17B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de tamano o tarea similar.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: acuerdo top-1 del 88,51% en WikiText-2 y del 92,05% en held-out frente a BF16, con KL de 0,123253 y 0,025130 respectivamente. Para tareas sensibles a la fidelidad token a token, la variante 8-bit es mas adecuada.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios especificos; deben evaluarse antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se han publicado tasas de alucinacion en la informacion disponible.
- Idiomas soportados no informados: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA o AMD sin conversion.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y los terminos del modelo base de IBM para confirmar obligaciones de atribucion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
