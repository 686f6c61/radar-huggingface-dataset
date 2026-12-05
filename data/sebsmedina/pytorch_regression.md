# sebsmedina/pytorch_regression

## Resumen

`sebsmedina/pytorch_regression` es un modelo de regresion lineal minima implementado en PyTorch y publicado como ejemplo pedagogico del Seminario de Actualizacion del IFTS N.º 18 (docente: Cynthia M. Villagra). No es un modelo de lenguaje ni un sistema de IA generativa: es una unica capa `torch.nn.Linear(3, 1)` que predice el precio de una vivienda en miles de dolares estadounidenses a partir de tres variables tabulares (superficie en metros cuadrados, presencia de balcon y presencia de ascensor).

El modelo resuelve un problema de regresion tabular supervisada sobre un dataset sintetico de 200 registros generados con semilla fija, del cual 160 se usan para entrenamiento y 40 para evaluacion. Su interes no reside en el rendimiento predictivo —trivial por la naturaleza lineal del problema— sino en demonstrar el ciclo completo de entrenamiento explicito en PyTorch (definicion de clase, `MSELoss`, `SGD` con tasa de aprendizaje 0,1 y 500 epocas) y la publicacion de pesos en formato `safetensors`, que no ejecuta codigo al cargarse.

Con solo 4 parametros totales (3 pesos y 1 bias) y un tamano de repositorio practicamente nulo, el modelo es relevante unicamente como material docente o como referencia de integracion de `safetensors` en pipelines de PyTorch. No debe confundirse con un modelo fundacional: carece de contexto, tokenizador, capacidades linguisticas o arquitectura transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (`torch.nn.Linear(3, 1)`) |
| Parametros totales | 4 (3 pesos + 1 bias) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto) |
| Tipos de cuantizacion | no disponible (pesos en float32 via safetensors) |
| Idiomas soportados | es (documentacion y model card en castellano; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |
| Entradas | 3 features: `m2` (35-120), `balcon` (0/1), `ascensor` (0/1) |
| Salida | `precio` en miles de US$ (escalar continuo) |
| Normalizacion | media y desvio por feature, en `config.json` |
| Funcion de perdida | MSE (`MSELoss`) |
| Optimizador | SGD, lr = 0,1 |
| Epocas | 500 |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una regresion lineal pura: una sola capa `torch.nn.Linear(3, 1)` definida en `modelo.py`, con tres pesos y un bias. No hay capas ocultas, funciones de activacion, mecanismos de atencion ni componentes secuenciales. Los pesos aprendidos, almacenados en `model.safetensors`, son `lineal.weight = [35,157 · 4,351 · 5,992]` y `lineal.bias = 147,769`, expresados en la escala de las entradas normalizadas.

El entrenamiento es supervisado y explicito: se calcula la media y el desvio de cada feature sobre el conjunto de entrenamiento (valores persistidos en `config.json`), se normalizan las entradas, se minimiza el error cuadratico medio con descenso por gradiente estocastico (lr = 0,1) durante 500 epocas y se evalua sobre 40 registros reservados. La perdida se estabiliza antes de la epoca 100. El dataset es sintetico, generado en `train.py` con la misma semilla que el ejemplo de la Clase 10, con 200 registros en total (160 train / 40 test). No hay RLHF, DPO ni fine-tuning posterior. La innovacion tecnica destacable es el uso de `safetensors` como formato de serializacion seguro: a diferencia de pickle o joblib, no ejecuta codigo al cargarse y solo contiene numeros.

## Capacidades

- Regresion tabular sobre tres features numericas/binarias (`m2`, `balcon`, `ascensor`).
- Prediccion de un escalar continuo (precio en miles de US$).
- Carga de pesos via `safetensors.torch.load_file` y `load_state_dict`.
- Replicacion del mismo problema resuelto con scikit-learn (comparacion pedagogica de pesos tras desnormalizar).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de PyTorch: ilustrar el ciclo de entrenamiento explicito (forward, loss, backward, step) con un modelo de 4 parametros que cabe en una transparencia y se entrena en segundos.
- Ensenanza de normalizacion de features: el modelo demuestra por que los pesos en escala normalizada difieren de los de scikit-learn y como desnormalizarlos (35,157 / 23,398 ≈ 1,503 para `m2`).
- Introduccion a `safetensors`: ejemplo minimo de publicacion y carga de pesos sin riesgo de ejecucion de codigo, contrastable con pickle/joblib.
- Prueba de integracion de pipelines de inferencia tabular: sirve como smoke test en CI para verificar que un entorno PyTorch + safetensors carga y predice correctamente.
- Referencia de estructura de repositorio: `model.safetensors`, `config.json`, `modelo.py`, `train.py`, `predict.py` y `requirements.txt` como plantilla para publicar modelos pequenos.
- Ejercicio de evaluacion de regresion: calcular MAE y R² sobre un hold-out de 40 registros y comparar con la implementacion de scikit-learn.
- Demostracion de reproducibilidad: semilla fija y dataset sintetico permiten regenerar exactamente los mismos pesos y resultados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 40 registros de test no vistos durante el entrenamiento:

| Metrica | Resultado |
|---|---|
| MAE | 3,08 miles de US$ |
| R² | 0,989 |

No se han publicado comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB (4 parametros en float32, aproximadamente 16 bytes de pesos mas overhead de PyTorch).
- GPU recomendadas: ninguna en particular; el modelo se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: PyTorch nativo (script `predict.py`), sin soporte practico de vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo, la inferencia es del orden de microsegundos en CPU para un batch pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sebsmedina/pytorch_regression` | 4 | Regresion lineal PyTorch | no aplica | MAE 3,08 / R² 0,989 (test sintetico) | MIT | Hugging Face |
| Regresion lineal de scikit-learn (ejemplo de la Clase 10) | 4 (3 coef. + intercepto) | Regresion lineal | no aplica | Equivalente tras desnormalizar | BSD-3-Clause (scikit-learn) | Paquete PyPI |
| Regresion lineal con NumPy (implementacion manual) | 4 | Regresion lineal | no aplica | Depende de la implementacion | BSD-3-Clause (NumPy) | Paquete PyPI |

La comparativa se limita a implementaciones del mismo problema pedagogico; no existen modelos fundacionales comparables porque la tarea es de regresion tabular trivial.

## Limitaciones y advertencias

- Fines exclusivamente educativos: los datos son sinteticos y no representan precios inmobiliarios reales.
- Dominio restringido: solo conoce viviendas de 35 a 120 m²; fuera de ese rango la prediccion no es fiable.
- Dependencia critica de la normalizacion: si se omiten la media y el desvio de `config.json`, las predicciones son incorrectas. Los pesos por si solos no bastan.
- Dependencia de la arquitectura: para cargar los pesos hace falta la misma clase `RegresionLineal` de `modelo.py`; si cambia, `load_state_dict` falla.
- Sin capacidades de lenguaje, vision, audio ni razonamiento: no es adecuado para tareas de NLP o generacion.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo extrapola linealmente fuera del rango de entrenamiento sin advertirlo.
- Sesgos conocidos: no documentados; el dataset sintetico no reproduce distribuciones reales del mercado inmobiliario.
- Licencia MIT: permite uso comercial y modificacion, pero el caracter pedagogico y la ausencia de validacion sobre datos reales desaconsejan su uso en produccion.
- Sin garantias de mantenimiento: 0 likes y 59 descargas en el momento de la consulta; el autor no ofrece soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebsmedina/pytorch_regression
- Documentacion de safetensors: https://github.com/huggingface/safetensors
- PyTorch: https://pytorch.org/
- Documentacion de `torch.nn.Linear`: https://pytorch.org/docs/stable/generated/torch.nn.Linear.html
- Documentacion de `torch.nn.MSELoss`: https://pytorch.org/docs/stable/generated/torch.nn.MSELoss.html
- Documentacion de `torch.optim.SGD`: https://pytorch.org/docs/stable/generated/torch.optim.SGD.html
- scikit-learn (comparativa pedagogica): https://scikit-learn.org/
