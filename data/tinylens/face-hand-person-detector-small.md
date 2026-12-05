# tinylens/face-hand-person-detector-small

## Resumen

`tinylens/face-hand-person-detector-small` es un detector de objetos especializado en localizar caras, manos y personas en imagenes, desarrollado por tinylens. Se trata de un fine-tuning del modelo D-FINE nano de COCO (`ustc-community/dfine-nano-coco`) adaptado a tres clases concretas, con solo 3,7 millones de parametros totales. El modelo resuelve el problema de disponer de un detector unico y ligero para las tres clases mas habituales en tareas de privacidad, edicion fotografica y analisis de escenas humanas, evitando encadenar varios detectores especializados.

La relevancia practica del modelo reside en su tamano: 14 MB en formato int8 ONNX y 18 MB en fp32, lo que permite ejecutarlo en CPU a unos 22-23 ms por imagen de 640x640. Esto lo hace apto para despliegues en navegador, dispositivos de borde y pipelines donde el coste por inferencia importa. La licencia Apache-2.0 y la ausencia de codigo remoto en la integracion con transformers facilitan su adopcion comercial.

El modelo se distribuye en formato ONNX (fp32 e int8) y safetensors, con soporte nativo de `DFineForObjectDetection` en la libreria transformers. El autor publica tambien una variante mayor (`face-hand-person-detector-base`, 10,2M parametros) y una demo en Spaces que permite difuminar caras detectadas directamente en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (transformer de deteccion, fine-tuning de D-FINE nano) |
| Parametros totales | 3.749.405 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 (ONNX, 18 MB) e int8 (ONNX, 14 MB) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Clases detectadas | face, hand, person |
| Resolucion de entrada | 640x640 (redimensionado sin mantener relacion de aspecto) |
| Salidas | scores (1, 300, 3) con sigmoide; boxes (1, 300, 4) en formato cx, cy, w, h relativo |
| Modelo base | ustc-community/dfine-nano-coco |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-nano-coco`, un detector D-FINE de 3,8M parametros entrenado sobre COCO con licencia Apache-2.0. D-FINE es una familia de detectores basados en transformer que refinan las predicciones de cajas mediante un mecanismo de distribucion fina (fine-grained distribution refinement), lo que permite obtener precision competitiva con muy pocos parametros. El fine-tuning se realizo a 640x640 durante 24.000 pasos con batch de 16, optimizador AdamW con learning rate 0,0002 y warmup de 1.000 pasos, aplicando recortes aleatorios del 70-100% por lado y volteos horizontales. Se conservo el checkpoint con mejor AP medio de validacion.

Los datos de entrenamiento son 13.462 imagenes de Open Images train en las que las tres clases (face, hand, person) estan verificadas por humanos y ninguna contiene cajas de tipo group-of. Las anotaciones de Open Images son CC BY 4.0 sobre imagenes CC BY 2.0. La cuantizacion a int8 se genero a partir del modelo fp32 y, segun la model card, mantiene la precision dentro de 1 punto respecto a fp32 en todas las clases, lo que indica una cuantizacion bien calibrada para este rango de tamano.

## Capacidades

- Deteccion de caras en imagenes RGB, con cajas delimitadoras y puntuaciones de confianza por clase.
- Deteccion de manos, incluyendo manos parcialmente visibles u ocluidas dentro de escenas complejas.
- Deteccion de personas, agregando las anotaciones de Open Images de Man, Woman, Boy y Girl en una unica clase `person`.
- Salida multi-clase en una sola pasada: hasta 300 detecciones por imagen con puntuaciones independientes por clase.
- Soporte de inferencia via ONNX Runtime (fp32 e int8) y via transformers con `DFineForObjectDetection` sin codigo remoto.
- Ejecucion en CPU con latencia de 22-23 ms por imagen de 640x640 en un equipo de 12 hilos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de deteccion.

## Casos de uso

- Difuminado automatico de caras en fotos y videos: el modelo detecta caras con AP 57,08 y permite aplicar un desenfoque o pixelado antes de publicar contenido, como demuestra la demo del autor en Spaces. Es adecuado por su baja latencia y porque corre en el navegador sin subir imagenes a un servidor.
- Moderacion de contenido visual: deteccion de personas y manos en imagenes subidas por usuarios para aplicar politicas de privacidad o marcar contenido sensible antes de revision humana.
- Analisis de escenas para accesibilidad: localizar personas y manos en imagenes para generar descripciones o avisos en aplicaciones de asistencia a personas con discapacidad visual, con la ventaja de ejecutarse en dispositivo.
- Preprocesado en pipelines de edicion fotografica: identificar caras y manos para aplicar retoques selectivos (suavizado de piel, correccion de manos) sin intervencion manual, integrándose como etapa previa a modelos generativos.
- Analisis de interaccion en entornos controlados: conteo de personas y deteccion de manos levantadas en aulas, salas de reunion o eventos, con procesamiento en CPU que abarata el despliegue en hardware modesto.
- Filtrado previo en datasets de vision: descartar o etiquetar imagenes que contienen caras o personas antes de entrenar otros modelos, reduciendo riesgos de privacidad en el corpus de entrenamiento.
- Seguridad en dispositivos de borde: deteccion de presencia humana en camaras IP o sistemas de vigilancia con recursos limitados, donde un modelo de 14 MB int8 cabe en memoria y se ejecuta en tiempo real en CPU.

## Benchmarks y rendimiento

AP estilo COCO (IoU 0,50:0,95) y AP50 por clase sobre 8.000 imagenes de test de Open Images V7, evaluadas por el autor con el mismo protocolo para todos los modelos. Cada clase se puntua solo en imagenes donde fue verificada por humanos y sin cajas group-of.

| Modelo | Parametros | Licencia | Face AP (AP50) | Hand AP (AP50) | Person AP (AP50) | ms CPU / imagen |
|---|---|---|---|---|---|---|
| face-hand-person-detector-small, fp32 ONNX (este modelo) | 3,7M | Apache-2.0 | 57,08 (82,92) | 34,20 (63,86) | 51,80 (71,22) | 22 |
| face-hand-person-detector-small, int8 ONNX | 3,7M | Apache-2.0 | 57,17 (83,01) | 34,44 (63,99) | 51,81 (71,09) | 23 |
| face-hand-person-detector-base, fp32 ONNX | 10,2M | Apache-2.0 | 63,54 (87,96) | 38,52 (70,74) | 59,26 (76,94) | 53 |
| face-hand-person-detector-base, int8 ONNX | 10,2M | Apache-2.0 | 63,45 (87,84) | 38,56 (71,03) | 59,09 (76,82) | 57 |
| adetailer face_yolov8n (solo caras) | 3,2M | Apache-2.0 (card) | 50,94 (80,50) | – | – | 14 |
| adetailer face_yolov8s (solo caras) | 11,2M | Apache-2.0 (card) | 51,49 (81,24) | – | – | 28 |
| adetailer hand_yolov8n (solo manos) | 3,2M | Apache-2.0 (card) | – | 25,27 (49,68) | – | 12 |
| adetailer hand_yolov8s (solo manos) | 11,2M | Apache-2.0 (card) | – | 26,81 (52,32) | – | 27 |
| YOLO-Face-Person-Detector (YOLOv8x) | 68,2M | AGPL-3.0 | 44,53 (79,57) | – | 49,51 (67,59) | 190 |
| D-FINE nano COCO (clase person) | 3,8M | Apache-2.0 | – | – | 51,45 (70,32) | 34 |
| D-FINE small COCO (clase person) | 10,3M | Apache-2.0 | – | – | 55,20 (72,82) | 74 |

El autor senala que el modelo int8 queda por detras de D-FINE small COCO en person AP (51,81 frente a 55,20) y en person AP50 (71,09 frente a 72,82). El resto de comparaciones favorecen a este modelo en su categoria de tamano. Los tiempos de CPU son orientativos (ONNX Runtime para los modelos propios, PyTorch para los comparados, 12 hilos).

## Requisitos de hardware

- VRAM: al ser un modelo de 3,7M parametros, la inferencia en GPU requiere menos de 1 GB de VRAM; en CPU funciona con memoria RAM minima (el modelo int8 ocupa 14 MB en disco).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con margen de sobra; tambien A100/H100 para lotes grandes. En la practica, la CPU es suficiente para la mayoria de despliegues.
- Cabe en GPU consumer sin problema; tambien en dispositivos de borde y navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (recomendado para produccion y borde), transformers con `DFineForObjectDetection`, y exportacion a otros runtimes ONNX. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplican a un detector visual).
- Latencia estimada: 22 ms (fp32) y 23 ms (int8) por imagen de 640x640 en CPU de 12 hilos; en GPU la latencia sera considerablemente menor. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto/entrada | Face AP | Hand AP | Person AP | Licencia |
|---|---|---|---|---|---|---|---|
| face-hand-person-detector-small (este) | 3,7M | face, hand, person | 640x640 | 57,08 | 34,20 | 51,80 | Apache-2.0 |
| face-hand-person-detector-base | 10,2M | face, hand, person | 640x640 | 63,54 | 38,52 | 59,26 | Apache-2.0 |
| adetailer face_yolov8n | 3,2M | face | no disponible | 50,94 | – | – | Apache-2.0 (card) |
| adetailer hand_yolov8n | 3,2M | hand | no disponible | – | 25,27 | – | Apache-2.0 (card) |
| YOLO-Face-Person-Detector (YOLOv8x) | 68,2M | face, person | no disponible | 44,53 | – | 49,51 | AGPL-3.0 |
| D-FINE nano COCO | 3,8M | 80 clases COCO | 640x640 | – | – | 51,45 | Apache-2.0 |

La ventaja principal frente a los detectores especializados de adetailer es la cobertura de tres clases en un solo modelo con menor coste agregado que encadenar detectores separados. Frente a YOLO-Face-Person-Detector, ofrece mejor AP con 18 veces menos parametros y una licencia permisiva (Apache-2.0 frente a AGPL-3.0).

## Limitaciones y advertencias

- El modelo solo detecta tres clases (face, hand, person); no reconoce otras categorias de objetos.
- La evaluacion se realizo sobre imagenes upright de Open Images V7; el rendimiento puede degradarse con rotaciones fuertes, oclusiones extremas o imagenes de dominios muy distintos (ilustraciones, vision nocturna, imagenes medicas).
- El redimensionado a 640x640 no mantiene la relacion de aspecto, lo que puede afectar a objetos muy alargados o a imagenes con aspect ratios extremos.
- AP de manos (34,20) notablemente inferior a la de caras y personas; las manos pequenas, parcialmente ocluidas o en movimiento pueden no detectarse.
- La cuantizacion int8 mantiene la precision dentro de 1 punto, pero conviene validar en el dominio concreto de despliegue.
- Riesgo de falsos positivos en escenas con formas que recuerden a caras o manos; el umbral de confianza (0,4 en el ejemplo del autor) debe ajustarse segun la aplicacion.
- No se documentan sesgos demograficos especificos, pero al entrenar sobre Open Images puede heredar sesgos de representacion del dataset.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de las imagenes y anotaciones de Open Images (CC BY 2.0 y CC BY 4.0 respectivamente) si se redistribuyen datos derivados.
- Sin datos publicados de sesgos, robustez adversarial ni evaluacion en dominios distintos a Open Images.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/face-hand-person-detector-small
- Variante base: https://huggingface.co/tinylens/face-hand-person-detector-base
- Demo en Spaces: https://huggingface.co/spaces/tinylens/face-hand-person-detector
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Detector comparado adetailer: https://huggingface.co/Bingsu/adetailer
- Detector comparado YOLO-Face-Person-Detector: https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector
- Dataset Open Images: https://storage.googleapis.com/openimages/web/index.html
