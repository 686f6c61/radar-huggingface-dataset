# weathernext-community/weathernext2-model4

## Resumen

WeatherNext 2 (model4) es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research. Se trata de una red neuronal generativa funcional (Functional Generative Network, FGN) que, en un unico pase hacia delante, avanza el estado de la atmosfera 6 horas sobre una rejilla global de 0,25 grados de latitud/longitud. Predice 13 niveles de presion de temperatura, geopotencial, viento y humedad, junto con variables de superficie, precipitacion, vientos a 100 metros y un conjunto de diagnosticos de ciclones tropicales.

El modelo resuelve el problema de la prediccion por conjuntos (ensemble) de forma eficiente: en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalizacion. Una extraccion produce una prediccion autoconsistente y un ensemble es simplemente varias extracciones, lo que en la practica equivale a la dimension de lote.

Esta ficha corresponde al checkpoint `model4` (entrenamiento independiente numero 4), entrenado con datos hasta 2024 y ajustado para inicializacion a partir del analisis operativo ECMWF HRES. Con 215,4 millones de parametros y una licencia permisiva CC-BY-4.0, resulta relevante para investigadores que quieran reproducir o combinar ensembles multi-modelo sin depender de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) con graph neural network sobre malla icosaedrica; rejilla de salida 0,25 grados (721x1440) |
| Parametros totales | 215.424.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 2 fotogramas de analisis HRES separados 6 horas; rollout autorregresivo de N pasos de 6 horas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de campos fisicos, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

WeatherNext 2 es una Functional Generative Network que opera sobre una malla de 40.962 nodos (variante de 0,25 grados). A diferencia de los modelos generativos que inyectan ruido en la entrada o emplean muestreo por difusion, el modelo extrae un vector de ruido de 32 dimensiones por cada miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalizacion de la red. Esto permite generar ensembles de forma nativa situando los miembros en la dimension de lote, sin coste adicional de muestreo iterativo.

El checkpoint `model4` se entrena con datos hasta 2024 y se ajusta finamente para inicializacion desde el analisis operativo ECMWF HRES. Requiere dos fotogramas cronologicos de analisis HRES separados 6 horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los estaticos. El modelo predice campos normalizados y el `WeatherNext2FeatureExtractor` gestiona la normalizacion, los forzamientos de reloj y la conversion a unidades fisicas. La generacion autorregresiva (`generate()`) avanza cada miembro con su propio estado predicho y muestrea ruido nuevo en cada paso de 6 horas.

## Capacidades

- Prediccion meteorologica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25 grados (721x1440).
- Prediccion de 13 niveles de presion para temperatura, geopotencial, viento y humedad.
- Variables de superficie, precipitacion y vientos a 100 metros.
- Diagnosticos de ciclones tropicales.
- Generacion de ensembles nativos mediante ruido independiente por miembro (`num_members`).
- Rollout autorregresivo multi-paso (`generate()` con `num_steps`), por ejemplo 20 pasos equivalen a 5 dias.
- Combinacion en ensembles multi-modelo agrupando los cuatro checkpoints entrenados de forma independiente (model1, model2, model3, model4).
- No soporta tool calling, agentes ni capacidades linguisticas: es un modelo numerico de campos fisicos.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera un pase de 6 horas sobre rejilla global de 0,25 grados, adecuado para producir pronosticos deterministas de temperatura, viento y geopotencial a partir de dos analisis HRES.
- Generacion de ensembles probabilistas: con `generate(num_members=8)` se obtienen multiples trayectorias autoconsistentes compartiendo pesos pero con ruido independiente, util para cuantificar incertidumbre en predicciones de precipitacion y vientos.
- Prediccion de ciclones tropicales: los diagnosticos incluidos permiten rastrear trayectorias y estructura de tormentas en el rollout autorregresivo.
- Ensembles multi-modelo: combinando las extracciones de ruido de model1, model2, model3 y model4 se agrupan ambos tipos de ensemble (ruido y multi-modelo) para reducir varianza en la prediccion.
- Investigacion en modelos generativos funcionales: la modulacion de capas de normalizacion por un vector de ruido de 32 dimensiones es un mecanismo replicable para otros dominios fisicos.
- Evaluacion comparativa de prediccion: permite contrastar pronosticos frente a reanalisis ERA5 o analisis HRES en estudios de verificacion meteorologica.
- Prototipado de pipelines de prediccion por conjuntos en entornos de investigacion con licencia permisiva CC-BY-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 2,2 GB en safetensors (215,4 M de parametros). En precision completa (fp32) requiere alrededor de 0,9 GB solo para pesos; con estados de activacion y la malla de 40.962 nodos y rejilla 721x1440, se recomienda al menos 8-16 GB de VRAM para un miembro y mas para ensembles.
- GPU recomendadas: A100 o H100 para ensembles grandes y rollouts largos; RTX 4090 o RTX 3090 para inferencia de un unico miembro.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para inferencia de un miembro; los ensembles de 8 miembros requieren mas memoria o limitar `batch_size=1`.
- Opciones de despliegue: `transformers>=5.26.0` con `torch` y `accelerate`; `device_map="auto"` para reparto automatico. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es linguistico).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeatherNext 2 model4 | 215,4 M | 0,25 grados, paso 6 h, 13 niveles | CC-BY-4.0 | Hugging Face |
| WeatherNext 2 (model1, default) | 183,8 M | 0,25 grados, paso 6 h | CC-BY-4.0 | Hugging Face |
| WeatherNext Cyclones | 183,8 M | 0,25 grados, sin vientos a 100 m | CC-BY-4.0 | Hugging Face |

Los tres checkpoints comparten arquitectura y resolucion; model4 se distingue por incluir vientos a 100 metros y por ser un entrenamiento independiente util para ensembles multi-modelo.

## Limitaciones y advertencias

- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para normalizar, aplicar forzamientos de reloj y convertir a unidades fisicas.
- Requiere dos fotogramas de analisis HRES separados 6 horas con latitud ascendente, niveles de presion del checkpoint y todos los campos de entrada, incluidos los estaticos.
- Este checkpoint requiere entradas de vientos a 100 metros, ausentes en los conjuntos de datos de muestra publicados.
- El ruido lo muestrea el procesador, no el pase hacia delante; no se debe pasar un segundo argumento `noise` ni repetir la mascara sobre los miembros del ensemble.
- En `generate()`, `seconds_since_epoch` corresponde al tiempo valido del primer pronostico, no al ultimo fotograma de condicionamiento.
- No dispone de capacidades linguisticas, tool calling ni agentes; no debe evaluarse con benchmarks de texto.
- Riesgo de alucinacion en sentido fisico: el modelo puede generar campos plausibles pero no verificados; requiere validacion frente a observaciones o reanalisis.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; verificar los terminos exactos de atribucion y de los datos HRES subyacentes.
- No se documentan sesgos ni limitaciones de idioma por tratarse de un modelo numerico.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model4
- WeatherNext 2 (model1, default): https://huggingface.co/weathernext-community/weathernext2
- WeatherNext 2 (model2): https://huggingface.co/weathernext-community/weathernext2-model2
- WeatherNext 2 (model3): https://huggingface.co/weathernext-community/weathernext2-model3
- WeatherNext Cyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo en transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
