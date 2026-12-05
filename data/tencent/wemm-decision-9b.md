# tencent/WeMM-Decision-9B

## Resumen

WeMM-Decision-9B es un modelo multimodal de la familia WeMM desarrollado por Tencent, publicado en Hugging Face bajo licencia Apache 2.0 y con acceso restringido (gated). El identificador interno `qwen3_5` en sus tags y su pipeline `image-text-to-text` indican que se trata de un modelo de lenguaje con capacidad de procesamiento de imagen y texto, orientado a tareas de extraccion de caracteristicas (`feature-extraction`) y conversacion multimodal. Con 8.392.695.024 parametros reales en safetensors (aproximadamente 8,4 mil millones), se posiciona en la categoria de modelos multimodales de tamano medio.

El modelo resuelve el problema de combinar comprension de imagenes con razonamiento textual y decision en un unico checkpoint, lo que lo hace adecuado para pipelines donde se necesita tanto representacion vectorial de entradas multimodales como generacion conversacional. Su tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de Inference Endpoints de Hugging Face, y `custom_code` implica que requiere cargar codigo remoto especifico del repositorio.

La relevancia de este lanzamiento radica en que Tencent amplia su linea WeMM hacia modelos de decision multimodales con licencia permisiva, aunque la ausencia de model card publica, benchmarks y documentacion de entrenamiento limita sustancialmente la evaluacion independiente. El repositorio ocupa 16,8 GB y fue creado en noviembre de 2026, con ultima actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), no disponible el detalle exacto |
| Parametros totales | 8.392.695.024 (8,4 B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 16,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags: se trata de un modelo basado en la familia `qwen3_5` con capacidades multimodales (image-text-to-text) y de extraccion de caracteristicas. El numero de parametros (8,4 B) y el tamano del repositorio (16,8 GB) son coherentes con pesos en precision de 16 bits sin cuantizar. El tag `custom_code` indica que la carga requiere `trust_remote_code=True` y que el repositorio incluye implementaciones propias, probablemente para el encoder visual o el proyector multimodal.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco hay documentacion sobre la estrategia de alineacion multimodal ni sobre el preentrenamiento del componente de vision. Toda esta informacion debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Generacion de texto conversacional en formato multimodal (image-text-to-text).
- Comprension de imagenes combinada con instrucciones textuales.
- Extraccion de caracteristicas (feature-extraction), util para embeddings multimodales.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con Inference Endpoints de Hugging Face (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la informacion.
- Razonamiento agente multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking, vision, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Busqueda multimodal por similitud: usar la capacidad de `feature-extraction` para generar embeddings de pares imagen-texto y alimentar un indice vectorial para recuperacion semantica en catalogos de producto.
- Moderacion de contenido visual: clasificar imagenes acompanadas de texto mediante el pipeline image-text-to-text, aprovechando el formato conversacional para obtener justificaciones textuales de la decision.
- Asistencia en accesibilidad: describir imagenes en lenguaje natural a partir de una instruccion textual, integrado en aplicaciones de lectura de pantalla.
- Extraccion de informacion de documentos escaneados: combinar OCR externo con el modelo para interpretar el contenido visual y responder preguntas sobre el documento.
- Clasificacion y enrutado de tickets con adjuntos: procesar imagenes enviadas por usuarios en sistemas de soporte y decidir la categoria o el equipo de destino.
- Generacion de embeddings para RAG multimodal: indexar pares imagen-texto y recuperar contexto visual en pipelines de generacion aumentada.
- Prototipado de agentes visuales: usar el modelo como componente de percepcion en un agente que recibe capturas de pantalla e instrucciones.

En todos los casos, la idoneidad depende de validar el contexto maximo, los idiomas y el rendimiento real, datos no publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 17 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion 8 bits: alrededor de 9-10 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion 4 bits: alrededor de 5-6 GB de pesos, con overhead adicional (si se generan cuantizaciones compatibles, no publicadas oficialmente).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para produccion; L40S o RTX 6000 Ada para despliegue de una sola GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con margen limitado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, TGI, llama.cpp u Ollama solo si existe soporte para la arquitectura `qwen3_5` multimodal, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| WeMM-Decision-9B (Tencent) | 8,4 B | no disponible | Apache 2.0 | Gated | Multimodal image-text-to-text y feature-extraction |
| Qwen2.5-VL-7B | 7 B | 128 K (segun documentacion publica de Qwen) | Apache 2.0 | Abierto | Multimodal con fuerte soporte de documentos y video |
| Llama 3.2 11B Vision | 11 B | 128 K (segun documentacion publica de Meta) | Llama Community License | Abierto | Multimodal con restricciones de licencia para grandes usuarios |
| InternVL2.5-8B | 8 B | 32 K+ (segun documentacion publica) | MIT | Abierto | Multimodal con benchmarks publicados |

La comparativa se basa en caracteristicas generales de modelos publicos; para WeMM-Decision-9B no hay datos de rendimiento que permitan una comparacion cuantitativa. Los datos de contexto de los modelos alternativos provienen de su documentacion publica y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Ausencia de model card publica: no hay documentacion sobre datos de entrenamiento, sesgos ni evaluacion.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad en tareas de decision.
- Idiomas no declarados: se desconoce si el modelo soporta castellano de forma solida; probablemente el entrenamiento este centrado en ingles y chino, pero no esta confirmado.
- Contexto maximo desconocido: impide planificar casos de uso con documentos o conversaciones largas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede anadir friccion en pipelines automatizados y en entornos de CI.
- Dependencia de `custom_code`: la carga exige `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar codigo del repositorio.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los pesos del componente visual no tengan licencias adicionales no declaradas.
- Sin cuantizaciones oficiales: el despliegue en GPUs de consumo requiere generar cuantizaciones propias, con posible perdida de calidad no evaluada.
- Modelo reciente y sin adopcion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-9B
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent (quienes somos): https://www.tencent.com/who-we-are/
- Tencent en Wikipedia (EN): https://en.wikipedia.org/wiki/Tencent
- Tencent en Wikipedia (FR): https://fr.wikipedia.org/wiki/Tencent
- Articulo sobre Tencent en LeBigData: https://www.lebigdata.fr/tencent-tout-savoir
