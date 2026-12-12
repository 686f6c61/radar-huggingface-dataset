# tacodevs/Behemoth-128B-v3-Ultra-DPO-v1-FP8-Dynamic

## Resumen

Behemoth-128B-v3-Ultra-DPO-v1-FP8-Dynamic es una cuantizacion en FP8 dinamico del modelo TheDrummer/Behemoth-128B-v3, publicada por el usuario tacodevs. El modelo base es un transformer de tipo Mistral con 125.025.988.608 parametros (aproximadamente 125.000 millones) y 128,3 GB de pesos en el repositorio. Sobre esta base se ha aplicado un ajuste fino DPO mediante LoRA de rango 32 durante 2 epocas, orientado a prosa pura y sin soporte de herramientas, y posteriormente se ha fusionado y cuantizado con el formato compressed-tensors FP8_DYNAMIC.

La relevancia de esta publicacion es doble: por un lado, demuestra un flujo de trabajo de ajuste fino con DPO sobre un modelo grande y su cuantizacion posterior sin perdida apreciable de calidad declarada; por otro, esta optimizado explicitamente para AMD Instinct MI355X (gfx950) con ROCm y SGLang, lo que lo convierte en una referencia practica para despliegues en hardware AMD en lugar de NVIDIA. El modelo esta etiquetado para roleplay y generacion de prosa creativa, no para tareas de agente o tool calling.

No se dispone de informacion sobre el pipeline, los idiomas soportados ni el numero de tokens de contexto en la informacion proporcionada. La licencia figura como "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (familia Mistral, segun tags) |
| Parametros totales | 125.025.988.608 (~125.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (compressed-tensors): pesos F8_E4M3 por canal rowwise, escalas F32, lm_head y embed_tokens en BF16, torch_dtype bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors), incluye tekken.json |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Mistral con aproximadamente 125.000 millones de parametros. Sobre el se aplico un ajuste fino DPO (Direct Preference Optimization) mediante LoRA de rango 32 durante 2 epocas, con un objetivo declarado de "prosa pura, cero herramientas": el entrenamiento busca mejorar la calidad de la generacion de texto narrativo y creativo, no las capacidades de function calling ni de agente. Posteriormente, el adaptador se fusiono con los pesos base en BF16 y el conjunto se cuantizo a FP8_DYNAMIC con compressed-tensors, manteniendo lm_head y embed_tokens en BF16 para preservar la precision en las capas de entrada y salida.

La cuantizacion emplea pesos F8_E4M3 con escalas F32 por canal en disposicion rowwise, lo que reduce el peso del modelo a aproximadamente la mitad respecto a BF16 (128,3 GB en el repositorio). El autor declara que la cuantizacion es "lossless" y que el modelo esta optimizado para AMD Instinct MI355X (gfx950) con ROCm y SGLang, activando la variable de entorno SGLANG_ROCM_HIPBLASLT_PTPC=1. No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni la composicion del corpus de preferencias.

## Capacidades

- Generacion de texto y prosa creativa, con enfasis en narrativa y roleplay segun el ajuste DPO aplicado.
- Razonamiento general y respuesta a instrucciones heredadas del modelo base Mistral.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no soportado por diseno ("zero-tool" en la model card).
- Agentes y razonamiento multi-paso: no es el objetivo del ajuste; no se documenta soporte.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).
- Tokenizador Tekken de Mistral incluido (tekken.json).

## Casos de uso

- Generacion de narrativa y ficcion interactiva: el ajuste DPO sobre prosa permite producir dialogos y descripciones coherentes en sesiones de escritura creativa, aprovechando el tamano del modelo para mantener estilo y consistencia en textos largos.
- Roleplay y personajes conversacionales: la etiqueta roleplay y el entrenamiento orientado a prosa lo hacen adecuado para bots de personaje en entornos controlados, donde no se requiere tool calling.
- Asistencia a la escritura editorial: redaccion, reescritura y expansion de borradores con un modelo de 125.000 millones de parametros que puede mantener registro y tono a lo largo de documentos extensos.
- Traduccion y adaptacion de estilo (si el modelo base soporta los idiomas objetivo): util para localizacion de contenido creativo, aunque la cobertura linguistica no esta documentada.
- Prototipado de investigacion en DPO y cuantizacion FP8: sirve como caso de estudio reproducible de fusion de LoRA y cuantizacion compressed-tensors sobre un modelo grande.
- Despliegue en infraestructura AMD: validacion de pipelines ROCm + SGLang en MI355X para equipos que evaluan alternativas a NVIDIA en inferencia de modelos de gran tamano.
- Generacion de datos sinteticos de prosa: produccion de corpus narrativos para entrenamiento o evaluacion de otros modelos, con la ventaja de un modelo grande y ajustado a preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8, los pesos ocupan aproximadamente 125 GB, por lo que se necesita al menos una GPU con 140-160 GB de memoria para cargar el modelo completo con margen para KV cache.
- GPU recomendadas: AMD Instinct MI355X (objetivo declarado, gfx950); tambien son viables MI300X (192 GB) y, en el lado NVIDIA, H200 (141 GB) o configuraciones multi-GPU con H100 (80 GB) en tensor parallel.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB); requeriria offloading masivo a CPU/RAM con una penalizacion severa de latencia.
- Opciones de despliegue: SGLang con ROCm (configuracion recomendada por el autor, SGLANG_ROCM_HIPBLASLT_PTPC=1); vLLM con soporte compressed-tensors; llama.cpp y Ollama no soportan de forma nativa el formato compressed-tensors FP8 de este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Behemoth-128B-v3-Ultra-DPO-v1-FP8-Dynamic | ~125.000 M | no disponible | FP8_DYNAMIC | other | Hugging Face (0 descargas) |
| TheDrummer/Behemoth-128B-v3 (base) | ~125.000 M | no disponible | BF16 | no disponible | Hugging Face |
| Mistral Large (familia Mistral) | no disponible | no disponible | BF16/FP8 | comercial | API y pesos bajo acuerdo |
| Llama 3.1 405B | 405.000 M | 128.000 tokens | BF16/FP8 | Llama 3.1 Community | Hugging Face |

La comparativa con Mistral Large y Llama 3.1 405B es orientativa por familia y tamano; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos del modelo base TheDrummer/Behemoth-128B-v3 antes de cualquier uso comercial; la licencia del derivado no aclara las restricciones heredadas.
- Sin soporte de tool calling ni de agentes por diseno: no es adecuado para pipelines que requieran function calling o razonamiento multi-paso con herramientas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano; el ajuste DPO sobre prosa no elimina este comportamiento y puede incluso favorecer respuestas creativas sobre respuestas factuales.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Longitud de contexto no disponible: no se debe asumir la ventana del modelo base sin verificarla en la configuracion.
- El ajuste DPO con LoRA de rango 32 durante 2 epocas puede introducir sesgos de estilo o preferencias del dataset de anotacion, no documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria ni reportes independientes de calidad.
- Despliegue limitado a hardware de gama alta (>= 140 GB de VRAM) y con soporte especifico de compressed-tensors; no funciona en herramientas de inferencia que no soporten este formato.
- La optimizacion declarada para MI355X con ROCm implica que el rendimiento en otras plataformas puede no estar validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tacodevs/Behemoth-128B-v3-Ultra-DPO-v1-FP8-Dynamic
- Modelo base: https://huggingface.co/TheDrummer/Behemoth-128B-v3
- Documentacion de compressed-tensors (Neural Magic): https://github.com/neuralmagic/compressed-tensors
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
