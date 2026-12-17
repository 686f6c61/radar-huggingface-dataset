# subi2288/basketball-dfine-s-640-onnx

## Resumen

basketball-dfine-s-640-onnx es un modelo de deteccion de objetos basado en D-FINE-Small, ajustado (fine-tuning) para escenas de baloncesto en pista cubierta y exportado a ONNX con pesos en FP16. Lo publica el usuario subi2288 en Hugging Face bajo licencia Apache-2.0. El modelo detecta tres clases: balon (`ball`), aro (`rim`) y persona (`person`), lo que lo orienta a analitica deportiva y seguimiento de jugadas en video.

Su relevancia practica reside en el formato y el tamano: un unico fichero ONNX de 20,06 MiB con pesos FP16 y entradas/salidas FP32, pensado para ejecutarse en GPUs de consumo con 6 GB de VRAM, en CPU y en entornos web mediante `onnxruntime` / `onnxruntime-web`, sin dependencias AGPL. La entrada es una imagen RGB de 640x640 normalizada a `[0, 1]` en formato NCHW y la salida son 300 candidatos con logits de clase y cajas normalizadas `(cx, cy, w, h)`.

No es un modelo de lenguaje: no maneja idiomas, contexto textual ni generacion de texto. Es un detector de vision por computador especializado, con una latencia declarada de unos 29,1 ms por fotograma en una NVIDIA RTX 2060 (6 GB, CUDAExecutionProvider).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-Small (detector basado en DETR con distribucion de refinamiento; base `ustc-community/dfine-small-coco`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640 RGB) |
| Tipos de cuantizacion | pesos en FP16 (Weight-FP16 ONNX) con entradas/salidas FP32 |
| Idiomas soportados | no aplica / no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dfine-s-ball-fp16.onnx`, 20,06 MiB) |

## Arquitectura y entrenamiento

El modelo parte de D-FINE-Small, un detector de la familia DETR con mecanismo de refinamiento de distribucion (Distribution Focal Loss / refinamiento iterativo de cajas), preentrenado en COCO (`ustc-community/dfine-small-coco`). Sobre esa base se realizo un ajuste fino para tres clases de baloncesto en pista cubierta y se exporto a ONNX con almacenamiento de pesos en FP16, manteniendo E/S en FP32; segun la model card, la perdida por cuantizacion es despreciable.

El entrenamiento uso 697 fotogramas de baloncesto en interior, deduplicados con `dHash` perceptual de 256 bits, con sobremuestreo de balones ocluidos (guarded-ball oversampling) y negativos duros sin balon. Se incorporaron conjuntos abiertos CC-BY 4.0 de pistas cubiertas, incluido `kenantabak/evren-basketball-court-5class-detection-tr`. El ajuste se hizo en una unica RTX 2060 de 6 GB. No se detallan en la informacion disponible el numero de tokens (no aplica), epocas, hiperparametros ni si hubo etapas de RLHF/DPO (no aplica a vision).

## Capacidades

- Deteccion de objetos en imagenes de baloncesto en pista cubierta para tres clases: balon, aro y persona.
- Salida de hasta 300 candidatos por imagen con logits por clase y cajas normalizadas `(cx, cy, w, h)`, convertibles a coordenadas `xyxy` en pixeles.
- Inferencia en GPU (CUDAExecutionProvider), CPU (CPUExecutionProvider) y entornos web (`onnxruntime-web`).
- Procesamiento de video fotograma a fotograma mediante scripts CLI (`infer_onnx.py`), con umbral de confianza configurable.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision generativa, audio ni capacidades multilingues: es exclusivamente un detector.

## Casos de uso

- Analitica de partidos en interior: detectar balon, aro y jugadores fotograma a fotograma para calcular posesiones, tiros y trayectorias; la latencia de ~29 ms/frame en RTX 2060 permite procesar video 1080p/720p en tiempo casi real.
- Seguimiento de balon en transmisiones de pabellon: con `conf >= 0.55` se obtiene 98,6% de precision y un error de centro de 1,38 px, adecuado para overlay de graficos sobre el balon.
- Automatizacion de anotacion de video: generar cajas preliminares para revisar manualmente, reduciendo el coste de etiquetado en nuevos partidos.
- Estadisticas de tiros y aciertos: combinar la deteccion de balon y aro con reglas geometricas para contar lanzamientos y determinar si entran.
- Despliegue en web o edge: al ser un ONNX de 20 MiB sin dependencias AGPL, puede integrarse en aplicaciones web con `onnxruntime-web` o en dispositivos de borde para analisis local sin subir video a la nube.
- Control de aforo y presencia en pista: la clase `person` permite contar jugadores y detectar aglomeraciones en canchas cubiertas.
- Prototipado en GPU de consumo: cabe en GPUs de 6 GB (RTX 2060 y similares), lo que facilita pruebas en equipos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion en un conjunto interno de prueba cross-venue de 5v5 en interior: 115 fotogramas 1080p verificados por humanos en 6 gimnasios no vistos en entrenamiento, con 121 balones de ground truth.

| Punto de operacion | ball AP@50 | Precision | Recall | F1 | Error de centro |
|---|---|---|---|---|---|
| `conf >= 0.40` (mejor F1) | 0,662 | 90,1% | 67,8% | 0,774 | 1,86 px |
| `conf >= 0.45` (equilibrado) | 0,662 | 92,9% | 65,3% | 0,767 | 1,74 px |
| `conf >= 0.55` (alta precision) | 0,662 | 98,6% | 57,9% | 0,729 | 1,38 px |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje. Tampoco hay metricas publicadas para las clases `rim` y `person`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16; la model card indica que cabe en GPUs de consumo con 6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 2060 (6 GB) como referencia medida; cualquier GPU con soporte CUDAExecutionProvider y >= 6 GB es suficiente. Tambien funciona en CPU via CPUExecutionProvider.
- Cabe en GPU de consumo: si, en RTX 2060 y superiores de la misma gama; el fichero pesa 20,06 MiB.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador), CUDAExecutionProvider y CPUExecutionProvider; script CLI `infer_onnx.py`.
- Latencia y throughput estimados: ~29,1 ms/frame en NVIDIA RTX 2060 (6 GB, CUDAExecutionProvider), equivalente a unos 34 fotogramas por segundo en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basketball-dfine-s-640-onnx | no disponible (base D-FINE-Small) | imagen 640x640 RGB | ball AP@50 0,662; F1 0,774 (conf 0,40) | Apache-2.0 | ONNX, 20,06 MiB |
| D-FINE-Small COCO (`ustc-community/dfine-small-coco`) | no disponible | imagen COCO | no disponible en esta ficha | Apache-2.0 | Hugging Face / GitHub |
| Deteccion generica COCO (p. ej. YOLO) | no disponible | imagen variable | no disponible en esta ficha | variable segun modelo | multiple |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada; la comparativa se limita a formato, licencia y especializacion.

## Limitaciones y advertencias

- Entrenado especificamente para angulos de camara de gimnasio interior de medio a corto alcance (1080p/720p); el rendimiento puede degradarse en pistas exteriores, transmisiones desde gradas altas o balones muy ocluidos sin seguimiento temporal.
- Conjunto de evaluacion pequeno (115 fotogramas, 121 balones); las metricas tienen incertidumbre estadistica no reportada.
- No hay metricas publicadas para las clases `rim` y `person`.
- Riesgo de falsos positivos y negativos en escenas con iluminacion adversa, movimiento rapido o camaras en movimiento; el recall cae al 57,9% en el punto de alta precision.
- No incorpora seguimiento temporal (tracking); el seguimiento debe anadirse externamente.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos de entrenamiento incluyen imagenes CC-BY 4.0 que requieren atribucion.
- Al ser un modelo de vision, no aplica ninguna advertencia sobre sesgos linguisticos ni alucinacion textual; los sesgos relevantes son de dominio (escenas de interior) y de clase (solo tres categorias).

## Enlaces

- Hugging Face: https://huggingface.co/subi2288/basketball-dfine-s-640-onnx
- Repositorio base D-FINE: https://github.com/Peterande/D-FINE
- Modelo base D-FINE-Small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Conjunto de datos de atribucion: https://huggingface.co/datasets/kenantabak/evren-basketball-court-5class-detection-tr
- ONNX Runtime: https://onnxruntime.ai/
