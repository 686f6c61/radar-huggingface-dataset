# RhizomeResearch/siglip2-vitso400m16-256

## Resumen

`siglip2-vitso400m16-256` es una conversion a JAX/Equinox del codificador visual de SigLIP 2 en su variante SO400M con parches de 16x16 y resolucion de 256x256, publicada por RhizomeResearch para su libreria Meristax. No es un modelo nuevo: es un port de pesos de `google/siglip2-so400m-patch16-256` al formato de parametros de Meristax, almacenado como safetensors y verificado mediante SHA-256. El modelo original lo desarrolla Google Research dentro del proyecto Big Vision.

SigLIP 2 es la evolucion del preentrenamiento imagen-texto con perdida sigmoide de SigLIP, al que anade preentrenamiento basado en captioning, autodestilacion y prediccion enmascarada. El resultado son codificadores con mejor comprension semantica, localizacion y caracteristicas densas, utiles tanto para clasificacion zero-shot como para tareas que requieren mapas de caracteristicas por region.

Este checkpoint concreto es solo el codificador de imagen (no incluye el codificador de texto ni el modulo de similitud), por lo que su uso natural es la extraccion de caracteristicas visuales: embeddings de imagen para recuperacion, clasificacion lineal, segmentacion o como vision encoder en arquitecturas multimodales. Su relevancia practica esta en que ofrece pesos SigLIP 2 en el ecosistema JAX sin pasar por PyTorch, con 412,6 millones de parametros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), SigLIP 2, parches 16x16, resolucion 256x256 |
| Parametros totales | 412.649.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 256x256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el encoder de imagen no procesa texto directamente; el SigLIP 2 original es multilingue) |
| Licencia | Apache 2.0 (heredada de SigLIP 2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El checkpoint es el codificador visual de un ViT con parches de 16x16 sobre imagenes de 256x256 y aproximadamente 400 millones de parametros (de ahi SO400M). SigLIP 2, descrito en el paper arXiv:2502.14786, parte del preentrenamiento imagen-texto con perdida sigmoide de SigLIP y lo amplia con tres componentes: preentrenamiento basado en captioning, autodestilacion y prediccion enmascarada. Segun la model card, estas tecnicas mejoran la comprension semantica, la localizacion y la calidad de las caracteristicas densas frente a SigLIP 1. El modelo original de Google es multilingue, aunque esta ficha no puede confirmar detalles del dataset de entrenamiento (numero de tokens, composicion) porque no se incluyen en la informacion proporcionada.

La conversion a Meristax reescribe los pesos al layout de parametros de JAX/Equinox y los guarda como safetensors, partiendo de un archivo Equimo 0.2.3 de `poiretclement/equimo` con SHA-256 `134bce3d1e34f3b05160887f067ff10a565e46002831b9bb78d537c817bd1168`. La carga en Meristax construye la arquitectura sin asignar pesos aleatorios y verifica cada archivo descargado contra su digest SHA-256. Los modelos de Meristax aceptan un ejemplo sin batch; el batching se hace con `jax.vmap`, y se puede especificar `dtype=` o `device=` al cargar.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings globales y mapas de caracteristicas densas por region, aptos para recuperacion, clasificacion lineal y segmentacion.
- Comprension semantica imagen-texto (en combinacion con el codificador de texto de SigLIP 2): clasificacion zero-shot y alineamiento imagen-texto, ya que los pesos provienen del modelo original.
- Localizacion y caracteristicas densas: el entrenamiento de SigLIP 2 mejora la calidad de features por parche, utiles para tareas de grounding y deteccion.
- Vision encoder para modelos multimodales: puede integrarse como torre visual en arquitecturas VLM.
- Ejecucion en JAX/Equinox: compatible con `jax.vmap` para batching, seleccion de `dtype` y `device`, y verificacion de integridad por SHA-256.
- Capacidades multilingues: no aplicables directamente a este checkpoint (solo vision); el SigLIP 2 original es multilingue.
- Tool calling, agentes, thinking mode, audio: no soportados (no es un modelo de lenguaje).

## Casos de uso

- Recuperacion de imagenes por similitud: extraer embeddings de un corpus de imagenes y construir un indice vectorial para busqueda visual; el encoder de 412 M de parametros ofrece un equilibrio razonable entre calidad y coste de indexado.
- Clasificacion de imagenes con pocas etiquetas: usar los embeddings como entrada a un clasificador lineal o k-NN, aprovechando las mejoras de SigLIP 2 en comprension semantica.
- Vision encoder en pipelines multimodales en JAX: integrar la torre visual en un VLM propio dentro del ecosistema Equinox, evitando dependencias de PyTorch.
- Segmentacion y grounding: emplear las caracteristicas densas por parche para tareas que requieren localizacion, como deteccion de regiones o segmentacion guiada por texto (con el encoder de texto correspondiente).
- Filtrado y moderacion de contenido visual: calcular embeddings de imagenes subidas y comparar contra prototipos de categorias para triaje automatizado.
- Investigacion en representaciones visuales: servir como baseline reproducible en JAX para experimentos de alineamiento imagen-texto, evaluacion de features densas o estudios de destilacion.
- Preprocesado para sistemas de recomendacion visual: generar embeddings de catalogo de productos para similitud y ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (ImageNet zero-shot, retrieval, segmentation, etc.) para este checkpoint convertido. Los resultados del modelo original SigLIP 2 SO400M pueden consultarse en el paper arXiv:2502.14786, pero no se reproducen aqui para no atribuir numeros no verificados a esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 1,65 GB; en precision completa (fp32) la huella ronda 1,7 GB, y en bf16/fp16 aproximadamente 0,9 GB, mas memoria para activaciones segun el tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16 con batches pequenos; A100/H100 para throughput alto o batches grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, etc.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox) es la via documentada; al ser pesos safetensors en layout JAX, no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI sin conversion. La carga admite `dtype=` y `device=` para precision y acelerador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parche | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitso400m16-256 | 412,6 M | 256 / 16 | no aplica | Apache 2.0 | safetensors (JAX) | Conversion no oficial para Meristax |
| google/siglip2-so400m-patch16-256 | ~400 M | 256 / 16 | no aplica | Apache 2.0 | safetensors (PyTorch) | Modelo original de Google, incluye torre de texto |
| google/siglip2-base-patch16-256 | ~90 M | 256 / 16 | no aplica | Apache 2.0 | safetensors (PyTorch) | Variante base, menor coste y calidad |
| google/siglip-so400m-patch14-384 | ~400 M | 384 / 14 | no aplica | Apache 2.0 | safetensors (PyTorch) | Generacion anterior, mayor resolucion |

La comparativa se limita a variantes de la familia SigLIP/SigLIP 2 porque la informacion disponible no incluye datos de rendimiento que permitan contrastar con otros encoders visuales (CLIP, DINOv2, etc.) de forma rigurosa.

## Limitaciones y advertencias

- Es un codificador de imagen unicamente: no genera texto ni realiza razonamiento; para tareas imagen-texto requiere el codificador de texto de SigLIP 2, que no forma parte de este repositorio.
- Conversion no oficial: el autor de la model card declara explicitamente que no es un release oficial de Google y que no implica endorsement.
- Sesgos: no documentados en la informacion proporcionada; al heredar los pesos de SigLIP 2, arrastra los sesgos del dataset de preentrenamiento original, cuya composicion no se detalla aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las similitudes imagen-texto pueden producir asociaciones erroneas en dominios alejados del entrenamiento.
- Limitaciones de idioma: el checkpoint no procesa texto; las capacidades multilingues del SigLIP 2 original dependen de su torre de texto.
- Licencia: Apache 2.0 permite uso comercial, pero los terminos pueden cambiar upstream; la model card recomienda comprobar la version vigente antes de usar. El LICENSE del repo es una instantanea de esos terminos y NOTICE contiene la atribucion requerida.
- Compatibilidad: los pesos estan en layout JAX/Equinox; no son intercambiables con checkpoints PyTorch sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitso400m16-256
- Modelo original: https://huggingface.co/google/siglip2-so400m-patch16-256
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Big Vision (Google Research): https://github.com/google-research/big_vision
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 (referencia upstream): https://huggingface.co/google/siglip2-base-patch16-256
