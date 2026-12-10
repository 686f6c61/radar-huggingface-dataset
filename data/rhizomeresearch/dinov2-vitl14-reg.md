# RhizomeResearch/dinov2-vitl14-reg

## Resumen

DINOv2 con registros (variante ViT-L/14) es un codificador visual auto-supervisado desarrollado originalmente por Meta AI Research (Facebook Research) y publicado en 2023. Este repositorio concreto, `RhizomeResearch/dinov2-vitl14-reg`, es una conversion independiente de los pesos originales al formato JAX/Equinox de la libreria Meristax, mantenida por RhizomeResearch. El modelo no genera texto: produce caracteristicas visuales de proposito general que funcionan en modo congelado para clasificacion, recuperacion de imagenes, segmentacion y estimacion de profundidad.

La relevancia de esta version radica en la incorporacion de tokens de registro (registers), una innovacion descrita en *Vision Transformers Need Registers* (arXiv:2309.16588) que elimina los artefactos de alta norma en los mapas de caracteristicas, mejorando la calidad de las representaciones densas. El checkpoint contiene 304.372.736 parametros (un Vision Transformer grande con patch de 14x14) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial.

Para el ecosistema JAX, este repositorio ofrece una alternativa practica a los pesos originales en PyTorch: los pesos se convierten al layout de parametros de Equinox y se almacenan en safetensors, con verificacion SHA-256 de cada fichero descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) con tokens de registro, auto-supervisado (DINOv2) |
| Parametros totales | 304.372.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resuelve imagenes en parches de 14x14) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la libreria permite cargar con `dtype=` alternativo) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada del modelo original DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamano del repositorio | 2.4 GB (checkpoint principal de 1.22 GB) |
| Libreria | meristax (JAX/Equinox) |
| Modelo base | facebook/dinov2-with-registers-large |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo "large" con parches de 14x14 pixeles, entrenado con el objetivo auto-supervisado de DINOv2: destilacion auto-supervisada (self-distillation) sobre 142 millones de imagenes curadas, sin etiquetas. A diferencia del ViT estandar, esta variante incorpora tokens de registro adicionales en la secuencia de entrada; estos tokens absorben la informacion global que de otro modo se acumularia en parches individuales, eliminando los artefactos de alta norma que aparecian en los mapas de caracteristicas de los ViT clasicos y mejorando las tareas densas como segmentacion y profundidad.

La conversion a Meristax reconstruye la arquitectura y el layout de parametros en JAX/Equinox a partir de un archivo de Equimo 0.2.3 (repositorio `poiretclement/equimo`), con un SHA-256 de referencia documentado en la model card. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset mas alla de la cifra de 142 millones de imagenes del paper original. Tampoco se documenta el uso de RLHF/DPO, algo que no aplica a un codificador visual auto-supervisado.

## Capacidades

- Extraccion de caracteristicas visuales de proposito general en modo congelado (frozen features).
- Clasificacion de imagenes mediante cabezas lineales sobre las caracteristicas extraidas.
- Recuperacion de imagenes (image retrieval) por similitud en el espacio de embeddings.
- Segmentacion densa y estimacion de profundidad, favorecidas por la presencia de tokens de registro.
- Procesamiento de una imagen no batcheada por llamada; el batching se realiza con `jax.vmap`.
- Carga con control de integridad SHA-256 de cada fichero descargado.
- Carga directa en otra precision o en acelerador mediante los argumentos `dtype=` y `device=`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Busqueda visual y recuperacion de imagenes: extraer embeddings de un catalogo de productos y consultar por similitud vectorial; las caracteristicas congeladas de DINOv2 funcionan bien sin reentrenamiento.
- Clasificacion de imagenes con pocas etiquetas: entrenar una regresion logistica sobre las caracteristicas extraidas para tareas de vision industrial o control de calidad.
- Segmentacion semantica en pipelines de teledeteccion: usar los mapas de caracteristicas densas (sin artefactos de alta norma gracias a los registros) como entrada a un decodificador ligero.
- Estimacion de profundidad monoculo: emplear las representaciones internas como base para un cabezal de profundidad en robots moviles o conduccion asistida.
- Deteccion de duplicados y near-duplicates en grandes repositorios de imagenes: comparar embeddings para deduplicar datasets de entrenamiento.
- Preprocesamiento para sistemas multimodales: generar caracteristicas visuales que alimenten un modelo de lenguaje en arquitecturas vision-language, sustituyendo al codificador visual por defecto.
- Indexacion de archivos fotograficos o medicos: construir un indice vectorial para busqueda por contenido sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de exactitud en ImageNet, ADE20k, NYUv2 ni otras tareas; solo remite a los papers originales (arXiv:2304.07193 y arXiv:2309.16588) para los resultados del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.3-1.5 GB en fp32 para el checkpoint de 1.22 GB, mas el espacio de activaciones segun la resolucion de imagen.
- En fp16/bf16 la huella de pesos baja a unos 0.6-0.7 GB, aunque la libreria no documenta cuantizacion especifica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para imagenes de resolucion moderada; A100/H100 para lotes grandes o alta resolucion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dependiendo del tamano de lote y resolucion.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitl14-reg (este) | 304 M | ViT-L/14 con registros, JAX/Equinox | Imagenes, parches 14x14 | Apache 2.0 | Hugging Face (meristax) |
| facebook/dinov2-with-registers-large | 304 M | ViT-L/14 con registros, PyTorch | Imagenes, parches 14x14 | Apache 2.0 | Hugging Face (oficial) |
| facebook/dinov2-large | 304 M | ViT-L/14 sin registros, PyTorch | Imagenes, parches 14x14 | Apache 2.0 | Hugging Face (oficial) |
| openai/clip-vit-large-patch14 | 428 M | ViT-L/14 + encoder de texto | Imagen + texto | MIT | Hugging Face |

La diferencia principal frente al checkpoint oficial es el framework: este repositorio esta pensado para JAX/Equinox y no para PyTorch. Frente a CLIP, DINOv2 no tiene encoder de texto ni alineacion imagen-texto, pero ofrece caracteristicas densas de mayor calidad para tareas de vision pura.

## Limitaciones y advertencias

- Es un codificador visual, no un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- Los sesgos del dataset de entrenamiento (142 millones de imagenes curadas) pueden reflejarse en las representaciones; no se documenta un analisis de sesgo especifico en esta conversion.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las caracteristicas pueden fallar en dominios muy alejados de la distribucion de entrenamiento (imagenes medicas, satelitales especializadas, etc.).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la version vigente del LICENSE upstream, ya que los terminos pueden cambiar.
- Esta es una conversion independiente, no una release oficial de Meta AI; no implica endorsement de los autores originales.
- La libreria Meristax es poco comun y puede tener menos soporte comunitario que PyTorch; la integracion con herramientas estandar de vision puede requerir conversion adicional.
- No se documentan limites de resolucion de imagen ni comportamiento con imagenes de entrada de distinto tamano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitl14-reg
- Modelo base oficial: https://huggingface.co/facebook/dinov2-with-registers-large
- Repositorio DINOv2 (Meta): https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
