# saola-ai/dinov3-vits16-onnx

## Resumen

`saola-ai/dinov3-vits16-onnx` es una exportación a ONNX del modelo de visión DINOv3 ViT-S/16 destilado sobre el conjunto LVD-1689M, originalmente publicado por Meta Platforms como `facebook/dinov3-vits16-pretrain-lvd1689m`. No es un modelo de lenguaje ni un modelo generativo: es un extractor de características de imagen basado en un Vision Transformer de tamaño pequeño (variante S con parches de 16x16) que produce un vector de 384 dimensiones por imagen a partir del token de clase.

Su relevancia práctica radica en que empaqueta el backbone en un único fichero ONNX (opset 17) con pesos sin modificar y una interfaz fija de entrada/salida, lo que permite desplegarlo en runtimes ligeros (ONNX Runtime, TensorRT, OpenVINO) sin depender de PyTorch ni del código original de Meta. El repositorio ocupa aproximadamente 0,1 GB y está pensado para tareas de extracción de características, recuperación de imágenes y clasificación con cabezales entrenados aparte.

Al tratarse de una exportación, las capacidades del modelo son las del backbone DINOv3 subyacente: representaciones visuales de propósito general, no generación de texto ni razonamiento multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), DINOv3 destilado |
| Parametros totales | no disponible (variante ViT-S; el dato exacto no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (el fichero publicado es float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin interfaz de texto) |
| Licencia | DINOv3 License (`dinov3-license`, fichero LICENSE.md incluido) |
| Formato de pesos | ONNX (opset 17), fichero `dinov3_vits16.onnx` |

Detalles de interfaz del grafo ONNX:

| Elemento | Valor |
|---|---|
| Entrada | `pixels`: N x 3 x 224 x 224, float32, RGB |
| Normalizacion | media ImageNet (0.485, 0.456, 0.406), desviacion (0.229, 0.224, 0.225) |
| Salida | `class_token`: N x 384, token de clase tras la layer norm final |
| SHA-256 del fichero | `1d0f0f8a455b4ce469e94064213b8f07203df8b11fb2acb25d02f1aa83d26081` |
| Commit de origen | `114c1379950215c8b35dfcd4e90a5c251dde0d32` |
| Modelo base | `facebook/dinov3-vits16-pretrain-lvd1689m` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia DINOv3 de Meta: un Vision Transformer con autoatención estándar y parches de 16x16 sobre imágenes de 224x224, entrenado con el objetivo de autoaprendizaje DINOv3 (destilación de representaciones densas de un modelo maestro). La variante publicada aquí corresponde al checkpoint destilado sobre LVD-1689M, un conjunto de aproximadamente 1689 millones de imágenes no etiquetadas.

La exportación a ONNX conserva los pesos sin cambios y recorta la salida al token de clase tras la normalización final, descartando las salidas de tokens de parche. El grafo se generó con opset 17 y no incorpora operaciones específicas de PyTorch, lo que facilita su ejecución en motores compatibles con ONNX. No se dispone de información sobre hiperparámetros de entrenamiento, número exacto de tokens/imágenes vistas, composición detallada del dataset ni si hubo fases de ajuste con datos etiquetados.

## Capacidades

- Extracción de características de imagen: genera un embedding de 384 dimensiones por imagen (token de clase normalizado).
- Recuperación de imágenes por similitud (image retrieval) usando los embeddings como representación.
- Clasificación lineal o con cabezal ligero sobre las características extraídas (k-NN, regresión logística, MLP).
- Segmentación y detección densa: el backbone DINOv3 es adecuado como extractor para cabezales de segmentación, aunque esta exportación solo expone el token de clase.
- Procesamiento por lotes: la dimensión N del tensor de entrada permite inferencia batched.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Recuperación visual en catálogos: indexar embeddings de 384 dimensiones de productos y recuperar los más similares mediante búsqueda vectorial (FAISS, pgvector). El modelo es adecuado por su tamaño reducido y su salida compacta.
- Moderación y deduplicación de imágenes: calcular embeddings de imágenes subidas y detectar duplicados o contenido casi idéntico por distancia coseno.
- Clasificación de imágenes con datos escasos: congelar el backbone ONNX y entrenar un clasificador lineal sobre los vectores de 384 dimensiones, útil cuando no hay presupuesto para fine-tuning completo.
- Búsqueda visual en aplicaciones móviles o edge: al ser un fichero ONNX de 0,1 GB y entrada fija de 224x224, puede ejecutarse en ONNX Runtime en dispositivos con recursos limitados.
- Preprocesado para pipelines de visión: usar el embedding como entrada de un modelo posterior (detección de anomalías, clustering no supervisado, recomendación visual).
- Control de calidad industrial: comparar embeddings de piezas frente a una referencia para detectar desviaciones, aprovechando la invariancia del backbone a cambios menores.
- Etiquetado asistido: agrupar imágenes no etiquetadas por similitud para priorizar revisiones humanas antes de entrenar un clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el fichero es float32, por lo que la huella en memoria es del orden de cientos de MB incluyendo activaciones, aunque el dato exacto no figura en la información proporcionada.
- GPU recomendadas: no disponible. Al ser un modelo pequeño y exportado a ONNX, es ejecutable en CPU y en GPU consumer (por ejemplo, RTX 4090) mediante ONNX Runtime, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se detalla el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT), TensorRT, OpenVINO y otros runtimes compatibles con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saola-ai/dinov3-vits16-onnx` | no disponible (ViT-S/16) | 224x224 px, salida 384 dim | no disponible | DINOv3 License | ONNX en Hugging Face |
| `facebook/dinov3-vits16-pretrain-lvd1689m` | no disponible (ViT-S/16) | 224x224 px | no disponible | DINOv3 License | Pesos originales en Hugging Face |
| Otros backbones ViT-S de visión | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base del que deriva esta exportación; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3 con restricciones de control de exportaciones y de uso final: es obligatorio revisar LICENSE.md antes de cualquier uso comercial o redistribución.
- Solo expone el token de clase: no hay salida de tokens de parche, por lo que no sirve directamente para tareas densas (segmentación, detección) sin un modelo adicional.
- Entrada fija de 224x224 px con normalización ImageNet concreta: cualquier desviación en el preprocesado degrada los embeddings.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones.
- Riesgo de sesgo heredado del dataset LVD-1689M, cuya composición no se detalla en la información disponible.
- No se han publicado métricas de rendimiento ni evaluaciones en este repositorio, por lo que no hay garantía documentada de calidad en dominios específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saola-ai/dinov3-vits16-onnx
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Licencia DINOv3: LICENSE.md incluido en el repositorio del modelo
