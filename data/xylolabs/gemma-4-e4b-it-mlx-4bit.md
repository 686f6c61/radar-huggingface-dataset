# Xylolabs/gemma-4-E4B-it-MLX-4bit

## Resumen

Gemma-4-E4B-it-MLX-4bit es una cuantizacion a 4 bits del modelo multimodal google/gemma-4-E4B-it, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un modelo instruido de Google capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y generar respuestas conversacionales. Esta version reduce el peso de los pesos originales a 5,28 GB, lo que permite ejecutar un modelo de 7.463 millones de parametros totales en equipos con memoria unificada de Apple.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal instruido en hardware de consumo de Apple mediante la libreria mlx-lm, sin necesidad de GPU dedicadas. El autor publica ademas una version de 8 bits y datos de divergencia KL frente a la referencia BF16, lo que permite evaluar la perdida de fidelidad introducida por la cuantizacion.

La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks estandar) es limitada en la model card proporcionada; los datos tecnicos concretos que se detallan a continuacion proceden de los metadatos de Hugging Face y de la propia model card del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), segun pipeline del modelo base; detalles internos no disponibles |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta version); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un modelo instruido de Google con capacidad multimodal (entrada de imagen y texto). La model card de esta cuantizacion no detalla la arquitectura interna del modelo base (tipo de atencion, composicion de capas, uso de MoE u otras innovaciones), por lo que esos datos se consideran no disponibles en la informacion proporcionada. El pipeline declarado es image-text-to-text y la etiqueta gemma4 confirma la familia a la que pertenece.

El proceso de cuantizacion lo realiza Xylolabs, que publica pesos en formato MLX a 4 bits junto con una referencia BF16 para medir la fidelidad. La model card reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out), lo que constituye la innovacion tecnica documentada de esta publicacion: una evaluacion cuantitativa de la perdida por cuantizacion en lugar de una simple conversion de pesos. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en modo instruido (variante -it).
- Procesamiento de entradas imagen-texto y generacion de respuestas a partir de imagenes, segun el pipeline image-text-to-text declarado.
- Ejecucion local en Apple Silicon mediante mlx-lm, con comandos de generacion y chat.
- Capacidad de contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: mediante `mlx_lm.chat` se puede mantener una conversacion multi-turno con el modelo en un equipo Apple Silicon, aprovechando la ventana de 32K tokens para contexto acumulado.
- Analisis de imagenes en local: al ser un modelo image-text-to-text, permite describir, resumir o responder preguntas sobre imagenes sin enviar datos a servicios en la nube, util para entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones multimodales: la instalacion con `pip install mlx-lm` y la carga directa del repositorio facilitan iterar sobre prompts y flujos de imagen-texto en un portatil Apple.
- Generacion de texto asistida en estaciones de trabajo Apple: el tamano de 5,28 GB permite mantener el modelo cargado en memoria unificada junto con otras herramientas de desarrollo.
- Evaluacion de cuantizacion: los datos de KL y top-1 publicados permiten usar esta version como referencia para comparar estrategias de cuantizacion en proyectos de investigacion sobre eficiencia de modelos.
- Despliegue en entornos sin GPU dedicada: equipos Apple con memoria unificada de 128 GB o superior pueden ejecutar el modelo sin infraestructura de GPU, segun la tabla de hardware de la model card.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion tal como figuran en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,28 GB | 0,037543 | 92,06% | 0,021029 | 94,96% | 0,031886 | 93,65% |
| Xylolabs MLX 8-bit | 7,930152714 GB | 0,006640 | 96,75% | 0,002836 | 98,28% | 0,004860 | 97,49% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,3 GB de pesos en 4 bits; la memoria total necesaria sera superior al incluir cache KV y overhead de ejecucion, especialmente con contexto de 32K.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada para esta version de 4 bits con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX para Apple Silicon; no se documenta soporte en la informacion disponible.
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA/AMD; en Apple Silicon, si, segun la tabla de hardware del autor.
- Opciones de despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-4bit | 7.463 M totales | 32K | 4-bit | apache-2.0 | MLX safetensors |
| Xylolabs/gemma-4-E4B-it-MLX-8bit | 7.463 M totales (mismo base) | 32K | 8-bit | apache-2.0 | MLX safetensors |
| google/gemma-4-E4B-it (base) | 7.463 M totales | no disponible | BF16 (referencia) | apache-2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible. No se dispone de datos de rendimiento en tareas estandar para comparar con modelos de otras familias, por lo que esa comparacion se considera no disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: frente a la referencia BF16, el acuerdo top-1 cae al 92,06% en WikiText-2 y al 93,65% en el conjunto held-out, con divergencias KL de 0,037543 y 0,031886 respectivamente. Para tareas sensibles a la precision puede ser preferible la variante de 8 bits.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos.
- Limitaciones de contexto o idioma: el contexto documentado es de 32K tokens; los idiomas soportados no estan disponibles.
- Restricciones de licencia: la model card indica que se aplica la misma licencia que google/gemma-4-E4B-it, con cambios listados en el fichero NOTICE. Aunque los metadatos declaran apache-2.0, conviene revisar la licencia del modelo base antes de uso comercial.
- Dependencia de plataforma: los pesos estan en formato MLX y requieren Apple Silicon y la libreria mlx-lm; no son directamente utilizables en ecosistemas CUDA sin conversion.
- Madurez: el repositorio tiene pocas descargas (97) y cero likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
