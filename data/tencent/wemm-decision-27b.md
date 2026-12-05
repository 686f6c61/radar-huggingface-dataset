# tencent/WeMM-Decision-27B

## Resumen

WeMM-Decision-27B es un modelo multimodal de la familia WeMM desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/WeMM-Decision-27B`. Segun los metadatos del repositorio, se trata de un modelo de tipo `qwen3_5` orientado a tareas de `image-text-to-text` y `feature-extraction`, lo que indica que acepta imagenes y texto como entrada y puede emplearse tanto para generacion conversacional como para extraccion de representaciones. El repositorio tiene un tamano de 52,2 GB y contiene pesos en formato safetensors.

El modelo cuenta con 26.085.330.160 parametros totales (aproximadamente 26 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano. La nomenclatura "Decision" en el nombre sugiere un enfoque orientado a toma de decisiones o razonamiento multi-paso, aunque la informacion disponible no detalla en que consiste exactamente esa especializacion. El pipeline declarado es `image-text-to-text`, lo que confirma su naturaleza multimodal.

Es relevante ahora porque combina una arquitectura basada en Qwen 3.5 con capacidades multimodales y una licencia Apache 2.0 permisiva, lo que facilita su adopcion en entornos comerciales. No obstante, el acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos. La informacion publica disponible es limitada, por lo que muchos datos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en qwen3_5 (custom_code) |
| Parametros totales | 26.085.330.160 (~26 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text, feature-extraction |
| Tamano del repositorio | 52,2 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura se basa en `qwen3_5`, segun la etiqueta del repositorio, e incorpora codigo personalizado (`custom_code`), lo que implica que requiere confiar en implementaciones propias del autor al cargar el modelo con transformers. El pipeline `image-text-to-text` confirma que el modelo procesa conjuntamente imagenes y texto, probablemente mediante un encoder visual acoplado a un modelo de lenguaje de la familia Qwen 3.5. El pipeline secundario `feature-extraction` sugiere que tambien puede utilizarse para obtener embeddings multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. Toda esta informacion debe considerarse no disponible a partir de los datos proporcionados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento conjunto de imagenes y texto (`image-text-to-text`), lo que permite describir imagenes, responder preguntas sobre contenido visual y tareas de comprension multimodal.
- Extraccion de caracteristicas y embeddings (`feature-extraction`), util para busqueda semantica o recuperacion multimodal.
- Razonamiento orientado a decisiones, segun sugiere la denominacion "Decision", aunque no se detalla el mecanismo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Asistencia multimodal en atencion al cliente: el modelo puede interpretar capturas de pantalla o imagenes enviadas por el usuario junto con texto para resolver incidencias, gracias a su pipeline image-text-to-text.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando OCR implicito y razonamiento textual.
- Busqueda semantica multimodal: uso de `feature-extraction` para generar embeddings de imagenes y texto y construir indices de recuperacion en sistemas RAG.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes en plataformas, apoyandose en la comprension conjunta de imagen y texto.
- Generacion de descripciones accesibles: produccion de texto alternativo para imagenes en aplicaciones de accesibilidad.
- Prototipado de agentes que toman decisiones: la orientacion "Decision" del modelo puede aprovecharse en flujos donde se requiere elegir acciones a partir de contexto visual y textual, aunque requiere validacion empirica.
- Investigacion en representaciones multimodales: uso del modelo como extractor de features para experimentos de alineacion vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26 mil millones de parametros en safetensors (probablemente bf16/fp16), se requieren aproximadamente 52 GB solo para los pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria los 26-30 GB y en 4 bits unos 13-16 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para precision completa; para cuantizacion 4/8 bits podrian emplearse RTX 4090 (24 GB) o A6000 (48 GB), sujeto a soporte real de cuantizacion.
- Cabe en GPU de consumo: posible en RTX 4090 solo con cuantizacion agresiva y si el codigo personalizado lo permite; no confirmado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Decision-27B | ~26 mil millones | no disponible | Apache 2.0 | Si | Gated en HF |
| Qwen2.5-VL-32B | ~32 mil millones | no disponible en esta ficha | Apache 2.0 | Si | Publico en HF |
| InternVL2.5-26B | ~26 mil millones | no disponible en esta ficha | MIT (segun version) | Si | Publico en HF |
| LLaVA-OneVision-72B | ~72 mil millones | no disponible en esta ficha | Apache 2.0 | Si | Publico en HF |

Nota: los datos de los modelos comparables se ofrecen como referencia general de categoria; no se dispone de comparaciones de rendimiento verificadas con WeMM-Decision-27B.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Informacion tecnica muy limitada: no se publican datos de contexto, idiomas, cuantizaciones ni benchmarks, lo que dificulta evaluar su idoneidad en produccion.
- Codigo personalizado (`custom_code`): requiere confiar en la implementacion del autor y puede no ser compatible con herramientas estandar como vLLM o TGI sin adaptaciones.
- Riesgo de alucinacion: inherente a los modelos generativos multimodales; no hay datos especificos de mitigacion.
- Sesgos conocidos: no disponibles; se recomienda auditar antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated.
- Idiomas: no confirmados; no se garantiza un rendimiento adecuado en castellano.
- Sin resultados de benchmarks publicos: no es posible validar su rendimiento frente a alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-27B
- Tencent (corporativo): https://www.tencent.com/
- Tencent (quienes somos): https://www.tencent.com/who-we-are/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
