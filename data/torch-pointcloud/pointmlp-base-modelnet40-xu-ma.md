# torch-pointcloud/pointmlp-base.modelnet40.xu-ma

## Resumen

PointMLP base (variante xu-ma) es un modelo de clasificación de nubes de puntos 3D publicado en el Hub bajo el identificador `torch-pointcloud/pointmlp-base.modelnet40.xu-ma`. Se trata de una conversión a la librería `torch-pointcloud` del PointMLP original de Ma et al. (ICLR 2022), un framework residual de tipo MLP con agrupación afín geométrica. Clasifica nubes de puntos de 3 coordenadas en una de las 40 categorías de ModelNet40.

El modelo tiene 13,27 millones de parámetros y una dimensión de características de 1024. Fue entrenado sobre ModelNet40 y declara una precisión global (OA) del 94,17 % y una precisión media por clase (mAcc) del 91,3 %. La relevancia practice de esta ficha está en su formato: al estar empaquetado como safetensors y registrado en `torch-pointcloud`, permite cargar el modelo con `tp.create_model(...)` en una sola llamada y extraer embeddings de 1024 dimensiones, sin depender del repositorio de entrenamiento original.

Es una pieza útil para pipelines de visión 3D: reconocimiento de objetos, recuperación de formas y preprocesado para tareas posteriores de segmentación o detección. El checkpoint pesa 0,1 GB y la licencia es Apache 2.0, lo que lo hace apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointMLP (residual MLP con geometric affine grouping), convertido desde ma-xu/pointMLP-pytorch |
| Parametros totales | 13.274.728 (≈ 13,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre nubes de puntos con número variable de puntos, ejemplo de la model card con 8.192 puntos) |
| Tipos de cuantizacion | No disponible (solo safetensors en precisión del repo) |
| Idiomas soportados | No aplica (modelo 3D, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: entrada de 3 canales (coordenadas x, y, z), 40 clases, 1024 características, repositorio de 0,1 GB, librería `torch-pointcloud`.

## Arquitectura y entrenamiento

PointMLP es un framework de clasificación de nubes de puntos basado en MLPs residuales y módulos de agrupación geométrica afín (`geometric affine grouping`). Cada bloque proyecta localmente las coordenadas de los vecinos mediante una transformación afín antes de aplicar el MLP residual, lo que permite modelar geometría local sin usar convoluciones ni operaciones de grafo como PointNet++. La red procesa la nube de puntos con resolución adaptativa y aplica *modulated linking*, que conecta el módulo de agrupación local con la rama de residuos. El checkpoint here tiene 13,2 M de parámetros y 1024 características en la cabeza de representación.

El entrenamiento se realizó sobre ModelNet40, un benchmark estándar de 12.311 modelos CAD (9.843 de entrenamiento y 2.468 de test) repartidos en 40 categorías. La model card no detalla el número de tokens equivalente, la composición del dataset más allá de ModelNet40, el esquema de aumento de datos ni si hubo etapas de RLHF, DPO o similares (no aplican en este dominio). Los pesos proceden de la conversión de `ma-xu/pointMLP-pytorch` (Apache-2.0).

## Capacidades

- Clasificación de nubes de puntos 3D en 40 categorías de ModelNet40 (entrada con coordenadas x, y, z).
- Extracción de embeddings de 1024 dimensiones mediante `forward_features` o `reset_classifier(num_classes=0)`.
- Entrada flexible: la model card muestra un ejemplo con 8.192 puntos y devuelve logits por lote.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no aplica.
- Capacidad especial: punto de entrada único para pipelines de visión 3D vía la librería `torch-pointcloud`.

## Casos de uso

- Reconocimiento de objetos 3D en escenas CAD o escaneos: el modelo clasifica directamente la nube de puntos en una de las 40 categorías de ModelNet40, útil para etiquetado automático de mallas y modelos.
- Recuperación de formas (shape retrieval): extraer los embeddings de 1024 dimensiones con `forward_features` y usarlos como índice vectorial para búsqueda por similitud entre geometrías.
- Preprocesado para tareas aguas abajo: usar las características de 1024 dimensiones como entrada para modelos de segmentación, detección o generación que trabajen con representaciones de nube de puntos.
- Control de calidad en escaneos industriales: clasificar piezas capturadas con LiDAR o escáneres estructurados para detectar categorías de producto o anomalías en líneas de producción.
- Clasificación en robótica y manipulación: los modelos PointMLP se usan típicamente para dar contexto geométrico a un brazo robótico antes de la planificación de agarre; el checkpoint cabe en 0,1 GB y puede ejecutarse en la propia estación.
- Pipeline de investigación en visión 3D: el repositorio de `torch-pointcloud` lo hace apto como baseline reproducible para comparar con PointNet, PointNet++ o arquitecturas más recientes.
- Clasificación en dispositivos con recursos limitados: al pesar 0,1 GB y tener 13,2 M de parámetros, puede servirse en GPUs consumer o incluso en CPU para inferencia por lotes pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| ModelNet40 | OA (precision global) | 94,17 % |
| ModelNet40 | mAcc (precision media por clase) | 91,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El contexto es un problema de clasificacion 3D, por lo que esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,1 GB (≈ 13,2 M de parámetros). En float32 ocupa en torno a 0,05 GB de pesos; con overhead de activaciones para lotes pequeños cabe en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño no requiere A100/H100 y funciona con RTX 4090, RTX 3090 o cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, sin restricciones relevantes por tamaño (depende más del número de puntos de la nube y del batch que del modelo).
- Opciones de despliegue: la model card documenta `torch-pointcloud` como librería de carga (`tp.create_model`). Opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de visión 3D basado en PyTorch; la integración esperada es la propia librería `torch-pointcloud` o un script PyTorch personalizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointMLP base (xu-ma) | 13,2 M | Nubes de puntos (ej. 8.192 puntos) | OA 94,17; mAcc 91,3 en ModelNet40 | Apache-2.0 | Hub de HF, librería `torch-pointcloud` |
| PointNet | no disponible | Nubes de puntos | no disponible en esta ficha | no disponible | no disponible |
| PointNet++ | no disponible | Nubes de puntos | no disponible en esta ficha | no disponible | no disponible |

No hay dos modelos comparables concretos con datos numéricos en la información disponible. Las alternativas clásicas de la misma categoría (PointNet, PointNet++, DGCNN) no se declaran aquí con métricas que permitan comparación directa, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentación de sesgos en la model card; como modelo entrenado unicamente sobre ModelNet40, su rendimiento fuera del dominio CAD puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido generativo; sin embargo, el clasificador siempre asigna una de las 40 clases aunque la entrada no pertenezca a ninguna, por lo que puede producir etiquetas incorrectas con alta confianza.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto. La entrada debe ser una nube de puntos con coordenadas x, y, z y, segun la model card, `normal` opcional.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribución; el peso original procede de `ma-xu/pointMLP-pytorch` (también Apache-2.0).
- Caveat para produccion: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`). Verifica el rendimiento en tu propio conjunto antes de desplegar.
- El repo no especifica preprocesado de normalización ni número de puntos recomendado más allá del ejemplo de la model card; la librería `torch-pointcloud` aplica el transform `info["transform"]` antes de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/pointmlp-base.modelnet40.xu-ma
- Paper PointMLP (arXiv 2202.07123): https://arxiv.org/abs/2202.07123
- Repositorio original ma-xu/pointMLP-pytorch: https://github.com/ma-xu/pointMLP-pytorch
- Librería torch-pointcloud / PyTorch PointCloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de la librería: https://doi.org/10.5281/zenodo.22159632
