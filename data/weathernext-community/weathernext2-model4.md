# weathernext-community/weathernext2-model4

## Resumen

WeatherNext 2 (model4) es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research. Cada paso hacia delante avanza el estado de la atmosfera 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitacion, vientos a 100 m y un conjunto de diagnosticos de ciclones tropicales.

Se trata de una Functional Generative Network (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusion, el modelo extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalizacion. Una extraccion produce una prediccion autoconsistente, y un ensemble es simplemente varias extracciones, lo que en la practica equivale a la dimension de batch.

Este repositorio contiene los pesos del entrenamiento numero 4 de la familia WeatherNext 2, entrenados con datos hasta 2024 y ajustados para inicializacion desde analisis operativos ECMWF HRES. Con 215,4 millones de parametros y un grafo de 40.962 nodos de malla, es relevante porque ofrece prediccion probabilistica global de alta resolucion en un unico paso, sin los costes computacionales de un muestreador de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo neuronal (graph neural network) |
| Parametros totales | 215.424.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de prediccion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo meteorologico, sin capacidades linguisticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network que opera sobre una malla de grafo de 40.962 nodos correspondiente a una rejilla global de 0,25° (721×1440). En lugar de un esquema de difusion iterativo, la generacion se consigue modulando todas las capas de normalizacion con un vector de ruido latente de 32 dimensiones por miembro, lo que permite generar un ensemble completo en una sola pasada paralelizando los miembros en la dimension de batch. Cada paso temporal avanza 6 horas y el modelo soporta rollout autorregresivo mediante `generate()`, con remuestreo de ruido en cada paso.

Los pesos corresponden al entrenamiento `WeatherNext2_<2025_model4`, con datos de entrenamiento hasta 2024 y ajuste fino para inicializacion desde analisis operativos ECMWF HRES. El modelo predice campos normalizados; el `WeatherNext2FeatureExtractor` gestiona la normalizacion, los forzamientos temporales (clock forcings) y la conversion a unidades fisicas. La inicializacion requiere dos fotogramas cronologicos de analisis HRES separados por seis horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los estaticos. Se trata de uno de cuatro checkpoints entrenados de forma independiente (model1 a model4), que pueden combinarse en un ensemble multimodelo.

## Capacidades

- Prediccion meteorologica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie, precipitacion y vientos a 100 m.
- Diagnosticos de ciclones tropicales.
- Generacion de ensembles mediante ruido latente: `num_members` repite la condicion inicial y ejecuta los miembros en el eje de batch.
- Rollout autorregresivo multi-paso (por ejemplo, 20 pasos = 5 dias) con remuestreo de ruido en cada paso.
- Combinacion con otros checkpoints (model1, model2, model3) para ensembles multimodelo.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento: es un modelo puramente fisico-meteorologico.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera pronosticos globales a 5 dias (20 pasos de 6 horas) mediante `generate()`, adecuado para alimentar sistemas de alerta temprana con resolucion de 0,25°.
- Ensembles probabilistas de bajo coste: al obtener un ensemble completo en una sola pasada (los miembros van en el batch), se pueden generar 8 o mas miembros con un coste computacional proximo al de una unica prediccion determinista, ideal para estimar incertidumbre.
- Prediccion de vientos a 100 m para energia eolica: el checkpoint incluye explicitamente vientos a 100 m, lo que permite estimar produccion eolica a escala global.
- Seguimiento de ciclones tropicales: los diagnosticos de ciclones incluidos permiten generar trayectorias e intensidad estimadas para sistemas tropicales.
- Investigacion climatica y validacion de modelos: la licencia CC-BY-4.0 y los pesos abiertos permiten reproducir experimentos y comparar con otros modelos de prediccion.
- Ensemble multimodelo para reducir incertidumbre: combinar las extracciones independientes de model1 a model4 permite agrupar ambos tipos de ensemble y mejorar la calibracion probabilistica.
- Generacion de escenarios de precipitacion: los campos de precipitacion predichos sirven para estudios hidrologicos y de gestion de recursos hidricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 215,4 M de parametros (aproximadamente 0,86 GB en fp32 y 0,43 GB en fp16), pero la memoria real depende del tamano del batch, del numero de miembros del ensemble y de la rejilla de salida (721×1440 por campo), por lo que el consumo dominante es el de activaciones, no el de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, cabria en GPUs de consumo, pero el coste de activaciones para ensembles grandes puede requerir GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: los pesos si; el ensemble completo con multiples miembros y rollout largo puede no caber en GPUs de gama consumer con poca VRAM.
- Opciones de despliegue: requiere una rama especifica de Transformers (`git+https://github.com/kashif/transformers.git@add-weathernext2`) hasta que se fusione el PR huggingface/transformers#47874; compatible con `device_map="auto"` y `torch`/`accelerate`. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext2 model4 | 215,4 M | 0,25° (721×1440) | 6 h por paso | CC-BY-4.0 | Hugging Face |
| WeatherNext2 (model1) | 183,8 M | 0,25° (721×1440) | 6 h por paso | CC-BY-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440) | 6 h por paso | CC-BY-4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada. La diferencia principal entre model4 y model1 es el entrenamiento independiente y el ajuste fino de inicializacion; model4 anade vientos a 100 m respecto a WeatherNextCyclones.

## Limitaciones y advertencias

- Modelo especializado en meteorologia: no genera texto, no razona y no soporta idiomas; cualquier uso fuera de prediccion atmosferica no es aplicable.
- Requiere datos de inicializacion especificos: dos fotogramas HRES separados 6 horas, con latitud ascendente y los niveles de presion del checkpoint; el checkpoint ademas exige entradas de viento a 100 m que no estan en los datasets de ejemplo publicados.
- Dependencia de una rama no fusionada de Transformers: hasta que se fusione el PR, la instalacion requiere el fork de kashif, lo que implica riesgo de inestabilidad en produccion.
- Riesgo de deriva en rollouts largos: el modelo es autorregresivo y los errores se acumulan con los pasos; no se documentan limites de horizonte en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos de atribucion para productos derivados.
- No se documentan sesgos ni evaluaciones de calibracion en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model4
- Modelo base (model1): https://huggingface.co/weathernext-community/weathernext2
- Modelo model2: https://huggingface.co/weathernext-community/weathernext2-model2
- Modelo model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Modelo WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Paper (arXiv): https://arxiv.org/abs/2506.10772
- Repositorio oficial: https://github.com/google-deepmind/weathernext
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en Transformers: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
- PR de Transformers: https://github.com/huggingface/transformers/pull/47874
