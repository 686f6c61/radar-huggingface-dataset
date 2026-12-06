# sraivante/TinyFaceNet-1M

## Resumen

TinyFaceNet-1M es una red neuronal convolucional de tipo MobileFaceNet desarrollada por el usuario sraivante, diseñada para extraer embeddings faciales de 128 dimensiones a partir de imágenes RGB de 112x112 píxeles. Con solo 1,03 millones de parámetros, el modelo se ha entrenado mediante destilación de conocimiento a partir de insightface `buffalo_l` (ArcFace, 65M parámetros) sobre un archivo fotográfico privado, y posteriormente se ha cuantizado a INT8 con ONNX Runtime. Su propósito no es el reconocimiento facial general, sino la identificación en conjunto cerrado de un grupo reducido de personas previamente enroladas en un dispositivo de borde.

El modelo resuelve un problema muy concreto: responder a la pregunta "¿cuál de mis N personas conocidas es esta cara, o ninguna?" en hardware de bajo consumo como una Raspberry Pi 5, sin GPU y con un peso de apenas 1,1 MB en INT8. No está pensado para verificación 1:1 de personas desconocidas ni para búsqueda 1:N sobre galerías grandes, tareas en las que su rendimiento es deficiente (62,6 % en LFW frente al 50 % del azar).

Su relevancia radica en que se publica como una receta completa de extremo a extremo: pipeline de datos, entrenamiento, estudio de cuantización, prueba con webcam y lecciones aprendidas. Esto lo convierte en una referencia útil para quien quiera destilar su propia red facial minúscula desde ArcFace, más que en un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN estilo MobileFaceNet (destilada de ArcFace) |
| Parametros totales | 1,03 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 112x112 RGB) |
| Tipos de cuantizacion | INT8 (ONNX Runtime), fp32 (ONNX y safetensors) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt`, `.safetensors`, ONNX fp32, ONNX INT8 |
| Entrada | Imagen RGB 112x112 |
| Salida | Embedding de 128 dimensiones con normalización L2 |
| Coste computacional | 171 M MACs por cara |
| Peso INT8 | 1,1 MB |
| Activación pico INT8 | 312 KB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

TinyFaceNet-1M sigue la estela de MobileFaceNet, una arquitectura convolucional ligera pensada para reconocimiento facial en dispositivos móviles. La red recibe imágenes de 112x112 píxeles y produce un embedding de 128 dimensiones normalizado en L2, que se compara mediante distancia coseno o euclídea para decidir la identidad. El entrenamiento se realizó por destilación de conocimiento desde insightface `buffalo_l`, un modelo ArcFace de 65M de parámetros, sobre un archivo fotográfico privado pequeño. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset, aunque por la naturaleza de la tarea se trata de imágenes faciales etiquetadas por identidad.

Una innovación destacable es el enfoque de publicación como receta reproducible: se incluyen los scripts de entrenamiento (`code/train.py`), cuantización y evaluación (`quantize_eval.py`), y enrolamiento (`code/enroll.py`). La cuantización a INT8 con ONNX Runtime reduce el modelo a 1,1 MB y 312 KB de activación pico, lo que permite su despliegue en placas como Raspberry Pi 5 con tiempos de inferencia de 10-20 ms por cara. La cabeza de destilación y el clasificador de 10 vías se eliminaron antes de la publicación, de modo que el checkpoint contiene únicamente el backbone de embeddings.

## Capacidades

- Extracción de embeddings faciales de 128 dimensiones a partir de imágenes RGB de 112x112.
- Identificación en conjunto cerrado: responde "cuál de mis N personas es esta, o ninguna" para grupos de 5-20 personas enroladas previamente.
- Rechazo de desconocidos con umbral (THR) de 0,55, con una tasa del 97,2 % de rechazo sobre 12.000 caras no vistas.
- Funcionamiento offline en dispositivos de borde sin GPU (Raspberry Pi 5, Pi 4, Pi Zero 2 W, Jetson, Coral Edge TPU, móviles Android/iOS).
- Cuantización INT8 lista para ONNX Runtime, con conversión posible a TFLite y Edge TPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No soporta reconocimiento facial general ni verificación de personas no enroladas.

## Casos de uso

- Etiquetado de familiares en archivos fotográficos y de vídeo personales: el modelo se ejecuta offline en una Raspberry Pi 5 y clasifica cada cara detectada como una de las identidades enroladas o como "desconocido", con una precisión del 94-98 % en fechas reservadas para 9 identidades.
- Timbre inteligente o cámara doméstica: permite responder si una cara pertenece a un miembro del hogar, combinando el modelo con un detector ligero y un voto de 7 fotogramas en `live_test.py` para reducir falsos positivos en condiciones de poca luz.
- Organización automática de álbumes familiares: el pipeline completo (detector + alineamiento + embedding) corre a 5-10 fps en Raspberry Pi 5, suficiente para procesar lotes de fotos sin conexión.
- Destilación de un modelo facial propio: los scripts `code/train.py` y `quantize_eval.py` permiten replicar el proceso de destilación desde ArcFace sobre un conjunto de fotos propio, ajustando el número de identidades y el umbral.
- Despliegue en dispositivos móviles: el archivo ONNX puede convertirse a NNAPI o CoreML para ejecutarse en Android/iOS con tiempos de 5-15 ms por cara, útil en aplicaciones de control de acceso a un grupo reducido.
- Integración en placas con NPU: en Rockchip RK3588 o Google Coral Edge TPU se alcanzan 1-3 ms por cara, lo que permite construir un sistema de reconocimiento de hogar o pequeña oficina con hardware de bajo coste.
- Enrolamiento de un equipo pequeño: con 5-20 caras por persona y `code/enroll.py`, se puede montar un sistema de identificación para un equipo de trabajo o un hogar, siempre que todas las personas se enrolen de antemano.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LFW (6000 pares, protocolo 10-fold) | 62,6 % | Azar = 50 %; insuficiente para verificación general |
| Identificación en conjunto cerrado (9 identidades, fechas reservadas) | 94-98 % | Uso principal del modelo |
| Rechazo de desconocidos (12.000 caras no vistas, THR 0,55) | 97,2 % | Tasa de rechazo correcta |
| Tiempo de inferencia en Raspberry Pi 5 (INT8) | ~10-20 ms/cara | Estimación; pipeline completo 5-10 fps |
| Tiempo de inferencia en CPU de escritorio (INT8) | ~3 ms/cara | Medido |
| Coste computacional | 171 M MACs/cara | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo INT8 ocupa 1,1 MB de pesos y 312 KB de activación pico, por lo que cabe en cualquier CPU moderna.
- GPU recomendadas: no son necesarias; en NVIDIA Jetson Orin Nano/Nano se alcanza <2 ms por cara con TensorRT u ORT-CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, aunque su uso típico es CPU.
- Opciones de despliegue: ONNX Runtime (CPU, ARM64, CUDA), TensorRT, TFLite (con conversión), Edge TPU compiler, ORT Mobile, NNAPI, CoreML.
- Latencia y throughput estimados: Raspberry Pi 5 ~10-20 ms/cara (5-10 fps con pipeline completo); Pi 4 ~30-60 ms; Pi 3 ~80-150 ms; Pi Zero 2 W ~100-200 ms; Jetson <2 ms; Coral Edge TPU ~1-3 ms; Android/iOS ~5-15 ms; ESP32-S3 ~3-8 s (experimental); Raspberry Pi Pico 2 no práctico.
- El detector facial, no este embedder, es el cuello de botella en placas pequeñas; se recomienda emparejarlo con BlazeFace (~0,1 M), SCRFD-500M o Ultra-Light-Fast (~1 MB) en lugar del `det_10g` de buffalo_l.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyFaceNet-1M | 1,03 M | Imagen 112x112 | LFW 62,6 %; conjunto cerrado 94-98 % | Apache 2.0 | Hugging Face |
| MobileFaceNet (original) | ~1 M | Imagen 112x112 | No disponible en la información | No disponible | No disponible |
| insightface buffalo_l (ArcFace) | 65 M | Imagen 112x112 | No disponible en la información | No disponible | No disponible |
| BlazeFace (detector) | ~0,1 M | Imagen | No disponible en la información | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos de estos modelos en la información proporcionada; la comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- No es un modelo de reconocimiento facial general: su rendimiento en LFW (62,6 %) está muy cerca del azar y no sirve para verificación 1:1 de personas desconocidas.
- No debe usarse para búsqueda 1:N sobre galerías grandes, vigilancia ni verificación de identidad, ya que no separa desconocidos entre sí.
- Solo funciona bien en conjuntos cerrados donde todas las personas se han enrolado previamente (5-20 caras por persona).
- El checkpoint contiene únicamente el backbone de embeddings; no incluye la cabeza de clasificación ni los centroides de identidad, por lo que no puede nombrar a nadie por sí solo.
- No se publican fotos, vídeos ni recortes faciales; los nombres se sustituyen por `PERSON_A ... PERSON_I` + `other` para preservar la privacidad.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos/negativos en la clasificación según el umbral elegido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se entrenó sobre un archivo privado y destilado de buffalo_l; conviene revisar las condiciones de uso de insightface para producción.
- El detector facial es el cuello de botella en placas pequeñas; el rendimiento del pipeline completo depende del detector elegido.
- Las estimaciones de tiempo en placas distintas de la CPU de escritorio son aproximadas (±2x) y no medidas.
- No soporta idiomas ni texto; es exclusivamente visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/TinyFaceNet-1M
- Repositorio de código y receta: incluido en `code/` del propio repositorio de Hugging Face (no se proporciona URL externa)
- insightface buffalo_l (modelo profesor): no se proporciona enlace en la información disponible
- Paper de MobileFaceNet: no se proporciona enlace en la información disponible
- Paper de ArcFace: no se proporciona enlace en la información disponible
