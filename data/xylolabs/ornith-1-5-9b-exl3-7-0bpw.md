# Xylolabs/Ornith-1.5-9B-EXL3-7.0bpw

## Resumen

Ornith-1.5-9B-EXL3-7.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen 3.5 (etiquetada como qwen3_5) y esta orientado a generacion de texto y conversacion. Esta version cuantizada a 7.0 bits por peso reduce el peso en disco a 9,55 GB repartidos en dos ficheros safetensors, manteniendo una divergencia KL media de 0,001289 y un 98,5970 % de acuerdo top-1 con el modelo BF16 de referencia segun las mediciones del propio autor.

El repositorio no incluye la model card del modelo original, por lo que las capacidades declaradas provienen de la cuantizacion y de los metadatos del Hub. La relevancia de esta ficha reside en que permite ejecutar un modelo de aproximadamente 9B (4.776.971.648 pesos en los metadatos del Hub, presumiblemente tras poda o empaquetado de atencion por capas) en GPU con 12-16 GB de VRAM usando TabbyAPI, sin necesidad de cuantizar uno mismo.

La cuantizacion usa 6 bpw en las capas de vision elegibles y 7.0 bpw en el resto. La licencia es MIT con terminos base Apache-2.0, lo que permite uso comercial y modificaciones, con la obligacion de respetar el aviso de atribucion a ornith-ai y a Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (qwen3_5), con capas de vision; detalles completos no disponibles |
| Parametros totales | 4.776.971.648 (metadatos del Hub); nombre comercial 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 7.0 bpw global, 6 bpw en capas de vision elegibles |
| Idiomas soportados | no disponibles |
| Licencia | MIT con terminos base Apache-2.0 (ver LICENSE.base, LICENSE y NOTICE) |
| Formato de pesos | safetensors (2 ficheros: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors) |

## Arquitectura y entrenamiento

El modelo base es ornith-ai/Ornith-1.5-9B, etiquetado en el Hub como qwen3_5. No se ha publicado en la informacion disponible la arquitectura exacta del modelo base, el numero de capas, el tipo de atencion, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La model card de la cuantizacion solo indica que las capas de vision elegibles se cuantizan a 6 bpw y el resto a 7.0 bpw, lo que confirma que el modelo base incluye componentes multimodales.

La innovacion tecnica destacable de este repositorio es el esquema de cuantizacion EXL3 a 7.0 bpw, evaluado con ExLlamaV3 1.7.5 sobre NVIDIA H200 con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas reservadas (held-out). El autor reporta los siguientes valores de fidelidad frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Tamano en disco | 9.554189 GB |
| WikiText-2 KL | 0.001239600 |
| Chat KL | 0.001629376 |
| Held-out KL | 0.000996885 |
| Mean KL | 0.001288620 |
| Mean top-1 | 98.5970 % |

No se dispone de informacion sobre el proceso de entrenamiento del modelo base mas alla de la referencia al checkpoint `489cb97981`.

## Capacidades

- Generacion de texto y conversacion (pipeline_tag: text-generation; tags: conversational).
- Componentes de vision: la cuantizacion menciona capas de vision elegibles, lo que indica capacidad multimodal de entrada de imagen en el modelo base.
- Capacidades de codigo, matematicas, razonamiento y tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional de bajo coste: el modelo puede gestionar dialogos multi-turno siempre que la ventana de contexto real, no disponible en la informacion, sea suficiente; el tamano de 9,55 GB permite tenerlo residente en una unica GPU consumer de 16 GB.
- Prototipado de aplicaciones multimodales: la cuantizacion conserva las capas de vision a 6 bpw, por lo que es posible integrar el modelo en pipelines que reciban texto e imagen en un servidor unico con TabbyAPI.
- Despliegue en produccion con TabbyAPI: el fichero de instrucciones (`hf download` y `./start.sh --model-name`) permite levantar un endpoint compatible con OpenAI en minutos, adecuado para equipos que no quieran preprocesar cuantizaciones propias.
- Evaluacion comparativa de cuantizaciones: con mean KL de 0,001289 y top-1 del 98,5970 %, es util como linea base para medir el impacto de otras cuantizaciones (GGUF Q4-Q8, AWQ, GPTQ) sobre el mismo modelo base.
- Investigacion sobre fidelidad de cuantizacion: el repositorio aporta CSV y graficos (accuracy-by-size.csv, accuracy-kl-dark.png) para estudiar la relacion entre tamanio de pesos y divergencia KL.
- Entornos con restricciones de memoria: al ocupar 9,55 GB, encaja en estaciones con GPU de 12 GB o 16 GB donde un modelo BF16 de 9B no cabria sin cuantizar.
- Uso comercial con licencia permisiva: la licencia MIT con terminos base Apache-2.0 permite redistribuir e integrar en productos propietarios respetando los avisos de atribucion.

## Benchmarks y rendimiento

No hay benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento publicado por el autor es la fidelidad de la cuantizacion frente a BF16:

| Metrica | Xylolabs EXL3 7.0 bpw |
|---|---|
| Tamano | 9.554189 GB |
| WikiText-2 KL | 0.001239600 |
| Chat KL | 0.001629376 |
| Held-out KL | 0.000996885 |
| Mean KL | 0.001288620 |
| Mean top-1 | 98.5970 % |

Estos valores se obtuvieron con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No se proporcionan metricas de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: unos 9,55 GB para los pesos, mas overhead de KV cache y activaciones; con cuantizacion EXL3 se recomienda al menos 12 GB de VRAM para contexto corto y 16 GB para contexto medio.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), y por arquitectura compatible con ExLlamaV3 cualquier GPU Ampere o posterior (A100, H100, RTX 3090, RTX 4090).
- GPUs consumer compatibles: RTX 3090 (24 GB), RTX 4090 (24 GB) y, con margen ajustado y contexto reducido, GPUs de 12 GB como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: TabbyAPI (via exllamav3), la libreria indicada por el autor; ExLlamaV3 de forma directa. Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan indicados en la informacion disponible y EXL3 no es compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-EXL3-7.0bpw | 4.776.971.648 (metadatos) | no disponible | MIT + Apache-2.0 base | Hugging Face | Cuantizacion EXL3 7 bpw, 0 descargas y 0 likes |
| ornith-ai/Ornith-1.5-9B (modelo base) | no disponible | no disponible | no disponible | Hugging Face | Referencia BF16 de la cuantizacion |
| Otras cuantizaciones EXL3 de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas concretas en la informacion proporcionada |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no incluye la informacion del modelo base: no hay datos sobre contexto maximo, idiomas, sesgos ni rendimiento por tarea.
- La cuantizacion introduce una divergencia KL media de 0,001289 frente a BF16; en tareas sensibles a precision (matematicas exactas, generacion de codigo de sintaxis delicada) puede producir diferencias acumuladas.
- No se han publicado benchmarks de tarea, por lo que no es posible validar capacidad de razonamiento, codigo o tool calling.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 1 de enero de 2027, por lo que no hay evidencia comunitaria de que el checkpoint sea estable en produccion.
- La libreria exllamav3 limita el despliegue a GPU NVIDIA con kernels compatibles; no es utilizable con llama.cpp u Ollama en su formato actual.
- La vision se cuantiza a 6 bpw, inferior al 7,0 bpw global, por lo que la perdida de fidelidad en tareas visuales puede ser mayor que la reportada en texto.
- La licencia es MIT, pero remite a terminos base Apache-2.0 (LICENSE.base) y a un fichero NOTICE; conviene revisarlos antes de redistribuir en productos comerciales.
- No hay aviso de seguridad ni de alineacion del modelo base, por lo que no se recomienda usarlo en produccion cara al publico sin filtros adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Herramienta de despliegue (TabbyAPI): https://github.com/theroyallab/tabbyAPI
- Detalles de benchmarks: BENCHMARKS.md (fichero incluido en el repositorio)
- CSV de accuracy: accuracy-by-size.csv (fichero incluido en el repositorio)
- Grafico KL: accuracy-kl-dark.png (fichero incluido en el repositorio)
- Licencias: LICENSE, LICENSE.base y NOTICE (ficheros incluidos en el repositorio)
