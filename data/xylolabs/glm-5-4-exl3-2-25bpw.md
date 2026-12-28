# Xylolabs/GLM-5.4-EXL3-2.25bpw

## Resumen

GLM-5.4-EXL3-2.25bpw es una cuantizacion EXL3 de 2,25 bits por peso (bpw) de GLM-5.4, el modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer y publicado por Xylolabs. El modelo ocupa 212,7 GB en disco (repo del Hub de 212,8 GB) partiendo de los pesos BF16 del modelo base zai-org/GLM-5.4-BF16, que tiene 106.323.639.298 parametros en el Hub y esta clasificado como MoE con arquitectura de tipo looped-model.

El objetivo de esta publicacion es hacer utilizable un modelo de escala de 106.000 millones de parametros en dos GPU de clase H200 con un formato de cuantizacion agresivo (2,25 bpw) pero calibrado: segun el autor, su divergencia KL es entre un 18% y un 29% inferior a la de otro fichero publico de 2,25 bpw en los cuatro textos de prueba. Es relevante porque demuestra que los modelos MoE con arquitectura loop pueden servirse en entornos de dos aceleradores con una perdida de fidelidad acotada, y porque la ampliacion de exllamav3 que acompaña a la release es necesaria: el ExLlamaV3 publicado todavia no carga GLM-5.4.

Solo genera texto (version text-only) y se distribuye bajo la GLM-5.4 License, con soporte de idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (GLM Loop, MoE) |
| Parametros totales | 106.323.639.298 (segun metadatos del Hub; el autor declara un nivel comparable a modelos de 2T-3T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-seq-len 32768 |
| Tipos de cuantizacion | EXL3 a 2,25 bpw (unica incluida en este repo) |
| Idiomas soportados | en, zh |
| Licencia | other / glm-5.4 (GLM-5.4 License, igual que el modelo original) |
| Formato de pesos | safetensors (EXL3), requiere la libreria exllamav3 con el branch glm-5.4 |
| Tamano del repositorio | 212,8 GB (212,7 GB segun el autor) |
| Libreria recomendada | exllamav3 + TabbyAPI |
| Tipo de modulo | text-generation (solo texto) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es el primer modelo insignia de Z.ai sobre la arquitectura Loop Transformer, con el repositorio de la familia identificado como glm_loop y las etiquetas moe y looped-model. El informe tecnico asociado es el arXiv 2602.15763 ("GLM-5: from Vibe Coding to Agentic Engineering"), que cubre la familia GLM-5; no se detallan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que esa informacion no aparece en la model card. La model card si indica que esta cuantizacion contiene solo pesos de texto y que existe un modo de razonamiento configurable.

Esta publicacion concreta no es un reentrenamiento: es una cuantizacion de los pesos BF16 del modelo base realizada por Xylolabs con su pipeline de cuantizacion (el repositorio asociado se llama tensix-bfp-gptq) y exportada al formato EXL3 para ExLlamaV3 y TabbyAPI. El autor reporta que, a 212,7 GB, su divergencia KL frente a BF16 es un 18-29% inferior a la de otro fichero publico de 2,25 bpw (213,3 GB) en los cuatro textos de prueba. El despliegue necesita el branch glm-5.4 de exllamav3 (commit 497da54f), porque la version publicada de ExLlamaV3 todavia no soporta GLM-5.4, y una version concreta de TabbyAPI (commit e0a192d8).

## Capacidades

- Generacion de texto conversacional y de codigo, con el enfoque de "Generalized Coding" que Z.ai atribuye a la familia GLM-5.
- Razonamiento por fases: la model card menciona un modo de pensamiento con etiquetas think y permite reducir la extension del razonamiento mediante `chat_template_kwargs` con `reasoning_effort: low`.
- Soporte de agentes y tareas de multiples pasos: la guia de inicio rapido esta planteada explicitamente para que un agente de programacion levante el modelo en TabbyAPI.
- Servidor con API compatible con OpenAI en el puerto 5000 (via TabbyAPI), con clave de API impresa al arrancar.
- Multilingue limitado a ingles y chino.
- Capacidades multimodales: no disponibles; esta es una version solo texto.
- Tool calling y function calling: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Agentes de programacion en local: un agente puede levantar el modelo mediante la receta de TabbyAPI incluida y usarlo como backend compatible con OpenAI para tareas de edicion de codigo, con 32K de contexto configurados y un modo de razonamiento reducido cuando la latencia importa.
- Asistencia de codigo en entornos con requisitos de soberania del dato: al servirse en GPU propias con API local, evita enviar repositorios privados a servicios externos; la cuantizacion a 2,25 bpw reduce el coste de VRAM frente al BF16.
- Evaluacion de la fidelidad de cuantizaciones en MoE: el repo publica KL y coincidencia top-1 frente a BF16 en cuatro textos, por lo que es un punto de comparacion util para equipos que calibran formatos de 2 bits equivalentes (IQ2_S GGUF, entre ellos).
- Generacion conversational en ingles y chino: el modelo declara soporte para ambos idiomas, lo que permite atender usuarios bilingues con un unico checkpoint.
- Investigacion sobre arquitecturas looped y MoE: el modelo base forma parte de la familia GLM-5 documentada en arXiv 2602.15763, y esta cuantizacion permite ejecutar experimentos de inferencia sobre un modelo de 106.000 millones de parametros con dos H200.
- Pipelines de razonamiento con coste controlado: la opcion `reasoning_effort: low` permite degradar de forma explicita la profundidad del razonamiento en peticiones sencillas y reservar la configuracion completa para casos complejos.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K. Publica unicamente metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base, medidas en GPU NVIDIA H200 (divergencia KL, cuanto menor mejor; top-1 es la coincidencia de token en las respuestas A):

| Cuantizacion | Tamano | KL, replies A | KL, replies B | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 3.0 bpw | 288,4 GB | 0,0327 | 0,0313 | 0,0654 | 0,0560 | 95,6% |
| Xylolabs IQ2_S (GGUF) | 232,9 GB | 0,1049 | 0,0893 | 0,2284 | 0,1398 | 91,8% |
| Xylolabs EXL3 2.25 bpw (este repo) | 212,7 GB | 0,0846 | 0,0666 | 0,1943 | 0,1295 | 92,5% |
| Xylolabs IQ1_M (GGUF) | 183,8 GB | 0,2360 | 0,1989 | 0,5270 | 0,2854 | 87,1% |

El autor indica que los numeros completos y el metodo estan en el fichero BENCHMARKS.md del repositorio. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria total: 219 GB repartidos entre GPU, con reparto automatico segun el autor; el fichero de pesos ocupa 212,7 GB.
- Caso de referencia medido: dos NVIDIA H200 con 20 tokens por segundo. No se indican valores de latencia ni de throughput para otras configuraciones.
- GPU de un solo acelerador: no disponible; un fichero de 212,7 GB no cabe en una RTX 4090 ni en una A100 de 80 GB sin un conjunto mayor de GPUs.
- Software: ExLlamaV3 con el branch glm-5.4 (commit 497da54f675b6aba4a3a30a0d455cef43dab3c9c) copiado sobre el entorno de TabbyAPI (commit e0a192d8); Python 3.10 a 3.14; git.
- Opciones de despliegue con esta cuantizacion: ExLlamaV3 y TabbyAPI (servidor en el puerto 5000). El modelo base GLM-5.4 tambien lista SGLang, vLLM, TokenSpeed y Transformers, pero esas recetas corresponden al BF16, no a este fichero EXL3.
- Otros ficheros del mismo autor con distintos compromisos de tamano: EXL3 3.0 bpw (288,4 GB) y GGUF IQ2_S (232,9 GB) e IQ1_M (183,8 GB).

## Comparativa con modelos similares

No hay informacion sobre otros modelos de la misma categoria. La comparativa disponible en la documentacion es contra otras cuantizaciones del mismo modelo base:

| Fichero | Formato | Tamano | KL (replies A) | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs EXL3 3.0 bpw | EXL3 | 288,4 GB | 0,0327 | 95,6% |
| Xylolabs GLM-5.4 GGUF IQ2_S | GGUF | 232,9 GB | 0,1049 | 91,8% |
| Xylolabs EXL3 2.25 bpw (este) | EXL3 | 212,7 GB | 0,0846 | 92,5% |
| Xylolabs GLM-5.4 GGUF IQ1_M | GGUF | 183,8 GB | 0,2360 | 87,1% |
| Otro fichero publico de 2,25 bpw | no disponible | 213,3 GB | no disponible | no disponible |

El autor afirma que este fichero tiene una KL entre un 18% y un 29% inferior a la del otro fichero publico de 2,25 bpw en los cuatro textos de prueba, pero no publica sus valores absolutos.

## Limitaciones y advertencias

- Perdida de calidad no nula frente a BF16: KL de 0,0846 en replies A y top-1 del 92,5%; sigue siendo una cuantizacion de 2 bits y no equivale al modelo original.
- Requiere una bifurcacion de ExLlamaV3: el ExLlamaV3 publicado no carga GLM-5.4, y el procedimiento documentado exige copiar manualmente la carpeta exllamav3 del branch glm-5.4 dentro del entorno virtual de TabbyAPI en un commit concreto.
- Coste de hardware muy alto: 219 GB de VRAM entre GPU y dos H200 para 20 tokens por segundo; no es viable en GPU de consumo.
- Solo texto: esta cuantizacion es text-only, por lo que no aporta capacidades de vision aunque el modelo base las ofrezca en otras variantes.
- Idiomas limitados a ingles y chino; el castellano no figura entre los idiomas soportados, lo que aumenta el riesgo de errores de fluidez y de alucinacion en ese idioma.
- Licencia: se hereda la GLM-5.4 License del modelo original, etiquetada como "other" en el Hub. Es necesario revisar LICENSE y NOTICE para comprobar las condiciones de uso comercial antes de desplegar en produccion.
- Contexto configurado en el ejemplo a 32768 tokens; la longitud maxima de contexto del modelo no esta especificada en la informacion disponible.
- Razonamiento extenso por defecto: la model card contempla reducir la extension del pensamiento mediante `reasoning_effort: low`, lo que sugiere que en el ajuste normal puede generar trazas largas y consumir mas tokens y latencia.
- Repositorio reciente (creado el 25 de diciembre de 2026) con 234 descargas y 0 likes: poca validacion externa de la comunidad.
- No se documentan en la model card datos sobre sesgos, ni evaluaciones de seguridad, ni soporte verificado de tool calling.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/glm-5.4-exl3-2.25bpw/
- Modelo base (BF16): https://huggingface.co/zai-org/GLM-5.4-BF16
- Cuantizacion EXL3 3.0 bpw del mismo autor: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw
- Cuantizaciones GGUF del mismo autor: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Repositorio de ExLlamaV3 (branch glm-5.4): https://github.com/XylolabsInc/exllamav3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe tecnico GLM-5 (arXiv 2602.15763): https://arxiv.org/abs/2602.15763
- API de GLM-5.4 en Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang (cookbook): https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM (recetas): https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentacion de Transformers para glm_loop: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Fichero BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw/blob/main/BENCHMARKS.md
