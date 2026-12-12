# originbio/TinyPath

## Resumen

TinyPath es un modelo de extracción de características visuales (image feature extraction) especializado en imágenes de histopatología, desarrollado por el usuario originbio. Se distribuye como un wrapper de `timm` dentro del ecosistema `transformers`, con pesos en safetensors y código personalizado, y está pensado para servir como extractor de representaciones de parches o tejidos en pipelines de patología computacional.

El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con un total de 103.630.848 parámetros (aproximadamente 103,6 M), lo que lo sitúa en la gama compacta de modelos visuales. Su construcción se apoya en técnicas de poda (pruning) y destilación de conocimiento (knowledge distillation), según indican las etiquetas del repositorio, lo que apunta a un modelo derivado de uno mayor y comprimido para reducir coste computacional manteniendo capacidad representacional.

Es relevante en el contexto de la patología digital porque los extractores genéricos (ImageNet) no capturan bien las particularidades morfológicas del tejido teñido con H&E u otras tinciones. TinyPath ofrece una alternativa ligera y de licencia Apache 2.0 para tareas de recuperación de imágenes, clasificación downstream o clustering de parches. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con wrapper de timm |
| Parametros totales | 103.630.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual definido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TinyPath es un Vision Transformer empaquetado como `timm_wrapper` dentro de `transformers`, con código personalizado (`custom_code`) necesario para cargarlo. Las etiquetas del repositorio indican que se ha obtenido mediante poda (pruning) y destilación de conocimiento (knowledge distillation), lo que sugiere que un ViT de mayor tamaño actuó como profesor y que la poda redujo el número de parámetros o cabezas hasta los ~103,6 M finales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de ajuste fino supervisado o preferencias.

El dominio declarado es la histopatología y patología digital. No se detalla si el preentrenamiento fue auto-supervisado (DINO, MAE, SimCLR) o supervisado con etiquetas de tejido; tampoco se documentan innovaciones como atención lineal o decodificación especulativa, que en un modelo de extracción de características no resultarían aplicables. Los artículos referenciados en las etiquetas (arXiv:2501.16239 y arXiv:2608.17872) son las fuentes técnicas a consultar para detalles de entrenamiento, aunque su contenido no se incluye en la información proporcionada.

## Capacidades

- Extracción de características visuales a partir de imágenes de histopatología (parches o imágenes completas).
- Generación de embeddings de imagen aptos para tareas downstream: clasificación de tejido, recuperación por similitud, clustering y detección de anomalías.
- Integración con `transformers` mediante `AutoModel` y con `timm` a través del wrapper correspondiente.
- Uso como backbone congelado o ajustable en pipelines de aprendizaje profundo.
- Soporte de procesamiento por lotes de imágenes (batch inference) propio de la librería `transformers`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de feature extraction.

## Casos de uso

- Recuperación de imágenes patológicas (content-based image retrieval): usar los embeddings de TinyPath para indexar parches de tejido en una base vectorial y recuperar casos morfológicamente similares en un visor de patología digital.
- Clasificación de tejido downstream: congelar el backbone y entrenar una cabeza lineal sobre los embeddings para distinguir tipos de tejido o regiones tumorales frente a sanas, con un coste de ajuste bajo gracias a los ~103 M de parámetros.
- Clustering no supervisado de parches: agrupar miles de parches de una biopsia completa (WSI) por similitud de embedding para descubrir patrones morfológicos o priorizar regiones de revisión por el patólogo.
- Detección de artefactos y control de calidad: entrenar un clasificador ligero sobre los embeddings para identificar parches desenfocados, con pliegues o con tinción deficiente antes de pasarlos a un modelo diagnóstico.
- Pre-filtrado en pipelines de WSI: usar TinyPath como extractor rápido y barato para descartar regiones de fondo o tejido irrelevante antes de aplicar modelos más pesados, reduciendo el cómputo total.
- Búsqueda de casos similares en archivos hospitalarios: construir un motor de similitud sobre la base de datos de biopsias históricas para apoyar la revisión de casos raros o la docencia.
- Baseline para investigación en patología computacional: servir de referencia ligera y reproducible (licencia Apache 2.0) frente a extractores genéricos tipo ImageNet en experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,4-0,5 GB solo para pesos; en FP16/BF16 aproximadamente 0,2 GB. El consumo real dependerá del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para lotes moderados; RTX 3060/4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es lo bastante pequeño como para ejecutarse también en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660 en adelante, RTX 20xx/30xx/40xx).
- Opciones de despliegue: `transformers` (con `trust_remote_code=True` por el código personalizado), `timm` como wrapper nativo, y exportación a ONNX o TorchScript para servir con Triton u otros runtimes. vLLM y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un ViT de ~103 M de parámetros, se espera un throughput alto en GPU moderna, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto / entrada | Licencia | Acceso |
|---|---|---|---|---|---|
| TinyPath | ~103,6 M | Histopatología | Imagen (ViT) | Apache 2.0 | Gated en HF |
| ViT-B/16 (ImageNet) | ~86 M | Visión general | Imagen 224x224 | Apache 2.0 (timm) | Abierto |
| CTransPath | ~27 M | Histopatología | Imagen (Swin) | Uso no comercial | Abierto con condiciones |
| UNI (ViT-L) | ~307 M | Histopatología | Imagen 224x224 | No comercial | Gated en HF |

La comparación con CTransPath y UNI se ofrece a título orientativo por categoría (extractores en patología); no se dispone de resultados de benchmarks de TinyPath que permitan una comparación cuantitativa rigurosa. Los parámetros de los modelos de referencia son aproximados y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la integración automatizada.
- Requiere `trust_remote_code=True` por el uso de código personalizado (`custom_code`), lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni la composición del dataset, lo que dificulta evaluar sesgos de dominio (tinciones, escáneres, poblaciones o centros concretos).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de representaciones poco fiables fuera de la distribución de entrenamiento (por ejemplo, otras tinciones o modalidades de imagen médica).
- Modelo puramente visual: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Al ser un extractor de características, no produce diagnósticos por sí mismo; cualquier uso clínico requiere validación regulatoria y supervisión profesional.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que las condiciones del acceso gated no añadan restricciones adicionales.
- Solo 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado, sin evidencia comunitaria de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/originbio/TinyPath
- Paper referenciado (arXiv:2501.16239): https://arxiv.org/abs/2501.16239
- Paper referenciado (arXiv:2608.17872): https://arxiv.org/abs/2608.17872
- Librería timm: https://github.com/huggingface/pytorch-image-models
- Documentación de transformers: https://huggingface.co/docs/transformers
