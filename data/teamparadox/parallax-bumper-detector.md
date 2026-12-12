# TeamParadox/parallax-bumper-detector

## Resumen

Parallax bumper detector es un conjunto de detectores de objetos basados en YOLOv8m, desarrollados por TeamParadox (FRC Team 2102) para su sistema de vision Parallax, una herramienta de scouting para competiciones de FIRST Robotics Competition (FRC). El modelo resuelve un problema muy concreto: localizar los parachoques (bumpers) de los robots en el campo a partir de la retransmision en directo del evento, clasificandolos por color de alianza (`blue_bumper` y `red_bumper`). Se trata de un modelo de vision por computador especializado, no de un modelo de lenguaje.

El repositorio contiene dos pesos entrenados con la libreria Ultralytics, ambos con entrada de 640 pixeles. El modelo principal, `frc_bumpers_2026cur_v3.pt`, se emplea para localizar parachoques que alimentan al lector de numeros de equipo del mismo proyecto, y alcanza un mAP50 de 0,975 y un mAP50-95 de 0,763 en validacion. El segundo, `frc_bumpers_equipment_hardneg.pt`, sirve como respaldo en el detector unificado y obtiene 0,967 / 0,733, aunque fue validado en particiones distintas, por lo que las cifras no son directamente comparables.

Su relevancia es acotada pero clara dentro del ecosistema FRC: demuestra un flujo de trabajo de ajuste fino incremental sobre un dataset pequeno (382 imagenes base) y un enfoque practico para reducir falsos positivos mediante negativos duros extraidos de video de retransmision. No es un modelo de proposito general ni compite con detectores genericos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; cuantizacion no documentada) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 (Ultralytics); dataset base CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Tamano del repositorio | 0,1 GB |
| Resolucion de entrada | 640 x 640 |
| Clases | `0: blue_bumper`, `1: red_bumper` |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8m, un detector de objetos de una sola etapa con backbone CNN y cabeza de deteccion anclada, implementado en la libreria Ultralytics. El modelo opera sobre fotogramas individuales con entrada de 640 pixeles y produce cajas delimitadoras con su clase de color de alianza. No se documenta el numero de parametros ni el coste computacional exacto en la informacion disponible.

El entrenamiento es incremental: cada modelo se ajusta fino a partir del anterior. La base es el dataset `frc-bumpers` de Benjamin en Roboflow Universe (382 imagenes de entrenamiento, licencia CC BY 4.0). Sobre esa base se anaden negativos duros extraidos de video de retransmision de 2026, despues equipamiento de campo que generaba falsos positivos como parachoques y, finalmente, negativos duros de la division Curie de 2026. El script de entrenamiento es `scripts/train_bumper_model.py`. No se menciona uso de RLHF ni de tecnicas de destilacion.

## Capacidades

- Deteccion de parachoques de robots FRC en fotogramas de video, con cajas delimitadoras.
- Clasificacion del parche por color de alianza: `blue_bumper` y `red_bumper`.
- Integracion como etapa previa del lector de numeros de equipo del proyecto Parallax.
- Funcionamiento como mitad "bumper" del detector de respaldo de dos modelos cuando falta el detector unificado.
- Robustez frente a negativos duros: equipamiento de campo y elementos de retransmision que se confundian con parachoques.
- Inferencia sobre fotogramas individuales con umbral de confianza configurable (ejemplo con `conf=0.25`).

## Casos de uso

- Scouting automatico en FRC: el modelo detecta los parachoques de cada robot en la retransmision y permite asociar cada robot a su alianza, alimentando el sistema Parallax de seguimiento de todos los robots del campo.
- Lectura de numeros de equipo: `frc_bumpers_2026cur_v3.pt` localiza los parachoques para recortar la region donde despues se aplica el lector de numeros del mismo proyecto.
- Deteccion de respaldo: `frc_bumpers_equipment_hardneg.pt` actua como alternativa cuando el detector unificado no esta disponible, manteniendo la funcionalidad de localizacion de parachoques.
- Analisis post-partido: procesar grabaciones de retransmision para extraer posiciones y alianzas de los robots y generar estadisticas de scouting.
- Filtrado de falsos positivos: el entrenamiento con negativos duros permite descartar equipamiento de campo que en versiones anteriores se detectaba erroneamente como parachoques.
- Prototipado de vision para equipos FRC: sirve como punto de partida reutilizable para otros equipos que quieran adaptar la deteccion de parachoques a sus propios datos.

## Benchmarks y rendimiento

| Modelo | Uso | mAP50 | mAP50-95 |
|---|---|---|---|
| `frc_bumpers_2026cur_v3.pt` | Localizacion para el lector de numeros de equipo | 0,975 | 0,763 |
| `frc_bumpers_equipment_hardneg.pt` | Respaldo (mitad bumper) | 0,967 | 0,733 |

Los dos modelos se validaron en particiones distintas, por lo que sus cifras no son directamente comparables. No se publican resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura YOLOv8m, la inferencia cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de los pesos, pero no se confirma en la model card.
- Opciones de despliegue: Ultralytics (Python, `YOLO(...)`), con descarga de pesos via `huggingface_hub`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia de categoria, el modelo se basa en YOLOv8m de Ultralytics, pero no se aportan datos de modelos alternativos con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los parachoques fuera de paleta (verde azulado, azul marino muy oscuro) a menudo no se detectan o reciben el color equivocado; Parallax anade una comprobacion de color HSV por encima para mitigarlo.
- El modelo se entreno con angulos de retransmision de 2026, por lo que puede degradarse con otros angulos, camaras o temporadas.
- Dataset base pequeno (382 imagenes de entrenamiento), lo que limita la generalizacion.
- Las metricas de los dos modelos no son comparables entre si por usar particiones de validacion distintas.
- Licencia AGPL-3.0 (Ultralytics): impone obligaciones de copyleft para uso en red; conviene revisar su compatibilidad antes de un uso comercial o de integrarlo en productos propietarios.
- El dataset base es CC BY 4.0 y requiere atribucion.
- Riesgo de falsos positivos y negativos en escenas con equipamiento de campo similar a parachoques, aunque el entrenamiento con negativos duros lo reduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-bumper-detector
- Lector de numeros de equipo: https://huggingface.co/TeamParadox/parallax-team-number-reader
- Repositorio Parallax: https://github.com/Paradox2102/frc-vision-scorer
- Dataset base en Roboflow Universe: https://universe.roboflow.com/benjamins-workspace-h5vao/frc-bumpers-h0p1g
