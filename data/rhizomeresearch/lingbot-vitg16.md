# RhizomeResearch/lingbot-vitg16

## Resumen

lingbot-vitg16 es una conversión a JAX/Equinox de los pesos LingBot-Vision ViT-g/16, un backbone Vision Transformer auto-supervisado de 1.134 millones de parámetros (aproximadamente 1,1B) orientado a percepción espacial densa. Lo publica RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales en JAX/Equinox, y deriva del modelo original de robbyant (repo `robbyant/lingbot-vision-vit-giant`). El modelo no es generativo: se usa para extracción de características de imagen (`image-feature-extraction`), es decir, produce representaciones por parche con estructura espacial útil para tareas densas.

La familia LingBot-Vision va desde ViT-S/16 hasta este ViT-g/16 de 1,1B parámetros. El teacher ViT-g/16 se preentrena con masked boundary modeling, un objetivo centrado en bordes que genera características de parche espacialmente estructuradas sin perder semántica fuerte; los backbones menores se destilan de él. Este repositorio contiene únicamente el checkpoint del teacher, convertido al layout de parámetros de Meristax y almacenado en safetensors.

Es relevante porque ofrece una alternativa Apache 2.0, ejecutable en el ecosistema JAX, para extracción de features densas (segmentación, correspondencia, profundidad, flujo), un nicho tradicionalmente dominado por modelos en PyTorch. La conversión es independiente y no está respaldada por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), variante g/16 (parches de 16x16) |
| Parametros totales | 1.134.474.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; modelo de visión sin cabecera de texto) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer estándar en configuración giant con patch size 16, sin cabecera generativa: la salida son features por parche. El preentrenamiento es auto-supervisado con masked boundary modeling, un objetivo que enmascara y predice información en regiones de borde para forzar representaciones con estructura espacial fina, manteniendo al mismo tiempo buena semántica global. Los backbones menores de la familia (ViT-S/16 y superiores) se obtienen por destilación desde este ViT-g/16 teacher. El paper asociado es "Vision Pretraining for Dense Spatial Perception" (arXiv:2607.05247).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste supervisado o preferencias (no aplica RLHF/DPO en un backbone de visión). La conversión a Meristax se realizó desde un archivo Equimo 2.2.0, con verificación SHA-256 de cada fichero descargado; el modelo se construye sin asignar pesos aleatorios y se puede cargar directamente en otra precisión o dispositivo mediante `dtype=` y `device=`.

## Capacidades

- Extracción de características de imagen por parche (dense feature extraction) para percepción espacial.
- Representaciones espacialmente estructuradas gracias al objetivo de masked boundary modeling, adecuadas para tareas que requieren localización fina.
- Semántica global fuerte, útil como backbone congelado para clasificación o retrieval tras añadir una cabecera.
- Base para modelos de correspondencia densa, segmentación y estimación de profundidad o flujo (uso como encoder).
- Ejecución en JAX/Equinox con `jax.vmap` para procesar lotes; entrada de un único ejemplo sin batch.
- Carga en precisión alternativa (por ejemplo bf16/fp16) o en acelerador mediante argumentos de carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Segmentación semántica e instancias: usar los features por parche como entrada a una cabeza ligera de segmentación; la estructura espacial del objetivo de bordes reduce el coste de ajuste fino frente a backbones puramente semánticos.
- Correspondencia densa entre imágenes: extraer descriptores por parche de dos imágenes y emparejarlos para tareas de registro, stitching o seguimiento; el ViT-g/16 ofrece descriptores de alta dimensión con localización precisa.
- Estimación de profundidad monocular: congelar el backbone y entrenar un decodificador de profundidad sobre los features, aprovechando la sensibilidad a bordes para preservar discontinuidades.
- Búsqueda visual y retrieval: usar el pooling global de los features como embedding de imagen para índices vectoriales en catálogos o moderación de contenido.
- Preprocesado para pipelines de percepción en robótica: encoder congelado en JAX que alimenta políticas o módulos de planificación que ya corren en el ecosistema JAX, evitando conversiones cruzadas de framework.
- Investigación en representaciones auto-supervisadas: servir como teacher de referencia para destilar backbones menores (ViT-S/16 y superiores) o para estudiar el efecto del masked boundary modeling.
- Análisis de imágenes médicas o satelitales: extracción de features densas para detección de anomalías o cambio, con la ventaja de una licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 4,5 GB solo para pesos, más activaciones; en bf16/fp16, alrededor de 2,3 GB para pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y alta resolución; RTX 4090 (24 GB) para inferencia en bf16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 para un único ejemplo; con lotes grandes o resoluciones altas conviene 16-24 GB.
- Opciones de despliegue: Meristax (JAX/Equinox) como vía nativa; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un backbone de visión sin decodificador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-vitg16 | 1,13B | ViT auto-supervisado (features densas) | resolución no especificada | Apache 2.0 | Hugging Face (conversión JAX) |
| DINOv2 ViT-g/14 | ~1,1B | ViT auto-supervisado | 518x518 típico | Apache 2.0 (variantes) | Hugging Face, PyTorch |
| ViT-g/14 CLIP | ~1,0B | ViT + texto (contrastivo) | 224x224 típico | MIT / Apache según variante | Hugging Face |

La comparación con DINOv2 y CLIP se ofrece como referencia de categoría; no se dispone de resultados de benchmarks de lingbot-vitg16 para establecer una comparación cuantitativa. La diferencia principal frente a CLIP es que lingbot-vitg16 no tiene torre de texto, y frente a DINOv2, el objetivo de entrenamiento (masked boundary modeling) está optimizado para estructura espacial.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; cualquier uso conversacional requiere un modelo de lenguaje adicional.
- No se documentan sesgos específicos, pero al ser un backbone entrenado con datos no especificados, puede heredar sesgos de ese corpus en tareas de clasificación o retrieval.
- Riesgo de features poco fiables en dominios muy alejados del entrenamiento (imágenes médicas, satelitales, ilustraciones) sin ajuste fino previo.
- La resolución de entrada y el régimen de interpolación posicional no están documentados; usarlo fuera de la resolución nativa puede degradar la calidad de los features.
- Licencia Apache 2.0 heredada del upstream: permite uso comercial, pero los términos pueden cambiar en origen; conviene revisar la versión actual del LICENSE antes de desplegar.
- Es una conversión independiente, no una release oficial de los autores originales; no hay respaldo implícito ni garantías de paridad numérica exacta con el modelo PyTorch/Equimo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de producción.
- La librería Meristax es específica del ecosistema JAX/Equinox; integrarlo en stacks PyTorch requiere serialización intermedia o servir el modelo por separado.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/lingbot-vitg16
- Modelo upstream: https://huggingface.co/robbyant/lingbot-vision-vit-giant
- Repositorio LingBot-Vision: https://github.com/robbyant/lingbot-vision
- Paper: https://arxiv.org/abs/2607.05247
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/robbyant/lingbot-vision/blob/main/LICENSE
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
