# strangelab/disk-lightglue-kornia-fp16-storage

## Resumen

`disk-lightglue-kornia-fp16-storage` es un paquete de pesos para Kornia que reúne el detector de puntos clave DISK y el emparejador LightGlue en un único archivo `model.safetensors`. Lo publica el usuario `strangelab` con el objetivo de reducir el coste de descarga de la ruta estándar de Kornia: el detector se almacena en float32 y el emparejador en float16, de modo que el conjunto pesa 28,17 MB frente a los 52,01 MB de los pesos originales.

No es un modelo generativo ni de lenguaje: es un componente de visión por computador para detección de puntos clave, correspondencia entre imágenes y estimación de homografías. Su relevancia práctica está en el ahorro de ancho de banda y almacenamiento en despliegues de registro de imágenes sobre CPU, sin pérdida apreciable de exactitud según las mediciones del autor.

El paquete suma 12.977.003 parámetros según los metadatos del Hub, se distribuye bajo licencia Apache 2.0 y se integra con la API `kornia.feature` (DISK y LightGlue). No incluye tokenizador, plantilla de chat ni capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de puntos clave (DISK) y transformer de emparejamiento de puntos clave (LightGlue) |
| Parametros totales | 12.977.003 (suma de detector y emparejador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Pesos almacenados en float32 (detector) y float16 (emparejador); Kornia ejecuta ambos modulos en float32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Libreria | kornia |
| Pipeline | keypoint-detection |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |

## Arquitectura y entrenamiento

El paquete combina dos componentes independientes. El detector DISK proviene del checkpoint de profundidad del proyecto DISK (EPFL CVLab) y produce puntos clave con descriptores de 128 dimensiones. El emparejador LightGlue corresponde al release de LightGlue para DISK y se instancia en Kornia con `features.LightGlue(features=None, input_dim=128)`. LightGlue es un transformer que aprende a emparejar descriptores mediante atención cruzada entre ambos conjuntos de puntos.

El autor no documenta un entrenamiento propio: el trabajo consiste en reempaquetar los pesos originales en un único archivo safetensors, con el detector en float32 y el emparejador en float16, y en validar que la inferencia en float32 con Kornia mantiene los resultados. No se especifican datos de entrenamiento, número de tokens ni procesos de ajuste fino, porque el modelo no se ha reentrenado. La única innovación técnica destacable es el formato de almacenamiento compacto y la receta de carga verificada con versiones concretas de dependencias (torch 2.8.0, kornia 0.8.2, pillow 12.2.0, safetensors 0.8.0, huggingface-hub 1.33.0, opencv-python-headless 4.12.0.88).

## Capacidades

- Deteccion de puntos clave en imagenes RGB con el detector DISK, con control del numero de puntos (el ejemplo usa `n=2048` y `pad_if_not_divisible=True`).
- Extraccion de descriptores locales de 128 dimensiones por punto clave.
- Emparejamiento de descriptores entre dos imagenes mediante LightGlue, con soporte de tamanos de imagen como entrada.
- Estimacion de homografia a partir de las correspondencias, combinando el modelo con `cv2.findHomography` y RANSAC.
- Registro de imagenes con solapamiento, evaluado en el conjunto HPatches.
- Ejecucion en CPU sin GPU, con un peso total de 28,17 MB.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, agentes, capacidades multilingues ni procesamiento de audio.

## Casos de uso

- Registro de fotografias con solapamiento en aplicaciones de escritorio: el modelo empareja dos imagenes redimensionadas a 640x480 y devuelve una homografia que permite alinear una sobre otra; el peso de 28,17 MB lo hace viable en instalaciones de cliente sin GPU.
- Panoramicas y stitching: las correspondencias y la homografia por pares sirven de entrada a un pipeline de union de imagenes; el autor reporta 60 de 72 pares registrados con error medio de esquina proyectada inferior a cinco pixeles en HPatches.
- Alineacion de imagenes medicas o de satelite en entornos con ancho de banda limitado: al reducir la descarga a la mitad respecto a los pesos originales, el despliegue en dispositivos remotos o contenedores ligeros es mas rapido.
- Verificacion de duplicados y copias de imagenes: el emparejamiento de puntos clave con RANSAC permite decidir si dos imagenes muestran la misma escena aunque difieran en escala, rotacion o recorte.
- Realidad aumentada basada en marcadores naturales: la homografia estimada por par de fotogramas puede alimentar el seguimiento de una superficie plana en CPU.
- Automatizacion de control de calidad en fotografia de producto: comparar la imagen capturada con una referencia para detectar encuadres incorrectos mediante el numero de inliers de la homografia.
- Docencia y prototipado en vision por computador: el ejemplo de `match.py` incluido en la model card permite reproducir un pipeline completo de deteccion, emparejamiento y homografia con seis dependencias fijadas por version.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`). Evaluacion sobre HPatches con umbral de error medio de esquina proyectada inferior a cinco pixeles a 640x480.

| Metrica | Stock | Compacto (este paquete) |
|---|---|---|
| Peso de detector y emparejador (MB) | 52,01 | 28,17 |
| Pares registrados de 72 | 58/72 | 60/72 |
| Pares registrados en conjunto de confirmacion de 24 | 22/24 | 22/24 |

El autor indica que el paquete compacto conserva los 58 registros que la ruta estandar resolvia y anade dos mas en el conjunto principal. No se publican otras metricas (por ejemplo, precision de puntos clave, tiempo de inferencia o numero de inliers) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta el ejemplo en CPU (Mac con Arm); con 28,17 MB de pesos en disco y ejecucion en float32, el consumo de memoria es de decenas de MB, no de GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y cualquier GPU con soporte de PyTorch puede ejecutarlo.
- Cabe en GPU consumer: si, con margen amplio, aunque no es necesario.
- Opciones de despliegue: PyTorch con Kornia 0.8.2 y safetensors; el ejemplo usa `huggingface_hub.hf_hub_download` para obtener `model.safetensors`. No se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El ejemplo fija `torch.set_num_threads(4)`, `torch.set_num_interop_threads(1)` y `cv2.setNumThreads(4)`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en registro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disk-lightglue-kornia-fp16-storage | 12.977.003 | No aplica | 60/72 en HPatches; 22/24 en confirmacion | Apache 2.0 | Hugging Face, formato safetensors |
| DISK + LightGlue estandar en Kornia (stock) | No disponible | No aplica | 58/72 en HPatches; 22/24 en confirmacion | Apache 2.0 (segun fuentes originales) | Descarga de 52,01 MB |
| ETH-CVG/lightglue_disk (checkpoint Transformers) | No disponible | No aplica | No disponible | No disponible | Hugging Face, configuracion y cargador propios de Transformers |

La comparativa se limita a las variantes de DISK y LightGlue citadas por el autor; no hay datos de otros detectores o emparejadores (SuperPoint, SIFT, LoFTR) en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de HPatches son mediciones del autor marcadas como no verificadas; no hay evaluacion independiente.
- El umbral de exito es un error medio de esquina proyectada inferior a cinco pixeles a 640x480; el autor advierte de que las correspondencias y las homografias ajustadas pueden diferir respecto a la ruta estandar aunque el numero de registros coincida.
- El paquete no es compatible con el cargador de Transformers: requiere la receta de Kornia descrita en la model card. El checkpoint `ETH-CVG/lightglue_disk` tiene configuracion y cargador separados.
- El emparejador se almacena en float16 pero Kornia lo ejecuta en float32; no se documenta el comportamiento si se fuerza inferencia en float16.
- Las versiones de dependencias del ejemplo estan fijadas (torch 2.8.0, kornia 0.8.2, pillow 12.2.0, safetensors 0.8.0, huggingface-hub 1.33.0, opencv-python-headless 4.12.0.88); otras combinaciones no estan validadas.
- No hay datos sobre sesgos, dominios de imagen no evaluados (por ejemplo, imagenes medicas o nocturnas) ni comportamiento con imagenes sin solapamiento.
- Aunque la licencia del paquete es Apache 2.0, el autor indica que se incluyen las licencias de DISK y LightGlue; conviene revisarlas antes de un uso comercial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/disk-lightglue-kornia-fp16-storage
- Model card y mediciones: https://huggingface.co/strangelab/disk-lightglue-kornia-fp16-storage/blob/034f0d477e2c1ac10e98bffcc00f33024b1f145c/README.md
- Pesos DISK depth: https://github.com/cvlab-epfl/disk/blob/8dc6d4d65b47210f629e21ad1fbfb56944b11696/depth-save.pth
- Release de LightGlue: https://github.com/cvg/LightGlue/releases/tag/v0.1_arxiv
- Documentacion de Kornia (feature): https://kornia.readthedocs.io/en/latest/feature.html
- Datos de evaluacion HPatches: https://huggingface.co/datasets/vbalnt/hpatches/tree/594f211e80b75081ad84a396c93960c8653235f8
- Checkpoint equivalente para Transformers: https://huggingface.co/ETH-CVG/lightglue_disk
