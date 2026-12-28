# Sec365/sec365-snn-forecast

## Resumen

Sec365 SNN-Forecast es una red neuronal de pulsos (spiking neural network, SNN) desarrollada por Sec365 que predice la trayectoria futura de un objeto a partir exclusivamente de eventos generados por una camara neuromorfica (DVS). El modelo principal, con 413.450 parametros, recibe 8 cuadros de eventos de 2x64x64 (equivalentes a 32 cuadros de historial) y regresa la posicion del objeto en los horizontes +4, +8, +12, +16 y +20 cuadros. Esta implementado desde cero en PyTorch puro, sin dependencias de frameworks neuromorficos externos.

La propuesta es relevante porque demuestra que una SNN convolucional de tamano reducido puede superar a la extrapolacion lineal en tareas de forecasting de trayectorias cuando existe dinamica no trivial (gravedad, rebotes). Sobre 1.000 trayectorias balisticas sinteticas no vistas en entrenamiento, el modelo logra un error medio de 7,7 px en una rejilla de 64x64, frente a 21,7 px de la extrapolacion lineal alimentada con las posiciones reales. El repositorio incluye un segundo modelo experimental de 10.762 parametros (`SeqForecastSNN`) orientado a trafico real a partir de centroides extraidos por un rastreador.

El proyecto se distribuye con dos checkpoints (`forecast_snn.pt` para el modelo sintetico y `forecast_real.pt` para el de video real), scripts de simulacion, entrenamiento y demostracion, y una evaluacion comparativa contra extrapolacion lineal. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolucional con neuronas LIF (3 convoluciones + capa densa de 128 con LIF); modelo secundario `SeqForecastSNN` basado en secuencia de centroides |
| Parametros totales | 413.450 (modelo sintetico `ForecastSNN`); 10.762 (modelo de video real `SeqForecastSNN`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; 8 cuadros de eventos 2x64x64 (32 cuadros de historial), procesados en 16 pasos de tiempo; 16 centroides en el modelo de video real |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt), ingles (en) en documentacion y codigo; la tarea no es de lenguaje natural |
| Licencia | cc-by-nc-4.0 segun metadatos de Hugging Face (la model card menciona Apache-2.0 en el resumen en ingles: discrepancia a verificar) |
| Formato de pesos | checkpoints PyTorch (`.pt`): `forecast_snn.pt`, `forecast_real.pt` |

## Arquitectura y entrenamiento

El modelo principal `ForecastSNN` es una SNN convolucional que procesa eventos ON/OFF simulados a partir de video. El flujo es: un simulador balistico genera trayectorias con gravedad, rebote y reflexion; un simulador de camara DVS convierte los cuadros en eventos ON/OFF; 32 cuadros de historial se agrupan en 8 cuadros de eventos 2x64x64, y cada cuadro entra a la red durante 2 pasos de tiempo (16 pasos en total). La red aplica 3 convoluciones con neuronas LIF, seguida de una capa densa de 128 unidades con LIF, y la salida acumula potencial para producir 5 posiciones futuras (x, y). La red no recibe posicion ni velocidad explicitas: la dinamica del movimiento se mantiene en el potencial de membrana de las neuronas entre pasos, sin RNN ni ventanas temporales largas.

El entrenamiento es 100% sintetico y con generacion de datos al vuelo (`python -m src.train --epochs 30`), lo que permite un dataset infinito. El modelo secundario `SeqForecastSNN` (10.762 parametros) se entrena con unos 340 trayectorias extraidas de video de trafico real mediante un rastreador; lee los ultimos 16 centroides (desplazamientos normalizados por velocidad mas posicion absoluta) y predice una correccion sobre la extrapolacion lineal. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, ni se detalla el numero exacto de tokens, composicion del dataset o hiperparametros de entrenamiento.

## Capacidades

- Prediccion de trayectoria futura de un objeto en 5 horizontes (+4, +8, +12, +16, +20 cuadros) a partir de eventos DVS.
- Modelado implicito de fisica simple: gravedad, rebotes (quique) y reflexion en trayectorias balisticas.
- Procesamiento de eventos ON/OFF de camaras neuromorficas simuladas (2x64x64, 8 cuadros de eventos).
- Extraccion de trayectorias de trafico real mediante un rastreador de centroides (`src/detect.py`, `src/tracker.py`, `src/extract_trajs.py`).
- Correccion de extrapolacion lineal en el modelo de video real (`SeqForecastSNN`).
- Capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes o multilingue: no disponibles. El modelo es de forecasting de series temporales sobre eventos, no de lenguaje natural.

## Casos de uso

- Seguimiento de objetos en camaras neuromorficas: el modelo predice la posicion futura de un objeto a partir de eventos ON/OFF, lo que permitiria control de latencia baja en sistemas de vision event-based embarcados.
- Analisis de movimiento balistico en simulacion: dado un historial de 32 cuadros, la red estima la parabola de caida y el rebote con un error medio de 7,7 px en rejilla 64x64, util en entornos de entrenamiento fisico sintetico.
- Investigacion en redes de pulsos: el repositorio sirve como base reproducible para estudiar SNNs convolucionales con LIF, dado que el entrenamiento y la simulacion estan implementados desde cero en PyTorch.
- Prediccion de trafico en camaras fijas: el modelo `SeqForecastSNN` puede integrarse en un pipeline de rastreo de vehiculos para anticipar trayectorias en el horizonte mas largo (+20 cuadros), donde supera a la extrapolacion lineal (44,3 px frente a 80,2 px en el video `c02`).
- Benchmark de metodos de forecasting: la comparativa contra extrapolacion lineal y "parado en la ultima posicion" con posiciones reales como referencia permite evaluar nuevos metodos de prediccion de trayectorias bajo las mismas condiciones.
- Prototipado de camaras DVS: el simulador de eventos (`src/events.py`) y el simulador balistico (`src/sim.py`) sirven para generar datos sinteticos etiquetados y validar pipelines de vision neuromorfica antes de disponer de hardware DVS real.
- Evaluacion de trade-offs en horizontes: la tabla de error por horizonte (+4 a +20) permite seleccionar el horizonte adecuado segun la tolerancia de error de la aplicacion.

## Benchmarks y rendimiento

Resultados sobre 1.000 trayectorias sinteticas nuevas (semillas 100000+), error en pixeles sobre rejilla 64x64:

| Horizonte | SNN (solo eventos) | Extrapolacion lineal* | Parado en ultima posicion* |
|---|---|---|---|
| +4 cuadros | 6,5 | 6,2 | 8,4 |
| +8 | 7,7 | 13,8 | 13,5 |
| +12 | 7,7 | 21,8 | 17,5 |
| +16 | 8,0 | 29,6 | 20,5 |
| +20 | 8,4 | 37,0 | 22,8 |
| Media | 7,7 | 21,7 | 16,5 |

*Las referencias reciben la posicion real del objeto, informacion que la SNN no tiene.

Resultados en video real `c02` (el video tambien entro en el entrenamiento), error en pixeles sobre cuadro 320x240:

| Horizonte | Solo extrapolacion lineal | Lineal + correccion SNN |
|---|---|---|
| +4 | 10,3 | 12,6 |
| +8 | 17,8 | 21,6 |
| +12 | 25,7 | 32,7 |
| +16 | 34,1 | 41,2 |
| +20 | 80,2 | 44,3 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque la tarea no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 413.450 parametros el modelo es muy ligero y cabe en GPU consumer de gama baja o incluso en CPU.
- GPU recomendadas: no disponibles; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superiores) seria suficiente dado el tamano. No se documentan requisitos de A100/H100.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: inferencia directa con PyTorch (`python -m src.demo`, `python -m src.demo_real`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SNN-Forecast | 413.450 | 8 cuadros de eventos (32 de historial) | 7,7 px medio en sintetico | cc-by-nc-4.0 (metadatos) / Apache-2.0 (model card) | Hugging Face, PyTorch desde cero |
| Extrapolacion lineal (referencia) | 0 | no aplica | 21,7 px medio en sintetico | no disponible | implementacion ad hoc |
| Parado en ultima posicion (referencia) | 0 | no aplica | 16,5 px medio en sintetico | no disponible | implementacion ad hoc |
| SeqForecastSNN (modelo secundario del mismo repo) | 10.762 | 16 centroides | solo supera a lineal en +20 (44,3 px) | cc-by-nc-4.0 / Apache-2.0 | incluido en el repo |

No se identifican modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado fuerte es sintetico: un solo objeto, fondo limpio, fisica simple y rejilla 64x64.
- En video real, la SNN solo supera a la extrapolacion lineal en el horizonte +20 cuadros; en horizontes cortos empeora el error.
- El entrenamiento en video real usa unas 340 trayectorias y el test emplea un video que tambien estuvo en entrenamiento, lo que invalida la generalizacion reportada.
- La camara DVS es simulada a partir de video convencional; no se valida con hardware DVS fisico.
- El script de entrenamiento evalua con las semillas 0-399, que tambien estan en el conjunto de entrenamiento; los numeros publicados usan semillas nuevas (100000+) y son ligeramente distintos (7,65 frente a 7,67 px).
- Discrepancia de licencia: los metadatos de Hugging Face indican cc-by-nc-4.0 (no comercial), mientras que el resumen en ingles de la model card menciona Apache-2.0. Para uso comercial debe verificarse antes de adoptar el modelo; cc-by-nc-4.0 restringe el uso comercial.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.
- No hay soporte documentado para cuantizacion ni para despliegue en formatos diferentes a PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-snn-forecast
- DOI: https://doi.org/10.57967/hf/12696
- ORCID del autor principal: https://orcid.org/0000-0002-4542-3926
- Repositorio de codigo: https://huggingface.co/Sec365/Sec365-snn-forecast (incluye `src/`, `checkpoints/`, `eval_real.py`)
