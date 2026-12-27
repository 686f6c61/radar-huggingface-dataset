# seesaw112233/PrimateFlow-face

## Resumen

PrimateFlow Face es un modelo de deteccion de rostros de primates y estimacion de 68 puntos clave faciales (landmarks) desarrollado por Ziqing Shi (usuario seesaw112233) dentro del proyecto PrimateFlow. El modelo parte de los pesos oficiales de Ultralytics YOLO26m-pose y se ha especializado en una unica clase (rostro de primate) con 68 keypoints que siguen el orden iBUG: mandibula (0-16), cejas (17-26), nariz (27-35), ojos (36-47) y boca (48-67).

El modelo resuelve la localizacion simultanea de la caja del rostro y de sus landmarks en una sola pasada de red, algo relevante para investigacion conductual de primates (macaacos y titi) donde el seguimiento facial preciso es la base para analisis de pose, malla 3D y comportamiento. Se distribuye en dos formatos: pesos PyTorch (`best.pt`, YOLO26m-pose entrenado a 640 px) y un paquete Core ML (`face_detector.mlpackage`) con entrada de 320 x 320 pensado para Mac, aunque sin verificar en Neural Engine.

Es relevante ahora porque aplica la arquitectura YOLO26 a un dominio especifico con datos abiertos (PrimateFace v1.0.0, 34.623 imagenes con licencias abiertas), ofreciendo un punto de partida listo para pipelines de vision por computador en etologia y conservacion. El repo ocupa unos 0,1 GB y el modelo tiene descargas y likes practicamente nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-pose (familia Ultralytics YOLO26, detector con cabecera de keypoints) |
| Parametros totales | no disponible (variante "m" de YOLO26-pose; numero exacto no publicado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px en PyTorch y 320 x 320 en Core ML) |
| Tipos de cuantizacion | no disponible (se menciona version Core ML; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y Core ML (`face_detector.mlpackage`); metadatos en `face_meta.json` |

## Arquitectura y entrenamiento

PrimateFlow Face es un detector tipo YOLO26 con cabecera de pose, derivado de los pesos oficiales `YOLO26m-pose` de Ultralytics. En una unica red predice las cajas de los rostros y 68 keypoints por rostro, con confianza por punto. La salida de la version Core ML son tres mapas de caracteristicas en bruto que requieren decodificacion manual en el codigo del usuario (el autor referencia `app/PrimateFlow/Core/Face.swift` del repositorio PrimateFlow como ejemplo de decodificador).

El entrenamiento se realizo sobre PrimateFace v1.0.0, restringido a imagenes Tier-1 (34.623 imagenes con licencias abiertas, con anotaciones CC BY 4.0). Los rostros sin landmarks se usaron unicamente para entrenar la caja. El proceso partio de los pesos oficiales YOLO26m-pose y duro 100 epocas a 640 pixeles en una sola GPU. No se indica en la informacion disponible el uso de RLHF/DPO (no aplica a este tipo de modelo) ni detalles adicionales sobre aumentos de datos; el autor remite a `TRAINING.md` del repositorio PrimateFlow para mas informacion.

## Capacidades

- Deteccion de rostros de primates (una clase) en imagenes.
- Localizacion de 68 landmarks faciales por rostro en orden iBUG: mandibula, cejas, nariz, ojos y boca, con confianza por punto.
- Inferencia en una sola pasada de red (deteccion y landmarks conjuntamente).
- Salida compatible con la API de Ultralytics (`boxes.xyxy`, `keypoints.xy`, `keypoints.conf`).
- Version Core ML para ejecucion en macOS sobre recortes de rostro cuadrados con relleno gris (valor 114).
- No clasifica emociones, no marca orejas y no distingue dientes descubiertos.
- No se reporta soporte de tool calling, agentes ni capacidades linguisticas o multimodales mas alla de la vision.

## Casos de uso

- Seguimiento facial en estudios de etologia: integracion del modelo en pipelines de video para detectar y seguir rostros de macacos fotograma a fotograma, obteniendo cajas y landmarks que alimentan analisis de pose y conducta.
- Medida de apertura de boca: los landmarks 48-67 permiten estimar la apertura oral; el autor reporta una correlacion de 0,96 con la referencia en imagenes de test.
- Preprocesamiento para malla 3D y reconstruccion de pose: los 68 puntos sirven de entrada a modelos de malla facial o de pose corporal dentro del ecosistema PrimateFlow.
- Revision de datasets de primates: deteccion automatica de rostros y landmarks para anotar o validar imagenes de censos y estudios de campo con licencias abiertas.
- Aplicaciones de escritorio en macOS: el paquete Core ML permite ejecutar el detector localmente en Mac sobre recortes de rostro a 320 x 320, util para herramientas de analisis sin GPU dedicada.
- Investigacion academica reproducible: al partir de YOLO26m-pose y entrenarse con PrimateFace (Zenodo) y codigo disponible, sirve como linea base comparable para nuevos trabajos de landmarks en primates.
- Prototipado rapido con Ultralytics: la API estandar permite cargar `best.pt` y realizar inferencia en pocas lineas, adecuado para validar ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

En imagenes de PrimateFace reservadas para test (no vistas en entrenamiento), el autor reporta:

| Metrica | Resultado | Notas |
|---|---|---|
| Error de landmarks | ~1,5-2 % del tamano del rostro | La mayoria de landmarks de referencia generados por el propio modelo de PrimateFace |
| Correlacion de apertura de boca | 0,96 | Frente a la referencia |
| Error en caras verificadas por humanos (13 caras de test) | 3,5 % | Subconjunto pequeno con anotacion manual |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es de vision, por lo que esos benchmarks no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; para un YOLO26m-pose a 640 px se espera un consumo modesto, pero no hay cifras publicadas.
- GPU recomendadas: el autor indica entrenamiento de 100 epocas en una sola GPU sin especificar el modelo; para inferencia, cualquier GPU compatible con PyTorch/Ultralytics deberia bastar.
- GPU de consumo: el tamano del repo (0,1 GB) y la variante "m" de YOLO26 sugieren que cabe en GPUs de consumo como RTX 3060 o superiores, aunque no se confirma en la informacion disponible.
- Despliegue: Ultralytics (PyTorch, `best.pt`) y Core ML en macOS (`face_detector.mlpackage`); la version Core ML no ha sido verificada en Neural Engine.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: la version Core ML requiere decodificar manualmente las tres salidas de mapas de caracteristicas; el autor remite al decoder de ejemplo en `app/PrimateFlow/Core/Face.swift`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrimateFlow Face | Detector YOLO26-pose con 68 landmarks de rostro primate | no disponible (YOLO26m-pose) | Imagen 640 px (PyTorch) / 320 x 320 (Core ML) | AGPL-3.0 | Hugging Face (seesaw112233/PrimateFlow-face) y ecosistema PrimateFlow |
| Ultralytics YOLO26m-pose (base) | Detector con cabecera de pose general | no disponible | Resolucion configurable (entrenado aqui a 640 px) | AGPL-3.0 | Ultralytics |
| PrimateFace (modelo de referencia de landmarks) | Modelo de landmarks faciales de primates | no disponible | no disponible | No disponible en la informacion | Zenodo (PrimateFace v1.0.0) |
| YOLOv8-pose (Ultralytics) | Detector con pose general | no disponible | Resolucion configurable | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos adicionales de otros modelos especificos de landmarks de primates en la informacion proporcionada.

## Limitaciones y advertencias

- Rostros girados 90 grados pueden fallar gravemente; el autor sugiere rotar la imagen y reintentar.
- Las bocas muy abiertas son raras en los datos de entrenamiento.
- Los landmarks no muestran dientes ni orejas, por lo que no distinguen dientes descubiertos de boca abierta.
- No debe inferirse emocion ni bienestar del animal solo a partir de este modelo.
- La evaluacion se basa mayoritariamente en landmarks de referencia generados por el propio modelo de PrimateFace; solo 13 caras de test tenian anotacion humana, con un error del 3,5 %.
- La version Core ML no ha sido probada en Neural Engine y devuelve mapas sin decodificar; requiere implementacion de decodificador propia.
- Licencia AGPL-3.0 (impuesta por derivar de Ultralytics YOLO26): no se ofrece otra licencia, ni comercial; quien construya un producto o servicio sobre el modelo debe publicar el codigo fuente completo de ese producto bajo AGPL-3.0.
- El codigo de entrenamiento y conversion del repositorio PrimateFlow esta bajo CC BY-NC 4.0, lo que restringe el uso comercial de ese material.
- Las licencias de las imagenes originales, incluidas algunas CC BY-SA, se recogen en `tier1_license_attribution.csv`; es necesario revisar la atribucion antes de redistribuir imagenes.
- Riesgo de sesgo por la composicion de PrimateFace Tier-1; no se detalla la distribucion de especies ni condiciones de captura.
- Repo reciente (creado el 26 de diciembre de 2026) con 0 descargas y 0 likes; la madurez en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seesaw112233/PrimateFlow-face
- Repositorio PrimateFlow: https://huggingface.co/seesaw112233/PrimateFlow
- Documento de entrenamiento: https://huggingface.co/seesaw112233/PrimateFlow/blob/main/TRAINING.md
- Dataset PrimateFace v1.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24690050
- Licencia AGPL-3.0 del modelo: archivo LICENSE en el repositorio de Hugging Face
- Ultralytics YOLO26 (modelo base): https://ultralytics.com (referencia de Ultralytics/YOLO26)
- Documentacion de lectura en chino: README_zh.md en el repositorio de Hugging Face
