# strangelab/depth-anything-v2-small-fp16-storage

## Resumen

Depth Anything V2 Small en versión FP16 para almacenamiento es un export del modelo de estimación de profundidad monocular Depth Anything V2 Small, desarrollado originalmente por Lihe Yang y colaboradores y redistribuido por Strange Lab. El modelo resuelve el problema de estimar profundidad relativa a partir de una única imagen RGB, sin necesidad de calibración ni sensores adicionales, mediante la pipeline `depth-estimation` de Transformers.

La aportación de esta variante es puramente de almacenamiento y transferencia: convierte los pesos originales en float32 (99.173.660 bytes) a float16 (49.603.410 bytes), manteniendo la arquitectura y el preprocesado del modelo base. Según las mediciones del autor, la degradación es mínima: las decisiones de orden cercano/lejano coinciden con el modelo original en 393.035 de 393.051 pares, y la correlación de Spearman mínima por imagen es de 0,999994.

Es relevante para despliegues en entornos con ancho de banda limitado, dispositivos embebidos o pipelines de CPU donde el coste de descarga y almacenamiento importa, ya que reduce el tamaño del checkpoint a la mitad sin cambiar el código de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder ViT + decoder de profundidad, export nativo de Transformers) |
| Parámetros totales | 24.785.089 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | FP16 (almacenamiento); el modelo base está en FP32; existen ports ONNX FP16 (49,6 MB) y Q4F16 (19,1 MB) de onnx-community |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un export nativo de Transformers del Depth Anything V2 Small de Lihe Yang y colaboradores, publicado en el paper arXiv:2406.09414. La arquitectura subyacente es la de Depth Anything V2, que emplea un encoder basado en Vision Transformer y un decoder de profundidad que produce un mapa de profundidad inversa relativa. Esta variante concreta no introduce cambios arquitectónicos: conserva la arquitectura y el preprocesado del modelo base y solo convierte los pesos de float32 a float16 para almacenamiento.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de visión y la model card no los documenta. La innovación destacable de esta ficha es la reducción del checkpoint de 99.173.660 bytes a 49.603.410 bytes, con una pérdida de precisión medida muy baja en la tarea de ordenación de pares cercano/lejano.

## Capacidades

- Estimación de profundidad relativa monocular a partir de una única imagen RGB.
- Predicción de profundidad inversa relativa: valores mayores indican superficies más cercanas.
- Integración directa con la pipeline `depth-estimation` de Transformers.
- Compatible con `endpoints_compatible` según los tags del Hub.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.
- No dispone de escala absoluta de distancia: una sola imagen no proporciona métrica real.

## Casos de uso

- Estimación de profundidad en dispositivos con almacenamiento o ancho de banda limitado: el checkpoint de 49,6 MB frente a los 99,2 MB del original reduce el coste de descarga y despliegue en entornos embebidos, manteniendo la precisión de ordenación cercano/lejano.
- Procesamiento en CPU sin GPU: con tiempos medianos en caliente de 257 ms por inferencia en una ejecución local de CPU, es adecuado para pipelines por lotes o aplicaciones interactivas de baja frecuencia.
- Realidad aumentada y robótica indoor: la concordancia con el sensor de profundidad en 383.579 de 393.051 pares en el benchmark TUM RGB-D lo hace utilizable en escenas interiores tipo Kinect para oclusión y ordenación de objetos.
- Generación de mapas de profundidad para postprocesado de imagen: integrable en pipelines de Transformers para efectos de desenfoque selectivo, reiluminación o segmentación asistida por profundidad.
- Prototipado rápido en notebooks y entornos de investigación: la carga estándar en Transformers 4.51.3 expande los pesos a float32, por lo que el ahorro aplica a almacenamiento y transferencia, no a memoria en tiempo de ejecución.
- Evaluación comparativa de variantes cuantizadas: sirve como referencia FP16 frente a los ports ONNX FP16 y Q4F16 para medir el impacto de la cuantización en tareas de profundidad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el benchmark Strange Lab test — TUM RGB-D, 25 frames interiores de cinco secuencias:

| Métrica | Valor |
|---|---|
| Descarga de pesos (bytes) | 49.603.410 |
| Descarga de pesos de referencia (bytes) | 99.173.660 |
| Pares cercano/lejano ordenados como el sensor (de 393.051) | 383.579 |
| Decisiones que coinciden con el modelo original (de 393.051) | 393.035 |
| Mediana de inferencia en caliente en CPU (ms) | 257 |
| Mediana de inferencia en caliente del modelo original en CPU (ms) | 250 |
| Correlación de Spearman mínima por imagen (rejilla de 4 píxeles) | 0,999994 |

Comparativa declarada en la model card:

| TUM RGB-D, cinco secuencias | Stock Small | Compact Small |
|---|---|---|
| Archivo de pesos | 99.173.660 bytes | 49.603.410 bytes |
| Pares ordenados como el sensor | 383.585/393.051 | 383.579/393.051 |
| Mediana de inferencia en caliente en CPU | 250 ms | 257 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 24.785.089 parámetros, y en FP32 en tiempo de ejecución (comportamiento por defecto en Transformers 4.51.3) ocupa aproximadamente 99 MB de pesos, más activaciones.
- GPU recomendadas: no disponible; el autor solo reporta mediciones en CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: pipeline `depth-estimation` de Transformers (probado con transformers==4.51.3, torch y pillow en Python 3.11); ports ONNX FP16 y Q4F16 disponibles en onnx-community.
- Latencia y throughput estimados: mediana de 257 ms en caliente en una ejecución local de CPU para esta variante, frente a 250 ms del modelo original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/depth-anything-v2-small-fp16-storage | 24.785.089 | no disponible | 383.579/393.051 pares correctos en TUM RGB-D; 257 ms en CPU | Apache-2.0 | Hugging Face (Transformers) |
| depth-anything/Depth-Anything-V2-Small-hf (base) | no disponible en la información | no disponible | 383.585/393.051 pares correctos en TUM RGB-D; 250 ms en CPU | Apache-2.0 | Hugging Face (Transformers) |
| onnx-community/depth-anything-v2-small (ONNX FP16 / Q4F16) | no disponible | no disponible | no disponible | no disponible | Hugging Face (ONNX, 49,6 MB FP16 y 19,1 MB Q4F16) |

## Limitaciones y advertencias

- El modelo predice profundidad relativa inversa; no proporciona escala absoluta de distancia a partir de una sola imagen.
- Las mediciones del autor se realizaron sobre 25 frames de cinco secuencias del benchmark TUM RGB-D, con frames relacionados dentro de cada grabación y escenas interiores Kinect; la generalización a otros dominios no está verificada.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El ahorro de tamaño aplica a almacenamiento y transferencia: la carga estándar en Transformers 4.51.3 expande los pesos a float32, por lo que no se reduce la memoria en tiempo de ejecución.
- La conversión a float16 puede introducir diferencias numéricas menores; el autor reporta una correlación de Spearman mínima de 0,999994 por imagen, pero no se documentan otros escenarios.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- No dispone de capacidades de texto, agentes ni tool calling; no debe emplearse fuera de tareas de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/depth-anything-v2-small-fp16-storage
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Revisión upstream citada: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf/tree/5426e4f0f36572d16453bbda7a8389317b1bef99
- Paper: https://arxiv.org/abs/2406.09414
- Benchmark TUM RGB-D: https://cvg.cit.tum.de/data/datasets/rgbd-dataset
- Ports ONNX: https://huggingface.co/onnx-community/depth-anything-v2-small/tree/4472b7362082ad9968fee890ca0f1e5aca36b93d/onnx
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/depth-anything-v2-small-fp16-storage/blob/86665acd3d8c326507f4f55791b91239419c46af/README.md
