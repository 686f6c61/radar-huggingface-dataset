# numanbekir/visdrone-yolo11s

## Resumen

visdrone-yolo11s es un detector de objetos YOLO11s (variante "small" de la familia YOLO11 de Ultralytics) entrenado específicamente sobre el conjunto de datos VisDrone2019-DET, orientado a la detección de objetos pequeños en imágenes aéreas capturadas por drones. Lo publica el usuario numanbekir y se distribuye en formato ONNX, con dos variantes de resolución de entrada (640 y 1280 píxeles) derivadas del mismo entrenamiento. Resuelve el problema de detectar peatones, vehículos y otros objetos de pequeña escala (muchos por debajo de 32 píxeles) en vistas cenitales y oblicuas, un escenario donde los detectores genéricos entrenados en COCO rinden mal.

El modelo es relevante para pipelines de visión por computador en aplicaciones de teledetección, vigilancia aérea y análisis de tráfico, donde el tamaño de los objetos y la resolución de entrada marcan la diferencia. La variante de 1280 píxeles mejora notablemente el mAP50 frente a la de 640 (0,503 frente a 0,347 en validación), lo que refleja el compromiso entre coste computacional y precisión en objetos pequeños. El repositorio ocupa 0,1 GB e incluye únicamente los pesos exportados a ONNX, sin pesos PyTorch ni datos de entrenamiento.

Se trata de un modelo de detección, no de un modelo de lenguaje: no genera texto ni razona. Su ficha debe leerse en clave de visión por computador. La licencia es AGPL-3.0 por herencia de Ultralytics YOLO11, y los datos de entrenamiento (VisDrone2019-DET) tienen restricciones de uso académico no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (CNN de detección de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | no disponible (variante "s" de YOLO11; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640 o 1280x1280) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX en float32) |
| Idiomas soportados | no aplica (modelo de detección de objetos, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (modelo); datos VisDrone2019-DET solo uso académico no comercial |
| Formato de pesos | ONNX (`yolo11s_640.onnx`, `yolo11s_1280.onnx`) |
| Clases | 10: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor |
| Entrada | RGB, float32, valores 0-1, forma (1, 3, S, S) con letterbox gris (114) |
| Salida | (1, 14, N): cx, cy, w, h en píxeles + 10 puntuaciones de clase; sin NMS interno |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLO11s, un detector de objetos de una etapa basado en una red convolucional con cuello de agregación de características multi-escala (estilo PAN-FPN) y cabecera de predicción directa de cajas y clases. Se parte de pesos preentrenados en COCO y se hace fine-tuning sobre VisDrone2019-DET con Ultralytics 8.4.175, 50 épocas, semilla 0, batch 16 a 640 y batch 4 a 1280, en una única GPU RTX 3060 Laptop. El mejor checkpoint se selecciona sobre validación y se exporta a ONNX con `yolo export format=onnx`.

No hay innovaciones arquitectónicas propias: el valor está en el ajuste fino sobre un dominio específico (vistas de dron) y en la doble exportación a dos resoluciones. La salida no incluye NMS; el post-procesado (umbral de puntuación, NMS class-aware con IoU 0,7 y deshacer el letterbox) corre en el lado del usuario, con implementaciones de referencia en los repositorios del autor. No se documenta el número exacto de tokens ni composición del dataset más allá de VisDrone2019-DET; tampoco se indica uso de RLHF/DPO, que no aplica a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes aéreas de dron, con 10 clases de tráfico y viandantes (peatones, vehículos, bicicletas, motos, etc.).
- Detección de objetos pequeños: muchos objetos de VisDrone miden menos de 32 píxeles; la variante de 1280 mejora sustancialmente la AP en objetos pequeños (0,223 frente a 0,111 en validación).
- Inferencia vía ONNX Runtime, con entrada y salida explícitas y post-procesado de referencia en Python.
- Dos resoluciones de entrada intercambiables (640 y 1280) según el compromiso precisión/latencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector puro.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Vigilancia aérea y conteo de personas: procesar fotogramas de dron con la variante de 1280 para contar peatones y vehículos en escenas densas, donde la resolución alta reduce los falsos negativos en objetos pequeños.
- Análisis de tráfico urbano: clasificar y localizar coches, furgonetas, camiones, autobuses y motos en imágenes cenitales para estimar ocupación de vías o aparcamientos.
- Seguridad en eventos multitudinarios: detectar aglomeraciones de peatones en vistas oblicuas de dron y activar alertas cuando la densidad supera umbrales, usando la salida de cajas y clases.
- Inspección de infraestructuras: localizar vehículos y personas en imágenes de obra o recintos para auditoría de presencia y cumplimiento.
- Búsqueda y rescate asistida: pre-filtrar imágenes aéreas de gran superficie para localizar personas, reduciendo el volumen que revisa un operador humano.
- Pipeline de anotación asistida: usar el modelo como pre-etiquetador en herramientas de anotación para acelerar la creación de datasets propios del dominio aéreo, con revisión humana posterior.
- Integración en sistemas embebidos o edge con ONNX Runtime: desplegar la variante de 640 en dispositivos con recursos limitados para detección en tiempo casi real a bordo de dron.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mAP50 medida con pycocotools sobre etiquetas YOLO convertidas, área all, maxDets 100; detecciones con Ultralytics predict):

| Fichero | Entrada | Salida | mAP50 val | mAP50 test-dev |
|---|---|---|---|---|
| `yolo11s_640.onnx` | (1, 3, 640, 640) | (1, 14, 8400) | 0,347 | 0,288 |
| `yolo11s_1280.onnx` | (1, 3, 1280, 1280) | (1, 14, 33600) | 0,503 | 0,411 |

Con el pipeline ONNX del repositorio (redimensionado con Pillow en lugar de OpenCV): 0,355 / 0,294 a 640 y 0,505 en validación a 1280.

AP en objetos pequeños (IoU 0,50:0,95, validación): 0,111 a 640 y 0,223 a 1280.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un YOLO11s a 640 en float32 cabe holgadamente en GPUs consumer de 4-6 GB; a 1280 el consumo de activaciones crece y conviene al menos 8 GB.
- GPU recomendadas: RTX 3060 (usada en el entrenamiento), RTX 4090, A100, H100 para lotes grandes o alta concurrencia; en CPU es viable con ONNX Runtime para la variante de 640.
- Cabe en GPU consumer: sí, la variante de 640 en GPUs de gama media; la de 1280 requiere más memoria pero sigue siendo asequible en 8 GB o más.
- Opciones de despliegue: ONNX Runtime (referencia del autor), TensorRT, OpenVINO, y cualquier runtime compatible con ONNX; no se distribuyen pesos GGUF ni formatos para llama.cpp/Ollama, que no aplican.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y de la resolución de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/dominio | mAP50 (VisDrone val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| visdrone-yolo11s (este) | no disponible (YOLO11s) | 640 / 1280 | Dominio dron (VisDrone) | 0,347 / 0,503 | AGPL-3.0 | ONNX en HF |
| YOLO11s COCO (Ultralytics) | no disponible (YOLO11s) | 640 | Dominio general (COCO) | no disponible en esta ficha | AGPL-3.0 | Pesos .pt/.onnx |
| YOLOv8s VisDrone (variantes de la comunidad) | no disponible | 640 / 1280 | Dominio dron | no disponible en esta ficha | AGPL-3.0 | variable |
| Detectores genéricos COCO (p. ej. Faster R-CNN) | no disponible | variable | General | no disponible en esta ficha | variable | variable |

No se dispone de cifras comparativas verificadas de los modelos alternativos en la información proporcionada; los datos de la columna propia son los únicos confirmados por el autor.

## Limitaciones y advertencias

- Entrenado sobre vistas cenitales y oblicuas de dron; las fotos a nivel de suelo quedan fuera de distribución y el rendimiento caerá.
- Los objetos pequeños siguen siendo difíciles: AP (IoU 0,50:0,95) en objetos pequeños de 0,111 a 640 y 0,223 a 1280 en validación.
- Las "regiones ignoradas" de VisDrone se descartaron en el conversor de etiquetas, por lo que las detecciones en esas zonas cuentan como falsos positivos en las métricas reportadas.
- Solo hay una ejecución de entrenamiento por resolución de entrada; no se reporta varianza entre semillas.
- Licencia AGPL-3.0 para el modelo (heredada de Ultralytics YOLO11): el uso comercial en productos de red puede obligar a liberar el código fuente; revisar implicaciones legales antes de producción.
- Los datos de entrenamiento VisDrone2019-DET son solo para uso académico no comercial; no se incluyen en el repositorio y sus términos condicionan cualquier uso posterior.
- No incluye NMS en el grafo ONNX: es obligatorio implementar el post-procesado (umbral, NMS class-aware IoU 0,7, deshacer letterbox) o los resultados serán incorrectos.
- Riesgo de falsos positivos y negativos en escenas con oclusiones densas o condiciones de iluminación adversas; no se documentan sesgos demográficos ni geográficos específicos más allá del dominio aéreo.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/numanbekir/visdrone-yolo11s
- Repositorio de entrenamiento y pipeline ONNX: https://github.com/numanbekir/aerial-object-detection
- Código de evaluación (mAP estilo COCO): https://github.com/numanbekir/detection-eval
- Dataset VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- Ultralytics YOLO11 (framework base): https://github.com/ultralytics/ultralytics
