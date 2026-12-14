# Xylolabs/YOLO11n-QC

## Resumen

YOLO11n-QC es un paquete de binarios de contexto QNN precompilados para el acelerador NPU Qualcomm Hexagon HTP v68, derivados del modelo Ultralytics YOLO11n (deteccion de objetos COCO de 80 clases). Lo desarrolla Xylolabs y se distribuye a traves de Hugging Face con la libreria `onnxruntime`. El objetivo es ejecutar inferencia de deteccion de objetos al 100 % sobre la NPU Hexagon, sin fallback a CPU, mediante ONNX Runtime con el execution provider QNN.

El repositorio incluye dos variantes cuantizadas en QInt8 con cuantizacion simetrica per-channel: `W8A8` (pesos y activaciones en 8 bits) y `W8A16` (pesos en 8 bits, activaciones en 16 bits). Segun la model card, ambas variantes se ejecutan integramente en Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`, usando `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`.

Es relevante porque ofrece un artefacto listo para desplegar en hardware edge con NPU Qualcomm (por ejemplo, QCS6490 DragonWing), con metricas medidas de latencia, FPS y paridad frente a FP32, lo que facilita la evaluacion rapida en dispositivos con recursos limitados. No es un modelo de lenguaje: es un detector de objetos especializado para inferencia en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos (Ultralytics YOLO11n), compilada como binarios de contexto QNN para Hexagon HTP v68 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | QInt8 per-channel simetrica; variantes W8A8 y W8A16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para ONNX Runtime QNN; variantes de 3,39 MB (W8A8) y 3,60 MB (W8A16) |
| Entrada | Tensor `[1, 3, 640, 640]` |
| Clases | 80 clases COCO |
| Runtime | `onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0` |
| Hardware objetivo | Qualcomm Hexagon HTP v68 (QNN `burst` mode) |

## Arquitectura y entrenamiento

El modelo subyacente es Ultralytics YOLO11n, un detector de objetos de la familia YOLO11 en su variante "n" (nano), entrenado sobre el conjunto COCO de 80 clases. La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo tecnicas de ajuste adicionales; esos datos no estan disponibles en la informacion proporcionada.

La contribucion de Xylolabs es el proceso de calibracion, cuantizacion, compilacion y empaquetado de los binarios de contexto QNN para Hexagon HTP v68. Se generan dos variantes con cuantizacion simetrica per-channel de pesos en QInt8: W8A8 (activaciones en 8 bits) y W8A16 (activaciones en 16 bits). Ambas se ejecutan completamente en la NPU con ONNX Runtime QNN, deshabilitando el fallback a CPU. La model card reporta paridad en las tres cabezas de deteccion ("3 heads parity") frente a la referencia FP32.

## Capacidades

- Deteccion de objetos en imagenes con 80 clases COCO.
- Inferencia 100 % en NPU Qualcomm Hexagon HTP v68 sin fallback a CPU.
- Dos niveles de precision cuantizada (W8A8 y W8A16) para equilibrar velocidad y fidelidad numerica.
- Ejecucion via ONNX Runtime con el execution provider QNN.
- Script de ejecucion incluido (`run_edge_vision_qc.py`) para pruebas en dispositivo.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de vision especializado.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con NPU Qualcomm: el modelo alcanza 68,72 FPS en W8A8 sobre QCS6490 DragonWing, adecuado para videovigilancia o analisis de camaras en directo.
- Vision artificial en robotica movil: con 14,552 ms de latencia mediana en W8A8, permite bucles de percepcion a alta frecuencia en robots o drones con SoC Qualcomm.
- Control de calidad en linea de produccion: deteccion de defectos o presencia de piezas en cintas transportadoras usando la variante W8A16 cuando se prioriza fidelidad numerica (coseno 0,999729 frente a FP32).
- Sistemas de conteo y seguimiento en comercio minorista: analisis de afluencia en camaras con entrada estandar `[1, 3, 640, 640]`.
- Automocion y ADAS de bajo coste: deteccion de peatones y vehiculos en plataformas con Hexagon HTP v68, aprovechando la ejecucion integra en NPU y el bajo consumo (temperatura maxima medida de 56,3-58,3 °C).
- Prototipado rapido en edge: el script `run_edge_vision_qc.py` y los binarios precompilados permiten validar latencia y precision en dispositivo sin recompilar el modelo.
- Evaluacion comparativa de cuantizacion: util para medir el compromiso entre velocidad (W8A8, 68,72 FPS) y paridad numerica (W8A16, coseno 0,999729) en un mismo hardware.

## Benchmarks y rendimiento

Mediciones de la model card sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2 kernel `6.18.2-3-qcom`, QNN `burst` mode, 2026-12-14, entrada `[1, 3, 640, 640]`):

| Precision | Binario | FPS (single) | Latencia mediana | Coseno vs FP32 | Paridad | RSS host | Temp. pico |
|---|---:|---:|---:|---:|---|---:|---:|
| W8A8 | 3,39 MB | 68,72 | 14,552 ms | 0,999032 | 3 heads parity | 141,8 MB | 56,3 °C |
| W8A16 | 3,60 MB | 35,94 | 27,824 ms | 0,999729 | 3 heads parity | 141,6 MB | 58,3 °C |

No se han publicado resultados de benchmarks estandar (mAP en COCO, por ejemplo) en la informacion disponible; las cifras anteriores son de latencia, rendimiento y paridad numerica medidas en el dispositivo indicado.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing, Radxa Dragon Q6A, 12 GB RAM).
- Memoria: RSS del host de aproximadamente 141,6-141,8 MB durante la inferencia.
- VRAM/GPU: no aplica; el modelo esta compilado para NPU Hexagon, no para GPU convencional. No hay datos de ejecucion en A100, H100, RTX 4090 ni similares.
- No cabe en consumer GPU en el sentido habitual: requiere el execution provider QNN y hardware Hexagon HTP v68.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), modo `burst` de QNN, con `session.disable_cpu_ep_fallback=1`.
- Latencia y throughput medidos: 14,552 ms y 68,72 FPS en W8A8; 27,824 ms y 35,94 FPS en W8A16.
- Consumo termico observado: temperatura pico de 56,3 °C (W8A8) y 58,3 °C (W8A16).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia de categoria, el modelo base es Ultralytics YOLO11n (COCO 80 clases) y este paquete es una compilacion cuantizada para Hexagon HTP v68; no se han encontrado en la informacion disponible cifras de alternativas comparables (por ejemplo, otras compilaciones QNN de YOLO11n u otros detectores edge) para elaborar una tabla comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-QC (W8A8) | no disponible | no aplica | 68,72 FPS, 14,552 ms en QCS6490 | AGPL-3.0 | Hugging Face |
| YOLO11n-QC (W8A16) | no disponible | no aplica | 35,94 FPS, 27,824 ms en QCS6490 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos distribuidos requiere evaluar el cumplimiento de la licencia.
- Modelo especializado solo en deteccion de objetos COCO de 80 clases; no cubre otras tareas de vision ni texto.
- Dependencia estricta de hardware Qualcomm Hexagon HTP v68 y de versiones concretas de ONNX Runtime y QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`); no es portable a otras NPU o GPU sin recompilacion.
- La cuantizacion W8A8 introduce una pequena perdida de fidelidad numerica (coseno 0,999032 frente a FP32); W8A16 mejora la paridad (0,999729) a costa de menor throughput.
- No se han publicado metricas de precision de deteccion (mAP) en la informacion disponible, por lo que no se puede cuantificar el impacto de la cuantizacion en la calidad de las detecciones.
- Sesgos conocidos del modelo base YOLO11n sobre COCO no estan documentados en la informacion proporcionada.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11n-QC
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentos referenciados en la model card (relativos al repo): `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE`
