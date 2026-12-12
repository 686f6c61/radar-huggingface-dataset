# wesjos/YOLO26n-face-ReLU

## Resumen

YOLO26n-face-ReLU es un conjunto de dos pesos de deteccion facial de clase unica (`face`) construidos sobre la arquitectura Ultralytics YOLO26n, sustituyendo las activaciones SiLU originales por ReLU. Lo desarrolla el usuario wesjos y se publica bajo licencia AGPL-3.0. El objetivo es doble: por un lado, ofrecer un detector facial ligero entrenado a 640×640 sobre el conjunto WIDER FACE; por otro, demostrar que el cambio a ReLU mejora la compatibilidad y el rendimiento en despliegues NPU e INT8, donde SiLU requiere operaciones `exp` y division que los backends deben emular.

El repositorio incluye dos variantes: un peso de deteccion pura (`yolo26n_face_wider640_relu.pt`, tarea `detect`) que devuelve solo la caja facial, con un mAP50 de 0,6964 en el split val oficial de WIDER; y un peso de pose (`yolo26n_face_wider_pose_ft_kpt.pt`, tarea `pose`) que devuelve caja mas cinco puntos faciales (ojo izquierdo, ojo derecho, punta de nariz, comisura izquierda y comisura derecha) en una sola pasada, con un mAP50 de 0,6585. La diferencia de 3,8 puntos porcentuales entre ambos refleja el coste intrinseco de la competicion de gradientes en multitarea, concentrado casi enteramente en el bucket de caras muy pequenas.

El modelo es relevante para quienes necesitan deteccion facial en tiempo real sobre hardware de borde con aceleradores INT8 o NPU, donde la sustitucion de SiLU por ReLU reporta una mejora de velocidad de aproximadamente 1,4 a 2 veces respecto al original con SiLU, a costa de una perdida de precision que el autor no cuantifica en la informacion disponible. En GPU de escritorio en FP32 con batch 1, ambos son equivalentes, ya que la activacion no es el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n con activaciones ReLU (sustituye SiLU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 (soportado por diseno, activaciones ReLU compatibles con NPU); FP32 en GPU; otros no disponibles |
| Idiomas soportados | no aplica (deteccion facial, independiente del idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Entrada | Imagen 640×640 |
| Tarea | `detect` (caja) y `pose` (caja + 5 landmarks) |
| Clases | 1 (`face`) |
| Dataset de entrenamiento | WIDER FACE |
| mAP50 (deteccion) | 0,6964 |
| mAP50 (pose) | 0,6585 |
| Puntos faciales | 5 (ojo izq., ojo der., nariz, comisura izq., comisura der.), `kpt_shape [5, 3]` |
| Libreria | Ultralytics (probado con 8.4.234) |
| Region | US |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO26n de Ultralytics, un transformer convolutional de una sola etapa (single-stage) orientado a deteccion en tiempo real, con la particularidad de que todas las activaciones SiLU se han reemplazado por ReLU. La motivacion es de compatibilidad con hardware: SiLU requiere `exp` y division, operaciones que los backends NPU e INT8 deben emular, mientras que ReLU es un simple `max(0, x)`. En despliegues NPU/INT8, los pesos ReLU corren aproximadamente 1,4 a 2 veces mas rapido que el original SiLU de la misma arquitectura y anchura; en GPU de escritorio en FP32 con batch 1 ambos rinden igual.

El entrenamiento se realizo a 640×640 sobre WIDER FACE, un dataset de referencia para deteccion facial caracterizado por una gran proporcion de caras muy pequenas. El peso de pose se obtiene por fine-tuning del peso de deteccion anadiendo la cabeza de keypoints, lo que explica la caida de 3,8 pp en mAP50 de deteccion (0,6964 a 0,6585), atribuida por el autor a la competicion de gradientes en multitarea y concentrada en el bucket de caras pequenas. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni si hubo RLHF/DPO (no aplica en vision). No se detalla el numero de parametros ni GFLOPs en la informacion proporcionada.

## Capacidades

- Deteccion de caras en imagenes a 640×640 con una sola clase `face`; la caja cubre la region facial (de la linea del pelo a la barbilla, sin cuello).
- Deteccion de caja mas cinco landmarks faciales en una sola pasada (variante pose): ojo izquierdo, ojo derecho, punta de nariz, comisura izquierda y comisura derecha.
- Confianza por punto de landmark (`kconf`), util para filtrar puntos bajo oclusion o perfil extremo.
- Salida de keypoints normalizados (`xyn`), convertibles a pixeles multiplicando por ancho y alto originales.
- Soporte de escenas densas mediante `max_det=900` (el valor por defecto de 300 trunca fotos de multitudes).
- Inferencia en tiempo real en CPU y GPU; compatible con despliegues NPU/INT8.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision general (solo caras), audio ni otras modalidades.

## Casos de uso

- Deteccion facial en tiempo real en dispositivos de borde: el modelo corre a 640×640 con arquitectura n (nano) y activaciones ReLU, lo que lo hace adecuado para NPU e INT8 en camaras inteligentes y sistemas embebidos donde SiLU penaliza el rendimiento.
- Anonimizacion y desenfoque de caras en pipelines de video: la caja facial permite aplicar blur o pixelado antes de almacenar o transmitir imagenes, con `max_det=900` para escenas concurridas.
- Analisis de aforo y conteo de personas en recintos: el detector devuelve cajas separadas limpiamente en grupos densos (segun los ejemplos de la model card, 6 caras en una foto de grupo sin duplicados), util para estimar ocupacion.
- Alineacion facial para reconocimiento o verificacion: la variante pose entrega cinco puntos que permiten calcular una transformacion afin para normalizar rostros antes de pasarlos a un modelo de reconocimiento facial.
- Deteccion de landmarks para animacion y avatares: los cinco puntos (ojos, nariz, comisuras) sirven para estimar pose de cabeza y expresion basica en aplicaciones de avatares o filtros en tiempo real.
- Preprocesado en pipelines de vision por computador: como etapa de deteccion previa a modelos mas pesados (reconocimiento de emociones, estimacion de edad), reduciendo el area de procesamiento a las regiones faciales.
- Moderacion de contenido y analisis forense: localizacion de caras en imagenes para su posterior clasificacion o censura, con confianza por deteccion para umbralizar.

## Benchmarks y rendimiento

Resultados medidos en el split val oficial de WIDER FACE con el mismo protocolo (segun la model card):

| Peso | Tarea | mAP50 |
|---|---|---|
| `yolo26n_face_wider640_relu.pt` | detect (solo caja) | 0,6964 |
| `yolo26n_face_wider_pose_ft_kpt.pt` | pose (caja + 5 puntos) | 0,6585 |

Diferencia entre ambos: 3,8 pp de mAP50 en deteccion, atribuida a la competicion de gradientes multitarea y concentrada en el bucket de caras muy pequenas (bootstrap pareado, significativo segun el autor).

En los ejemplos de demo, el peso pose detecto 6 caras (confianza 0,80-0,93) en una foto de seis personas, 6 caras (0,93-0,97) en una foto de grupo densa y 4 caras (0,88-0,96) en una escena con cuatro personajes. La reproducibilidad en CPU con `ultralytics 8.4.234`, `imgsz=640, conf=0.25, iou=0.5` devolvio exactamente 6/6/4 caras, con confianzas menores en la re-ejecucion porque las imagenes ya llevaban cajas y puntos dibujados.

No se han publicado resultados de mAP50-95, precision/recall por bucket de tamano ni errores en pixeles de landmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tratarse de un modelo nano (YOLO26n) a 640×640, la huella es reducida y cabe holgadamente en GPU de consumo, aunque no se aportan cifras exactas.
- GPU recomendadas: no especificadas; el modelo esta disenado tambien para NPU e INT8, y se ha probado en CPU con Ultralytics 8.4.234.
- Cabe en GPU de consumo: si, por el tamano nano de la arquitectura, aunque no se detallan modelos concretos.
- Opciones de despliegue: Ultralytics (`pip install ultralytics`), exportacion a formatos compatibles con NPU/INT8 (la razon del cambio a ReLU), PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles de forma numerica; el autor indica que en NPU/INT8 los pesos ReLU corren aproximadamente 1,4-2 veces mas rapido que el SiLU original de misma arquitectura y anchura, y que en GPU de escritorio FP32 batch 1 ambos son equivalentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-face-ReLU (detect) | no disponible | 640×640 | 0,6964 | AGPL-3.0 | Hugging Face |
| YOLO26n-face-ReLU (pose) | no disponible | 640×640 | 0,6585 | AGPL-3.0 | Hugging Face |
| YOLO26n original (SiLU) | no disponible | 640×640 | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otros detectores faciales WIDER FACE | no disponible | variable | no disponible | variable | variable |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El peso de pose pierde 3,8 pp de mAP50 en deteccion respecto al peso de deteccion pura; si solo se necesitan cajas, conviene usar el peso de deteccion.
- La precision se degrada en el bucket de caras muy pequenas, dominante en WIDER FACE; el rendimiento en caras diminutas es inferior al de caras medianas o grandes.
- Los landmarks pueden ser poco fiables bajo oclusion o perfil extremo; se recomienda filtrar por `kconf` punto a punto.
- Mantener `imgsz=640`: resoluciones superiores no fueron validadas y pueden perder precision.
- En escenas densas, el valor por defecto `max_det=300` trunca las detecciones; usar `max_det=900`.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede ser incompatible con productos comerciales cerrados; revisar antes de produccion.
- Riesgo de sesgo: el entrenamiento se limita a WIDER FACE, cuya distribucion demografica puede no representar todos los grupos; no se documentan evaluaciones de equidad.
- No se aportan datos de mAP50-95, precision/recall ni robustez ante condiciones adversas (iluminacion, oclusion, angulos extremos).
- Al ser un modelo de vision de clase unica, no cubre otras tareas (deteccion de objetos generales, segmentacion, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-ReLU
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Dataset WIDER FACE: http://shuoyang1213.me/WIDERFACE/
