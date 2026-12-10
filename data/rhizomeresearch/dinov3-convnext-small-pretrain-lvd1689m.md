# RhizomeResearch/dinov3-convnext-small-pretrain-lvd1689m

## Resumen

DINOv3 ConvNeXt Small es la variante ConvNeXt-Small de la familia DINOv3, un conjunto de modelos de visión auto-supervisados desarrollados por Meta AI (Facebook Research). El modelo original, `facebook/dinov3-convnext-small-pretrain-lvd1689m`, se obtiene por destilación del modelo DINOv3 ViT de 7B parámetros hacia arquitecturas más pequeñas, en este caso una ConvNeXt, manteniendo la calidad de las representaciones densas mediante la técnica de Gram anchoring. Está entrenado sobre el conjunto LVD-1689M de imágenes web curadas.

El repositorio que nos ocupa, `RhizomeResearch/dinov3-convnext-small-pretrain-lvd1689m`, no es el modelo original de Meta, sino una conversión independiente de los pesos al ecosistema Meristax, una librería JAX/Equinox de modelos multimodales. Los pesos se han convertido al layout de parámetros de Meristax y se almacenan en safetensors, con verificación de integridad mediante SHA-256 y comparación numérica frente a la implementación upstream (error absoluto máximo de 2,46e-05).

El modelo resuelve el problema de extracción de características visuales de propósito general: produce embeddings densos de imagen útiles para clasificación, segmentación, detección y recuperación, sin necesidad de ajuste fino supervisado. Con 49,45 millones de parámetros y un pipeline de `image-feature-extraction`, es relevante para quienes trabajan en JAX y necesitan un backbone visual ligero y verificado, aunque su licencia DINOv3 impone restricciones comerciales que conviene revisar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura, destilada de DINOv3 ViT 7B) |
| Parámetros totales | 49.454.688 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada definida por la implementación) |
| Tipos de cuantización | no disponible (pesos en safetensors; la librería permite `dtype=` al cargar) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es una ConvNeXt Small, una red convolucional pura inspirada en el diseño de Vision Transformers modernos. El modelo no se entrena desde cero con supervisión: forma parte de la familia DINOv3, donde un ViT de 7B parámetros se entrena de forma auto-supervisada con el objetivo DINO y posteriormente se destila en backbones más pequeños, tanto ViT como ConvNeXt. La innovación clave es el Gram anchoring, que preserva la nitidez de las características densas a alta resolución durante la destilación, evitando el deterioro típico de los mapas de features en modelos comprimidos.

Los pesos LVD-1689M se entrenan sobre imágenes web curadas (el conjunto LVD-1689M), a diferencia de la variante SAT-493M, orientada a imagery satelital. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo auto-supervisado de visión). La conversión a Meristax preserva el comportamiento numérico del original, con una discrepancia media absoluta de 3,4e-06 frente a la implementación upstream.

## Capacidades

- Extracción de características visuales densas de imagen, adecuadas para tareas downstream de clasificación, segmentación y detección.
- Generación de embeddings globales de imagen para recuperación y búsqueda por similitud.
- Representaciones auto-supervisadas que funcionan como backbone congelado o para ajuste fino ligero.
- Soporte de procesamiento por lotes mediante `jax.vmap` (la API de Meristax toma un ejemplo no batcheado).
- Carga con control de precisión y dispositivo (`dtype=`, `device=`) para aceleradores.
- Verificación de integridad de pesos mediante SHA-256 en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación semántica y de instancias: usar los mapas de características densas del ConvNeXt como entrada a cabezas de segmentación ligeras, aprovechando el Gram anchoring para mantener bordes nítidos a alta resolución.
- Recuperación de imágenes (image retrieval): extraer embeddings globales y construir un índice vectorial para búsqueda por similitud en catálogos o archivos fotográficos.
- Clasificación de imágenes con pocas etiquetas: congelar el backbone y entrenar un clasificador lineal sobre las features, útil cuando el etiquetado es escaso.
- Detección de objetos en pipelines de visión: servir como extractor de features en un detector de dos etapas o como backbone en un framework de detección.
- Control de calidad industrial: detectar defectos visuales en líneas de producción comparando embeddings de referencia con los de piezas nuevas.
- Preprocesamiento para modelos multimodales: generar representaciones visuales que alimenten un modelo de lenguaje en un pipeline VLM dentro de un stack JAX.
- Investigación en representaciones auto-supervisadas: servir como baseline reproducible en JAX para comparar con variantes ViT de DINOv3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de validación de la conversión (error absoluto máximo 2,46e-05 y error absoluto medio 3,4e-06 frente a la implementación upstream), no resultados de tareas como ImageNet, ADE20K o COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 197,9 MB en safetensors; en fp32 ocupa aproximadamente 0,2 GB de memoria de pesos, más activaciones según resolución y tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp32; A100, H100 o RTX 4090 sobredimensionadas para este tamaño, útiles solo para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la resolución de entrada, el tamaño de lote y el acelerador.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-convnext-small-pretrain-lvd1689m | 49,45 M | ConvNeXt Small (JAX/Equinox) | imagen, resolución según implementación | DINOv3 License | Hugging Face (conversión independiente) |
| facebook/dinov3-convnext-small-pretrain-lvd1689m | 49,45 M | ConvNeXt Small (PyTorch) | imagen | DINOv3 License | Hugging Face (oficial) |
| DINOv3 ViT-Small (variante de la familia) | no disponible en la información | ViT Small | imagen | DINOv3 License | Hugging Face |
| CLIP ViT-B/32 | ~88 M (parte visual) | ViT + texto | imagen + texto | MIT (según variante) | Hugging Face |

La comparación directa con alternativas de la misma categoría (backbones visuales auto-supervisados) queda limitada por la ausencia de benchmarks en la información disponible. La diferencia principal frente al modelo oficial es el runtime (JAX/Equinox frente a PyTorch) y que se trata de una conversión no oficial, sin endorsement de Meta.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre imágenes web curadas (LVD-1689M), puede heredar sesgos de representación demográficos y geográficos presentes en esos datos; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las features pueden producir predicciones erróneas en dominios alejados de la distribución de entrenamiento (por ejemplo, imagery médica o satelital, para la que existe la variante SAT-493M).
- Limitaciones de contexto o idioma: es un modelo de visión sin capacidades lingüísticas; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: la DINOv3 License no es una licencia permisiva tipo MIT o Apache; impone condiciones para uso comercial que deben revisarse en el texto vigente, ya que los términos pueden cambiar upstream. No se debe asumir uso comercial libre.
- Conversión no oficial: este repositorio es una conversión independiente de RhizomeResearch, no una release de Meta; no hay endorsement implícito y la responsabilidad de validación recae en el usuario.
- Dependencia de la librería Meristax: el uso está atado a la API y versiones de esa librería; la interoperabilidad con el ecosistema PyTorch requiere conversión adicional.
- Verificación de integridad: la carga comprueba SHA-256, pero conviene validar el comportamiento numérico en el dominio propio antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-convnext-small-pretrain-lvd1689m
- Modelo upstream oficial: https://huggingface.co/facebook/dinov3-convnext-small-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
