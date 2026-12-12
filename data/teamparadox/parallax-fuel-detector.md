# TeamParadox/parallax-fuel-detector

## Resumen

Parallax fuel detector es un modelo de deteccion de objetos basado en YOLO26s, desarrollado por TeamParadox (FRC Team 2102, Team Paradox) para la temporada 2026 de FIRST Robotics Competition (FRC). Su tarea concreta es localizar las pelotas FUEL, la pieza de juego de 2026, tanto en el suelo como en el aire, en video de retransmision (broadcast). El modelo se integra en Parallax, el sistema open source de scouting por vision del equipo, concretamente en su rastreador de combustible en el suelo (`web/field/floor_fuel.py`).

El modelo resuelve un problema muy especifico: la deteccion de piezas de juego en video de eventos FRC para alimentar un sistema de puntuacion y analisis automatico. Se entrena sobre imagenes renderizadas en Blender a partir de una simulacion de partido 2026 cedida por el equipo 3128, con posiciones 3D exactas como etiquetas, y se evalua de forma zero-shot sobre video real.

Es relevante por su enfoque de entrenamiento puramente sintetico con hard negatives reales y por su publicacion abierta bajo AGPL-3.0, lo que permite a otros equipos reutilizar los pesos. Es un modelo pequeno (variante "s" de YOLO26), orientado a inferencia en tiempo real, y no un modelo de lenguaje: no dispone de contexto textual ni de capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch; cuantizacion no documentada) |
| Idiomas soportados | no aplica (deteccion visual) |
| Licencia | AGPL-3.0 (Ultralytics) |
| Formato de pesos | `.pt` (PyTorch, libreria Ultralytics); no se publica GGUF ni safetensors |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en su variante "s" (small), una arquitectura de deteccion de objetos de una sola etapa de la familia Ultralytics. El pipeline declarado es `object-detection` y la libreria de referencia es `ultralytics`. No se detallan en la informacion disponible el numero de parametros, la composicion exacta de las capas ni innovaciones de atencion.

El entrenamiento uso 1.001 imagenes con 142.435 cajas de pelotas. Las imagenes se renderizaron en Blender a partir de una simulacion de partido 2026 proporcionada por el equipo FRC 3128, con posiciones 3D exactas de las pelotas como etiquetas, cubriendo las tres camaras de retransmision. Se anadieron 80 recortes sin pelotas procedentes de retransmisiones reales de 2026 (camisetas amarillas, arbitros, pancartas) como hard negatives. La validacion emplea una parte posterior y no vista de la misma simulacion (t >= 138 s), y el modelo se aplica de forma zero-shot sobre video real. El script de construccion del dataset es `scripts/build_fuel_yolo_dataset.py`.

## Capacidades

- Deteccion de objetos: localiza pelotas FUEL individuales en el suelo y en el aire sobre fotogramas de video de retransmision.
- Deteccion en video broadcast: entrenado con las tres camaras de emision de un partido simulado.
- Robustez frente a falsos positivos: incorpora hard negatives reales (camisetas amarillas, arbitros, pancartas) para reducir confusiones.
- Inferencia en tiempo real: variante small de YOLO26, adecuada para procesamiento por fotograma.
- Integracion en pipeline: pensado para alimentar el rastreador `web/field/floor_fuel.py` del sistema Parallax.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modo thinking: es un modelo puramente visual de deteccion.

## Casos de uso

- Scouting automatico en FRC: el modelo detecta las pelotas FUEL en el video del evento y alimenta el sistema Parallax para contabilizar piezas y estimar puntuaciones sin intervencion manual.
- Rastreo de piezas en el suelo: integrado en `floor_fuel.py`, localiza las pelotas en una region acotada del campo para mantener su trayectoria entre fotogramas.
- Analisis de juego aereo: detecta pelotas en el aire, lo que permite estudiar lanzamientos y trayectorias durante el partido.
- Herramienta de entrenamiento para equipos: los equipos pueden reutilizar los pesos (AGPL-3.0) para revisar el rendimiento de sus robots en video real.
- Generacion de estadisticas post-partido: procesar la retransmision completa para extraer metricas de interaccion con las piezas.
- Base para fine-tuning: al ser un YOLO26s pequeno, sirve como punto de partida para adaptar la deteccion a otras piezas de juego o temporadas con un dataset propio.
- Prototipado en vision deportiva: ejemplo de entrenamiento sintetico con etiquetas 3D exactas aplicable a otros dominios con video broadcast.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de validacion |
|---|---|---|
| mAP50 | 0,842 | 186 imagenes, 30.922 pelotas |
| mAP50-95 | 0,678 | 186 imagenes, 30.922 pelotas |
| Precision | 0,902 | 186 imagenes, 30.922 pelotas |
| Recall | 0,781 | 186 imagenes, 30.922 pelotas |
| Deteccion de pelotas en suelo (simulacion) | 69 % a 96 % de precision | Simulacion |
| Deteccion de pelotas en el aire (simulacion) | 68 % | Simulacion |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por ser una variante YOLO26s, es previsible que quepa en GPUs de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el modelo esta pensado para inferencia en tiempo real sobre video, lo que sugiere hardware modesto, pero no se aportan cifras.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`, carga via `YOLO` y `hf_hub_download`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros detectores en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia YOLO26 de Ultralytics y comparte ecosistema con las variantes YOLO previas, pero no se aportan cifras comparativas de parametros, contexto ni rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax fuel detector (YOLO26s) | no disponible | no aplica | mAP50 0,842 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Validacion exclusivamente sobre fotogramas simulados; el uso sobre video real es zero-shot y no esta cuantificado en la model card.
- En simulacion detecta el 69 % de las pelotas visibles en el suelo con 96 % de precision, y el 68 % de las pelotas en el aire: el recall es limitado y pueden perderse piezas.
- El dataset de entrenamiento es pequeno (1.001 imagenes) y muy especifico de la simulacion del equipo 3128; puede no generalizar a otras condiciones de iluminacion, camaras o estadios.
- Riesgo de falsos positivos ante elementos visualmente similares (camisetas amarillas, arbitros, pancartas), mitigado solo parcialmente con 80 hard negatives.
- Licencia AGPL-3.0 (Ultralytics): el uso comercial o la integracion en servicios en red puede obligar a liberar el codigo derivado; revisar los terminos antes de un despliegue en produccion.
- No apto para tareas de lenguaje, razonamiento, codigo ni vision general: es un detector especifico de una unica clase de objeto.
- No se documentan sesgos demograficos ni linguisticos por tratarse de vision; el sesgo relevante es de dominio (simulacion frente a realidad).

## Enlaces

- Hugging Face: https://huggingface.co/TeamParadox/parallax-fuel-detector
- Repositorio Parallax (FRC Team 2102): https://github.com/Paradox2102/frc-vision-scorer
- Pesos en el repositorio Parallax: `models/fuel_yolo26s.pt` (Git LFS)
- Script de construccion del dataset: `scripts/build_fuel_yolo_dataset.py` (en el repositorio Parallax)
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
