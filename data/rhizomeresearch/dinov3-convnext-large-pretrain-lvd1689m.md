# RhizomeResearch/dinov3-convnext-large-pretrain-lvd1689m

## Resumen

DINOv3 ConvNeXt-Large (LVD-1689M) es un backbone de visión auto-supervisado desarrollado originalmente por Meta AI (equipo de DINOv3) y redistribuido aquí por RhizomeResearch como una conversión a JAX/Equinox para la librería Meristax. El modelo pertenece a la familia DINOv3, que escala el entrenamiento auto-supervisado DINO a un Vision Transformer de 7B parámetros y lo destila en una familia de backbones más pequeños, tanto ViT como ConvNeXt. Esta variante concreta es la ConvNeXt-Large preentrenada sobre el dataset LVD-1689M (imágenes web curadas).

El modelo no es un generador de texto ni un modelo multimodal generativo: es un extractor de características visuales (image-feature-extraction) pensado para producir embeddings densos de alta calidad que sirvan como base para tareas de visión por computador aguas abajo, como segmentación, detección, profundidad o clasificación. Su relevancia radica en que DINOv3 introduce el "Gram anchoring", una técnica que mantiene nítidas las características densas a alta resolución, lo que lo hace especialmente útil para tareas densas de predicción.

Esta conversión concreta tiene 196.230.336 parámetros (unos 196M, coherente con ConvNeXt-Large), se distribuye en safetensors con un tamaño de repo de 0,8 GB y se carga mediante la librería Meristax sobre JAX/Equinox. No es una release oficial de Meta, sino una conversión independiente que conserva la licencia upstream DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (backbone convolucional, familia DINOv3) |
| Parametros totales | 196.230.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto; entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es una ConvNeXt-Large, es decir, un backbone puramente convolucional con los bloques ConvNeXt modernizados (depthwise convolutions, normalización LayerNorm, activación GELU y diseño tipo inverted bottleneck). Dentro de la familia DINOv3, esta variante ConvNeXt se obtiene por destilación desde el ViT de 7B parámetros entrenado con DINO auto-supervisado, de modo que hereda las representaciones del modelo grande en una arquitectura convolucional más eficiente.

El preentrenamiento es auto-supervisado (sin etiquetas) sobre el dataset LVD-1689M, compuesto por imágenes web curadas. La innovación técnica central de DINOv3 es el Gram anchoring, que ancla las características densas durante el entrenamiento para evitar su degradación a medida que aumenta la resolución de entrada, manteniendo mapas de características nítidos y útiles para tareas densas. No se dispone de información sobre número exacto de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO (no aplicable a un modelo de visión auto-supervisado). La conversión a Meristax se validó comparando salidas con la implementación upstream, con un error absoluto máximo de 1,53e-05 y error absoluto medio de 1,7e-06.

## Capacidades

- Extracción de características visuales: genera embeddings globales y mapas de características densos a partir de imágenes.
- Tareas densas de visión: adecuado para segmentación semántica, estimación de profundidad, detección y correspondencia de píxeles gracias al Gram anchoring.
- Clasificación de imágenes mediante cabezas lineales o fine-tuning sobre los embeddings extraídos.
- Recuperación de imágenes (image retrieval) por similitud de embeddings.
- Base para modelos aguas abajo: sirve como backbone congelado o ajustable en pipelines de visión.
- Soporte de batching mediante `jax.vmap` (Meristax procesa un ejemplo no batcheado por llamada).
- Carga en precisión o dispositivo alternativo mediante `dtype=` y `device=`.
- No soporta tool calling, agentes, generación de texto, matemáticas ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Segmentación semántica de imágenes: usar los mapas de características densas del backbone como entrada a un decodificador ligero (por ejemplo, una cabeza lineal o un decoder tipo UPerNet) para segmentar clases en imágenes médicas, satelitales o de escena.
- Estimación de profundidad monocular: aprovechar las características densas de alta resolución para predecir mapas de profundidad en robótica o conducción asistida.
- Recuperación visual (image retrieval): indexar embeddings globales de un catálogo de imágenes y buscar por similitud vectorial en sistemas de búsqueda visual o comercio electrónico.
- Clasificación de imágenes con pocas etiquetas: congelar el backbone y entrenar una cabeza lineal sobre los embeddings, útil cuando el etiquetado es caro (por ejemplo, inspección de defectos industriales).
- Detección de objetos como backbone: integrar las características en un detector (tipo DETR o similar) para localizar objetos en imágenes de vigilancia o agricultura.
- Preprocesamiento para modelos multimodales: generar embeddings visuales que alimenten un LLM o un sistema de captioning en un pipeline multimodal.
- Análisis de imágenes satelitales: aunque esta variante está entrenada en LVD-1689M (web), sirve como base para fine-tuning en teledetección; para dominio satelital existe la variante SAT-493M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversión concreta. La model card solo reporta métricas de validación de la conversión (error absoluto máximo 1,53e-05 y error absoluto medio 1,7e-06 frente a la implementación upstream), no resultados de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 196M parámetros en fp32 (~785 MB de pesos) se requieren aproximadamente 1-2 GB de VRAM incluyendo activaciones para imágenes de resolución moderada; en bf16/fp16 baja a ~0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100/H100 para lotes grandes y alta resolución; RTX 4090 para prototipado rápido.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía nativa; al ser un backbone convolucional también puede exportarse a otros runtimes, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ConvNeXt-Large (esta conversión) | 196M | ConvNeXt | imagen | DINOv3 License | Hugging Face (RhizomeResearch) |
| facebook/dinov3-convnext-large-pretrain-lvd1689m | 196M | ConvNeXt | imagen | DINOv3 License | Hugging Face (oficial Meta) |
| DINOv3 ViT (familia) | hasta 7B | Vision Transformer | imagen | DINOv3 License | Hugging Face (oficial Meta) |
| DINOv2 (generación anterior) | ~300M (ViT-L) | Vision Transformer | imagen | Apache 2.0 (DINOv2) | Hugging Face |

La diferencia principal frente al modelo oficial de Meta es el runtime: esta versión usa JAX/Equinox vía Meristax, mientras que la oficial está pensada para PyTorch. Frente a DINOv2, DINOv3 mejora las características densas a alta resolución gracias al Gram anchoring y ofrece una variante convolucional (ConvNeXt) además de las ViT.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings visuales.
- Sesgos: al entrenarse sobre imágenes web curadas (LVD-1689M), puede heredar sesgos de representación de ese corpus (demográficos, geográficos, culturales).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir correspondencias erróneas en tareas de recuperación o clasificación fuera de distribución.
- Limitaciones de dominio: esta variante está entrenada en imágenes web; para teledetección conviene usar la variante SAT-493M.
- Restricciones de licencia: la DINOv3 License no es una licencia permisiva tipo MIT/Apache; conviene revisar los términos actuales antes de uso comercial, ya que pueden cambiar upstream.
- Esta conversión es independiente y no oficial: no cuenta con el aval de los autores originales de DINOv3.
- La API de Meristax procesa un ejemplo no batcheado por llamada; el batching requiere `jax.vmap`, lo que puede afectar al throughput si no se gestiona bien.
- No se documentan cuantizaciones ni optimizaciones de despliegue para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-convnext-large-pretrain-lvd1689m
- Modelo upstream oficial: https://huggingface.co/facebook/dinov3-convnext-large-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (conversión intermedia): https://huggingface.co/poiretclement/equimo
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
