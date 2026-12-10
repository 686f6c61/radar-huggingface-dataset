# RhizomeResearch/dinov3-vits16-pretrain-lvd1689m

## Resumen

DINOv3 ViT-S/16 (LVD-1689M) es un modelo de visión por computador auto-supervisado desarrollado originalmente por Meta AI (Facebook Research) y convertido a JAX/Equinox por RhizomeResearch para su uso con la librería Meristax. Se trata de un Vision Transformer pequeño (ViT-S, 21,6 millones de parámetros) con parches de 16x16 píxeles, entrenado sobre el conjunto curado LVD-1689M de imágenes web. Su función es la extracción de características visuales densas de alta calidad, sin necesidad de etiquetas, lo que lo hace útil como backbone congelado para tareas downstream.

El modelo forma parte de la familia DINOv3, que escala el entrenamiento auto-supervisado DINO hasta un ViT de 7.000 millones de parámetros y posteriormente destila ese conocimiento en backbones más pequeños (ViT y ConvNeXt). La innovación clave es el "Gram anchoring", una técnica que mantiene la nitidez de las características densas a alta resolución, un problema clásico en los modelos auto-supervisados cuando se evalúan a resoluciones superiores a la de entrenamiento.

Esta ficha corresponde a una conversión independiente de los pesos oficiales de Meta a safetensors con el layout de parámetros de Meristax (JAX/Equinox). No es un lanzamiento oficial de los autores originales y conserva la licencia DINOv3, no las licencias MIT/Apache-2.0 de Meristax. Es relevante para equipos que trabajen en el ecosistema JAX y necesiten un extractor de características visuales ligero, sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), auto-supervisado DINOv3 con Gram anchoring |
| Parametros totales | 21.601.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite `dtype=` al cargar en Meristax) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | DINOv3 License (upstream, no MIT/Apache-2.0) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamaño del checkpoint | 86,4 MB |
| Tamaño del repo | 0,1 GB |
| Modalidad | visión (extracción de características de imagen) |
| Librería | meristax (JAX/Equinox) |
| Modelo base | facebook/dinov3-vits16-pretrain-lvd1689m |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeño (ViT-S) con parches de 16x16 píxeles y 21,6 millones de parámetros. Sigue el paradigma de entrenamiento auto-supervisado DINO, que combina autodestilación con un profesor y un alumno sobre múltiples aumentaciones de la misma imagen, sin necesidad de etiquetas. La familia DINOv3 introduce el Gram anchoring, que ancla las matrices de Gram de las características densas del alumno a las del profesor para evitar la degradación de la representación espacial cuando se evalúa a resoluciones superiores a la de entrenamiento.

El checkpoint LVD-1689M se entrenó sobre un conjunto curado de 1.689 millones de imágenes web (LVD-1689M). Existen variantes SAT-493M entrenadas sobre imágenes de satélite. Este ViT-S/16 es uno de los backbones pequeños obtenidos por destilación del modelo DINOv3 de 7.000 millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO (no aplicables a un modelo auto-supervisado de visión). La conversión a Meristax se realizó desde un archivo Equimo 2.0.0-a1 y se almacenó como safetensors, con verificación SHA-256 de cada archivo descargado.

## Capacidades

- Extracción de características visuales densas (dense feature extraction) de imágenes, adecuada para tareas de segmentación, detección y correspondencia.
- Extracción de embeddings globales por imagen para clasificación, recuperación (retrieval) y búsqueda por similitud.
- Características de alta calidad a alta resolución gracias al Gram anchoring, útiles para tareas densas que requieren detalle espacial.
- Aprendizaje auto-supervisado: no requiere etiquetas para producir representaciones, lo que facilita el transfer learning con pocos datos.
- Uso como backbone congelado en pipelines downstream (clasificación lineal, k-NN, segmentación con cabezas ligeras).
- Compatibilidad con JAX/Equinox y `jax.vmap` para procesamiento por lotes; carga con `dtype=` y `device=` para precisión y acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- Capacidades multilingües: no aplica (modelo sin modalidad de texto).

## Casos de uso

- Segmentación semántica con cabezas ligeras: usar las características densas del ViT-S/16 como entrada a un decodificador simple (por ejemplo, un MLP o un cabezal lineal) para segmentar imágenes médicas o de satélite; el Gram anchoring preserva detalle espacial a alta resolución, lo que mejora los bordes de segmentación.
- Búsqueda visual por similitud: extraer embeddings globales de un catálogo de imágenes y construir un índice vectorial para recuperación (retrieval) en aplicaciones de comercio electrónico o gestión de activos digitales, aprovechando que el modelo no requiere etiquetas.
- Clasificación con pocas muestras (few-shot): congelar el backbone y entrenar un clasificador lineal o k-NN sobre los embeddings; el entrenamiento auto-supervisado sobre 1.689 millones de imágenes proporciona representaciones transferibles con muy pocos ejemplos etiquetados.
- Detección de anomalías visuales en inspección industrial: comparar características densas de imágenes de productos frente a una referencia para localizar defectos; la resolución efectiva de las características densas permite detectar anomalías pequeñas.
- Preprocesamiento para modelos multimodales: usar el ViT-S/16 como codificador visual ligero (86,4 MB) en pipelines JAX que combinen visión y texto, reduciendo el coste de memoria frente a backbones mayores.
- Investigación en representaciones auto-supervisadas: servir como baseline reproducible en JAX/Equinox para comparar técnicas de destilación, Gram anchoring o evaluación a alta resolución, con verificación de integridad SHA-256 en la carga.
- Análisis de imágenes de satélite (con la variante SAT-493M, no este checkpoint): aunque este checkpoint es LVD-1689M (imágenes web), el mismo código Meristax permite cargar la variante de satélite para teledetección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 86,4 MB en safetensors; en fp32 ocupa aproximadamente 86 MB y en bf16/fp16 unos 43 MB. El consumo real de VRAM depende del tamaño del lote y de la resolución de entrada, no especificados en la información.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para lotes pequeños; A100, H100, RTX 4090, RTX 3090 o superiores ofrecen margen amplio para lotes grandes y alta resolución.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, etc.) e incluso en iGPU con suficiente memoria compartida para inferencia por lotes pequeños.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía oficial de esta conversión; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables). El modelo se carga con `meristax.from_pretrained(...)` o construyendo la arquitectura con `dinov3_vits16_pretrain_lvd1689m(pretrained=True)`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-vits16-pretrain-lvd1689m (este) | 21,6 M | visión | no disponible | DINOv3 License | Hugging Face (JAX/Equinox) |
| facebook/dinov3-vits16-pretrain-lvd1689m | 21,6 M | visión | no disponible | DINOv3 License | Hugging Face (upstream, PyTorch) |
| DINOv3 ViT-7B (familia) | 7.000 M | visión | no disponible | DINOv3 License | Meta AI (paper) |
| DINOv3 ConvNeXt (familia) | no disponible | visión | no disponible | DINOv3 License | Meta AI (paper) |

La comparación directa con otros backbones auto-supervisados (por ejemplo, DINOv2, CLIP o SigLIP) no está disponible en la información proporcionada; no se han incluido datos de rendimiento comparativo porque no se han publicado en la información disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión: no genera texto, no soporta tool calling ni razonamiento multi-paso; no debe evaluarse con benchmarks de lenguaje.
- Licencia DINOv3: los términos pueden cambiar upstream y deben consultarse antes de uso comercial; esta conversión no está endorsada por los autores originales y no hereda las licencias MIT/Apache-2.0 de Meristax.
- Conversión independiente: aunque se verifican los SHA-256 de los archivos, no es un lanzamiento oficial; posibles discrepancias con los pesos upstream no están cubiertas por los autores originales.
- Riesgo de sesgo: al entrenarse sobre imágenes web curadas (LVD-1689M), puede heredar sesgos de representación de ese corpus; no se documentan en la información proporcionada.
- Alucinación: no aplica en el sentido generativo, pero las características pueden producir falsos positivos en tareas de recuperación o detección si se usan sin umbral adecuado.
- Limitaciones de resolución: el Gram anchoring mitiga la degradación a alta resolución, pero no se especifica en la información la resolución nativa de entrenamiento ni el rango recomendado de evaluación.
- Sin datos de benchmarks: no se puede comparar su rendimiento con alternativas sin medir empíricamente en la tarea concreta.
- Dependencia del ecosistema JAX/Equinox: requiere la librería Meristax; no es directamente compatible con PyTorch sin conversión adicional.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/RhizomeResearch/dinov3-vits16-pretrain-lvd1689m
- Modelo upstream en Hugging Face: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- Paper DINOv3 (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
