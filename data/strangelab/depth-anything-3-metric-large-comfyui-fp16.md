# strangelab/Depth-Anything-3-Metric-Large-ComfyUI-FP16

## Resumen

Depth-Anything-3-Metric-Large-ComfyUI-FP16 es una conversión a FP16 del checkpoint Depth Anything 3 Metric Large, empaquetada como fichero único para su uso directo en ComfyUI. Lo publica el usuario strangelab y deriva del modelo original depth-anything/DA3METRIC-LARGE de ByteDance. Resuelve un problema muy concreto: el fichero oficial de ComfyUI ocupa 1.336.748.056 bytes y este lo reduce a 668.404.900 bytes, es decir, un ahorro de 668 MB sin pérdida observable de calidad en FP16.

El modelo es un estimador de profundidad monocular con escala métrica: a partir de una sola imagen genera un mapa de profundidad y, opcionalmente, una malla 3D. Está pensado para el nodo Load Depth Anything 3 de ComfyUI y se ejecuta con precisión FP16 de forma nativa. La relevancia de esta variante es logística más que algorítmica: facilita el despliegue en equipos con poco espacio de disco y agiliza la descarga, manteniendo resultados idénticos al original en el régimen de precisión que ComfyUI ya usa por defecto.

No se trata de un modelo de lenguaje ni de un transformer generativo de texto, sino de un modelo de visión para estimación de profundidad. Su licencia es Apache 2.0 y el repositorio ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 (estimacion de profundidad monocular metrica); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (este fichero); FP32 en el original |
| Idiomas soportados | no disponible (no aplica a entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DA3METRIC-LARGE. Se sabe que pertenece a la familia Depth Anything 3 de ByteDance y que su tarea es la estimacion de profundidad metrica a partir de una unica imagen, con salida de mapa de profundidad y malla 3D. El checkpoint aqui descrito es una conversion de precision: toma el fichero original de ComfyUI y lo guarda en FP16, sin reentrenamiento ni modificacion de pesos mas alla del redondeo de precision.

El autor documento el proceso de validacion: comparo ambos ficheros en un Apple M4 con PyTorch 2.15.0 sobre MPS y ComfyUI 0.48.0, usando comfy-kitchen 0.2.42. En FP16, los mapas de profundidad crudos, el cielo, los vertices y las caras de la malla coincidieron byte a byte en las 16 imagenes de prueba. En FP32 solo coincidieron exactamente siete arrays de caras, con diferencias de hasta ocho triangulos y un incremento maximo del error absoluto relativo escalado por mediana de 0,000106. No se establecio mejora de velocidad ni de memoria de trabajo: el beneficio es exclusivamente el tamano del fichero.

## Capacidades

- Estimacion de profundidad monocular metrica a partir de una sola imagen.
- Generacion de mapas de profundidad con normalizacion min-max para visualizacion.
- Conversion de la geometria estimada en malla 3D con vertices y caras.
- Integracion nativa con los nodos de ComfyUI: Load Depth Anything 3, Run Depth Anything 3, Render Depth Anything 3 y Convert DA3 Geometry to Mesh.
- Modo mono con resolucion configurable (por ejemplo 504) y estrategia upper_bound_resize.
- Conversion de profundidad cruda a distancias metricas mediante calibracion de camara (multiplicador basado en focales).
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Postprocesado de imagenes en ComfyUI: cargar una foto, ejecutar Run Depth Anything 3 en modo mono y renderizar el mapa de profundidad para usarlo como mascara o control en pipelines de difusion.
- Generacion de mallas 3D para prototipado: conectar la geometria a Convert DA3 Geometry to Mesh con decimation 4 para obtener una malla ligera a partir de una sola fotografia, util en previsualizacion de assets.
- Reconstruccion de escenas de interior: el modelo esta validado en imagenes indoor de NYUv2, por lo que encaja en tareas de modelado de habitaciones y objetos cercanos con escala metrica.
- Despliegue en equipos con almacenamiento limitado: al ocupar 668 MB frente a 1.336 MB del original, es adecuado para instalaciones en portatiles o contenedores con cuotas de disco ajustadas.
- Efectos de profundidad de campo y bokeh sintetico: el mapa de profundidad permite separar primer plano y fondo para aplicar desenfoque selectivo en edicion fotografica.
- Automatizacion headless de ComfyUI: el autor verifico el uso de los nodos integrados sin interfaz grafica, lo que permite integrar la estimacion en scripts por lotes para procesar catalogos de imagenes.
- Calibracion metrica en vision por computador: aplicando el multiplicador de focales indicado por los autores se obtienen distancias en metros, util para medicion aproximada en interiores.

## Benchmarks y rendimiento

Los datos proceden del model-index declarado por el autor, medidos sobre las primeras 16 imagenes de tipos de escena distintos del test de NYUv2, con ComfyUI 0.48.0 en Apple M4 MPS y ejecucion FP16. No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Imagenes de interior evaluadas | 16 |
| Tamano del fichero original (bytes) | 1.336.748.056 |
| Tamano de este fichero FP16 (bytes) | 668.404.900 |
| Mapas de profundidad crudos identicos | 16 de 16 |
| Mallas identicas (vertices y caras) | 16 de 16 |
| Previews por defecto identicos sin semilla | 0 de 16 |
| Previews min-max identicos | 16 de 16 |
| Error absoluto relativo escalado por mediana (media) | 0,068762 (6,88 %) |
| Error absoluto relativo crudo asumiendo metros | 0,2866 (28,66 %) |
| Error absoluto relativo con calibracion de camara | 0,0852 (8,52 %) |

El autor indica ademas un tiempo de inferencia mediano de 432 ms para el fichero original y 431 ms para este, sin mejora significativa. La discrepancia en previews sin semilla se atribuye al muestreo de pixeles del renderer para fijar el rango de visualizacion; al fijar la semilla, las 16 previews coinciden en FP16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero pesa 668 MB, por lo que la huella en memoria es del orden de centenares de MB en FP16.
- GPU recomendadas: no se han publicado recomendaciones oficiales. La validacion se hizo en Apple M4 con backend MPS.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del fichero, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: ComfyUI 0.48.0 con los nodos nativos de Depth Anything 3; el autor uso comfy-kitchen 0.2.42. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 431 ms medianos por imagen en el setup descrito (Apple M4 MPS, FP16).
- Throughput: no disponible.
- No se probaron CUDA, BF16 ni otras versiones de ComfyUI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| Depth-Anything-3-Metric-Large-ComfyUI-FP16 (este) | no disponible | no aplica | FP16 | Apache 2.0 | safetensors | 668 MB |
| Depth Anything 3 Metric Large original (ComfyUI) | no disponible | no aplica | FP32/FP16 | Apache 2.0 | safetensors | 1.336 MB |
| depth-anything/DA3METRIC-LARGE (Hugging Face) | no disponible | no aplica | no disponible | Apache 2.0 | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de otros estimadores de profundidad comparables (por ejemplo, MiDaS o Depth Anything v2). No disponible para alternativas externas.

## Limitaciones y advertencias

- Solo se valido en 16 imagenes de interior de NYUv2; no se probaron escenas de exterior.
- Las imagenes de evaluacion pueden solaparse con los datos de entrenamiento originales, lo que puede inflar las metricas.
- No se probaron BF16, CUDA ni versiones de ComfyUI distintas de la 0.48.0; los resultados en otras plataformas pueden diferir.
- Seleccionar FP32 tras cargar este fichero no recupera los bits descartados en la conversion.
- En FP32, este fichero no reproduce exactamente el original: solo coincidieron siete arrays de caras y los recuentos de triangulos difieren hasta en ocho.
- Los previews por defecto sin control de semilla no coinciden con el original; es necesario fijar semilla o usar normalizacion min-max.
- La profundidad cruda no esta en metros: requiere el multiplicador de calibracion de focales indicado por los autores (focal media en pixeles a la resolucion de entrada dividida por 300).
- El error absoluto relativo crudo sin calibracion es alto (28,66 %), lo que desaconseja usar la salida como distancia sin calibrar.
- No hay datos publicados sobre sesgos, ya que no procesa texto ni datos personales de forma directa, pero la estimacion puede degradarse en escenas no representadas en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original de ByteDance.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-ComfyUI-FP16
- Modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Fichero original de ComfyUI: https://huggingface.co/Comfy-Org/Depth-Anything-3/blob/8265be070134dc7459217308cdc03109bde199b0/geometry_estimation/depth_anything_3_metric_large.safetensors
- Repositorio oficial Depth Anything 3 (ByteDance): https://github.com/ByteDance-Seed/Depth-Anything-3
- Notas de conversion de profundidad a distancia del autor original: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4/README.md#L235
- Release de ComfyUI 0.48.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.48.0
- Nodos de Depth Anything 3 en ComfyUI: https://github.com/Comfy-Org/ComfyUI/blob/96489a738aa2b10cf8505d63348543d5d9e0595a/comfy_extras/nodes_depth_anything_3.py
- Preprocesado y muestreo de pixeles del renderer: https://github.com/Comfy-Org/ComfyUI/blob/96489a738aa2b10cf8505d63348543d5d9e0595a/comfy/ldm/depth_anything_3/preprocess.py#L81-L105
- Dataset NYUv2 usado en la evaluacion: https://huggingface.co/datasets/dronefreak/NYUv2/tree/c459ef3391e7ae3c912b4aee49d6772660e4ddb4/data
- Calibracion de camara NYU Depth v2: https://cs.nyu.edu/~fergus/datasets/toolbox_nyu_depth_v2.zip
