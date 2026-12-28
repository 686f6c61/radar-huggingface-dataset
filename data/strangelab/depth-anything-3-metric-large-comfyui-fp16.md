# strangelab/Depth-Anything-3-Metric-Large-ComfyUI-FP16

## Resumen

Depth-Anything-3-Metric-Large-ComfyUI-FP16 es una conversión a FP16 del checkpoint DA3METRIC-LARGE de Depth Anything 3, preparada por el usuario strangelab para su uso directo en ComfyUI. El modelo realiza estimación de profundidad monocular métrica (profundidad en metros, no solo relativa) y reconstrucción de malla 3D a partir de una única fotografía, mediante los nodos de geometría integrados en ComfyUI 0.48.0 y posteriores.

El interés de esta ficha no reside en un nuevo modelo, sino en el empaquetado: reduce el archivo original de ComfyUI de 1.336.748.056 bytes a 668.404.900 bytes (un 50 % menos) manteniendo, según las pruebas del autor, mapas de profundidad y geometrías de malla idénticos byte a byte en 16 imágenes de interior de NYUv2 ejecutadas en FP16 sobre Apple M4 con MPS.

Es relevante para desarrolladores que despliegan pipelines de generación 3D o control de profundidad en ComfyUI y necesitan reducir el peso en disco y el tiempo de descarga sin renunciar a la precisión del checkpoint original, siempre que la precisión FP16 sea suficiente para su caso de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el checkpoint deriva de Depth Anything 3, tarea depth-estimation; no se detalla en la información proporcionada) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplicable (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP16 (este archivo); el original admite FP32 |
| Idiomas soportados | No disponible (modelo de imagen, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, archivo único para ComfyUI (`diffusion-single-file`) |
| Tamaño del archivo | 668.404.900 bytes (FP16) frente a 1.336.748.056 bytes del original |
| Tamaño del repositorio | 0,7 GB |
| Modelo base | depth-anything/DA3METRIC-LARGE |
| Relación con el modelo base | Quantized (FP16) |
| Pipeline | depth-estimation |
| Descargas / likes | 431 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia a la familia Depth Anything 3 en su variante Metric Large, orientada a profundidad métrica y reconstrucción geométrica. Tampoco se detallan en la documentación proporcionada los datos de entrenamiento, el número de tokens o imágenes, ni si hubo etapas de ajuste (RLHF, DPO u otras), algo que además no aplica de forma directa a un modelo de estimación de profundidad.

La innovación destacable de esta publicación es el proceso de conversión a FP16: el autor aplica una cuantización a media precisión que, en sus pruebas con PyTorch 2.15.0 MPS y ComfyUI 0.48.0 sobre Apple M4, produce mapas de profundidad brutos, vértices y caras de malla idénticos byte a byte a los del archivo original en precisión por defecto. En FP32 las mallas no coinciden exactamente (solo 7 de 16 arrays de caras coinciden) y el recuento de triángulos varía hasta en 8 unidades, con un empeoramiento máximo del error absoluto relativo escalado por mediana de 0,000106. Un detalle relevante del pipeline: el renderizador de ComfyUI muestrea píxeles para fijar el rango de visualización, por lo que las previsualizaciones no sembradas pueden variar; fijar la semilla hace que coincidan las 16.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una sola imagen (salida en metros tras aplicar la conversión de cámara indicada por los autores).
- Generación de mapas de profundidad visualizables (previsualización min-max) dentro de ComfyUI.
- Reconstrucción de malla 3D: conversión de la geometría estimada a malla con vértices y caras, con opción de decimación (por ejemplo, factor 4).
- Integración nativa con los nodos `Load Depth Anything 3`, `Run Depth Anything 3`, `Render Depth Anything 3` y `Convert DA3 Geometry to Mesh` de ComfyUI.
- Modo `mono` con control de resolución de entrada (504 en la configuración probada) y política de redimensionado `upper_bound_resize`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio: es un modelo puramente de imagen a geometría.

## Casos de uso

- Control de profundidad en pipelines de generación de imagen: usar el mapa de profundidad como condicionamiento en flujos de ComfyUI (por ejemplo, img2img con preservación de estructura) reduce la necesidad de modelo de profundidad adicional en VRAM y simplifica el grafo.
- Reconstrucción rápida de escena a partir de una foto única: el nodo `Convert DA3 Geometry to Mesh` con decimación 4 permite obtener una malla de decenas de miles de triángulos (70.340 triángulos en la imagen de ejemplo de 768 × 768) para prototipado de assets 3D.
- Previsualización de profundidad en herramientas creativas: artistas y diseñadores pueden obtener un mapa de profundidad de una imagen propia en una sola pasada en ComfyUI antes de decidir si merece la pena un refinamiento manual.
- Automatización de escenas interiores en flujos por lotes: con 16 imágenes de NYUv2 procesadas a 431 ms de mediana en Apple M4 MPS, el coste por imagen es bajo y adecuado para procesar lotes de imágenes de interior o de dataset de validación.
- Medición aproximada de distancias en interiores con cámara calibrada: aplicando la conversión de los autores (profundidad bruta multiplicada por la focal media en píxeles al tamaño de entrada dividida entre 300), el error relativo absoluto calibrado baja del 28,66 % al 8,52 % en la muestra de NYUv2, lo que permite estimaciones métricas razonables con calibración previa.
- Base para evaluación de rendimiento de modelos de profundidad: dado que el archivo FP16 produce salidas idénticas al original, sirve como referencia en tests de regresión de pipelines ComfyUI con menor consumo de disco.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados en el modelo-index). Evaluación sobre las primeras 16 imágenes de NYUv2 test (una por tipo de escena, índices 1, 9, 46, 56, 84, 153, 273, 284, 333, 351, 355, 411, 430, 462, 469 y 549), en ComfyUI 0.48.0 sobre Apple M4 con ejecución FP16 en MPS:

| Métrica | Valor |
|---|---|
| Imágenes de interior evaluadas | 16 |
| Tamaño del archivo original (bytes) | 1.336.748.056 |
| Tamaño del archivo FP16 (bytes) | 668.404.900 |
| Mapas de profundidad brutos idénticos | 16 de 16 |
| Mallas (vértices y caras) idénticas | 16 de 16 |
| Previsualizaciones por defecto idénticas sin semilla | 0 de 16 |
| Previsualizaciones min-max idénticas | 16 de 16 |
| Tiempo de inferencia mediano (precisión por defecto) | 432 ms (original) / 431 ms (FP16) |
| Error absoluto relativo escalado por mediana (FP16) | 6,88 % (ambos archivos, 0,068762) |
| Error absoluto relativo bruto asumiendo metros | 0,2866 (28,66 %) |
| Error absoluto relativo calibrado con intrínsecos redimensionados | 0,0852 (8,52 %) |

El autor advierte de que las imágenes de NYUv2 pueden solaparse con los datos de entrenamiento originales, que no se probaron escenas de exterior, BF16, CUDA ni otras versiones de ComfyUI, y que otros dispositivos pueden dar resultados distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un archivo safetensors de 668.404.900 bytes en FP16 (unos 668 MB de pesos), el pico de memoria sería del orden de 1 a 2 GB en resolución 504 y modo `mono`, aunque la información proporcionada no lo confirma.
- GPU recomendadas: no disponible; el autor solo reporta medidas en Apple M4 con MPS.
- Compatibilidad con GPU de consumo: no verificada en la documentación; el tamaño de pesos FP16 sugiere que podría ejecutarse en GPU de consumo, pero no hay prueba publicada.
- Opciones de despliegue: ComfyUI 0.48.0 o posterior con los nodos nativos `nodes_depth_anything_3.py`; comfy-kitchen 0.2.42 (en lugar de 0.2.43); PyTorch 2.15.0. No consta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 431 ms de mediana por imagen en Apple M4 MPS a resolución 504 (sin datos de throughput por lotes ni de otras plataformas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Depth Any. 3 Metric Large, NYUv2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-3-Metric-Large-ComfyUI-FP16 (esta ficha) | No disponible | No aplica | Según autor: 6,88 % escalado por mediana, 8,52 % calibrado, 431 ms en M4 MPS | Apache 2.0 | Hugging Face, ComfyUI single-file |
| Depth Anything 3 Metric Large original (ComfyUI) | No disponible | No aplica | Idénticos valores reportados (6,88 % y 8,52 %) | Apache 2.0 | Comfy-Org/Depth-Anything-3 |
| Depth Anything 3 (repositorio ByteDance-Seed) | No disponible en la información | No aplica | No disponible | No disponible en la información | GitHub |

No se dispone de datos comparativos con otros modelos de profundidad monocular (como Depth Anything 2, Zoedepth o MiDaS) en la información proporcionada; no se incluyen cifras que no estén respaldadas.

## Limitaciones y advertencias

- La muestra de evaluación es reducida (16 imágenes) y proviene de NYUv2, con posible solapamiento con los datos de entrenamiento. No se probaron escenas de exterior.
- No se estableció mejora de velocidad ni de memoria de trabajo: la única ventaja demostrada frente al original es el tamaño del archivo.
- Al cargar este archivo no se pueden recuperar los bits descartados: seleccionar FP32 después no restaura la precisión original.
- En FP32 las mallas no coinciden exactamente con las del original (7 de 16 arrays de caras), con diferencias de hasta 8 triángulos.
- Las previsualizaciones del renderizador de ComfyUI son no deterministas sin semilla fija, lo que puede confundir en pruebas de reproducibilidad.
- El error absoluto relativo bruto asumiendo metros es del 28,66 %; solo con calibración de cámara baja al 8,52 %. Sin calibración, la métrica metric-field no debe interpretarse como distancia real.
- Los resultados dependen del dispositivo: el autor declara explícitamente que otros dispositivos pueden dar resultados distintos y no se probaron CUDA ni BF16.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los términos del checkpoint base `depth-anything/DA3METRIC-LARGE` y la procedencia de los datos de NYUv2.
- Repositorio con 0 likes y 431 descargas: ecosistema de validación reducido, sin comunidad que haya replicado las pruebas del autor.
- No hay información sobre sesgos geográficos, demográficos o de dominio del modelo de profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-ComfyUI-FP16
- Archivo directo: ./depth_anything_3_metric_large_fp16.safetensors (dentro del repositorio anterior)
- Modelo base: depth-anything/DA3METRIC-LARGE
- Archivo original de ComfyUI: https://huggingface.co/Comfy-Org/Depth-Anything-3/blob/8265be070134dc7459217308cdc03109bde199b0/geometry_estimation/depth_anything_3_metric_large.safetensors
- Release de ComfyUI 0.48.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.48.0
- Nodos de Depth Anything 3 en ComfyUI: https://github.com/Comfy-Org/ComfyUI/blob/96489a738aa2b10cf8505d63348543d5d9e0595a/comfy_extras/nodes_depth_anything_3.py
- Preprocesado del renderizador: https://github.com/Comfy-Org/ComfyUI/blob/96489a738aa2b10cf8505d63348543d5d9e0595a/comfy/ldm/depth_anything_3/preprocess.py
- Repositorio ByteDance-Seed/Depth-Anything-3: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4/README.md
- Dataset NYUv2 (versión del autor): https://huggingface.co/datasets/dronefreak/NYUv2/tree/c459ef3391e7ae3c912b4aee49d6772660e4ddb4/data
- Calibración NYU RGB Depth: https://cs.nyu.edu/~fergus/datasets/toolbox_nyu_depth_v2.zip
