# Xylolabs/YOLOv8m-QC

## Resumen

YOLOv8m-QC es un paquete de binarios de contexto QNN cuantizados del modelo Ultralytics YOLOv8m, orientado a la deteccion de objetos de 80 clases de COCO, preparado especificamente para la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y se distribuye a traves de Hugging Face con la libreria `onnxruntime`.

El modelo resuelve el despliegue de vision por computador en hardware edge con aceleracion NPU: incluye builds `W8A8` y `W8A16` con entrada fija `1x3x640x640` y tres cabezas de deteccion raw pre-DFL. Es relevante para desarrolladores que necesitan ejecutar deteccion de objetos en tiempo real sobre plataformas Qualcomm como QCS6490 DragonWing, donde el soporte nativo de ONNX Runtime con el backend QNN permite aprovechar el Hexagon HTP v68.

El repositorio ocupa aproximadamente 0,2 GB e incluye los ficheros de contexto ONNX, un script de ejecucion (`run_edge_vision_qc.py`) y un fichero de evaluacion (`yolov8m_eval.npz`). La licencia es AGPL-3.0, heredada de Ultralytics YOLOv8m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos de una etapa, tres cabezas raw pre-DFL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU |
| Entrada | 1x3x640x640 (imagen RGB) |
| Clases | 80 clases COCO |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

YOLOv8m-QC no es un modelo entrenado desde cero por Xylolabs, sino una conversion y cuantizacion del modelo Ultralytics YOLOv8m original. La arquitectura subyacente es la de YOLOv8 en su variante media (m), un detector de objetos de una etapa con backbone CSPDarknet y cabezas de deteccion ancorless con distribucion focal (DFL). En esta version los binarios exponen tres cabezas de deteccion raw pre-DFL, lo que implica que el postprocesado DFL debe aplicarse fuera del grafo cuantizado.

El proceso de preparacion consiste en exportar el modelo a ONNX y compilarlo a binarios de contexto QNN para el Hexagon Tensor Processor v68, con dos esquemas de precision: `W8A8` (pesos y activaciones en 8 bits) y `W8A16` (pesos en 8 bits, activaciones en 16 bits). No se dispone de informacion sobre el dataset de entrenamiento original mas alla de que corresponde a COCO 80 clases, ni sobre tecnicas de ajuste fino o calibracion empleadas en la cuantizacion.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640 con 80 clases COCO.
- Ejecucion acelerada en NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN.
- Dos modos de precision intercambiables: `W8A8` para maximo rendimiento y `W8A16` para mayor fidelidad numerica.
- Salida con tres cabezas de deteccion raw pre-DFL, pensada para postprocesado posterior.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de vision.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con NPU Qualcomm: el build `W8A8` alcanza 45,59 FPS en QCS6490 DragonWing con latencia mediana de 21,933 ms, adecuado para aplicaciones de vigilancia o analisis de video en directo.
- Vision artificial industrial en lineas de produccion: la entrada fija 640x640 y la baja latencia permiten inspeccionar piezas en cinta transportadora sobre hardware embebido sin GPU dedicada.
- Sistemas de conteo y seguimiento en camaras IP: el modelo detecta las 80 clases COCO y puede alimentar pipelines de tracking con postprocesado DFL y NMS en CPU o DSP.
- Robotica movil y drones: el consumo reducido de los binarios QNN (26,87 MB en W8A8) y la ejecucion en Hexagon encajan en plataformas con restricciones termicas y de bateria.
- Aplicaciones de realidad aumentada o asistencia visual: la precision `W8A16` ofrece una similitud coseno de 0,999928 frente a FP32, util cuando se requiere mayor fidelidad numerica en la deteccion.
- Prototipado y evaluacion en placas QCS6490: el repositorio incluye `yolov8m_eval.npz` y un script de evaluacion que permite validar el modelo en 100 iteraciones antes de integrarlo en produccion.
- Despliegue en dispositivos IoT con inferencia local: al no requerir conexion a la nube, el modelo es adecuado para escenarios de privacidad donde las imagenes no deben salir del dispositivo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x640x640`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 26,87 MB | 45,59 FPS | 21,933 ms | 0,999462 |
| QCS6490 DragonWing | W8A16 | 27,74 MB | 21,17 FPS | 47,231 ms | 0,999928 |

No se han publicado resultados de mAP u otras metricas de precision de deteccion en la informacion disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precision y detalles.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en la NPU Hexagon del SoC, no en GPU. El binario ocupa 26,87 MB (W8A8) o 27,74 MB (W8A16).
- GPU recomendadas: no aplica; el objetivo es la NPU Hexagon HTP v68 de Qualcomm.
- Cabe en consumer GPU: no es el caso de uso; los binarios QNN estan compilados para Hexagon y no para CUDA o ROCm.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Opciones de despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn`; el repositorio incluye `run_edge_vision_qc.py` como script de inferencia y evaluacion.
- Latencia y throughput estimados: 45,59 FPS y 21,933 ms de latencia mediana en W8A8; 21,17 FPS y 47,231 ms en W8A16, segun las mediciones del autor en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m-QC (W8A8/W8A16) | no disponible | 1x3x640x640 | no aplica | AGPL-3.0 | Hugging Face, binarios QNN |
| Ultralytics YOLOv8m (FP32) | no disponible | 640x640 | no aplica | AGPL-3.0 | GitHub Ultralytics, pesos PyTorch |
| YOLOv8n / YOLOv8s | no disponible | 640x640 | no aplica | AGPL-3.0 | GitHub Ultralytics, pesos PyTorch |

La comparativa se limita a variantes de la misma familia YOLOv8 porque no se dispone de datos de otros detectores cuantizados para Hexagon en la informacion proporcionada. Frente a YOLOv8m en FP32, YOLOv8m-QC sacrifica flexibilidad de entrada (fija a 640x640) y requiere postprocesado DFL externo, pero habilita la ejecucion en NPU Qualcomm con latencias de decenas de milisegundos.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial en productos distribuidos puede obligar a liberar el codigo fuente bajo la misma licencia; revisar `NOTICE` antes de integrar.
- Entrada fija `1x3x640x640`: no admite resoluciones dinamicas sin recompilar los binarios QNN.
- Salida pre-DFL: las tres cabezas de deteccion requieren aplicar la distribucion focal y el NMS en postprocesado fuera del grafo.
- Sin datos publicados de mAP: no se dispone de metricas de precision de deteccion para validar la calidad frente al modelo FP32 original.
- Dependencia de hardware Qualcomm: los binarios QNN solo son ejecutables en NPU Hexagon compatibles; no funcionan en GPU NVIDIA, AMD ni CPU generica sin reexportar el modelo.
- Proyecto comunitario independiente: no esta respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion: no aplica como en modelos generativos, pero la cuantizacion W8A8 introduce un error numerico medido por coseno de 0,999462 frente a FP32.
- Sin soporte multilingue ni de texto: el modelo no procesa lenguaje natural ni tiene capacidades conversacionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLOv8m-QC
- Ultralytics YOLOv8m (modelo base): https://github.com/ultralytics/ultralytics
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de ONNX Runtime QNN: no disponible en la informacion proporcionada
- BENCHMARKS.md: referenciado en la model card, sin URL directa disponible
