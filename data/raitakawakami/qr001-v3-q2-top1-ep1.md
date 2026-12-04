# raitakawakami/qr001-v3-q2-top1-ep1

## Resumen

qr001-v3-q2-top1-ep1 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B desarrollado por el usuario raitakawakami para una tarea muy concreta dentro de un sistema de generacion aumentada por recuperacion (RAG) en japones: generar la siguiente consulta de busqueda a partir de la pregunta original del usuario y de los documentos ya recuperados. Si no es necesaria una busqueda adicional, el modelo devuelve la cadena "なし" (ninguno).

El modelo se ha entrenado mediante LoRA sobre Qwen3.5-0.8B y posteriormente se han fusionado los pesos de la epoca 1, por lo que el resultado es un checkpoint denso de aproximadamente 873 millones de parametros con licencia Apache 2.0. Forma parte del trabajo final del curso "LLM講座2 2026" y esta pensado para integrarse en un pipeline RAG multi-turno de recuperacion iterativa.

Su relevancia es acotada: no es un modelo de proposito general, sino un componente especializado que resuelve el paso de "reformulacion de consulta" en RAG. Su tamano reducido (menos de 1B de parametros) permite desplegarlo en hardware modesto, y su condicion de modelo base multimodal (image-text-to-text) hereda la ventana de contexto y capacidades de Qwen3.5-0.8B, aunque el ajuste se centra en texto japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-0.8B); no se detalla en la model card |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5 con capacidad image-text-to-text segun los tags del repositorio. Sobre esa base se aplico un ajuste fino con LoRA orientado a una unica tarea: dado un par (pregunta original, documentos ya recuperados), generar la siguiente consulta de busqueda o la etiqueta "なし" si no procede seguir recuperando. El checkpoint publicado corresponde a la epoca 1 con los adaptadores LoRA fusionados en los pesos base, de ahi que el repositorio contenga pesos densos completos en safetensors.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un manifiesto de modelo con la clave `4ba014b32adb35acd779af86959de1359bf77cfe34bf712a8f1a350fe6a26ecd` y que la version coincide con la usada en la ejecucion run39_G4, lo que sugiere un control de versiones del experimento pero no aporta detalles sobre el proceso de entrenamiento.

## Capacidades

- Generacion de la siguiente consulta de busqueda en pipelines RAG iterativos a partir de la pregunta original y el contexto recuperado.
- Deteccion de terminacion de la recuperacion: devuelve "なし" cuando no hace falta buscar mas.
- Procesamiento de texto en japones (unico idioma declarado).
- Capacidad multimodal heredada de la base (pipeline image-text-to-text), aunque el ajuste se centra en texto.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.
- No se documenta soporte de agentes multi-paso mas alla del bucle de recuperacion para el que fue entrenado.

## Casos de uso

- Reformulacion de consultas en RAG multi-turno: el modelo recibe la pregunta del usuario y los fragmentos ya recuperados y emite una nueva consulta mas especifica, permitiendo recuperaciones sucesivas sin intervencion humana.
- Control de parada de recuperacion: al devolver "なし" cuando la informacion ya es suficiente, evita bucles innecesarios de busqueda y reduce coste y latencia en el pipeline.
- Busqueda documental en japones: integrado en un sistema de preguntas y respuestas sobre corpus japoneses, genera consultas adaptadas al vocabulario del dominio.
- Asistentes de soporte interno: en un chatbot corporativo en japones, refina las consultas del usuario para localizar la documentacion correcta en bases de conocimiento internas.
- Sistemas de atencion al cliente con base de conocimiento: el modelo desambigua preguntas vagas generando consultas mas concretas antes de la recuperacion final.
- Investigacion academica sobre RAG: sirve como componente reproducible (con clave de manifiesto documentada) para experimentos de recuperacion iterativa en japones con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7-1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB (aunque no se publican cuantizaciones oficiales, seria factible generarlas con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien tarjetas de datacenter como A100 o H100, aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer sin problema, incluidas GPUs de portatil con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con el formato safetensors, tambien vLLM, TGI o llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qr001-v3-q2-top1-ep1 | 873 M | no disponible | Apache 2.0 | Reformulacion de consultas RAG en japones (fine-tuning de Qwen3.5-0.8B) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache 2.0 | Modelo general image-text-to-text |
| Otros fine-tunes de Qwen3.5-0.8B para RAG | variable | no disponible | segun autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de generacion de consultas RAG en japones su rendimiento puede degradarse respecto a la base.
- Solo declara japones; el uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion en la generacion de consultas: puede producir terminos no presentes en el dominio o consultas irrelevantes.
- El comportamiento de parada depende de la cadena exacta "なし"; cambios de formato o de tokenizacion pueden alterar la deteccion.
- Sin datos publicados de evaluacion, benchmarks ni tamano de contexto; no se puede garantizar su comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene revisar las condiciones de la licencia del modelo base.
- Repositorio con muy pocas descargas (7) y sin likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- No se publican cuantizaciones ni formatos GGUF; habria que generarlos para despliegue en CPU o GPUs muy limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/raitakawakami/qr001-v3-q2-top1-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
