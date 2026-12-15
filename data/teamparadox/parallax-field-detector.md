# TeamParadox/parallax-field-detector

## Resumen

Parallax field detector es un detector de objetos basado en YOLO26s, desarrollado por TeamParadox (FRC Team 2102) para el sistema de vision Parallax, una herramienta de scouting para la competicion FIRST Robotics Competition (FRC). El modelo detecta tres clases sobre video de retransmision: `fuel_ball`, `robot` y `hub_opening`, con un tamano de entrada de 640 px.

Se trata de un fine-tuning de un modelo YOLO26s de campo anterior (primavera de 2026), entrenado durante 40 epocas sobre 1.024 fotogramas de video de retransmision procedentes de 13 eventos de la temporada 2026. El modelo fue el detector principal de Parallax antes de los detectores unificados de 5 clases, y ahora forma la mitad robot/fuel/hub del sistema de respaldo de dos modelos, emparejado con `parallax-bumper-detector`.

Su relevancia es acotada pero concreta: es un ejemplo de pipeline de vision aplicada a robotica competitiva, con pesos publicados bajo licencia AGPL-3.0 y un dataset de destilacion abierto, lo que permite reproducir y adaptar el flujo completo para otras competiciones o entornos de video broadcast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (familia Ultralytics YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de objetos, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `hub_zone_yolo26s_2026cur_v2.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26s de la libreria Ultralytics, orientado a deteccion de objetos en tiempo real con resolucion de entrada de 640 px. La arquitectura concreta (backbone, neck y cabeza) corresponde a la implementacion estandar de YOLO26s en Ultralytics; no se detalla en la model card la configuracion exacta de capas ni el numero de parametros.

El entrenamiento parte de un modelo YOLO26s de campo previo de Parallax (primavera de 2026) y se realiza durante 40 epocas a 640 px sobre 1.024 fotogramas de video de retransmision de 13 eventos de la temporada 2026, de los cuales 294 proceden del evento Curie. Las etiquetas se generaron por destilacion, y el dataset asociado esta publicado en Hugging Face. No se indica en la informacion disponible si hubo tecnicas adicionales como aumento de datos, decodificacion especulativa o post-procesado especifico.

## Capacidades

- Deteccion de objetos en imagen de video broadcast con tres clases: `0: fuel_ball`, `1: robot` y `2: hub_opening`.
- Inferencia sobre fotogramas individuales a 640 px con umbral de confianza configurable (el ejemplo de la model card usa `conf=0.25`).
- Integracion directa con la libreria Ultralytics (`YOLO(...)`), lo que facilita su uso en pipelines de vision existentes.
- Uso como componente de un sistema de dos modelos en respaldo, emparejado con `parallax-bumper-detector` para la parte de identificacion de bumpers.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio o lenguaje natural.

## Casos de uso

- Scouting automatizado de robots en FRC: el modelo detecta robots y elementos de juego en fotogramas de la retransmision oficial, permitiendo construir estadisticas de posicionamiento y actividad a lo largo de un evento sin anotacion manual.
- Seguimiento de fuel balls y aperturas del hub: al detectar `fuel_ball` y `hub_opening` en el mismo fotograma, se puede estimar la actividad de puntuacion y el flujo de balones hacia el hub en cada alianza.
- Sistema de respaldo en pipelines de vision: al combinarse con `parallax-bumper-detector`, el detector cubre la parte robot/fuel/hub cuando el detector unificado de 5 clases falla o no esta disponible, manteniendo la continuidad del scouting.
- Analisis post-partido de video: procesar la retransmision de un evento completo en modo offline para generar resumenes de posiciones y eventos por robot, aprovechando la inferencia rapida de YOLO26s.
- Prototipado de sistemas de vision para robotica competitiva: el dataset de destilacion y los pesos publicados permiten reproducir el entrenamiento y adaptar el detector a otras temporadas o competiciones con clases similares.
- Investigacion en deteccion sobre video broadcast: sirve como caso de estudio de destilacion de etiquetas sobre video de retransmision con resolucion moderada (640 px) y condiciones de movimiento y desenfoque reales.
- Integracion en herramientas de analisis en directo: al ser un modelo Ultralytics, puede desplegarse en un servicio que consuma el stream del evento y emita detecciones en tiempo real para paneles de scouting.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre su propio split de validacion:

| Metrica | Valor |
|---|---|
| mAP50 | 0,864 |
| mAP50-95 | 0,678 |
| Precision | 0,770 |
| Recall | 0,840 |

No se han publicado resultados comparativos frente a otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO26s a 640 px, es un modelo pequeno que en la practica cabe en GPU consumer, aunque no se proporciona una cifra concreta.
- GPU recomendadas: no disponible; por el tamano de la familia YOLO26s, es razonable esperar buen rendimiento en GPU consumer (gama RTX) y en GPU de datacenter (A100, H100) sin necesidad de estas ultimas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con soporte CUDA; no se especifica el modelo minimo.
- Opciones de despliegue: Ultralytics (libreria nativa, segun el ejemplo de la model card), y en general los backends compatibles con pesos `.pt` de Ultralytics (exportacion a ONNX, TensorRT, etc., no confirmada en la informacion disponible). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia interna del propio proyecto, el modelo se empareja con `parallax-bumper-detector` (TeamParadox) dentro del sistema de respaldo de dos modelos, pero no se ofrecen metricas comparativas entre ambos ni frente a los detectores unificados de 5 clases.

| Modelo | Clases | Entrada | mAP50 | Licencia |
|---|---|---|---|---|
| parallax-field-detector | 3 (fuel_ball, robot, hub_opening) | 640 px | 0,864 | AGPL-3.0 |
| parallax-bumper-detector | no disponible | no disponible | no disponible | no disponible |
| Detectores unificados de 5 clases (Parallax) | 5 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta ajustado para la retransmision del evento Curie 2026; en otros recintos funciona, pero con menor recall sobre robots cerca de la barrera (rail) y sobre robots rapidos o con desenfoque de movimiento.
- Solo detecta tres clases; no cubre la identificacion de bumpers ni otras clases presentes en los detectores unificados de 5 clases.
- La licencia AGPL-3.0 (Ultralytics) impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado; es necesario revisar las implicaciones antes de un uso comercial o en productos cerrados.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos propio de un detector con precision 0,770 y recall 0,840; en escenas con oclusion o movimiento rapido el recall cae.
- No se proporcionan datos de sesgo, robustez frente a cambios de iluminacion, resolucion o camara, ni evaluacion en dominios distintos al video broadcast de FRC.
- El tamano del repositorio aparece como 0.0 GB en la informacion de Hugging Face, lo que puede indicar que los pesos se sirven mediante Git LFS o que el dato no esta actualizado; conviene verificar la descarga real del fichero `.pt`.
- No hay informacion sobre cuantizacion, exportacion a otros formatos ni requisitos minimos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-field-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/TeamParadox/parallax-field-detector
- Modelo emparejado (bumper detector): https://huggingface.co/TeamParadox/parallax-bumper-detector
- Repositorio del sistema Parallax: https://github.com/Paradox2102/frc-vision-scorer
