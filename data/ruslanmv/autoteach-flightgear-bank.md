# ruslanmv/autoteach-flightgear-bank

## Resumen

AutoTeach FlightGear Bank es un clasificador de imágenes basado en MobileNetV3, desarrollado por ruslanmv dentro del proyecto BOT-MMORPG-AI. Su función es determinar, a partir de una captura de la vista de persecución (chase view) del simulador FlightGear, si el avión está inclinado a la izquierda (`bank_left`), nivelado (`level`) o inclinado a la derecha (`bank_right`). El modelo se entrenó con la herramienta Premium AutoTeach del autor y se publica como un bundle de pesos PyTorch para su uso con el CLI de BOT-MMORPG-AI.

Se trata de un modelo de visión muy pequeño y especializado: recibe imágenes RGB de 224×126 píxeles, produce tres clases y consume unos 7 ms por imagen en CPU. El conjunto de entrenamiento consta de 1200 capturas de 800×450 tomadas en FlightGear 2020.3 sobre la zona de la bahía de San Francisco, etiquetadas automáticamente con el ángulo de alabeo real leído del property tree del simulador. No es un modelo de lenguaje ni un modelo generativo: es un clasificador cerrado de una única tarea.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de entrenamiento automático de agentes para videojuegos y simuladores, y como componente de percepción en un bucle de control de un bot de vuelo. La licencia GPL-2.0 es coherente con la del propio FlightGear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional), clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×126 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, pesos con hash verificado) |

## Arquitectura y entrenamiento

El modelo es un MobileNetV3 adaptado a la entrada de 224×126 píxeles y a tres clases de salida. Se entrenó mediante el flujo AutoTeach de BOT-MMORPG-AI, que captura pantallas del simulador mientras se pilota el avión a ángulos de alabeo seleccionados y usa el propio motor de FlightGear como fuente de etiquetas: el ángulo de roll se lee del property tree, de modo que el etiquetado es automático y consistente. El dataset contiene 1200 imágenes de 800×450 capturadas en FlightGear 2020.3 sobre la bahía de San Francisco.

La definición operativa de las clases es estricta: se considera "bank" un alabeo superior a 15° y "level" uno inferior a 5°; los alabeos intermedios se excluyeron de las métricas. No se mencionan datos sobre número de épocas, aumentos de datos, función de pérdida ni técnicas de regularización. Tampoco se indica si hubo ajuste fino adicional más allá del entrenamiento supervisado descrito.

## Capacidades

- Clasificación de imágenes en tres clases: `bank_left`, `level` y `bank_right`.
- Funciona con la vista de persecución del Cessna 172P en FlightGear.
- Inferencia rápida en CPU: aproximadamente 7 ms por imagen.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- Integración con el CLI de BOT-MMORPG-AI: `python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-flightgear-bank my_picture.png`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.
- No tiene capacidades multilingües: no procesa lenguaje.

## Casos de uso

- Percepción en bots de vuelo para FlightGear: el clasificador alimenta un bucle de control que decide si corregir el alabeo a izquierda o derecha según la salida del modelo, con latencia de milisegundos en CPU.
- Automatización de maniobras de giro: integrado en un agente que ejecuta virajes coordinados, el modelo permite cerrar el lazo de realimentación visual sin depender de leer el property tree en tiempo real.
- Investigación en aprendizaje por imitación para simuladores: sirve como ejemplo de pipeline AutoTeach que genera etiquetas automáticamente a partir del estado interno del juego.
- Docencia y prototipado de visión artificial: su tamaño reducido y su licencia GPL-2.0 lo hacen adecuado para demostrar clasificación de imágenes en entornos de simulación con hardware modesto.
- Pruebas de robustez ante cambios de escenario: el conjunto de evaluación en aeropuertos y horas del día no vistos permite estudiar generalización de clasificadores entrenados con etiquetas sintéticas.
- Componente de percepción en proyectos de game AI: puede combinarse con otros clasificadores de BOT-MMORPG-AI para construir un agente que interprete el estado visual del simulador.
- Validación de pipelines de despliegue ligero: al ejecutarse en CPU en unos 7 ms, sirve para probar integraciones de inferencia en entornos sin GPU.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Imágenes reservadas de los vuelos de entrenamiento | 99,5 % de acierto (macro-F1 0,995) |
| Otros aeropuertos y horas del día, grabados después (prueba honesta) | 391/427 (92 %) |
| Línea base: responder siempre la clase más frecuente | 180/427 (42 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; al ser una MobileNetV3 pequeña, cualquier GPU consumer es sobradamente suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU: el autor reporta unos 7 ms por imagen en CPU.
- Opciones de despliegue: CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict`), carga directa con PyTorch.
- Latencia y throughput: aproximadamente 7 ms por imagen en CPU según el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-flightgear-bank | MobileNetV3 | 224×126 RGB | 3 | GPL-2.0 | Hugging Face |
| MobileNetV3 genérico (ImageNet) | MobileNetV3 | 224×224 RGB | 1000 | según variante | Amplia |
| Clasificadores AutoTeach de BOT-MMORPG-AI | no disponible | no disponible | variable | GPL-2.0 | Repositorio del autor |

No se dispone de datos de rendimiento de alternativas directamente comparables en la misma tarea (clasificación de alabeo en FlightGear) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue tres estados de alabeo; no estima ángulos continuos ni otras actitudes de vuelo (cabeceo, guiñada).
- Entrenado exclusivamente con el Cessna 172P en vista de persecución; no se garantiza su funcionamiento con otros aviones, cámaras o versiones de FlightGear distintas de la 2020.3.
- El error más frecuente es clasificar un alabeo suave a la derecha como "level" (26 veces en la prueba de generalización).
- Los alabeos entre 5° y 15° quedaron fuera de las métricas, por lo que el comportamiento en esa franja no está caracterizado.
- Entrenado con imágenes de la bahía de San Francisco; la generalización a otros escenarios se evaluó solo parcialmente (Half Moon Bay, Palo Alto y Concord, en distintas horas del día).
- No debe usarse para vuelo real: el propio autor lo restringe a investigación y aprendizaje en FlightGear.
- Licencia GPL-2.0: cualquier distribución de obras derivadas debe cumplir los términos de copyleft de dicha licencia.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un clasificador de imágenes de simulador no se han evaluado cuestiones de equidad.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de clasificación errónea en condiciones visuales no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-flightgear-bank
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración: https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/videos/flightgear-demo.mp4
- FlightGear: https://www.flightgear.org/
