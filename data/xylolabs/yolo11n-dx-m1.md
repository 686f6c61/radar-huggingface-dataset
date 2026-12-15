# Xylolabs/YOLO11n-DX-M1

## Resumen

YOLO11n-DX-M1 es un binario DXNN v9 en INT8 del detector de objetos Ultralytics YOLO11 en su variante nano (`yolo11n`), preparado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. El modelo cubre las 80 clases de COCO a resolución de entrada `640x640` y expone un único grafo que devuelve tres cabezas de detección sin procesar (strides 8, 16 y 32) con normalización RGB fusionada.

No es un modelo entrenado desde cero: es una cuantización y compilación a formato propietario DXNN a partir de los pesos oficiales de Ultralytics (`ultralytics/assets` v8.3.0). Su relevancia radica en que permite desplegar detección de objetos en tiempo real sobre aceleradores de borde DEEPX con un binario de 3,72 MB, sin depender de TensorRT, ONNX Runtime ni GPU dedicada.

La ficha se centra en el artefacto cuantizado y su runtime; cualquier detalle de arquitectura interna de YOLO11n procede del modelo base de Ultralytics y se indica como tal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN detectora de una etapa (familia YOLO11, variante nano) compilada a DXNN v9 |
| Parámetros totales | no disponible (el modelo base `yolo11n` ronda los 2,6 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen `640x640`) |
| Tipos de cuantización | INT8 (binario DXNN v9) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 (heredada de Ultralytics/YOLO11) |
| Formato de pesos | DXNN v9 (`.dxnn`), binario único de 3,72 MB |
| Tarea | Detección de objetos, 80 clases COCO |
| Entrada | Imagen RGB `640x640` con normalización fusionada en el grafo |
| Salidas | Tres cabezas crudas: strides 8, 16 y 32 |
| Librería / runtime | `dxrt` / `dx-open-runtime` sobre driver `dx-open-driver` |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |
| Modelo base | Ultralytics/YOLO11 (`yolo11n`) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento a INT8 del detector YOLO11n de Ultralytics, compilada a un grafo DXNN v9 para la NPU DX-M1. El grafo único integra la normalización RGB de la entrada y emite las tres cabezas de detección sin postprocesado: el usuario debe aplicar la decodificación de cajas y el NMS en host (el ejemplo `vision.py` del runtime lo hace). No se documenta en la información disponible el método exacto de calibración (por ejemplo, si se usó calibración con el conjunto de validación de COCO, GPTQ o cuantización simétrica por tensor), ni el número de imágenes de calibración.

Tampoco se detallan los datos de entrenamiento del modelo base en esta ficha: YOLO11n se entrena sobre COCO (80 clases) con el pipeline de Ultralytics, pero los hiperparámetros, número de épocas y composición exacta del dataset no aparecen en la model card proporcionada. La innovación técnica relevante aquí no está en el entrenamiento sino en el empaquetado: un binario de 3,72 MB con rendimiento medido de 96,03 FPS en flujo único sobre DX-M1 y una fidelidad de cabeza cruda frente a FP32 con coseno de 0,999571 en 5 imágenes.

## Capacidades

- Detección de objetos en 80 clases COCO (persona, vehículo, animales, objetos cotidianos) a `640x640`.
- Inferencia en NPU de borde DEEPX DX-M1 con cuantización INT8 y grafo DXNN v9.
- Salida de tres cabezas crudas (strides 8, 16 y 32) para decodificación y NMS en host.
- Normalización RGB fusionada dentro del grafo, lo que simplifica el preprocesado.
- Ejecución mediante `dx_open_rt` con entrada/salida en ficheros binarios por tensor.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Videovigilancia en el borde: el modelo procesa flujos de cámara a ~96 FPS en DX-M1 en flujo único, suficiente para analizar varias cámaras 1080p por tarjeta si se comparte el acelerador entre streams, con decodificación y NMS en CPU.
- Detección en robots móviles o drones: el binario de 3,72 MB y el consumo de una NPU M.2 encajan en plataformas embebidas con presupuesto térmico y energético reducido, donde no cabe una GPU.
- Control de calidad en línea de producción: detección de piezas, defectos visibles o presencia/ausencia de componentes a alta cadencia, aprovechando la latencia de 10,4 ms por fotograma (6,985 ms de tiempo de firmware NPU).
- Analítica de aforo y conteo de personas: con las clases COCO de persona y vehículo, se puede alimentar un pipeline de conteo y seguimiento en host a partir de las detecciones por fotograma.
- Sistemas de seguridad perimetral en instalaciones industriales: detección de intrusiones de personas o vehículos en zonas restringidas, ejecutando el modelo localmente sin enviar vídeo a la nube.
- Prototipado y evaluación de hardware DEEPX: el artefacto sirve como referencia de rendimiento y paridad (coseno 0,999571 frente a FP32) para validar cadenas de compilación DXNN y comparar con otras cuantizaciones.
- Automatización de inventario o logística: reconocimiento de paquetes, vehículos y objetos en cintas o almacenes con inferencia local de baja latencia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_rt` sobre `dxm1-open 3.0.0`, flujo único, 10 calentamientos y 100 ejecuciones del fotograma cero (excluye decodificación de imagen y NMS):

| Métrica | Valor |
|---|---:|
| Tamaño del binario | 3,72 MB (1 grafo) |
| Throughput (flujo único) | 96,03 FPS (10,413 ms por fotograma) |
| Tiempo de firmware NPU | 6,985 ms por fotograma |
| Coseno de cabezas crudas frente a FP32 (5 imágenes) | 0,999571 |
| Objetos COCO detectados a IoU >= 0,50 | 9/17 |

No se han publicado resultados de benchmarks estándar (mAP en COCO val, latencia en otras plataformas) en la información disponible. La métrica de 9/17 objetos a IoU >= 0,50 es una comprobación de paridad sobre 5 imágenes, no un mAP completo.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato tarjeta M.2 con enlace PCIe Gen3 x4; es el único acelerador soportado por el binario DXNN v9.
- VRAM: no aplica; el modelo se ejecuta en la NPU, no en GPU. El binario ocupa 3,72 MB en almacenamiento.
- GPU recomendadas: no aplica. No hay soporte documentado para CUDA, ROCm ni otras GPU en este artefacto.
- Cabe en hardware de borde: sí, siempre que el sistema incluya una DX-M1; no se ejecuta en GPU de consumo ni en CPU sin el runtime específico.
- Despliegue: `dx-open-driver` + `dx-open-runtime` (ejemplo `vision.py` para preparar entradas y decodificar salidas) y el binario `dx_open_rt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son runtimes de LLM.
- Latencia y throughput: 10,413 ms por fotograma en flujo único (96,03 FPS); 6,985 ms de tiempo de firmware NPU. Excluye decodificación de imagen y NMS.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-DX-M1 (este) | no disponible (base `yolo11n`) | 640x640 | DXNN v9 / `dx-open-runtime` | AGPL-3.0 | Hugging Face, 0 descargas |
| Ultralytics/YOLO11 (`yolo11n`) | no disponible en la información | 640x640 | PyTorch / ONNX / TensorRT | AGPL-3.0 | Hugging Face, modelo base oficial |
| Otras cuantizaciones INT8 de YOLO11n | no disponible | 640x640 | ONNX Runtime, OpenVINO, TFLite | AGPL-3.0 | no disponible en la información |

La comparativa se limita al modelo base y a cuantizaciones genéricas porque no se han proporcionado datos de alternativas concretas para NPU DEEPX. La diferencia clave frente al modelo base es el formato propietario DXNN y el rendimiento medido en DX-M1; frente a cuantizaciones ONNX/OpenVINO, el artefacto solo es útil si el hardware objetivo es DEEPX.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el código fuente; revisar el NOTICE y la licencia antes de integrarlo en producción.
- El modelo solo detecta las 80 clases de COCO; no cubre clases personalizadas ni dominios específicos sin reentrenamiento del modelo base.
- La paridad medida es de 9/17 objetos COCO a IoU >= 0,50 sobre 5 imágenes: es una muestra pequeña y no garantiza el mismo mAP que el modelo FP32 en todos los escenarios.
- La cuantización INT8 puede degradar la detección de objetos pequeños o de bajo contraste; no se documenta el método de calibración ni su impacto por clase.
- El postprocesado (decodificación de cajas y NMS) no está incluido en el grafo; debe implementarse en host y afecta a la latencia extremo a extremo.
- Dependencia total del hardware DEEPX DX-M1 y de los repositorios `dx-open-driver` y `dx-open-runtime`; no hay portabilidad documentada a otras NPU o GPU.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; el soporte y la evolución dependen de Xylolabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- No se documentan sesgos del modelo base ni evaluación por subgrupos; al ser un detector COCO, hereda los sesgos de etiquetado y cobertura de ese dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11n-DX-M1
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo (referenciado en la model card)
- Licencia: `LICENSE` y `NOTICE` en el repositorio del modelo
