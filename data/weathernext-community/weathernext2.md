# weathernext-community/weathernext2

## Resumen

WeatherNext 2 es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research. Realiza una pasada hacia delante que avanza el estado de la atmosfera 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitacion, vientos a 100 m y un conjunto de diagnosticos de ciclones tropicales.

Tecnicamente es una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, el modelo extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalizacion. Una extraccion produce una prediccion autoconsistente, y un ensemble son simplemente varias extracciones, que aqui equivalen a la dimension de lote.

El checkpoint publicado corresponde a la variante WeatherNext2 (con vientos a 100 m), entrenada con datos hasta 2024 y ajustada para inicializacion desde analisis operativos ECMWF HRES. El repositorio sirve el checkpoint por defecto, la ejecucion de entrenamiento 1 (model1), y existen otras tres ejecuciones independientes (model2, model3, model4) para ensembles multimodelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) con graph neural network sobre malla esferica |
| Parametros totales | 215.424.547 (segun safetensors); 183,8 M citados en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 2 fotogramas de analisis HRES separados 6 horas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico meteorologico, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

WeatherNext 2 opera sobre una malla esferica de 40.962 nodos que representa la rejilla global de 0,25° (721×1440). Cada paso temporal avanza la atmosfera 6 horas y predice 13 niveles de presion para temperatura, geopotencial, viento y humedad, ademas de campos de superficie, precipitacion, vientos a 100 m y diagnosticos de ciclones tropicales. La innovacion central es el esquema FGN: un vector de ruido de 32 dimensiones por miembro modula la escala y el desplazamiento de todas las capas de normalizacion, de modo que el muestreo estocastico se integra en la propia red en lugar de requerir un sampler de difusion o la inyeccion de ruido en la entrada.

El checkpoint se entreno con datos hasta 2024 y se ajusto finamente para inicializacion desde analisis operativos ECMWF HRES. La model card no detalla el numero exacto de tokens ni la composicion completa del dataset de entrenamiento, aunque la referencia arXiv:2506.10772 apunta al articulo tecnico asociado. El procesador `WeatherNext2FeatureExtractor` gestiona la normalizacion, los forzamientos de reloj y la conversion de vuelta a unidades fisicas; el ruido lo muestrea el procesador, no el forward del modelo. La generacion autorregresiva (`generate()`) prepara las entradas, avanza cada miembro con su propio estado predicho y muestrea ruido nuevo en cada paso de 6 horas.

## Capacidades

- Prediccion meteorologica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie, precipitacion y vientos a 100 m.
- Diagnosticos de ciclones tropicales (variante WeatherNext2; la variante WeatherNextCyclones omite los vientos a 100 m).
- Generacion de ensembles mediante extracciones independientes de ruido (dimension de lote).
- Rollout autorregresivo multi-paso (por ejemplo, 20 pasos equivalen a 5 dias).
- Ensembles multimodelo combinando las cuatro ejecuciones de entrenamiento independientes (model1 a model4).
- Inicializacion desde dos fotogramas cronologicos de analisis HRES separados 6 horas.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera pronosticos globales a 5 dias o mas mediante rollout autorregresivo de 20 pasos, adecuado para sustituir o complementar pipelines de prediccion numerica tradicionales con menor coste computacional.
- Generacion de ensembles probabilisticos: con `num_members=8` o superior se obtienen multiples trayectorias autoconsistentes que permiten estimar incertidumbre en variables como temperatura a 2 m o precipitacion.
- Investigacion climatica y atmosferica: la salida en 13 niveles de presion y rejilla de 0,25° facilita estudios de circulacion atmosferica y validacion frente a reanalisis.
- Monitorizacion de ciclones tropicales: los diagnosticos especificos de ciclones permiten seguir trayectorias e intensidad en escenarios de pronostico operativo.
- Prediccion de energia renovable: los vientos a 100 m y la radiacion derivada de campos de superficie sirven para estimar produccion eolica y solar a corto y medio plazo.
- Evaluacion de riesgos meteorologicos: la precipitacion y los campos de superficie permiten alimentar sistemas de alerta temprana ante eventos extremos.
- Benchmarking de modelos meteorologicos: al estar disponible en transformers con pesos safetensors, sirve como referencia reproducible para comparar arquitecturas de prediccion neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 34,0 GB, aunque el modelo declara 215,4 M de parametros (183,8 M segun la model card); el tamano del repo incluye probablemente datos auxiliares y multiples artefactos.
- VRAM estimada para inferencia: no disponible de forma explicita; con 215 M de parametros en precision completa el modelo en si es ligero, pero la rejilla de 721×1440 y los 13 niveles de presion elevan el coste de activaciones y memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; se recomienda una GPU con suficiente memoria para tensores de rejilla global (A100 o superior para produccion).
- Cabe en GPU de consumo: no confirmado; el uso de `device_map="auto"` sugiere que puede ejecutarse en hardware modesto, pero la memoria de activaciones para la malla completa no esta cuantificada.
- Opciones de despliegue: transformers >= 5.26.0 con PyTorch y accelerate; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 | 215,4 M (183,8 M citados) | 0,25° (721×1440) | Paso de 6 h, rollout autorregresivo | CC-BY-4.0 | Hugging Face, transformers |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1440) | Paso de 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNext 2 model2/3/4 | 183,8 M cada uno | 0,25° (721×1440) | Paso de 6 h | CC-BY-4.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias (GraphCast, Pangu-Weather, GenCast) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datos hasta 2024, puede presentar degradacion en regimenes climaticos no representados en el periodo de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede generar predicciones fisicamente plausibles pero incorrectas en eventos extremos o condiciones de baja predictibilidad.
- Limitaciones de contexto: la inicializacion requiere dos fotogramas de analisis HRES separados 6 horas con latitud ascendente, los niveles de presion del checkpoint y todos los campos configurados, incluidos los estaticos.
- El checkpoint requiere entradas de viento a 100 m que no estan presentes en los conjuntos de datos de muestra publicados, lo que complica la reproduccion directa.
- Requiere transformers >= 5.26.0, una version muy reciente; versiones anteriores no son compatibles.
- El ruido lo muestrea el procesador, no el modelo: pasar un segundo argumento `noise` o repetir la mascara sobre los miembros del ensemble provoca errores.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no se detallan restricciones adicionales.
- En produccion, la generacion autorregresiva acumula error a lo largo de los pasos; el rollout de 20 pasos debe validarse frente a observaciones antes de uso operativo.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2
- Variante WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Checkpoint model2: https://huggingface.co/weathernext-community/weathernext2-model2
- Checkpoint model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Checkpoint model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv): https://arxiv.org/abs/2506.10772
