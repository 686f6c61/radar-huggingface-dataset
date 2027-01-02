# Xylolabs/Qwen3.5-9B-EXL3-6.0bpw

## Resumen

Qwen3.5-9B-EXL3-6.0bpw es una version cuantizada a 6 bits por peso (EXL3) del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs. El checkpoint emplea el formato EXL3 de ExLlamaV3, pensado para inferencia de alta eficiencia en GPUs NVIDIA con el servidor TabbyAPI. Su proposito es reducir la huella de memoria del modelo base manteniendo una divergencia KL muy baja respecto a los pesos BF16 originales.

El repositorio ocupa 8,7 GB y contiene dos ficheros safetensors. Segun la model card, las capas de vision elegibles usan tambien 6 bpw, lo que indica que la cuantizacion cubre el modulo multimodal del modelo base. La licencia es Apache-2.0 tanto en el modelo base como en la cuantizacion.

Es relevante para desarrolladores que quieran desplegar un modelo de ~9B con capacidades multimodales en hardware de gama alta-consumo o en un unico acelerador profesional, aceptando la dependencia de ExLlamaV3 y de TabbyAPI como unico stack de ejecucion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Qwen3.5-9B); cuantizacion EXL3 de 6 bits por peso |
| Parametros totales | 4.344.958.336 (segundo metadatos del Hub); el nombre comercial indica ~9B y no coincide con ese recuento |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6.0 bpw (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), en dos ficheros: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |
| Tamano del repositorio | 8,7 GB (8,690170 GB segun la tabla de precision) |
| Libreria de inferencia | exllamav3 (ExLlamaV3) |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo base es Qwen/Qwen3.5-9B, de arquitectura transformer y con modulo de vision, segun se deduce de la referencia de la model card a "capas de vision elegibles". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO o tecnicas de razonamiento con etiquetas think en el modelo base.

La innovacion tecnica del repositorio es el esquema de cuantizacion EXL3 a 6,0 bits por peso, con un modulo de vision cuantizado a la misma tasa cuando la capa lo permite. La model card reporta mediciones de fidelidad frente a BF16 obtenidas con ExLlamaV3 1.7.5 sobre una NVIDIA H200, promediando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidades multimodales derivadas del modelo base: la model card menciona capas de vision, por lo que se asume soporte de entrada de imagen, aunque no se detalla el alcance.
- Razonamiento, codigo y matematicas: heredados del modelo base Qwen3.5-9B, sin evaluacion especifica publicada en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente conversacional autoalojado: el checkpoint se carga en TabbyAPI con el comando documentado y expone una API compatible con OpenAI, adecuada para integrar un chatbot interno sin depender de servicios externos.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL y top-1 frente a BF16, por lo que sirve para medir el impacto real de 6 bpw en tareas propias antes de adoptar la cuantizacion.
- Inferencia con presupuesto de VRAM ajustado: con 8,7 GB de pesos, el modelo cabe en GPUs de 16-24 GB junto con una cache KV moderada, escenario habitual en estaciones de trabajo con una unica RTX 4090 o A6000.
- Prototipado multimodal: al mantener cuantizadas las capas de vision a 6 bpw, permite probar flujos de imagen mas texto en el mismo stack de ExLlamaV3 sin mantener una copia BF16.
- Servicio de generacion de texto en produccion interna: TabbyAPI soporta carga de multiples modelos y gestion de peticiones concurrentes, util para equipos que ya operan sobre ExLlamaV3.
- Banco de pruebas de calidad de cuantizacion para terceros: los ficheros CSV y el script de benchmark referenciados permiten reproducir la medicion de KL sobre WikiText-2 y conjuntos de chat.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16, no resultados de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---:|
| WikiText-2 KL | 0,001279709 |
| Chat KL | 0,002128786 |
| Held-out KL | 0,001267571 |
| Mean KL | 0,001558689 |
| Mean top-1 | 98,2284 % |
| Tamano de pesos | 8,690170 GB |

Condiciones de medida: ExLlamaV3 1.7.5 sobre NVIDIA H200, 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 8,69 GB; con cache KV y overhead de runtime se estima un consumo practico en torno a 10-12 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: la medicion oficial se hizo en NVIDIA H200; el modelo es compatible con cualquier GPU NVIDIA con soporte de ExLlamaV3 (Ampere y posteriores).
- GPU de consumo: cabe en RTX 4090 (24 GB) y, con contexto corto, en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB). En tarjetas de 12 GB el margen es escaso.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (documentado en la model card). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-6.0bpw | 4.344.958.336 segun metadatos | EXL3 6,0 bpw, safetensors | no disponible | Apache-2.0 | Cuantizacion de Qwen/Qwen3.5-9B para ExLlamaV3 |
| Qwen/Qwen3.5-9B (base, BF16) | no disponible en la informacion | safetensors BF16 | no disponible | Apache-2.0 | Referencia de calidad; mayor huella de memoria |
| Otras cuantizaciones EXL3 de la misma familia | no disponible | EXL3 | no disponible | Apache-2.0 | Existen otras tasas bpw segun la tabla "Mean KL by weight size" del autor, sin datos concretos en la informacion disponible |
| Cuantizaciones GGUF equivalentes | no disponible | GGUF | no disponible | Apache-2.0 | No disponibles en la informacion; distintas por stack de ejecucion (llama.cpp) |

No se dispone de datos de rendimiento en tareas que permitan una comparativa numerica frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al derivar del modelo base, hereda los sesgos de este, no evaluados en el repositorio.
- Riesgo de alucinacion: no se publica evaluacion especifica; la cuantizacion a 6 bits introduce un error medio KL de 0,00156 frente a BF16, con una tasa de coincidencia top-1 del 98,23 %, lo que implica divergencia acumulativa en generaciones largas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en el Hub; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos (LICENSE y NOTICE). La licencia del modelo base debe verificarse en su repositorio, aunque coincide en Apache-2.0 segun los metadatos.
- Dependencia de ExLlamaV3 y TabbyAPI: no hay soporte documentado para otros runtimes, lo que limita el despliegue a GPUs NVIDIA y complica portabilidad a CPU o a otros acceleradores.
- Discrepancia de nomenclatura: el nombre indica "9B" pero los metadatos del Hub declaran 4.344.958.336 parametros; conviene validar la talla real antes de dimensionar hardware.
- Adopcion nula: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni de validacion externa.
- Reproducibilidad: no se detalla la metodologia de cuantizacion (calibracion, dataset, orden de capas) mas alla de la tasa bpw aplicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: fichero BENCHMARKS.md del repositorio
- Resultados por tamano: fichero accuracy-by-size.csv del repositorio
- Grafica de KL por tamano: fichero accuracy-kl-dark.png del repositorio
