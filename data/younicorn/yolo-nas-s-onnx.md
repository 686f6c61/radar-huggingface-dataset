# Younicorn/yolo-nas-s-ONNX

## Resumen

`yolo-nas-s-ONNX` es un repositorio de grafos ONNX derivados de los pesos oficiales de YOLO-NAS Small (YOLO Neural Architecture Search), el detector de objetos de Deci AI publicado a traves de Ultralytics. El autor, Younicorn, exporta el modelo a tres precisiones (fp32, fp16 e int16 con activaciones A16W8) y los publica junto a los pesos externos necesarios (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime —Python, C++, C#, o en navegador via onnxruntime-web— pueda cargarlos directamente.

El valor practico del repositorio es la cuantizacion: la variante `int16` ocupa 14 MB frente a los 52 MB de `fp32` y mantiene una fidelidad coseno de 0.999 respecto al grafo de referencia, con un F1 de 69.47 % en COCO-val frente al 69.15 % del modelo original. La variante `fp16` ocupa 26 MB con fidelidad 1.000 y F1 de 66.75 %. El paquete esta pensado para despliegue en produccion en entornos con recursos limitados (NPU, CPU sin CUDA, WebNN o WASM en navegador).

La licencia AGPL-3.0 impuesta por los pesos base de YOLO-NAS es el principal condicionante legal para su adopcion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS Small (detector de objetos one-stage con neural architecture search); grafos ONNX exportados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa imagenes) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16 y pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano por precision | fp32: 52 MB · fp16: 26 MB · int16: 14 MB |
| Repositorio | 0.1 GB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Los grafos se obtienen directamente de `yolo_nas_s.pt` del repositorio de assets de Ultralytics. YOLO-NAS es una arquitectura de deteccion one-stage que combina bloques cuantizables (QSP y QCI, inspirados en los operadores cuantizables de TensorRT) con busqueda automatica de arquitectura y re-entrenamiento con alineacion de distribucion (distillation-aware ASR) para recuperar precision tras cuantizar. El repositorio publica el grafo `fp32` como referencia y deriva de el los grafos `fp16` e `int16` por conversion y cuantizacion.

No hay informacion en la model card sobre el dataset original, el numero de epochs, ni si hubo tecnicas de destilacion supervisada mas alla del propio entrenamiento oficial de Ultralytics. La card solo documenta la fidelidad de los grafos exportados respecto al `fp32`: `fp16` con 1.000 y `int16` con 0.999 en similitud coseno de salidas sobre entradas reales. Las metricas de calidad declaradas son F1 en COCO-val (69.15 % para `fp32`, 66.75 % para `fp16`, 69.47 % para `int16`) y un acuerdo de 99.64 % / 96.14 % en `coco-val-agreement` para `fp16`/`int16`.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas, clases y puntuaciones en formato estandar COCO.
- Variantes optimizadas por precision: `fp32` para maxima fidelidad, `fp16` para GPU/WebGPU, `int16` para NPU, WebNN, CPU y WASM.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, Rust y onnxruntime-web (navegador).
- Ejecucion en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o superior).
- No soporta tool calling ni generacion de texto (es un modelo de vision con salida de deteccion).
- Sin capacidades multilingues aplicables.
- Sin soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Deteccion de objetos en el borde (edge): la variante `int16` de 14 MB cabe en NPU y CPU sin CUDA, lo que permite ejecutar deteccion a baja latencia en dispositivos sin GPU dedicada, como camaras IP o mini-PCs industriales.
- Procesamiento en navegador sin backend: con onnxruntime-web 1.30 y WebGPU o WASM, el detector puede ejecutarse integramente en clientes, por ejemplo para anonimizar caras o etiquetar galerias antes de subirlas a un servidor.
- Inspeccion visual en linea de fabricacion: la inferencia a 38.4 imagenes/s en una RTX 4070 Ti con `fp32` permite analizar cadenas de montaje en tiempo real para detectar piezas ausentes o defectuosas mediante integracion en un pipeline C++ o Python.
- Control de aforo y seguridad: deteccion de personas en grabaciones o streams para estimar ocupacion, con la variante `fp16` (32.1 imagenes/s en GPU) como opcion equilibrada entre velocidad y precision.
- Preprocesado de datasets de vision: ejecutar deteccion automatica sobre corpus de imagenes para generar anotaciones preliminares y acelerar etiquetado, con la fidelidad de `fp16` (1.000) como garantia de que las cajas coinciden con el modelo original.
- Vigilancia de trafico y conteo de vehiculos: la F1 de ~69 % en COCO-val permite un primer filtrado en un pipeline con umbral de confianza ajustable, ejecutandose en contenedor ONNX Runtime sobre CPU multinucleo o GPU compartida.
- Aplicaciones de bajo consumo en asistentes de robotica: deteccion de obstaculos con el grafo `int16` (14 MB) en plataformas ARM con NPU integrada (WebNN, QNN, NNAPI), reduciendo la huella de memoria respecto a `fp32` en un factor de ~3.7x.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, usando ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | F1 COCO-val | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 52 MB | GPU, CPU, WebGPU, WASM | 69.15 % | referencia | 38.4 img/s (GPU) | 401 MB |
| fp16 | 26 MB | GPU, CPU, WebGPU, WASM | 66.75 % (acuerdo 99.64 %) | 1.000 | 32.1 img/s (GPU) | 319 MB |
| int16 (A16W8) | 14 MB | NPU, CPU, WebNN, WASM | 69.47 % (acuerdo 96.14 %) | 0.999 | no medido | no medido |

No se han publicado comparativas con otros modelos de deteccion (YOLOv8, RT-DETR, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria en inferencia (proceso completo, carga ligera): 401 MB con `fp32`, 319 MB con `fp16`. La variante `int16` no tiene medicion publicada.
- Velocidad en RTX 4070 Ti (12 GB): 38.4 img/s en `fp32` y 32.1 img/s en `fp16`. Con batch mayor o el pool de memoria por defecto de ONNX Runtime, el consumo crece.
- GPU compatibles: cualquier GPU NVIDIA con CUDA que soporte ONNX Runtime 1.29 (la RTX 4070 Ti es la referencia medida); A100, H100 o RTX 4090 no estan documentadas pero el modelo es lo bastante pequeno para caber en cualquier GPU moderna.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con >= 1 GB de VRAM; el limite lo marca el runtime y no el modelo.
- Despliegue: ONNX Runtime (Python `onnxruntime`, `onnxruntime-gpu`, `onnxruntime-web` 1.30+ para WebGPU/WASM), WebNN, NNAPI/QNN para NPU, `onnxruntime-genai` no aplica (modelo de vision). No hay soporte documentado de vLLM, llama.cpp ni Ollama, que estan orientados a LLMs.
- Latencia estimada: ~26 ms/imagen en `fp32` y ~31 ms/imagen en `fp16` a partir de las cifras de velocidad publicadas, con un solo proceso GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad objeto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-NAS Small ONNX (`Younicorn`) | no disponible | no aplica (vision) | F1 69.15 % COCO-val (fp32) | AGPL-3.0 | Hugging Face, 3 precisiones |
| YOLO-NAS Small `.pt` original (Ultralytics) | no disponible | no aplica | F1 69.15 % COCO-val | AGPL-3.0 | GitHub Ultralytics |
| YOLOv8s / YOLOv11s | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics, ampliamente distribuido |
| RT-DETR | no disponible | no aplica | no disponible | no disponible | Hugging Face / GitHub |

La tabla compara disponibilidad y licencia; los datos de benchmarks comparativos con YOLOv8 y RT-DETR no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de YOLO-NAS: cualquier uso en un servicio en red obliga a liberar el codigo fuente bajo la misma licencia, lo que descarta su uso en productos propietarios sin acuerdo adicional con Ultralytics.
- F1 en COCO-val de 69.15 % (`fp32`): es un modelo "Small"; para escenas densas o clases con muchos falsos positivos conviene subir a una variante mayor (Medium/Large) si se necesita mas precision.
- La variante `fp16` pierde 2.4 puntos de F1 frente a `fp32` (66.75 % vs 69.15 %), aunque la similitud coseno sea 1.000; la diferencia se concentra en las cajas con menor confianza.
- La variante `int16` mantiene o mejora el F1 pero solo se ejecuta en NPU, CPU, WebNN y WASM; no esta documentada su velocidad y no puede usarse con el proveedor CUDA.
- En navegador conviene importar `onnxruntime-web/webgpu` (1.30+). Con el proveedor WebGPU antiguo del paquete `onnxruntime-web` por defecto, algunos grafos `fp16` producen salidas incorrectas.
- El detector devuelve cajas y etiquetas COCO; la precision en clases poco representadas del dataset de entrenamiento original no esta documentada.
- El paquete no incluye tokenizadores, preprocesado ni postprocesado NMS; el usuario debe replicar el pipeline de Ultralytics (redimensionado a 640x640, escalado de cajas, NMS por clase) para obtener resultados equivalentes a los F1 publicados.
- Posible riesgo de alucinacion de detecciones en imagenes fuera de distribucion (fotografia aerea, imagen medica, escenas nocturnas), comun en todos los detectores COCO.
- El repositorio pesa 0.1 GB; los pesos externos (`*.onnx_data`) deben descargarse junto con el grafo `.onnx` correspondiente, no solo el fichero `.onnx`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo-nas-s-ONNX
- Pesos originales YOLO-NAS Small (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_s.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
