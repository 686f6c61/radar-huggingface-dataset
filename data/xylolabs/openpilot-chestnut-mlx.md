# Xylolabs/openpilot-Chestnut-MLX

## Resumen

openpilot-Chestnut-MLX es un port a MLX del modelo de conduccion Chestnut perteneciente a openpilot v0.11.2, el sistema de asistencia a la conduccion de codigo abierto desarrollado por comma.ai. No se trata de un modelo de lenguaje: es una red neuronal de percepcion y planificacion que procesa fotogramas de camara y estados recurrentes para producir trayectorias, deteccion de carriles, bordes de carretera, prediccion de deseos de conduccion y deteccion de vehiculos lideres. El port lo publica el usuario Xylolabs e incluye los pesos FP16 originales, codigo de inferencia y archivos de paridad, omitiendo los ficheros ONNX.

El modelo tiene 395.302.078 parametros totales (unos 789,7 MB en pesos FP16) y se distribuye en formato safetensors para el runtime MLX de Apple, con version minima 0.32.5 y Python 3.14. Su relevancia radica en que permite ejecutar el modelo de conduccion de comma.ai fuera del stack ONNX Runtime, concretamente sobre silicio Apple mediante MLX, manteniendo una paridad numerica verificada frente a la referencia ONNX original.

La publicacion incluye dos variantes: la version Chestnut (equivalente a Mountain Dew retrained, lanzada en openpilot v0.11.2) y un precursor opcional para GPU USB de la version v0.11.1. La licencia es MIT, heredada del repositorio original de comma.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion (percepcion + planificacion) con estado recurrente; arquitectura interna no detallada en la model card |
| Parametros totales | 395.302.078 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa 1 fotograma mas colas recurrentes |
| Tipos de cuantizacion | FP16 (pesos originales); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime MLX); el original upstream usa ONNX y tinygrad pkl |
| Tamano del repositorio | 1,2 GB |
| Version minima de MLX | 0.32.5 |
| Version de Python | 3.14 |
| Memoria estimada | 8 GB en CPU Linux (1 fotograma y colas recurrentes) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Se sabe que es el modelo de conduccion "Chestnut" de openpilot v0.11.2, que comma.ai distribuye originalmente como `big_driving_supercombo.onnx` y `big_driving_tinygrad.pkl`, y que opera sobre fotogramas de camara con estado recurrente (colas de estado que se desplazan y anaden entre fotogramas). El modelo produce multiples salidas: `lane_lines`, `lane_lines_prob`, `road_edges`, `meta`, `desire_pred`, `pose`, `wide_from_device_euler`, `road_transform`, `plan`, `lead`, `lead_prob`, `desire_state`, `action`, `hidden_state`, `pad`, `next_state_img_q`, `next_state_desire_q` y `next_state_feat_q`.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la model card. La innovacion tecnica destacable de esta publicacion es el propio port a MLX: reproduce la inferencia del modelo original con paridad numerica verificada frente a ONNX Runtime CPU con pesos FP16 ensanchados a FP32, sobre 48 fotogramas (cuatro semillas de 12 fotogramas).

## Capacidades

- Percepcion de carriles: genera `lane_lines` y `lane_lines_prob` a partir de fotogramas de camara.
- Deteccion de bordes de carretera: produce `road_edges` y `road_transform`.
- Planificacion de trayectoria: emite la salida `plan` con la trayectoria prevista.
- Prediccion de deseo de conduccion: genera `desire_pred` y `desire_state`.
- Deteccion de vehiculo lider: produce `lead` y `lead_prob`.
- Estimacion de pose y orientacion: salidas `pose` y `wide_from_device_euler`.
- Estado recurrente: mantiene colas de estado (`next_state_img_q`, `next_state_desire_q`, `next_state_feat_q`) que se desplazan y anaden entre fotogramas con coincidencia bit a bit.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en conduccion autonoma sobre Apple Silicon: permite ejecutar el modelo de comma.ai en Macs con MLX sin depender de ONNX Runtime, util para experimentar con el pipeline de percepcion y planificacion.
- Validacion de paridad de ports: los archivos de paridad incluidos (`parity.py`) permiten comprobar que una implementacion alternativa reproduce las salidas del modelo original, util para desarrolladores que portan modelos entre runtimes.
- Prototipado de sistemas ADAS: el modelo puede integrarse en un banco de pruebas que alimente fotogramas de camara y consuma las trayectorias y detecciones para evaluar comportamientos.
- Educacion y divulgacion: sirve para estudiar como un modelo de conduccion real descompone la tarea en salidas de percepcion y planificacion.
- Reproducibilidad de resultados: los checksums SHA-256 documentados permiten verificar que los pesos y las fuentes coinciden con la version upstream de openpilot.
- Desarrollo de herramientas de analisis de escenas viales: las salidas de carriles, bordes y vehiculo lider pueden alimentar visualizadores o metricas de evaluacion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas de paridad frente a la referencia ONNX sobre 48 fotogramas:

| Salida | Error absoluto maximo | Error relativo maximo |
|---|---:|---:|
| `lane_lines` | 0,0000605583191 | 0,0186793172 |
| `lane_lines_prob` | 0,0000638961792 | 0,0000568953433 |
| `road_edges` | 0,0000605583191 | 0,00723317617 |
| `meta` | 0,0000469684601 | 0,00465749123 |
| `desire_pred` | 0,0000534057617 | 0,0000944027737 |
| `pose` | 0,0000127553940 | 0,00136108265 |
| `wide_from_device_euler` | 0,0000214576721 | 0,00211069775 |
| `road_transform` | 0,0000228881836 | 0,00578999019 |
| `plan` | 0,000320434570 | 0,00753979335 |
| `lead` | 0,000495910645 | 0,000854554777 |
| `lead_prob` | 0,0000199079514 | 0,0000372351663 |
| `desire_state` | 0,0000991821289 | 0,0000674327557 |
| `action` | 0,00000572204590 | 0,000100662543 |
| `hidden_state` | 0,000111103058 | 17,4186047 |
| `pad` | 0 | 0 |
| `next_state_img_q` | 0 | 0 (coincidencia bit a bit en 48 fotogramas) |
| `next_state_desire_q` | 0 | 0 (coincidencia bit a bit en 48 fotogramas) |
| `next_state_feat_q` | 0,000111103058 | 17,4186047 (desplazamiento y anadido bit a bit exactos) |

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de memoria de host para `model.safetensors` con 1 fotograma y colas recurrentes, segun la model card.
- GPU recomendadas: no se especifican; el runtime es MLX, orientado a silicio Apple (M1/M2/M3/M4 y posteriores).
- Cabe en hardware de consumo: si, en equipos Apple con al menos 8 GB de memoria unificada; tambien se documenta ejecucion en CPU Linux con 8 GB.
- Opciones de despliegue: MLX (version minima 0.32.5) con Python 3.14; el original upstream usa ONNX Runtime y tinygrad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-Chestnut-MLX (este) | 395.302.078 | 1 fotograma + colas recurrentes | MIT | MLX | Hugging Face |
| openpilot Chestnut original (comma.ai) | no disponible | 1 fotograma + colas recurrentes | MIT | ONNX Runtime / tinygrad | Hugging Face y GitHub |
| openpilot v0.11.1 precursor (USB GPU) | no disponible | 1 fotograma + colas recurrentes | MIT | ONNX | Incluido en este repo (`egpu-v0-11-1`) |

No se dispone de informacion sobre otros modelos de conduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling o agentes.
- No debe usarse como sistema de conduccion autonomo sin las salvaguardas del stack completo de openpilot; es un componente de un sistema mayor.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto mas alla de la ventana de un fotograma mas colas recurrentes.
- La licencia MIT se hereda del repositorio original de comma.ai; la model card advierte de que el repositorio upstream en la revision indicada no incluye fichero LICENSE ni NOTICE, y que la licencia incluida reproduce el aviso MIT y el copyright de comma.ai.
- El port omite los ficheros ONNX originales; para comparaciones con la referencia hay que acudir al repositorio upstream.
- Requiere MLX 0.32.5 o superior y Python 3.14, lo que limita su uso a entornos con esas versiones.
- El error relativo maximo en `hidden_state` y `next_state_feat_q` alcanza 17,4186047, aunque las colas finales coinciden bit a bit; conviene tenerlo en cuenta si se consumen estados internos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-MLX
- Repositorio upstream de pesos: https://huggingface.co/commaai/openpilot_driving_models/tree/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805
- Model card upstream: https://huggingface.co/commaai/openpilot_driving_models/raw/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805/README.md
- Commit de openpilot v0.11.2: https://github.com/commaai/openpilot/commit/3273b97113edfb8272ee34390f562d0a71900d9d
- Commit de openpilot v0.11.1: https://github.com/commaai/openpilot/commit/4df40d2c1946a57242230186edd073c4073060a6
- Revision de release de openpilot: https://github.com/commaai/openpilot/commit/68400059d4389d12137fb25bb63126fe3f52fac3
- Aviso de licencia de openpilot: https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/LICENSE
- Modelo ONNX original: https://huggingface.co/commaai/openpilot_driving_models/blob/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805/8d736683-fed4-4e48-96fd-eae5d9d5bc56/12864/big_driving_supercombo.onnx
- Pesos tinygrad originales: https://github.com/commaai/openpilot/blob/3273b97113edfb8272ee34390f562d0a71900d9d/openpilot/selfdrive/modeld/models/big_driving_tinygrad.pkl
