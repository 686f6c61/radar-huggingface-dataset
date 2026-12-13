# RhizomeResearch/dinov2-vitb14-reg

## Resumen

DINOv2 con registros (variante ViT-B/14) es un modelo de visión auto-supervisado desarrollado originalmente por Meta AI Research (Facebook Research) que aprende representaciones visuales genéricas sin necesidad de etiquetas. Esta ficha concreta, publicada por RhizomeResearch bajo el identificador `dinov2-vitb14-reg`, es una conversión independiente de los pesos oficiales de `facebook/dinov2-with-registers-base` al formato JAX/Equinox para la librería Meristax. No es un modelo generativo de texto: es un extractor de características visuales pensado para usarse congelado como backbone en tareas de clasificación, recuperación, segmentación y estimación de profundidad.

La arquitectura es un Vision Transformer (ViT) de tipo base con parches de 14x14 píxeles, es decir, un ViT-B/14, al que se le añaden los denominados tokens de registro introducidos en el trabajo *Vision Transformers Need Registers*. Estos tokens eliminan los artefactos de alta norma que aparecen en los mapas de características de los ViT y que degradan la calidad de las representaciones densas. El modelo se entrenó con auto-destilación auto-supervisada sobre 142 millones de imágenes curadas.

Su relevancia actual reside en que ofrece características visuales de propósito general que funcionan bien en modo congelado, lo que abarata enormemente el coste de adaptación a tareas concretas. Además, esta conversión concreta permite usar los pesos dentro del ecosistema JAX/Equinox mediante Meristax, algo poco habitual, ya que la mayoría de distribuciones de DINOv2 se ofrecen en PyTorch. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) con tokens de registro |
| Parametros totales | 86.583.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada típica 518x518 con parches 14x14) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo sin modalidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño base con parche de 14 píxeles. La innovación principal respecto al ViT original es la incorporación de tokens de registro: un conjunto de tokens adicionales que se concatenan a la secuencia de entrada y que absorben la información global que, de otro modo, se filtra hacia los tokens de parche y genera artefactos de alta norma en los mapas de atención. Esto mejora la calidad de las características densas, especialmente en tareas de segmentación y correspondencia.

El entrenamiento original de DINOv2 combina auto-destilación auto-supervisada con un objetivo de imagen a nivel y otro a nivel de parche, sobre un conjunto curado de 142 millones de imágenes. No se empleó RLHF ni DPO, ya que no es un modelo de lenguaje. La conversión de esta ficha traslada los pesos desde el archivo de Equimo 0.2.3 al layout de parámetros de JAX/Equinox, verificando cada archivo mediante SHA-256. No se documentan detalles adicionales sobre hiperparámetros de entrenamiento en la información proporcionada.

## Capacidades

- Extracción de características visuales de propósito general a partir de imágenes.
- Clasificación de imágenes usando el modelo congelado y un clasificador lineal o una cabeza ligera.
- Recuperación de imágenes (image retrieval) mediante similitud de embeddings.
- Segmentación semántica y de instancias cuando se combina con cabezas o métodos de segmentación que explotan las características densas.
- Estimación de profundidad monocular usando las características congeladas.
- Correspondencia densa entre imágenes y tareas de matching geométrico.
- Uso como backbone en pipelines de visión por computador con JAX/Equinox.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No es multilingüe en sentido lingüístico; opera exclusivamente sobre píxeles.

## Casos de uso

- Clasificación de imágenes con pocas etiquetas: se congelan las características del modelo y se entrena un clasificador lineal sobre ellas, lo que permite obtener resultados competitivos con muy pocos datos y sin ajustar los 86 millones de parámetros.
- Recuperación visual en catálogos: se generan embeddings de imágenes de producto y se indexan para búsqueda por similitud, aprovechando que las características funcionan bien sin fine-tuning.
- Segmentación de imágenes médicas o de satélite: se usan los mapas de características densas como entrada a una cabeza de segmentación ligera, beneficiándose de los tokens de registro para reducir artefactos.
- Estimación de profundidad en robótica: se emplea el backbone congelado para alimentar un decodificador de profundidad en un pipeline JAX, con despliegue en aceleradores.
- Detección de duplicados y near-duplicates en grandes repositorios de imágenes: los embeddings permiten agrupar imágenes visualmente similares sin entrenamiento adicional.
- Preprocesamiento para sistemas multimodales: se extraen características visuales que luego se conectan a un modelo de lenguaje en una arquitectura visión-lenguaje, sirviendo como encoder visual congelado.
- Análisis de cambios en imágenes de teledetección: se comparan embeddings de la misma zona en distintas fechas para detectar alteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni equivalentes de visión (ImageNet, ADE20K, etc.) para esta conversión concreta. Los resultados de referencia del modelo original DINOv2 ViT-B/14 con registros pueden consultarse en el paper arXiv:2304.07193 y en el repositorio oficial de Facebook Research, pero no se reproducen aquí porque no forman parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 346,4 MB en precisión original; en fp32 la huella en memoria ronda 350 MB, y en bf16/fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en bf16; A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060 son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas, dado el reducido tamaño del modelo.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; también puede desplegarse con el stack original de PyTorch usando los pesos oficiales de `facebook/dinov2-with-registers-base`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitb14-reg (esta ficha) | 86,6 M | ViT-B/14 con registros, JAX/Equinox | imagen 518x518 (parche 14) | Apache 2.0 | Hugging Face, librería Meristax |
| facebook/dinov2-with-registers-base | ~86 M | ViT-B/14 con registros, PyTorch | imagen 518x518 (parche 14) | Apache 2.0 | Hugging Face, repo oficial |
| facebook/dinov2-base | ~86 M | ViT-B/14 sin registros, PyTorch | imagen 518x518 (parche 14) | Apache 2.0 | Hugging Face, repo oficial |
| google/vit-base-patch16-224 | ~86 M | ViT-B/16 supervisado | imagen 224x224 | Apache 2.0 | Hugging Face |

La diferencia principal entre esta conversión y el modelo oficial es el framework: Meristax usa JAX/Equinox, mientras que el original usa PyTorch. La variante con registros mejora la calidad de las características densas frente a la versión sin registros. Los modelos comparables de la misma categoría (backbones ViT-B) tienen un tamaño de parámetros prácticamente idéntico, por lo que la elección depende del ecosistema y de si se necesitan registros.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo extrae características visuales.
- Sesgos conocidos: al entrenarse sobre 142 millones de imágenes curadas, puede heredar sesgos de representación demográficos y geográficos del dataset original; la model card no documenta un análisis específico de sesgos para esta conversión.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las características pueden producir similitudes engañosas en dominios muy alejados de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no hay contexto textual ni soporte multilingüe; la resolución de entrada está ligada al tamaño de parche 14x14.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que los términos pueden cambiar upstream y recomienda consultar la versión vigente en el repositorio oficial de DINOv2. Se requiere atribución según el NOTICE.
- Esta es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- La librería Meristax toma ejemplos no batcheados; es necesario usar `jax.vmap` para procesar lotes, lo que puede requerir adaptación en pipelines existentes.
- El número de descargas (32) y de likes (0) es muy bajo, por lo que el soporte comunitario y la validación externa son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitb14-reg
- Modelo base oficial: https://huggingface.co/facebook/dinov2-with-registers-base
- Repositorio oficial de DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
