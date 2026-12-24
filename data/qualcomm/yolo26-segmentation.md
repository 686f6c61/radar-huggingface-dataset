# qualcomm/YOLO26-Segmentation

## Resumen
YOLO26-Segmentation es la variante de segmentacion de instancias de la familia Ultralytics YOLO26, publicada en el repositorio de Hugging Face de Qualcomm como YOLO26N-Seg lista para ejecutarse en dispositivos con NPU de Qualcomm. El modelo predice cajas delimitadoras, mascaras de segmentacion y clases de objeto sobre imagenes de 640x640, con 80 clases (conjunto COCO) y 2,7 millones de parametros, lo que da un tamano en coma flotante de 9,29 MB y 5,25 MB en cuantizacion w8a16.

No es un modelo de lenguaje ni un modelo generalista: es un detector-segmentador convolucional de proposito industrial, optimizado para inferencia en tiempo real en moviles, PC y plataformas IoT mediante Qualcomm AI Hub Workbench (compilacion ONNX y QNN_DLC para NPU). Su relevancia actual radica en que ofrece latencias de 1,5 a 3,4 ms por imagen en los chipsets Snapdragon de ultima generacion, con un consumo de memoria de pocos cientos de MB, lo que lo hace adecuado para vision embebida en produccion.

Pese a estar alojado por Qualcomm, el repositorio no distribuye pesos preexportados por restricciones de licencia AGPL-3.0: el usuario debe compilar y exportar el modelo por su cuenta con la libreria `ai-hub-models` a partir de los checkpoints de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion y segmentacion (familia Ultralytics YOLO26, variante Seg), checkpoint YOLO26N-Seg |
| Parametros totales | 2,7 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640x640) |
| Tipos de cuantizacion | float (32 bits) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision sin interfaz de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch; exportacion a ONNX y QNN_DLC (no se distribuyen pesos preexportados en el repositorio) |

Especificaciones adicionales declaradas en la model card: implementacion de referencia en Ultralytics (`ultralytics/models/yolo/segment`), modalidad `semantic_segmentation`, 80 clases de salida y libreria `pytorch` con etiquetas `real_time` y `android`.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura YOLO26 en su variante de segmentacion (Seg), un detector de etapa unica con cabecera dual que produce simultaneamente cajas delimitadoras, probabilidades de clase y prototipos/mascaras de segmentacion de instancia a partir de una unica pasada sobre la imagen. El checkpoint concreto es YOLO26N-Seg, el tamano "nano" de la familia: 2,7 M de parametros, 9,29 MB en float y 5,25 MB en w8a16, con entrada fija de 640x640 pixeles.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens o muestras, ni si se emplearon tecnicas de refinamiento como RLHF o DPO. Tampoco describe innovaciones tecnicas internas (tipo de atencion, perdidas, decodificacion). El valor anadido de esta publicacion no esta en el entrenamiento, sino en la compilacion y el perfilado del modelo para aceleradores de Qualcomm: el repositorio enlaza a Qualcomm AI Hub Workbench, que permite compilar el grafo de PyTorch a ONNX o QNN_DLC, perfilarlo y evaluarlo en dispositivos reales alojados, ademas de reexportar con pesos propios (checkpoints afinados) y formas de entrada personalizadas.

El modelo esta disenado para segmentacion de instancias (cajas + mascaras + clases), aunque la model card etiqueta la tarea como `Model_use_case.semantic_segmentation`.

## Capacidades
- Segmentacion de instancias de objetos en imagenes: predice cajas delimitadoras, mascaras y etiqueta de clase para cada objeto.
- Clasificacion sobre 80 clases del conjunto COCO (personas, vehiculos, animales, objetos de interior y exterior, etc.).
- Inferencia en tiempo real: 640x640 con latencias de milisegundos en NPU de Qualcomm.
- Ejecucion en dispositivos moviles Android y plataformas de borde con NPU (Dragonwing y Snapdragon).
- Compatibilidad con cuantizacion w8a16 y exportacion a ONNX y QNN_DLC.
- Reexportacion con pesos personalizados (checkpoints afinados) y formas de entrada propias.
- Capacidades de tool calling, agentes, razonamiento multi-paso, texto, audio o thinking mode: no disponibles (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles (salida numerica de vision, sin interfaz textual).

## Casos de uso
- Reconocimiento de objetos en aplicaciones moviles Android: el modelo se ejecuta en la NPU del telefono con latencias de 1,5 a 3 ms en w8a16 sobre Snapdragon 8 Elite Gen 6, lo que permite procesar video a 30 fps en el dispositivo sin enviar imagenes a la nube.
- Segmentacion semantica en videovigilancia de borde: con 80 clases COCO y mascaras por instancia, se pueden contar y seguir personas y vehiculos en camaras IP integradas con chipsets Dragonwing IQ-8275 o QCS8550, con consumo de memoria por debajo de 20 MB.
- Automatizacion industrial y robotica de bajo consumo: deteccion y perfilado de piezas en lineas de montaje usando camaras conectadas a plataformas QCS6490/QCS8450 (23,23 ms y 7,63 ms respectivamente en w8a16), sin necesidad de GPU dedicada.
- Analisis de imagenes en drones y dispositivos autonomos: el modelo cabe en 5,25 MB en w8a16, por lo que su huella de memoria es compatible con sistemas con presupuesto de RAM y energia muy reducido.
- Prototipado de vision por computador con Ultralytics: al basarse en la implementacion oficial `yolo/segment`, los equipos pueden afinar YOLO26N-Seg con datos propios y reexportar el checkpoint afinado a traves de `ai-hub-models` para cada chipset objetivo.
- Investigacion y benchmarks de eficiencia en NPU: el repositorio publica tiempos de inferencia y rango de memoria pico por chipset y precision (float, w8a16, QNN_DLC), lo que permite comparar configuraciones de despliegue antes de llevar un modelo a produccion.
- Sistemas de vision en comercio minorista: analisis de estanterias, conteo de productos y monitorizacion de aforo, ejecutados en dispositivos empotrados sin coste de inferencia en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision (mAP, mIoU, etc.) en la informacion disponible. La model card si publica medidas de tiempo de inferencia y rango de memoria pico por chipset, runtime y precision:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 1,521 | 2 - 101 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,383 | 6 - 105 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a16 | 2,510 | 2 - 202 |
| Snapdragon X2 Elite | ONNX | w8a16 | 2,586 | 3 - 3 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 2,832 | 2 - 95 |
| Qualcomm Dragonwing Q-8750 | ONNX | w8a16 | 2,832 | 2 - 95 |
| Snapdragon X Elite | ONNX | w8a16 | 6,204 | 7 - 7 |
| Qualcomm Dragonwing IQ-9075 | ONNX | w8a16 | 6,206 | 6 - 12 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 7,630 | 8 - 238 |
| Qualcomm Dragonwing QCS6490 | ONNX | w8a16 | 23,230 | 6 - 12 |
| Qualcomm Dragonwing Q-6690 | ONNX | w8a16 | 31,940 | 9 - 211 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 1,979 | 0 - 72 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 3,739 | 5 - 172 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,429 | 0 - 170 |
| Snapdragon X2 Elite | ONNX | float | 3,465 | 17 - 17 |
| Snapdragon X Elite | ONNX | float | 6,888 | 17 - 17 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 13,566 | 17 - 230 |

En todos los casos la unidad de computo principal es la NPU. La tabla publicada parece truncada al final del fragmento de la model card disponible.

## Requisitos de hardware
- VRAM/RAM estimada en inferencia: 9,29 MB de pesos en float y 5,25 MB en w8a16; la memoria pico medida en dispositivo oscila entre 0 y 238 MB segun chipset, runtime y precision.
- GPU de servidor recomendadas: no aplica de forma prioritaria; el modelo esta pensado para NPU de Qualcomm. En sistemas con GPU se puede ejecutar via ONNX Runtime o PyTorch, pero no hay datos de rendimiento publicados para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con holgura en cualquier GPU consumer por debajo de 10 MB de pesos; no se публикan latencias para ellas.
- Aceleradores objetivo con datos medidos: Snapdragon 8 Elite Gen 6/Gen 5, Snapdragon X Elite/X2 Elite, Snapdragon 8 Gen 1, Snapdragon 7 Gen 4, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, QCS6490, Q-6690, Q-7790 y Q-8750.
- Opciones de despliegue: exportacion a ONNX y QNN_DLC con Qualcomm AI Hub Workbench y la libreria `ai-hub-models`; ejecucion en Android y en plataformas Qualcomm. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican).
- Latencia y throughput: 1,521 ms (Snapdragon 8 Elite Extreme Gen 6, ONNX w8a16) como mejor caso y 31,94 ms (Dragonwing Q-6690, ONNX w8a16) como peor caso de la tabla publicada. El throughput no se declara de forma explicita, pero la latencia por imagen permite, en los modelos de gama alta, superar ampliamente los 30 fps.

## Comparativa con modelos similares
| Modelo | Parametros | Entrada / tarea | Licencia | Enfoque de despliegue | Rendimiento publicado |
|---|---|---|---|---|---|
| Qualcomm YOLO26-Segmentation (YOLO26N-Seg) | 2,7 M | 640x640, segmentacion de instancias, 80 clases | AGPL-3.0 | ONNX / QNN_DLC en NPU Qualcomm | 1,5 - 31,9 ms segun chipset y precision |
| Ultralytics YOLO26-Seg (checkpoint base) | 2,7 M (variante N) | 640x640, segmentacion de instancias, 80 clases | AGPL-3.0 | PyTorch, exportacion genérica | no disponible en la informacion |
| YOLOv8-Seg de Ultralytics | no disponible en la informacion | Segmentacion de instancias, 80 clases | AGPL-3.0 | PyTorch, ONNX, TensorRT | no disponible en la informacion |
| Otras variantes YOLO26-Seg (tamano M/L/X) | no disponible en la informacion | Segmentacion de instancias | AGPL-3.0 | PyTorch y exportaciones | no disponible en la informacion |

La comparativa se limita a la informacion proporcionada; no hay datos de mAP ni de latencias de los modelos alternativos en esta fuente.

## Limitaciones y advertencias
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre la obra derivada; para uso comercial cerrado habria que evaluar con asesoria legal o adquirir una licencia alternativa de Ultralytics.
- El repositorio no distribuye pesos preexportados por restricciones de licencia: el usuario debe compilar y exportar por su cuenta con `ai-hub-models`, lo que anade un paso obligatorio y potencialmente bloqueante en el flujo de trabajo.
- Cobertura de clases limitada a las 80 clases COCO; los objetos fuera de ese conjunto no se segmentaran correctamente.
- Resolucion de entrada fija de 640x640; los objetos pequenos o muy lejanos en imagenes de alta resolucion pueden perder detalle al reescalarse.
- No hay datos publicados de precision (mAP de caja o mascara) en la model card, por lo que no se puede validar la calidad de segmentacion a partir de la informacion disponible.
- Sin informacion sobre sesgos del modelo, composicion del dataset de entrenamiento ni evaluacion por subgrupos; se desconocen posibles sesgos de genero, etnia o contexto geografico heredados de COCO.
- Riesgo de alucinacion en el sentido de falsos positivos y mascaras imprecisas en objetos parcialmente ocultos o con baja iluminacion: comportamiento habitual en detectores de una etapa, aunque no se cuantifica en la informacion.
- La tabla de rendimiento publicada aparece truncada en el fragmento disponible; faltan filas QNN_DLC para varios chipsets.
- Modelo solo de vision: no procesa texto, no admite instrucciones en lenguaje natural ni dispone de interfaz de tool calling o agentes.
- Se etiqueta como `semantic_segmentation` en la model card, pero la descripcion del modelo indica segmentacion de instancias; conviene verificar el formato exacto de la salida antes de integrarlo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/qualcomm/YOLO26-Segmentation
- Libreria Qualcomm AI Hub Models (YOLO26-Segmentation): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolo26_seg
- Implementacion Ultralytics YOLO26-Segmentation: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/segment
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Demo visual del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolo26_seg/web-assets/model_demo.png
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Qualcomm: https://www.qualcomm.com/
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
