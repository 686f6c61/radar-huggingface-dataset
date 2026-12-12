# TeamParadox/parallax-det-v4

## Resumen

Parallax det_v4 es un conjunto de dos detectores de objetos desarrollados por TeamParadox (FRC Team 2102, Team Paradox) para su sistema de vision y scouting de competiciones de FIRST Robotics Competition (FRC). El modelo resuelve el problema de localizar y clasificar los elementos clave del campo de juego en retransmisiones en directo: balones de combustible, robots, aperturas de hub y bumpers azules y rojos, lo que permite nombrar a cada robot a partir del color de su bumper.

El paquete incluye dos arquitecturas especializadas por punto de vista: un YOLO26l entrenado a 1280 píxeles y desplegado a 960 para la cámara principal, y un RT-DETR-L a 1024 para las cámaras de esquina. Ambos modelos comparten un espacio de cinco clases y se distribuyen como pesos PyTorch (`.pt`) compatibles con la librería Ultralytics. Esta es la generación anterior de los detectores unificados de Parallax y actúa como respaldo cuando det_v5 no está disponible.

La relevancia del modelo es acotada pero concreta: es un componente de producción de un sistema open source de scouting deportivo, con pesos publicados bajo licencia AGPL-3.0 y entrenado sobre datos reales de retransmisiones de las temporadas 2025 y 2026. No es un modelo de propósito general, sino un detector de dominio específico optimizado para el vocabulario visual de la FRC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26l (camara principal) y RT-DETR-L (camaras de esquina) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; cuantizacion no documentada) |
| Idiomas soportados | no aplica (deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 0,1 GB |
| Clases | 5: `fuel_ball`, `robot`, `hub_opening`, `blue_bumper`, `red_bumper` |
| Tamano de inferencia | 960 (principal), 1024 (esquina) |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

El paquete combina dos familias de detectores. El modelo principal es un YOLO26l, un detector denso de una etapa de la familia YOLO, entrenado a resolución 1280 y desplegado a 960 píxeles. El modelo de esquina es un RT-DETR-L, un detector transformer end-to-end basado en DETR, desplegado a 1024 píxeles. Esta separación por punto de vista permite adaptar cada arquitectura a las características de su cámara: la vista principal prioriza velocidad y precisión en objetos cercanos, mientras que las vistas de esquina cubren ángulos más amplios y ocluidos.

El entrenamiento utilizó fotogramas de retransmisión de múltiples sedes de las temporadas 2025 y 2026 (vistas principal y de esquina), conjuntos curados de bumpers y campo, y dos conjuntos de Roboflow Universe: `frc` (licencia MIT) y `frc-bumpers-red-blue` (CC BY 4.0). Las clases ausentes se completaron mediante un ensemble de profesores (teacher ensemble). Ambos conjuntos de entrenamiento incluyen 18 fotogramas de un vídeo de partido simulado proporcionado por el equipo FRC 3128, y el modelo principal se entrenó además con renders de Blender de ese mismo partido. Los scripts de entrenamiento están en `scripts/det_v4/`.

## Capacidades

- Detección de objetos en cinco clases específicas del dominio FRC: balones de combustible, robots, aperturas de hub y bumpers azules y rojos.
- Localización de robots en el campo a partir de retransmisiones en directo, con vistas principal y de esquina.
- Identificación de equipos por color de bumper (azul o rojo).
- Detección de aperturas de hub para el análisis de interacción con el campo.
- Integración con la librería Ultralytics mediante las clases `YOLO` y `RTDETR`.
- Descarga directa de pesos desde Hugging Face con `hf_hub_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un detector de visión.

## Casos de uso

- Scouting automatizado de partidos FRC: el sistema Parallax usa estos pesos para rastrear a cada robot en la retransmisión y asignarle un nombre a partir del color de su bumper, generando estadísticas de participación sin anotación manual.
- Análisis post-partido de retransmisiones: procesar el vídeo completo de un evento para extraer trayectorias y tiempos de interacción con el hub, usando el modelo principal para la cámara central y el de esquina para los ángulos laterales.
- Respaldo de producción en el pipeline Parallax: cuando det_v5 no está disponible, det_v4 actúa como fallback con un rendimiento en validación compartida aproximadamente equivalente.
- Detección de bumpers para identificación de alianzas: el modelo distingue bumpers azules y rojos, lo que permite etiquetar automáticamente a los robots por alianza en cada fotograma.
- Monitorización en tiempo real durante eventos: con resoluciones de 960 y 1024 píxeles y arquitecturas de una etapa, es adecuado para inferencia por fotograma en flujos de vídeo en directo.
- Investigación en visión deportiva: servir de base o punto de comparación para experimentos de detección de objetos en dominios con oclusiones severas, movimiento rápido y condiciones de iluminación variables.
- Entrenamiento y ajuste fino: los scripts de `scripts/det_v4/` y los pesos publicados permiten reproducir el entrenamiento o adaptar el detector a otras competiciones de robótica con vocabulario visual similar.

## Benchmarks y rendimiento

Datos de validación publicados en la model card:

| Fichero | Vista | Arquitectura | Tamano de inferencia | Val mAP50 | Val mAP50-95 |
|---|---|---|---|---|---|
| `det_v4_main_yolo26l_synth.pt` | Camara principal | YOLO26l (entrenado a 1280) | 960 | 0,894 | 0,729 |
| `det_v4_corner_rtdetrl.pt` | Camaras de esquina | RT-DETR-L | 1024 | 0,872 | 0,693 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de deteccion de objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano de los pesos YOLO26l y RT-DETR-L, no documentado.
- GPU recomendadas: no disponible. Por el tamano del repositorio (0,1 GB) y las arquitecturas empleadas, es plausible su ejecucion en GPU de consumo, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el tamano reducido del repositorio sugiere que cabe en GPUs de consumo modernas, sin datos oficiales.
- Opciones de despliegue: libreria Ultralytics (`YOLO` y `RTDETR`), con descarga de pesos via `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto / resolucion | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parallax det_v4 (principal) | YOLO26l | 5 (FRC) | 960 | 0,729 | AGPL-3.0 | Hugging Face |
| Parallax det_v4 (esquina) | RT-DETR-L | 5 (FRC) | 1024 | 0,693 | AGPL-3.0 | Hugging Face |
| Parallax det_v5 | no disponible | 5 (FRC) | no disponible | no disponible (mejor en robots borrosos, ocluidos y de esquina) | no disponible | Hugging Face |
| YOLO26l generico (Ultralytics) | YOLO26l | 80 (COCO) | configurable | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| RT-DETR-L generico | RT-DETR-L | 80 (COCO) | configurable | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

La comparativa directa mas relevante es con det_v5, la generacion siguiente del mismo equipo: segun la model card, det_v5 es claramente mejor en robots rapidos, borrosos, ocluidos por railes y en esquinas cerradas, mientras que en el split de validacion compartido ambos estan aproximadamente igualados. Los modelos genericos de Ultralytics no estan especializados en el dominio FRC y requeririan ajuste fino para tareas equivalentes.

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta cinco clases del entorno FRC; no es util fuera de ese contexto sin reentrenamiento.
- Rendimiento inferior en condiciones dificiles: robots rapidos, borrosos, ocluidos por railes o en esquinas cerradas se detectan peor que con det_v5.
- Sesgos conocidos: no documentados en la model card; el entrenamiento se basa en retransmisiones de sedes concretas de 2025 y 2026, por lo que puede generalizar peor a otras condiciones de iluminacion, camaras o temporadas.
- Riesgo de falsos positivos y negativos: no cuantificado en la informacion disponible.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; el uso comercial o la integracion en servicios propietarios requiere revisar el cumplimiento de la licencia.
- Dependencia de la libreria Ultralytics: los pesos estan en formato `.pt` y requieren esa libreria para su carga.
- Datos de terceros: parte del entrenamiento proviene de conjuntos de Roboflow con licencias MIT y CC BY 4.0, cuyas atribuciones deben respetarse.
- Sin datos de latencia, VRAM ni cuantizacion: la evaluacion para produccion requiere medicion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-det-v4
- Modelo sucesor det_v5: https://huggingface.co/TeamParadox/parallax-det-v5
- Repositorio Parallax (frc-vision-scorer): https://github.com/Paradox2102/frc-vision-scorer
- Conjunto Roboflow `frc` (MIT): https://universe.roboflow.com/2006-sk-abtcw/frc-1a4zk
- Conjunto Roboflow `frc-bumpers-red-blue` (CC BY 4.0): https://universe.roboflow.com/2102frcrobots/frc-bumpers-red-blue-e2g7g
