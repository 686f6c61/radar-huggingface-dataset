# wajason/autolabel-edge-models

## Resumen

AutoLabel-Edge Edge Models es una colección de tres detectores de objetos destilados de 5,5 MB en formato ONNX (y pesos `.pt`), orientados a inspección industrial y detección de defectos en dispositivos *edge*. Los modelos se obtuvieron mediante un pipeline de co-etiquetado *few-shot* con doble profesor y certificados de calidad basados en martingalas, y están pensados para ejecutarse en TensorRT sobre Jetson Orin Nano 8 GB sin dependencia de PyTorch ni Ultralytics.

La colección cubre tres dominios concretos: defectos en placas de circuito impreso (DeepPCB, 6 clases), defectos superficiales en acero (NEU-DET, 6 clases) y tornillos (VISION Screw, 1 clase). El checkpoint `deeppcb_student_v2` alcanza un mAP@50 de 0,9878 sobre datos retenidos, mientras que el estudiante de 640×640 llega a 118,4 FPS en Jetson Orin Nano 8 GB con un consumo medido de 12,9 W. Es relevante ahora porque demuestra un flujo completo de autoetiquetado y destilación que reduce el coste de anotación en inspección visual industrial con precisión verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos destilado (familia YOLO/Ultralytics, pesos `.pt` y `.onnx`); detalles internos no disponibles |
| Parametros totales | No disponible (tamaño de artefacto: 5,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); tamaños de entrada 640×640, 1024×1024 y 1280×1280 |
| Tipos de cuantizacion | FP16 y INT8 (calibradores MinMax y Entropy validados por checkpoint) |
| Idiomas soportados | No disponible (modelo puramente visual) |
| Licencia | AGPL-3.0 (pesos); runtime MIT |
| Formato de pesos | `.pt` y `.onnx` listos para TensorRT |

## Arquitectura y entrenamiento

Los checkpoints son estudiantes destilados a partir de un pipeline de *co-labeling* *few-shot* con doble profesor y certificados de calidad de martingala. El autor indica que fueron entrenados con Ultralytics YOLO, de ahí la licencia AGPL-3.0 de los pesos. No se han publicado detalles sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF o DPO, ni innovaciones de atención, ya que se trata de un modelo de visión y no de un LLM.

La innovación técnica destacable es el propio pipeline AutoLabel-Edge: generación automática de etiquetas con doble profesor, certificación estadística de calidad y destilación hacia estudiantes muy pequeños (5,5 MB) con calibración INT8 validada empíricamente. Para cada checkpoint se recomienda un calibrador concreto: MinMax para DeepPCB (97,8 % de acuerdo con FP16 frente a un colapso del 8,9 % con Entropy), Entropy para NEU-DET (90,7 % de acuerdo) y MinMax para VISION Screw (100,0 % de acuerdo).

## Capacidades

- Detección de objetos en imágenes con salida de cajas y clases (pipeline `object-detection`).
- Detección de defectos industriales en tres dominios: DeepPCB (6 clases), NEU-DET (6 clases) y VISION Screw (1 clase).
- Inferencia en *edge* con TensorRT en FP16 e INT8 sin PyTorch ni Ultralytics en tiempo de ejecución.
- Autoetiquetado (*auto-labeling*) y destilación de estudiantes mediante el pipeline AutoLabel-Edge.
- Ejecución en Jetson Orin Nano 8 GB (JetPack 6, TensorRT 10.3).
- Integración con un servidor MCP de QA y un *Web Studio* local (componentes MIT del proyecto AutoLabel-Edge).
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües o multimodalidad de lenguaje.

## Casos de uso

- Inspección de placas de circuito impreso en línea de producción: `deeppcb_student_v2` (entrada 1024×1024, mAP@50 0,9878) permite detectar las 6 clases de defecto de DeepPCB a 51,3 FPS en Jetson Orin Nano 8 GB, suficiente para cámaras industriales a velocidad de cinta.
- Control de calidad de superficies de acero: `neudet_student_v2` (640×640, mAP@50 0,6935) se usa para clasificar y localizar los 6 tipos de defecto de NEU-DET a 118,4 FPS, integrándose en una línea de laminado o recocido.
- Verificación de tornillos y piezas de fijación: `screw_student_v2` (1280×1280, 1 clase, mAP@50 0,4581) sirve para presencia/ausencia y defectos en piezas pequeñas con mayor resolución de entrada.
- Autoetiquetado para acelerar la creación de datasets: el pipeline AutoLabel-Edge genera etiquetas con doble profesor y certificado de calidad, reduciendo el coste de anotación manual en nuevos dominios de inspección.
- Destilación de modelos propios hacia *edge*: equipos con modelos YOLO grandes pueden destilar hacia estudiantes de 5,5 MB usando el mismo pipeline y validar la cuantización INT8 con los calibradores recomendados.
- Despliegue en dispositivos con restricciones de potencia: con 12,9–13,8 W medidos en Jetson Orin Nano, es adecuado para cámaras inteligentes, robots móviles y líneas con presupuesto térmico limitado.
- Integración en flujos de QA automatizados: el servidor MCP de QA y el Web Studio local permiten revisar detecciones y certificados de calidad antes de liberar un lote.

## Benchmarks y rendimiento

| Modelo | Dataset | Entrada | mAP@50 | mAP@50-95 | Calibrador TensorRT INT8 recomendado |
|---|---|---:|---:|---:|---|
| `deeppcb_student_v2` | DeepPCB (6 clases) | 1024×1024 | 0,9878 | 0,6422 | MinMax (97,8 % acuerdo FP16) |
| `neudet_student_v2` | NEU-DET (6 clases) | 640×640 | 0,6935 | 0,3591 | Entropy (90,7 % acuerdo FP16) |
| `screw_student_v2` | VISION Screw (1 clase) | 1280×1280 | 0,4581 | 0,2363 | MinMax (100,0 % acuerdo FP16) |

Rendimiento en Jetson Orin Nano 8 GB (JetPack 6, TensorRT 10.3 FP16, `jetson_clocks`, sin PyTorch ni Ultralytics):

- Estudiante 640×640: 118,4 FPS de mediana (8,0 ms, 12,9 W).
- Estudiante 1024×1024: 51,3 FPS de mediana (18,9 ms, 13,8 W).

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con YOLOv8/YOLOv11 completos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de artefacto es de 5,5 MB por checkpoint, por lo que la huella de memoria es muy reducida incluso en FP16 e INT8.
- GPU recomendadas: Jetson Orin Nano 8 GB (validado con JetPack 6 y TensorRT 10.3); no se han publicado validaciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (5,5 MB) y entrada máxima 1280×1280; no obstante, no hay mediciones publicadas en GPUs de consumo.
- Opciones de despliegue: TensorRT (FP16 e INT8 con calibradores MinMax o Entropy), ONNX Runtime; el runtime `edge_bench/` del proyecto AutoLabel-Edge es *zero-PyTorch*.
- Latencia y throughput: 8,0 ms (118,4 FPS) para 640×640 y 18,9 ms (51,3 FPS) para 1024×1024 en Jetson Orin Nano 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoLabel-Edge Edge Models (este) | No disponible (5,5 MB) | 640×640, 1024×1024, 1280×1280 | mAP@50 0,4581–0,9878 según dataset | AGPL-3.0 (pesos), MIT (runtime) | Hugging Face + GitHub |
| YOLO/Ultralytics estándar | No disponible | Configurable | No disponible en esta ficha | AGPL-3.0 | Amplia |
| Otros detectores destilados *edge* | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada más allá de la referencia al entrenamiento con Ultralytics YOLO.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser modelos entrenados en datasets industriales concretos (DeepPCB, NEU-DET, VISION Screw), su rendimiento fuera de esos dominios no está garantizado.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos y falsos negativos en detección; el mAP@50-95 de `neudet_student_v2` (0,3591) y `screw_student_v2` (0,2363) es moderado-bajo, lo que exige umbrales de confianza ajustados en producción.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada está fijada por checkpoint (640, 1024 o 1280) y no se han publicado variantes adicionales.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 por respeto a la licencia del entrenador Ultralytics; el uso comercial en productos propietarios requiere revisar las obligaciones de AGPL-3.0. El runtime `edge_bench/`, la librería `al/`, el `studio/` y el `mcp_server.py` son MIT.
- Caveats de producción: la cuantización INT8 depende del calibrador recomendado por checkpoint; usar Entropy en DeepPCB degrada el acuerdo con FP16 al 8,9 %. El repositorio figura con 0 descargas y 0 likes y tamaño 0,0 GB, por lo que conviene verificar la integridad con `SHA256SUMS.txt` tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/wajason/autolabel-edge-models
- Repositorio GitHub: https://github.com/wajason/autolabel-edge
