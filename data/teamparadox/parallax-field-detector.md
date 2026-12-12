# TeamParadox/parallax-field-detector

## Resumen

Parallax field detector es un modelo de deteccion de objetos basado en YOLO26s, desarrollado por Team Paradox (FRC Team 2102) como parte de su sistema de vision y scouting para competiciones de FIRST Robotics Competition (FRC). El modelo esta entrenado especificamente para detectar tres clases de objetos en retransmisiones de video del juego FRC 2026 (REBUILT): `fuel_ball`, `robot` y `hub_opening`. Su proposito es permitir el seguimiento automatico de robots y elementos del juego a partir del livestream del evento, sin necesidad de instrumentacion en el campo.

El modelo se presenta como el detector principal de Parallax antes de la consolidacion en detectores unificados de cinco clases, y ahora funciona como la mitad de un sistema de respaldo de dos modelos, emparejado con `parallax-bumper-detector`. Esta construido sobre la arquitectura YOLO26s con entrada de 640 pixeles y fue afinado mediante destilacion sobre fotogramas de la division Curie de 2026.

La relevancia actual del modelo radica en su caracter especializado: no es un detector generico, sino una herramienta de nicho para analisis deportivo de robotica competitiva, publicada bajo licencia AGPL-3.0 y con pesos disponibles en formato `.pt` de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Tamano de entrada | 640 x 640 |
| Clases detectadas | `fuel_ball`, `robot`, `hub_opening` |
| Epocas de entrenamiento | 40 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s de Ultralytics, una red de deteccion de objetos de una sola etapa orientada a inferencia en tiempo real. La entrada es de 640 pixeles, configuracion estandar de la familia YOLO para equilibrar precision y velocidad. No se dispone de informacion sobre el numero de parametros ni sobre innovaciones arquitectonicas especificas de esta variante.

El entrenamiento consistio en un afinado (fine-tuning) a partir del primer modelo de campo YOLO26s de Parallax (primavera de 2026), utilizando fotogramas de retransmisiones de la division Curie de 2026 etiquetados por destilacion (dataset `data/hub_zone_distill`), durante 40 epocas. No se especifica el numero de imagenes, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales.

## Capacidades

- Deteccion de objetos en tiempo real sobre fotogramas de video de retransmisiones FRC.
- Deteccion de tres clases especificas: balones de combustible (`fuel_ball`), robots (`robot`) y aperturas de hub (`hub_opening`).
- Integracion con la libreria Ultralytics mediante `YOLO` y `hf_hub_download`.
- Umbral de confianza configurable en inferencia (ejemplo con `conf=0.25`).
- Capacidad de seguimiento de multiples robots en el campo cuando se combina con el resto del sistema Parallax.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- **Scouting automatizado en competiciones FRC**: el modelo detecta robots y elementos del juego en el livestream, permitiendo al sistema Parallax generar estadisticas de rendimiento por equipo sin necesidad de observadores humanos.
- **Seguimiento de robots en el campo**: combinado con el detector de parachoques, permite identificar y rastrear cada robot a lo largo de un match, habilitando analisis de trayectorias y tiempos de posesion.
- **Deteccion de interacciones con el hub**: la clase `hub_opening` permite detectar cuando un robot se aproxima o interactua con las aperturas del hub, util para medir puntuaciones y eficiencia ofensiva.
- **Analisis post-partido de retransmisiones**: procesamiento por lotes de videos grabados para extraer metricas de rendimiento y generar informes de scouting.
- **Sistema de respaldo en produccion**: al formar parte del fallback de dos modelos de Parallax, se usa cuando el detector unificado de cinco clases no esta disponible o falla, garantizando continuidad en el pipeline de vision.
- **Investigacion en vision deportiva**: como ejemplo reproducible de destilacion de etiquetas sobre video de retransmision para deteccion de objetos en dominios especializados.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor sobre su propio split:

| Metrica | Valor |
|---|---|
| mAP50 | 0.864 |
| mAP50-95 | 0.678 |
| Precision | 0.770 |
| Recall | 0.840 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO26s con entrada de 640, es esperable que quepa en GPUs de consumo, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano de la familia YOLO26s, pero no confirmado.
- Opciones de despliegue: Ultralytics (Python), con posibilidad de exportacion a otros formatos segun la libreria; no se detallan alternativas como vLLM, llama.cpp u Ollama (no aplican a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico modelo relacionado mencionado es `parallax-bumper-detector`, que complementa a este en el sistema de respaldo de dos modelos, pero no se ofrecen datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax field detector | no disponible | no aplica | mAP50 0.864 | AGPL-3.0 | Hugging Face |
| parallax-bumper-detector | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgo de dominio**: el modelo esta afinado para la retransmision de la division Curie de 2026; en otras sedes funciona pero con menor recall, especialmente en robots cerca de la barandilla y en robots rapidos o desenfocados.
- **Riesgo de falsos negativos**: la menor recall en condiciones no vistas puede provocar perdida de detecciones en produccion si se usa fuera del contexto previsto.
- **Licencia AGPL-3.0**: el uso comercial o la distribucion de software que incorpore el modelo estan sujetos a las obligaciones de la AGPL-3.0, incluida la publicacion del codigo fuente en determinados supuestos.
- **Sin datos de sesgo general**: no se documentan sesgos demograficos ni de otro tipo, aunque al operar sobre video de robotica el riesgo es limitado.
- **Dependencia de Ultralytics**: el modelo requiere la libreria Ultralytics, cuyas versiones y terminos de licencia deben verificarse para produccion.
- **Informacion incompleta**: no se publican parametros, requisitos de hardware ni detalles del dataset, lo que dificulta la evaluacion de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-field-detector
- Modelo complementario: https://huggingface.co/TeamParadox/parallax-bumper-detector
- Repositorio del sistema Parallax: https://github.com/Paradox2102/frc-vision-scorer
