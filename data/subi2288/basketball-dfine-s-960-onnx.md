# subi2288/basketball-dfine-s-960-onnx

## Resumen

`basketball-dfine-s-960-onnx` es un modelo de deteccion de objetos basado en D-FINE-Small, ajustado (fine-tuning) por el usuario `subi2288` para escenas de baloncesto en pista cubierta y exportado a ONNX con pesos en FP16. Detecta tres clases: balon (`0`), aro (`1`) y persona (`2`), con una resolucion de entrada nativa de 960 x 960 px RGB en formato NCHW `float32`.

El modelo parte de `ustc-community/dfine-small-coco` (Apache-2.0) y se presenta como una evolucion de la version anterior a 640 x 640 (`basketball-dfine-s-640-onnx`), con ajuste nativo a 960 x 960 y un conjunto curado de fotogramas FIBA de pista cubierta. Segun la model card, mejora el `ball AP@50` en gimnasios no vistos de 0.662 a 0.681 y el Best-F1 de 0.774 a 0.791, manteniendo un peso de 20.05 MiB.

Su relevancia practica radica en el equilibrio entre precision y coste: un detector especializado de ~20 MiB, ejecutable en CPU, CUDA y WebGPU, con latencia de ~38.3 ms por fotograma en una RTX 2060, orientado a analitica deportiva de video en tiempo casi real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-Small (detector basado en transformer, derivado de `ustc-community/dfine-small-coco`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (almacenamiento de pesos); E/S en FP32 |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dfine-s-ball-960-fp16.onnx`, 20.05 MiB) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Resolucion de entrada | 960 x 960 RGB, escalado a [0, 1], NCHW `float32` |
| Salidas | `logits` (1, 300, 3) con clases 0=ball, 1=rim, 2=person; `pred_boxes` (1, 300, 4) en `cx, cy, w, h` normalizados |
| Latencia de inferencia | ~38.3 ms/fotograma en NVIDIA RTX 2060 (6 GB, CUDAExecutionProvider) |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

La arquitectura base es D-FINE-Small, un detector de objetos de la familia D-FINE que emplea un enfoque de transformer de deteccion con refinamiento de cajas. La exportacion a ONNX utiliza almacenamiento de pesos en FP16 con entradas y salidas en FP32, y funciones Sin/Cos normalizadas en `float32` para garantizar compatibilidad con CPU. El modelo produce hasta 300 detecciones por imagen con logits por clase y cajas normalizadas.

El ajuste se realizo sobre `ustc-community/dfine-small-coco` con imagenes de baloncesto en pista cubierta, incluyendo fotogramas FIBA curados para casos dificiles y datos con licencia CC-BY 4.0 (`kenantabak/evren-basketball-court-5class-detection-tr`). La evaluacion se llevo a cabo sobre un conjunto interno de validacion cruzada entre instalaciones: 115 fotogramas 1080p verificados manualmente en 6 gimnasios no vistos, con 121 balones anotados como verdad de referencia y cero fotogramas de esas instalaciones en entrenamiento. No se detallan en la informacion disponible el numero total de imagenes de entrenamiento, el numero de epocas, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas.

## Capacidades

- Deteccion de objetos en imagenes RGB de 960 x 960 px con tres clases: balon, aro y persona.
- Salida de hasta 300 detecciones por fotograma con puntuacion por clase y cajas normalizadas (`cx, cy, w, h`).
- Inferencia en CPU, CUDA y WebGPU mediante ONNX Runtime.
- Procesamiento de video fotograma a fotograma para analitica deportiva.
- Compatibilidad con umbrales de confianza configurables (la model card recomienda 0.50 para mejor F1; 0.45 para alta recall y 0.55 para alta precision).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, multilingue ni audio.

## Casos de uso

- Seguimiento de balon en retransmisiones de baloncesto: el modelo detecta el balon con un error de centro de 1.46 px a `conf >= 0.50` en gimnasios no vistos, lo que permite alimentar un tracker posterior (la model card sugiere un tracker parabolico de doble umbral, 0.55 para nacimiento de pista y 0.28 para bloqueo con compuerta) y reconstruir trayectorias de tiro.
- Analitica tactica automatizada: la deteccion simultanea de personas, balon y aro permite calcular posesion, distancia al aro y ocupacion de zonas sin anotacion manual, procesando video 1080p o 720p de camaras cenitales o laterales de gimnasio.
- Estadisticas de tiro y efectividad: combinando la deteccion del balon y del aro con el tracker, se pueden contar intentos y aciertos por posesion en partidos grabados, con la precision declarada de 93.3% a `conf >= 0.50`.
- Arbitraje asistido y revision de jugadas: la deteccion de balon y persona con alta precision (`conf >= 0.55`, 95.2% de precision) sirve para localizar fotogramas clave en los que revisar posibles violaciones o contactos.
- Procesamiento en el borde (edge) o en navegador: al ser un ONNX de 20.05 MiB compatible con WebGPU y CPU, puede desplegarse en dispositivos sin GPU dedicada o en aplicaciones web para analisis de video en directo de baja latencia.
- Generacion automatica de clips y resumenes: integrado en un pipeline de video, el detector permite segmentar automaticamente momentos con presencia de balon cerca del aro para generar highlights o clips de entrenamiento.
- Entrenamiento y evaluacion de modelos superiores: las detecciones de este modelo pueden usarse como pseudoetiquetas para preentrenar trackers o modelos de reconocimiento de acciones en baloncesto.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto interno de validacion cruzada entre instalaciones (115 fotogramas 1080p verificados manualmente en 6 gimnasios no vistos, 121 balones como verdad de referencia):

| Punto de operacion | ball AP@50 | Precision | Recall | F1 | Error de centro |
|---|---:|---:|---:|---:|---:|
| conf >= 0.45 (alta recall) | 0.681 | 85.3% | 71.9% | 0.780 | 1.51 px |
| conf >= 0.50 (recomendado / mejor F1) | 0.681 | 93.3% | 68.6% | 0.791 | 1.46 px |
| conf >= 0.55 (alta precision) | 0.681 | 95.2% | 65.3% | 0.775 | 1.49 px |

Comparacion declarada frente a la version anterior a 640 x 640 (`basketball-dfine-s-640-onnx`):

| Metrica | v1 (640 x 640) | v2 (960 x 960) |
|---|---:|---:|
| ball AP@50 en gimnasios no vistos | 0.662 | 0.681 |
| Best-F1 | 0.774 | 0.791 |
| Recall a alta precision (conf >= 0.55) | no disponible | +7.4% respecto a v1 |
| Tamano del modelo | 20.05 MiB | 20.05 MiB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, COCO, FIBA oficial o comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 20.05 MiB en FP16 y la entrada es de 960 x 960 x 3 en FP32, por lo que el consumo de memoria es bajo y cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: la model card reporta ~38.3 ms/fotograma en una NVIDIA RTX 2060 de 6 GB con CUDAExecutionProvider. No se han publicado mediciones en A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU consumer: si, incluida la RTX 2060 de 6 GB citada; tambien es ejecutable en CPU y WebGPU segun la model card.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` y `CPUExecutionProvider`; la model card menciona compatibilidad con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: ~38.3 ms/fotograma (~26 FPS) en RTX 2060 con CUDAExecutionProvider. No se han publicado cifras para CPU ni WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basketball-dfine-s-960-onnx (este modelo) | no disponible (20.05 MiB en FP16) | 960 x 960 RGB | ball AP@50 0.681, Best-F1 0.791 en gimnasios no vistos | Apache-2.0 | Hugging Face (ONNX) |
| basketball-dfine-s-640-onnx (v1 del mismo autor) | no disponible (20.05 MiB) | 640 x 640 RGB | ball AP@50 0.662, Best-F1 0.774 | Apache-2.0 | Hugging Face (ONNX) |
| D-FINE-Small COCO (`ustc-community/dfine-small-coco`) | no disponible | 640 x 640 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face / GitHub |
| Detectores genericos COCO (YOLO, RT-DETR, etc.) | no disponible | variable | no disponible en la informacion proporcionada | variable | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos declarados por el autor para sus propias versiones.

## Limitaciones y advertencias

- Entrenado especificamente para angulos de camara de gimnasio cubierto de medio a gran plano (1080p / 720p); el rendimiento puede degradarse en pistas exteriores, planos muy cerrados o camaras en movimiento.
- La evaluacion se realizo sobre un conjunto interno de 115 fotogramas y 6 gimnasios no vistos; no hay validacion independiente ni benchmarks publicos que confirmen la generalizacion.
- Para video continuo, la model card recomienda emparejar el detector con un tracker parabolico de doble umbral (0.55 para nacimiento de pista, 0.28 para bloqueo con compuerta) para cubrir oclusiones breves del cuerpo; sin tracker, el recall a `conf >= 0.50` es del 68.6%.
- Riesgo de falsos positivos en escenas con objetos redondos o personas parcialmente visibles; a `conf >= 0.45` la precision baja al 85.3%.
- No se documentan sesgos especificos ni evaluacion de robustez ante condiciones de iluminacion adversas, oclusiones severas o cambios de dominio.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento con licencia CC-BY 4.0 (`kenantabak/evren-basketball-court-5class-detection-tr`) exigen atribucion; verificar el cumplimiento antes de redistribuir el modelo o sus derivados.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling, agentes ni capacidades multilingues.
- El modelo produce hasta 300 detecciones por fotograma; en escenas con muchas personas puede ser necesario aplicar supresion no maxima (NMS) o filtrado por clase en postprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subi2288/basketball-dfine-s-960-onnx
- Repositorio base D-FINE: https://github.com/Peterande/D-FINE
- Modelo base en Hugging Face: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset de atribucion (CC-BY 4.0): https://huggingface.co/datasets/kenantabak/evren-basketball-court-5class-detection-tr
- Version anterior del modelo (640 x 640): https://huggingface.co/subi2288/basketball-dfine-s-640-onnx (referenciada en la model card; no verificada en la busqueda)
