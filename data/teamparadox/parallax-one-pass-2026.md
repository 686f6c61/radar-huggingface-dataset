# TeamParadox/parallax-one-pass-2026

## Resumen

Parallax one-pass engine (FRC 2026) es un conjunto de tres redes neuronales pequenas publicadas por TeamParadox (FRC Team 2102) para el analisis automatico de retransmisiones de la competicion FIRST Robotics Competition (FRC) de la temporada 2026. El sistema decodifica una retransmision de partido en una sola pasada y extrae de forma simultanea la caja delimitadora, el numero de bumper, la trayectoria, la orientacion y los disparos de cada robot, cubriendo la camara principal y las dos camaras de esquina.

El paquete incluye `detector.pt` (YOLO26s, 20 MB, deteccion de robots, bumpers, aperturas de hub y balones de fuel), `shots.pt` (3 MB, estimacion de disparos por robot en decimas de segundo) y `heading.pt` (12 MB, orientacion del robot a partir de un recorte). El motor completo utiliza tambien dos modelos complementarios del mismo autor: el lector de numeros de equipo y el embedder de robots.

Es relevante porque demuestra una estrategia de vision por computador orientada a un dominio muy acotado: sustituir modelos grandes de proposito general por redes especializadas y ligeras que caben en memoria reducida, se ejecutan en tiempo real sobre una GPU de consumo alto (91-102 s por partido de tres camaras en una RTX 3090) y permiten a equipos de robotica sin infraestructura pesada hacer scouting automatizado de sus rivales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26s; ShotNet (`TeamShotNet`) y `HeadingNet` propietarias (no publicadas) |
| Parametros totales | No disponible (tamanos de checkpoint: 20 MB, 3 MB y 12 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de vision) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 (Ultralytics) |
| Formato de pesos | PyTorch (`.pt`); compatible con Ultralytics para `detector.pt` |

## Arquitectura y entrenamiento

`detector.pt` es un checkpoint YOLO26s estandar cargable con Ultralytics, con cinco clases: `fuel_ball`, `robot`, `hub_opening`, `blue_bumper` y `red_bumper`. Sustituye a tres redes mayores por una sola. Se entreno con el dataset `det_v5` de TeamParadox y 9.026 paneles procedentes de siete eventos, etiquetados combinando las cajas del autor y las de modelos mayores propios; algunos de esos modelos mayores vieron fotogramas de una simulacion cedida por el equipo FRC 3128.

`shots.pt` (`TeamShotNet`) predice cuantos balones envia cada robot a su hub (o a otro sitio) en cada decima de segundo, juzgando a los seis robots a la vez. Se entreno con los lanzamientos de las exportaciones publicas de partidos de Jonathan Norris / FRC Vision Scout (108 partidos) y 34 de sus partidos simulados. `heading.pt` (`HeadingNet`) estima la orientacion del robot a partir de un recorte y se entreno con el conjunto publico de angulos de robot de Norris (186.569 recortes). El codigo de `TeamShotNet` y `HeadingNet` aun no es publico y se anuncia que llegara al repositorio de Parallax en GitHub. No se documentan detalles de RLHF/DPO, ni numero total de tokens ni composicion completa del dataset, al tratarse de modelos de vision.

## Capacidades

- Deteccion de objetos en retransmisiones multicanara: robots, bumpers azules y rojos, aperturas de hub y balones de fuel.
- Video understanding en una sola pasada por fotograma, cubriendo camara principal y ambas camaras de esquina.
- Estimacion de disparos por robot a resolucion temporal de 0,1 s, contabilizando todos los robots simultaneamente.
- Estimacion de orientacion de robot (eje del chasis y frente) a partir de un recorte.
- Seguimiento de trayectoria y asociacion de robots con numero de equipo (mediante el modelo complementario `parallax-team-number-reader`).
- Embeddings de identidad de robot (mediante `parallax-robot-embedder`), utiles para reidentificacion.
- Integracion en pipelines Ultralytics (`YOLO(hf_hub_download(...))`), lo que facilita el despliegue en Python.
- No es un modelo linguistico: no tiene tool calling, function calling, modo de razonamiento, ni capacidades multilingues.

## Casos de uso

- Scouting automatizado de rivales en FRC: procesar las retransmisiones de los partidos del torneo y obtener, en minutos, las trayectorias y la tasa de disparos de cada equipo sin etiquetado manual.
- Analisis de rendimiento de equipo propio: medir en cada partido cuantos balones envia el robot propio por decima de segundo y contrastarlo con lo esperado segun la estrategia de juego.
- Evaluacion de estrategia de alianza: comparar la contribucion de cada robot a los disparos del hub y detectar alianzas con desequilibrios ofensivos.
- Validacion de simulaciones: el motor puede correr sobre partidos simulados (como los cedidos por el equipo 3128) para comparar el rendimiento esperado con el real.
- Reidentificacion y seguimiento: combinar `detector.pt`, el lector de numeros de equipo y el embedder de robots para seguir a un mismo robot a lo largo de un partido con cambios de camara.
- Investigacion en vision aplicada: el paquete sirve como caso de estudio de modelos ligeros especializados frente a deteccion de proposito general en dominios concretos.
- Herramientas para arbitraje o revision: la deteccion de `hub_opening`, `fuel_ball` y bumpers por color permite revisar jugadas disputadas con pistas visuales cuantificadas.

## Benchmarks y rendimiento

Los datos publicados son de dominio especifico y no corresponden a benchmarks generales (MMLU, HumanEval, etc.). No se han publicado resultados de benchmarks genericos en la informacion disponible.

| Prueba | Resultado |
|---|---|
| Motor completo, 9 retransmisiones no vistas (hand-track) | 1.250 de 1.293 posiciones correctas dentro de 1 m; 14 con equipo erroneo |
| Velocidad del motor completo, 3 camaras, RTX 3090 | 91-102 s por partido (incluye disparos y orientacion) |
| Disparos, 2 partidos etiquetados a mano (2026cur QM22 y QM84) | F1 0.80, precision 0.71, recall 0.92 (puntuacion de desarrollo) |
| Disparos, 27 rafagas en partidos no vistos, dos revisores independientes | 130 balones estimados frente a 132,5 contados |
| Disparos, robots ocultados a proposito en partidos no vistos | 1.298 de 1.452 disparos etiquetados detectados |
| Disparos, 3 partidos simulados con ground truth exacto | 2.046 disparos estimados frente a 2.131 reales |
| Orientacion (heading), 12 equipos no vistos | Eje del chasis dentro de 15 grados en 97,4% de recortes; frente real dentro de 30 grados en 86,5% |

## Requisitos de hardware

- GPU recomendada por el autor: RTX 3090, con 91-102 s por partido de tres camaras para el motor completo.
- El detector (`detector.pt`, 20 MB) y `heading.pt` (12 MB) son ligeros y caben con holgura en GPUs de consumo como RTX 3060, RTX 4070 o superiores, y probablemente en GPUs integradas solo para inferencia por fotograma con baja tasa.
- `shots.pt` (3 MB) es el componente mas ligero; aun no se publica el codigo de ejecucion.
- VRAM exacta no disponible; por los tamanos de checkpoint (20 MB, 3 MB, 12 MB) la inferencia cabe con espacio sobrado en tarjetas con 8 GB o mas, y en GPUs con 4 GB para el detector aislado.
- Despliegue: `detector.pt` es un checkpoint Ultralytics estandar, por lo que se puede ejecutar con Ultralytics, ONNX Runtime/OpenVINO tras exportacion, o en pipelines sobre GPUs NVIDIA con PyTorch. El contenedor de inferencia de `shots.pt` y `heading.pt` no esta publicado.
- Latencia y throughput: no se reportan FPS por componente; solo el tiempo total por partido (91-102 s en RTX 3090) para tres camaras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parallax one-pass engine (FRC 2026) | Detector + ShotNet + HeadingNet especifico de FRC | 20 MB + 3 MB + 12 MB | No aplica (vision) | 1.250/1.293 posiciones a <1 m; F1 0.80 en disparos | AGPL-3.0 | Hugging Face; codigo de dos redes pendiente de publicacion |
| YOLO26s generico | Detector de objetos | ~20 MB | No aplica | No disponible en la informacion | AGPL-3.0 (Ultralytics) | Publico en Ultralytics |
| FRC Vision Scout (Jonathan Norris) | Plataforma de scouting FRC | No disponible | No aplica | No disponible | No disponible | frcscout.app |
| Modelos VLM generales (p. ej. de video understanding) | Comprension video general | Varios GB | Decenas de miles de tokens | No disponible en la informacion | Segun modelo | Publicos |

La comparativa detallada con YOLO26s generico o con VLMs generales no esta disponible en la informacion proporcionada. La diferencia clave frente a un VLM generico es el coste computacional (segundos por partido de 3 camaras en lugar de minutos) y la salida estructurada (cajas, disparos y orientacion), a cambio de especializacion estricta en la temporada FRC 2026.

## Limitaciones y advertencias

- Solo valido para el juego FRC 2026: los robots se detectan en otras temporadas, pero la nocion de disparo corresponde a fuel en un hub de 2026.
- Las rafagas mas rapidas se subestiman: se reportan alrededor de 13 balones por segundo donde las etiquetas indican 16.
- Los disparos mientras un robot esta oculto son estimaciones, con la incertidumbre anadida.
- Confusion frecuente entre frente y parte trasera del robot: 86,5% de recortes con el frente real dentro de 30 grados, pero con confusion documentada.
- La metrica de disparos F1 0,80 esta calculada en los mismos dos partidos usados en el diseno, por lo que debe tratarse como puntuacion de desarrollo y no como rendimiento generalizado.
- Licencia AGPL-3.0 (heredada de Ultralytics): el uso en red puede obligar a publicar el codigo fuente derivado, lo que limita su incorporacion en productos cerrados.
- El codigo de `TeamShotNet` y `HeadingNet` no es publico todavia; no puede reproducirse el motor completo sin esperar su publicacion.
- El repositorio pesa 0,0 GB segun Hugging Face, aunque los checkpoints descritos suman 35 MB; verificar los archivos disponibles antes de desplegar.
- Dependencia de modelos complementarios (`parallax-team-number-reader` y `parallax-robot-embedder`) para la asociacion de equipos, cuya licencia y rendimiento no se detallan aqui.
- Uso de datos cedidos por Jonathan Norris / FRC Vision Scout y de una simulacion del equipo 3128: revisar las condiciones de atribucion antes de redistribucion publica.

## Enlaces

- Hugging Face: https://huggingface.co/TeamParadox/parallax-one-pass-2026
- Repositorio Parallax en GitHub: https://github.com/Paradox2102/frc-vision-scorer
- Lector de numeros de equipo: https://huggingface.co/TeamParadox/parallax-team-number-reader
- Embedder de robots: https://huggingface.co/TeamParadox/parallax-robot-embedder
- Dataset `parallax-det-v5`: https://huggingface.co/datasets/TeamParadox/parallax-det-v5
- FRC Vision Scout: https://frcscout.app
