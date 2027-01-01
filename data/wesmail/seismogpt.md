# wesmail/SeismoGPT

## Resumen

SeismoGPT es un transformer causal desarrollado por Waleed Esmail (y coautores) que pronostica la continuacion de un sismograma de tres componentes (Z, N, E) a partir unicamente de su primera parte, sin utilizar parametros de fuente ni modelos de Tierra. Se publica bajo licencia MIT y esta orientado a la prediccion de series temporales sismologicas, con un pipeline de `time-series-forecasting`.

El modelo tiene 26 millones de parametros y trabaja sobre sismogramas sinteticos de desplazamiento a 1,905 Hz, tokenizados en bloques de 16 muestras (8,4 s) con un contexto operativo de hasta 240 s desde la llegada de la onda S. Su relevancia radica en que plantea un enfoque puramente data-driven para la continuacion de formas de onda, una tarea tradicionalmente resuelta con metodos fisicos o modelos de fuente.

Los pesos actuales corresponden a la version v2 del paper (arXiv:2606.02912), que corrige errores de generacion de datos y de preprocesado presentes en la v1. El modelo solo ha sido entrenado y evaluado con datos sinteticos sin ruido para un unico modelo de Tierra 1D (ak135f), por lo que no es apto para uso operativo ni para alerta temprana de terremotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal |
| Parametros totales | 26 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 240 s desde la llegada de S (token de 16 muestras, 8,4 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

SeismoGPT es un transformer causal entrenado para predecir la continuacion de un sismograma de tres componentes a partir de su prefijo. La entrada es desplazamiento sintetico en Z, N y E muestreado a 1,905 Hz, filtrado en banda causal 0,02-0,476 Hz. La ventana comienza en la llegada de la onda P, se normaliza dividiendo por la amplitud absoluta maxima del primer token (un unico valor para las tres componentes) y se multiplica por 10. Cada token agrupa 16 muestras (8,4 s).

El modelo se entrena durante 49 epocas con una perdida que combina prediccion multi-paso y one-step (existe una ablacion `seismogpt_v2_onestep.ckpt` entrenada solo con la perdida one-step). Los datos de entrenamiento son sismogramas sinteticos sin ruido para el modelo de Tierra 1D ak135f, con distancias epicentrales de 10-90 grados (50-60 grados reservados para evaluacion), profundidades de 5-100 km y magnitudes Mw 3-7. No se reporta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. Los checkpoints publicados contienen los pesos y la configuracion del modelo, sin el estado del optimizador.

## Capacidades

- Pronostico de la continuacion de sismogramas sinteticos de tres componentes (Z, N, E) a partir de su prefijo.
- Prediccion multi-paso con horizontes de 120 s y 240 s desde la llegada de la onda S.
- Generalizacion parcial a distancias epicentrales no vistas durante el entrenamiento (50-60 grados reservados).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multilingue ni de texto: es un modelo de series temporales.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion sismologica comparativa: usar SeismoGPT como linea base data-driven para estudiar cuanto de la estructura de un sismograma es predecible sin parametros de fuente ni modelo de Tierra, frente a metodos fisicos.
- Generacion sintetica de continuaciones de forma de onda: completar sismogramas sinteticos parciales para pipelines de aumento de datos o pruebas de algoritmos de procesado sismico.
- Evaluacion de arquitecturas transformer en series temporales fisicas: servir como referencia reproducible (con codigo y configuraciones publicadas) para comparar transformers causales frente a baselines como el GRU incluido en el repositorio.
- Estudio de generalizacion fuera de distribucion: analizar el comportamiento del modelo a distancias epicentrales retenidas (50-60 grados) para investigar extrapolacion en modelos de series temporales.
- Docencia y formacion: ilustrar en cursos de sismologia computacional o deep learning como se formula la prediccion de formas de onda como un problema de modelado autoregresivo de series temporales.
- Reproduccion de resultados academicos: reproducir las tablas del paper con los 12 eventos de test incluidos en `examples/events.npz` y `events.csv` y los scripts del repositorio.

## Benchmarks y rendimiento

Resultados sobre 10.000 eventos de test, con NCC evaluada sobre las tres componentes conjuntamente. "Poor" es el porcentaje de pronosticos con NCC inferior a 0,5.

| Config. | Pronostico | Rango de entrenamiento: NCC mediana | Poor | Distancias retenidas 50-60 grados: NCC mediana | Poor |
|---|---|---|---|---|---|
| A | 120 s desde S | 0,97 | 0,3 % | 0,69 | 34 % |
| B | 240 s desde S | 0,97 | 1,5 % | 0,67 | 36 % |
| C | 240 s, inicio posterior | 0,96 | 1,1 % | 0,85 | 28 % |

El baseline GRU del mismo tamano obtiene una NCC mediana ligeramente superior en el rango de entrenamiento (0,99) pero cae a 0,07-0,13 en las distancias retenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 26 M de parametros, los pesos en precision completa ocupan del orden de 0,1 GB; la VRAM real dependera del tamano de lote y de la longitud de la secuencia (hasta 240 s de contexto). No hay cifras publicadas.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente por tamano de modelo; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (26 M), aunque no se publican mediciones especificas.
- Opciones de despliegue: el repositorio proporciona scripts de PyTorch Lightning y un script de demostracion (`scripts/demo_forecast.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales en `.ckpt`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NCC mediana, rango de entrenamiento) | Rendimiento (distancias retenidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SeismoGPT (v2) | 26 M | hasta 240 s desde S | 0,96-0,97 | 0,67-0,85 | MIT | Hugging Face y GitHub |
| GRU baseline (v2) | mismo tamano (26 M aprox.) | no disponible | 0,99 | 0,07-0,13 | MIT (en el mismo repo) | Hugging Face y GitHub |
| Otros modelos de pronostico de sismogramas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con sismogramas sinteticos sin ruido para un unico modelo de Tierra 1D (ak135f).
- Cobertura limitada a distancias de 10-90 grados (con 50-60 grados retenidos), profundidades de 5-100 km y magnitudes Mw 3-7.
- El rendimiento empeora a pocos grados de las distancias de entrenamiento; en las distancias retenidas la NCC mediana cae a 0,67-0,85 y entre el 28 % y el 36 % de los pronosticos son "poor".
- No ha sido probado con datos registrados reales.
- No es apto para alerta temprana de terremotos ni para ningun uso operativo.
- Los pesos v1 (`epoch=12-step=633750.ckpt`, etiqueta `v1`) contenian errores en la generacion de datos (profundidad de fuente, tiempos de llegada, escalado del tensor de momento) y un preprocesado que usaba muestras del futuro; no deben usarse en trabajos nuevos.
- No se reportan sesgos ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje, pero el modelo puede producir pronosticos fisicamente inconsistentes fuera de su dominio de entrenamiento.
- La licencia MIT permite uso comercial, pero las limitaciones tecnicas descritas desaconsejan cualquier aplicacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wesmail/SeismoGPT
- Paper: https://arxiv.org/abs/2606.02912
- Codigo: https://github.com/wesmail/seismogpt (rama `paper-review` para la version del paper)
