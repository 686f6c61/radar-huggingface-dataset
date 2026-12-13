# RhizomeResearch/dinov2-vitb14

## Resumen

DINOv2 ViT-B/14 es un codificador visual basado en Vision Transformer entrenado con auto-supervision mediante auto-destilacion sobre 142 millones de imagenes curadas. Lo desarrolla Meta AI (Facebook Research) y este repositorio concreto es una conversion independiente de los pesos originales al formato JAX/Equinox de la libreria Meristax, publicada por RhizomeResearch. El modelo no genera texto ni responde a instrucciones: produce representaciones vectoriales densas de imagenes que funcionan bien en modo congelado (sin fine-tuning) para clasificacion, recuperacion, segmentacion y estimacion de profundidad.

La relevancia practica esta en que sus caracteristicas visuales generalistas sirven como backbone congelado en pipelines de vision por computador, evitando reentrenar desde cero. Con 86,58 millones de parametros y un tamano de repo de 0,7 GB, es lo bastante ligero para desplegarse en GPU de consumo. Este checkpoint es una conversion de `facebook/dinov2-base` al layout de parametros de Meristax, con pesos en safetensors y verificacion SHA-256 de cada fichero descargado.

Conviene subrayar que no es una release oficial de Meta: es una conversion de terceros que conserva la licencia Apache 2.0 del modelo original. La ficha describe tanto el modelo subyacente como las particularidades de esta distribucion JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14), auto-supervisado por auto-destilacion DINOv2 |
| Parametros totales | 86.580.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; parche de 14x14 px, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el layout JAX/Equinox; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de DINOv2; no es la licencia propia de Meristax) |
| Formato de pesos | safetensors (layout JAX/Equinox); 346,3 MB para el checkpoint `dinov2_vitb14` |
| Libreria de carga | meristax |
| Modelo base | facebook/dinov2-base |
| Tamano del repo | 0,7 GB |
| Descargas | 47 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamano base con parches de 14x14 pixeles (ViT-B/14), entrenado con el objetivo auto-supervisado de DINOv2: auto-destilacion entre vistas aumentadas de la misma imagen, sin etiquetas. El entrenamiento original uso un conjunto curado de 142 millones de imagenes. El resultado es un extractor de caracteristicas de proposito general que, usado de forma congelada, rinde bien en tareas visuales diversas sin necesidad de ajuste fino.

Esta distribucion concreta no reentrena el modelo: convierte los pesos originales al layout de parametros JAX/Equinox de Meristax y los guarda en safetensors. La conversion parte de un archivo de Equimo 0.2.3 (`poiretclement/equimo`) con SHA-256 documentado, y la carga verifica cada fichero descargado contra su digest SHA-256. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint. Meristax procesa un ejemplo no batcheado por llamada; el batching se hace con `jax.vmap`, y se puede cargar directamente en otra precision o en acelerador mediante los argumentos `dtype=` y `device=`.

La model card menciona tambien variantes con tokens de registro (sufijo `_reg`), derivadas del trabajo *Vision Transformers Need Registers*, que eliminan artefactos de alta norma en los mapas de caracteristicas. Este repositorio concreto contiene la variante `dinov2_vitb14` sin ese sufijo.

## Capacidades

- Extraccion de caracteristicas visuales densas a partir de imagenes, aptas para tareas posteriores con cabezas ligeras o metodos de similitud.
- Clasificacion de imagenes en modo congelado (linear probing sobre las caracteristicas).
- Recuperacion de imagenes (image retrieval) por similitud en el espacio de embeddings.
- Segmentacion semantica y de instancias usando las caracteristicas como backbone.
- Estimacion de profundidad (depth estimation) a partir de las representaciones.
- Procesamiento por lotes mediante `jax.vmap` en el ecosistema JAX.
- Carga en precision alternativa y en acelerador (`dtype=`, `device=`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un codificador de vision.

## Casos de uso

- Busqueda visual y recuperacion de imagenes: indexar un catalogo calculando embeddings con el modelo y responder consultas por similitud coseno; las caracteristicas congeladas de DINOv2 son adecuadas para retrieval sin reentrenar.
- Clasificacion de imagenes con linear probing: extraer caracteristicas del backbone congelado y entrenar solo un clasificador lineal sobre ellas, reduciendo coste y datos frente a un entrenamiento completo.
- Segmentacion en pipelines de vision: usar los mapas de caracteristicas como entrada a cabezas de segmentacion para tareas de analisis de imagen.
- Estimacion de profundidad monocular: aprovechar las representaciones del backbone como base para un cabezal de profundidad en aplicaciones de robotica o conduccion asistida.
- Control de calidad industrial: deteccion de anomalias comparando embeddings de imagenes de producto frente a una referencia de piezas correctas.
- Preprocesado en sistemas multimodales: servir como codificador visual congelado que alimenta un modelo mayor de texto o multimodal, en un stack JAX/Equinox.
- Prototipado en investigacion JAX: reutilizar pesos DINOv2 dentro de Meristax para experimentos con diferenciacion automatica y aceleracion en TPU/GPU sin salir del ecosistema JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (ImageNet, segmentacion, retrieval) para esta conversion; los resultados de referencia del modelo original DINOv2 ViT-B/14 pueden consultarse en el paper arXiv:2304.07193, pero no se reproducen aqui al no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 346,3 MB en safetensors; con 86,58 millones de parametros, la inferencia en fp32 ronda 0,35 GB de pesos y en bf16/fp16 aproximadamente 0,17 GB, mas activaciones y memoria del lote (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, asi como en A100 y H100 para lotes grandes.
- Cabe en GPU de consumo: si, dado su tamano reducido.
- Opciones de despliegue: la libreria Meristax sobre JAX/Equinox (unica via documentada en esta distribucion); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un codificador de vision.
- Latencia y throughput: no disponibles; dependen del hardware, del tamano de imagen y del batching via `jax.vmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitb14 (esta ficha) | 86,58 M | ViT-B/14, JAX/Equinox | parches 14x14 px | Apache 2.0 | Hugging Face, libreria meristax |
| facebook/dinov2-base | ~86 M | ViT-B/14, PyTorch | parches 14x14 px | Apache 2.0 | Hugging Face, oficial de Meta |
| facebook/dinov2-small | ~22 M | ViT-S/14, PyTorch | parches 14x14 px | Apache 2.0 | Hugging Face, oficial de Meta |
| facebook/dinov2-large | ~300 M | ViT-L/14, PyTorch | parches 14x14 px | Apache 2.0 | Hugging Face, oficial de Meta |

La comparativa se limita a la familia DINOv2 porque la informacion proporcionada no incluye datos de rendimiento frente a otras familias de codificadores visuales (CLIP, SigLIP, etc.). Esta conversion replica la arquitectura y los pesos de `facebook/dinov2-base`; la diferencia practica es el ecosistema de ejecucion (JAX/Equinox frente a PyTorch) y que se trata de una conversion de terceros, no de una release oficial.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no responde a instrucciones, no soporta tool calling ni agentes.
- No es una release oficial de Meta AI; es una conversion independiente y no implica endorsement de los autores originales.
- La licencia es Apache 2.0 heredada de DINOv2, no la licencia propia de Meristax (MIT y Apache-2.0); los terminos pueden cambiar aguas arriba, por lo que conviene verificar la version vigente antes de uso comercial.
- La model card no documenta sesgos especificos de esta conversion; el entrenamiento original uso un dataset curado de 142 millones de imagenes, con los sesgos potenciales que ello implica.
- Riesgo de artefactos de alta norma en los mapas de caracteristicas en la variante sin tokens de registro; las variantes `_reg` del modelo original los mitigan, pero este repositorio no las incluye.
- Sin datos publicados de benchmarks ni de latencia/throughput para esta conversion; el rendimiento debe validarse en el caso de uso concreto.
- Dependencia de la libreria Meristax y del ecosistema JAX/Equinox; la integracion con stacks PyTorch requiere conversion adicional.
- Procesa un ejemplo no batcheado por llamada; el batching exige `jax.vmap`, lo que condiciona el diseno del pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitb14
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Repositorio oficial DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 de DINOv2: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
