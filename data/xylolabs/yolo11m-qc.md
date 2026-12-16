# Xylolabs/YOLO11m-QC

## Resumen

YOLO11m-QC es un paquete de context binaries QNN cuantizados de Ultralytics YOLO11m, preparados por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo realiza deteccion de objetos sobre 80 clases de COCO con entrada fija `1x3x640x640` y tres cabezas de deteccion crudas pre-DFL, empaquetadas en formato ONNX para el runtime `onnxruntime-qnn`.

El repositorio incluye dos variantes de cuantizacion, W8A8 y W8A16, con tamanos de 22.03 MB y 23.18 MB respectivamente, lo que lo orienta a despliegue en dispositivos edge con aceleracion NPU (plataforma QCS6490 DragonWing, Hexagon HTP v68). La relevancia practica reside en que permite ejecutar un detector YOLO11m a 45 FPS en W8A8 y 21.6 FPS en W8A16 sobre hardware Qualcomm, con una fidelidad frente a FP32 de 0.999462 y 0.999784 en similitud coseno.

El proyecto se distribuye bajo licencia AGPL-3.0 heredada de Ultralytics YOLO11m y se declara como proyecto comunitario independiente, sin afiliacion con Qualcomm Incorporated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, tres cabezas crudas pre-DFL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada `1x3x640x640`) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX context binaries para QNN (`yolo11m_w8a8_htpv68_ctx.onnx` y variante W8A16) |

## Arquitectura y entrenamiento

YOLO11m es un detector de objetos de una etapa de la familia Ultralytics YOLO11, en su variante de tamano medio ("m"). La salida se expone como tres cabezas de deteccion crudas antes de la capa DFL (Distribution Focal Loss), lo que implica que el postprocesado DFL debe aplicarse fuera del grafo QNN. La entrada esta fijada a `1x3x640x640` en formato NCHW.

Los pesos originales de Ultralytics YOLO11m se han convertido a grafos ONNX y compilado como context binaries para Hexagon HTP v68 mediante el flujo de `onnxruntime-qnn`. Se ofrecen dos configuraciones de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o imagenes, ni sobre si hubo etapas de ajuste adicionales; los datos de entrenamiento corresponden al modelo base Ultralytics YOLO11m, no documentados en esta ficha.

## Capacidades

- Deteccion de objetos en imagenes con 80 clases del conjunto COCO.
- Entrada fija de `1x3x640x640`, adecuada para pipelines de vision en tiempo real.
- Ejecucion acelerada en NPU Hexagon mediante `onnxruntime-qnn` (QNN EP).
- Dos perfiles de precision intercambiables: W8A8 para maximo throughput y W8A16 para mayor fidelidad numerica.
- Salidas crudas pre-DFL, lo que requiere postprocesado DFL en el host.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision-lenguaje ni audio.

## Casos de uso

- Deteccion de objetos en camaras de vigilancia edge: el modelo procesa fotogramas `1x3x640x640` a 45 FPS en W8A8 sobre QCS6490, lo que permite analitica en tiempo real sin enviar video a la nube.
- Robotica movil y drones: la variante W8A8 con 22.03 MB de peso cabe en memoria de un SoC Qualcomm y ofrece latencia mediana de 22.201 ms, adecuada para bucles de control a 20-40 Hz.
- Automocion y ADAS de bajo coste: la deteccion de 80 clases COCO cubre peatones, vehiculos y senales; W8A16 con similitud coseno 0.999784 frente a FP32 reduce el riesgo de degradacion en clases criticas.
- Inspeccion industrial en linea de produccion: el modelo puede integrarse en un pipeline de vision sobre NPU para contar o localizar piezas, con throughput de 21.6 FPS en W8A16 o 45.04 FPS en W8A8.
- Retail analytics: conteo de personas y seguimiento de productos en camaras de tienda, ejecutando inferencia local en dispositivos Dragonwing sin coste de cloud.
- Prototipado de aplicaciones de vision en dispositivos Qualcomm: el script `run_edge_vision_qc.py` incluido permite validar el modelo con un `.npz` de evaluacion y 100 iteraciones antes de integrarlo en produccion.
- Benchmarking de cuantizacion en NPU: el par W8A8/W8A16 permite comparar throughput frente a fidelidad numerica en el mismo hardware (45.04 vs 21.60 FPS; coseno 0.999462 vs 0.999784).

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x640x640`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 22.03 MB | 45.04 FPS | 22.201 ms | 0.999462 |
| QCS6490 DragonWing | W8A16 | 23.18 MB | 21.60 FPS | 46.290 ms | 0.999784 |

No se han publicado resultados de benchmarks estandar (mAP en COCO, por ejemplo) en la informacion disponible. Los datos anteriores son de rendimiento y fidelidad numerica, no de precision de deteccion.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 22.03 MB (W8A8) o 23.18 MB (W8A16) en disco; el repositorio completo pesa 0.2 GB. El consumo en memoria durante inferencia no esta documentado.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing). El modelo esta compilado especificamente para ese target; no se garantiza ejecucion en otras versiones de HTP sin recompilacion.
- No cabe en GPU consumer estandar en el sentido habitual: el formato es un context binary QNN, no un ONNX generico ejecutable en CUDA. Para GPU convencional habria que usar el ONNX original de Ultralytics YOLO11m, no estos binarios.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (QNN Execution Provider), tal como indica la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 22.201 ms / 45.04 FPS en W8A8 y 46.290 ms / 21.60 FPS en W8A16 sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11m-QC (W8A8) | no disponible | `1x3x640x640` | 45.04 FPS, 22.201 ms en QCS6490 | AGPL-3.0 | Hugging Face (Xylolabs/YOLO11m-QC) |
| YOLO11m (Ultralytics, FP32) | no disponible | `1x3x640x640` | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |
| YOLOv8m (Ultralytics) | no disponible | configurable | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |
| YOLO11n / YOLO11s (Ultralytics) | no disponible | configurable | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |

La comparativa se limita a variantes de la misma familia YOLO11/YOLOv8; no se dispone de datos de rendimiento de las alternativas en QCS6490 en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics YOLO11m: impone obligaciones de copyleft en red; para uso comercial propietario puede requerir licencia comercial de Ultralytics.
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU Qualcomm sin recompilacion.
- La entrada esta fija a `1x3x640x640`; no admite resoluciones dinamicas sin reconstruir el grafo.
- Las salidas son cabezas crudas pre-DFL: es obligatorio aplicar el postprocesado DFL en el host para obtener cajas finales, lo que anade complejidad de integracion.
- No se han publicado metricas de precision de deteccion (mAP) en la informacion disponible; solo fidelidad numerica frente a FP32 (coseno 0.999462 / 0.999784).
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos/negativos propios de un detector cuantizado a 8 bits.
- Sesgos conocidos: los derivados del dataset COCO (80 clases, sesgo hacia objetos y escenas comunes en el dataset); no se documentan analisis de sesgo en esta ficha.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11m-QC
- Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
- Repositorio Xylolabs (assets referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repo de Hugging Face): https://huggingface.co/Xylolabs/YOLO11m-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11m-QC/blob/main/NOTICE
