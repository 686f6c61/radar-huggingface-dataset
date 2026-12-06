# takumiecd/cst-mtgnn-metr-la

## Resumen

CST MTGNN para METR-LA es un modelo de prediccion de series temporales de trafico desarrollado por el usuario takumiecd, publicado en Hugging Face bajo licencia Apache 2.0. El modelo predice la velocidad del trafico en 207 sensores de la red METR-LA (Los Angeles) para los proximos 60 minutos, a partir de la hora previa de mediciones. Se trata de una variante del modelo MTGNN (Multivariate Time Series Forecasting with Graph Neural Networks) en la que el generador de grafo de sensores se sustituye por un `CSTLinear` (Chart-Structured Transformer) que produce las puntuaciones del grafo a partir de un Chart fijo construido con las coordenadas publicas de los sensores.

La relevancia del modelo reside en su propuesta metodologica: sustituir el aprendizaje de embeddings de identificadores de sensor por un mecanismo basado en coordenadas geograficas, reduciendo el numero de parametros del generador de grafo de 20.000 a 3.072 y mejorando el error absoluto medio (MAE) en todos los horizontes de prediccion evaluados. El autor reporta mejoras consistentes en tres semillas aleatorias (17, 29 y 43) y en escenarios de fallo de sensores (caidas regionales y retrasos de red) sobre el conjunto PEMS-BAY.

El repositorio incluye los checkpoints de METR-LA en formato Safetensors y enlaza a una coleccion separada con los pesos de PEMS-BAY. El tamano del repositorio es de 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos ocupan pocos megabytes, coherente con un modelo de grafos pequeno orientado a series temporales y no a texto generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTGNN (Graph Neural Network para series temporales) con generador de grafo CSTLinear (Chart-Structured Transformer) |
| Parametros totales | no disponible (el generador de grafo tiene 3.072 parametros; el total del modelo no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1 hora de mediciones de entrada (12 pasos de 5 minutos) para predecir 1 hora (12 pasos) |
| Tipos de cuantizacion | no disponible (pesos en Safetensors, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de MTGNN, una arquitectura de grafos para forecasting multivariante de series temporales que combina convoluciones dilatadas con un grafo de dependencias entre sensores aprendido. La innovacion del CST MTGNN es reemplazar el generador de grafo original, que concatena embeddings de identificadores de sensor con coordenadas escaladas, por un `CSTLinear` que genera las puntuaciones del grafo a partir de un Chart fijo construido con las coordenadas publicas de los sensores. Esto reduce el numero de parametros del generador de grafo de 20.000 a 3.072 y ancla la estructura del grafo a la geometria real de la red viaria.

El entrenamiento se realizo desde cero durante 100 epocas con batch size 64 en una RTX 4090, con seleccion de checkpoint por MAE de validacion. El grafo CST usa 512 Atoms con una tasa de aprendizaje inicial de 0.0048. El conjunto METR-LA se divide cronologicamente en 23.967 ventanas de entrenamiento, 3.417 de validacion y 6.843 de test, con timestamps objetivo no solapados entre particiones. El autor reporta un tiempo medio de entrenamiento de 11,2 minutos por ejecucion (frente a 10,2 minutos de MTGNN). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo de lenguaje.

## Capacidades

- Prediccion de velocidad de trafico a 15, 30 y 60 minutos en 207 sensores de METR-LA, con 12 pasos de 5 minutos.
- Forecasting multivariante con estructura de grafo aprendida entre sensores.
- Robustez ante fallos de sensores: evaluado con caidas regionales (30 y 120 minutos) y retrasos de red (5, 15 y 30 minutos) en PEMS-BAY (325 sensores).
- Manejo de datos faltantes mediante imputacion con la ultima lectura valida de la hora previa y la media de entrenamiento para huecos iniciales.
- Entrenamiento reproducible con tres semillas y comparacion controlada de coordenadas compartidas.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Prediccion de trafico en tiempo real para paneles de control urbano: el modelo genera forecasts a 15, 30 y 60 minutos para 207 sensores de Los Angeles, adecuado para sistemas de gestion de trafico que necesitan actualizaciones cada 5 minutos.
- Planificacion de rutas y estimacion de tiempos de llegada: con predicciones a una hora vista sobre la red METR-LA, se puede alimentar un motor de rutas que ajuste ETA segun la velocidad prevista por sensor.
- Deteccion de anomalias y congestion: comparar la velocidad observada con la predicha por el modelo permite identificar sensores con comportamiento anomalo o incidentes viales.
- Tolerancia a fallos de sensores en produccion: el modelo mantiene un MAE bajo en escenarios de caida regional (11,4% de mejora en sensores afectados con caida de 30 minutos) y retrasos de red, lo que lo hace adecuado para despliegues con infraestructura de sensores poco fiable.
- Investigacion en graph neural networks para series temporales: el codigo y los checkpoints permiten reproducir la comparacion controlada entre MTGNN y CST MTGNN con coordenadas compartidas, util para estudiar generadores de grafo alternativos.
- Benchmarking de modelos de forecasting de trafico: los resultados por semilla y por horizonte en METR-LA y PEMS-BAY sirven como referencia para evaluar nuevas arquitecturas en las mismas particiones y protocolo.
- Simulacion de escenarios de fallo: el protocolo de inyeccion de caidas y retrasos documentado en el repositorio permite evaluar la robustez de otros modelos bajo las mismas condiciones sinteticas.

## Benchmarks y rendimiento

Resultados de METR-LA con coordenadas compartidas, media de tres semillas (MAE en millas por hora, menor es mejor):

| Horizonte | MTGNN + coordenadas | CST + coordenadas | Reduccion MAE | Semillas a favor de CST |
|---|---:|---:|---:|---:|
| 15 min | 2.919 | 2.803 | 4,0% | 3/3 |
| 30 min | 3.347 | 3.180 | 5,0% | 3/3 |
| 60 min | 3.861 | 3.568 | 7,6% | 3/3 |
| Todos los 12 pasos | 3.306 | 3.125 | 5,5% | 3/3 |

Resultados por semilla (MAE todos los pasos):

| Semilla | MTGNN + coordenadas | CST + coordenadas | Reduccion MAE |
|---:|---:|---:|---:|
| 17 | 3.332 | 3.130 | 6,1% |
| 29 | 3.281 | 3.121 | 4,9% |
| 43 | 3.305 | 3.123 | 5,5% |

Comparacion inicial de checkpoints publicados (semilla 17):

| Modelo | MAE 15 min | MAE 30 min | MAE 60 min | MAE todos los horizontes | Parametros del grafo |
|---|---:|---:|---:|---:|---:|
| MTGNN | 2.938 | 3.401 | 3.960 | 3.355 | 19.840 |
| CST MTGNN | 2.809 | 3.190 | 3.573 | 3.132 | 3.072 |

Resultados de robustez en PEMS-BAY (media de tres semillas, MAE en mph, todos los 12 pasos):

| Condicion de alimentacion | MTGNN + coordenadas | CST | Reduccion MAE global | Reduccion MAE sensores afectados |
|---|---:|---:|---:|---:|
| Sin fallo inyectado | 1.744 | 1.585 | 9,1% (3/3) | — |
| Caida regional, 30 min | 1.749 | 1.589 | 9,2% (3/3) | 11,4% (3/3) |
| Caida regional, 120 min | 1.823 | 1.658 | 9,0% (3/3) | 7,2% (3/3) |
| Retraso regional, 15 min | 1.780 | 1.610 | 9,6% (3/3) | 11,7% (3/3) |
| Retraso en toda la red, 5 min | 1.904 | 1.681 | 11,7% (3/3) | 11,7% (3/3) |
| Retraso en toda la red, 15 min | 2.151 | 1.865 | 13,3% (3/3) | 13,3% (3/3) |
| Retraso en toda la red, 30 min | 2.537 | 2.201 | 13,2% (3/3) | 13,2% (3/3) |
| Caida regional 120 min + retraso 15 min | 2.233 | 1.946 | 12,9% (3/3) | 12,9% (3/3) |

En sensores afectados por una caida de dos horas, CST redujo el MAE de 3.338 a 3.099 mph. Con retraso en toda la red de 15 y 30 minutos, CST redujo el MAE a 60 minutos en un 17,5% y un 18,0% respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el generador de grafo tiene 3.072 parametros y el repositorio ocupa 0.0 GB, por lo que el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU de entrenamiento reportada: RTX 4090 (100 epocas, batch size 64, 11,2 minutos por ejecucion).
- Cabe en GPU consumer: si, sin duda; el cuello de botella es la longitud de las series y el tamano del grafo, no el numero de parametros.
- Opciones de despliegue: PyTorch nativo con la libreria `torchcst`; el repositorio de GitHub incluye CLI de inferencia y scripts de evaluacion. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros del grafo | Contexto de entrada | MAE 60 min (METR-LA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CST MTGNN (este modelo) | 3.072 | 1 hora (12 pasos) | 3.568 (media 3 semillas) | Apache 2.0 | Hugging Face + GitHub |
| MTGNN + coordenadas | 19.840 | 1 hora (12 pasos) | 3.861 (media 3 semillas) | no disponible en esta ficha | Referencia en el mismo repo |
| MTGNN original | 19.840 | 1 hora (12 pasos) | 3.960 (semilla 17) | no disponible en esta ficha | Referencia en el mismo repo |

No se dispone de datos de otros modelos comparables (por ejemplo, Graph WaveNet, STGCN o DCRNN) en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para METR-LA (207 sensores de Los Angeles); su aplicacion a otras redes viarias requiere reentrenamiento o fine-tuning.
- Los checkpoints descargables en la raiz del repositorio son los de METR-LA; los de PEMS-BAY estan en una coleccion separada y no se incluyen aqui.
- El modelo asume una ventana de entrada de una hora con pasos de 5 minutos; no admite contextos mas largos ni resoluciones temporales distintas sin reentrenamiento.
- La imputacion de datos faltantes usa la ultima lectura valida y la media de entrenamiento, lo que puede introducir sesgo en huecos prolongados.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion no aplica en el sentido habitual, pero las predicciones pueden ser poco fiables en condiciones de trafico anomalas no representadas en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion fuera de los conjuntos evaluados.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los reportados por el propio autor; no hay evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/takumiecd/cst-mtgnn-metr-la
- Coleccion PEMS-BAY: https://huggingface.co/takumiecd/cst-mtgnn-pems-bay
- Repositorio GitHub: https://github.com/takumiecd/cst-mtgnn-metr-la
- Protocolo de evaluacion de fallos: https://github.com/takumiecd/cst-mtgnn-metr-la#feed-outages-and-latency
- Dataset METR-LA (Zenodo): https://zenodo.org/records/5146275
- Resultados por semilla (CSV): results/coordinate-controlled/test-by-seed.csv
- Resumen (JSON): results/coordinate-controlled/summary.json
- Evaluacion de fallos por semilla (CSV): results/pems-bay-feed-robustness/test-by-seed.csv
- Metricas por horizonte y hashes de checkpoint (JSON): results/pems-bay-feed-robustness/summary.json
