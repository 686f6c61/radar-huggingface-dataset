# weathernext-community/weathernext-cyclones-model2

## Resumen

WeatherNext Cyclones (model2) es la variante especializada en ciclones tropicales de WeatherNext 2, desarrollada por Google DeepMind y publicada en el repositorio de la comunidad weathernext-community. Resuelve un problema concreto: predecir de forma probabilística la trayectoria e intensidad de ciclones tropicales junto con el estado completo de la atmósfera, integrando 17 diagnósticos de ciclón (existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central) en una única pasada hacia adelante que avanza el estado atmosférico 6 horas sobre una rejilla de 0,25 grados.

El modelo emplea una arquitectura de red neuronal de grafos (graph neural network) con un esquema de generación funcional denominado Functional Generative Network (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusión, extrae un vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce un pronóstico autoconsistente y un ensemble es simplemente varias extracciones, lo que equivale a la dimensión de batch.

Con 215,4 millones de parámetros y un tamaño de repositorio de 4,0 GB, es un modelo compacto pero especializado. Su relevancia actual radica en que es el modelo que se ejecutó en vivo durante la temporada de huracanes del Atlántico de 2025 (denominado públicamente FNV3, con la versión postprocesada del NHC como GDMI) y en que ofrece revisiones con distintos cortes temporales de entrenamiento para evaluar en años no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network (Functional Generative Network, FGN) |
| Parametros totales | 215.419.937 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal de 2 marcos de análisis HRES separados 6 horas; rollout autorregresivo configurable) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico meteorologico, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de WeatherNext 2; ambas difieren únicamente en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m. El modelo opera sobre una rejilla de latitud/longitud de 0,25 grados y, en cada paso, avanza el estado de la atmósfera 6 horas prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, campos de superficie, precipitación y 17 diagnósticos de ciclón tropical. La innovación técnica central es el esquema FGN: un único vector de ruido de 32 dimensiones por miembro del ensemble modula la escala y el desplazamiento de todas las capas de normalización, de modo que un sorteo genera un pronóstico autoconsistente y el ensemble se obtiene repitiendo la condición inicial a lo largo del eje de batch.

El modelo se distribuye en tres revisiones con distintos cortes temporales de entrenamiento: `main` (entrenado hasta 2024, corresponde al modelo operacional de la temporada 2025), `<2024` (entrenado hasta 2023, reproduce los resultados de 2024 del paper) y `<2023` (entrenado hasta 2022, reproduce los resultados de 2023). Esta estructura permite evaluar en años no vistos. No se especifican en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio). El soporte en Transformers aún no está en una versión publicada y requiere instalar una rama específica hasta que se fusione la pull request correspondiente.

## Capacidades

- Pronóstico meteorológico probabilístico del estado completo de la atmósfera a 6 horas por paso sobre rejilla de 0,25 grados.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie y precipitación.
- Predicción de 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles mediante ruido: cada miembro recibe ruido independiente con pesos compartidos.
- Rollout autorregresivo multi-paso mediante `generate()`, con muestreo de ruido nuevo en cada paso de 6 horas y avance de cada miembro con su propio estado predicho.
- Evaluación sobre años no vistos gracias a las revisiones con distintos cortes de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües; es un modelo numérico de dominio específico.

## Casos de uso

- Predicción operacional de ciclones tropicales: el modelo genera diagnósticos de existencia, intensidad y estructura de vientos por cuadrante en cada paso de 6 horas, adecuado para alimentar sistemas de alerta temprana que requieren pronósticos probabilísticos de trayectoria e intensidad.
- Generación de ensembles de pronóstico: con `generate(num_members=8)` se obtienen múltiples miembros autoconsistentes que comparten pesos pero reciben ruido independiente, lo que permite estimar la incertidumbre del pronóstico sin entrenar múltiples modelos.
- Rollout de varios días: con `num_steps=20` se cubren 5 días de pronóstico autorregresivo, útil para planificación de evacuaciones y logística de respuesta ante desastres.
- Evaluación retrospectiva de modelos: las revisiones `<2024` y `<2023` permiten reproducir los resultados del paper en años concretos y comparar el rendimiento del modelo operacional frente a análisis históricos.
- Investigación en meteorología tropical: los 17 diagnósticos de ciclón permiten estudiar la estructura del viento y la presión central de forma coherente con el estado atmosférico completo, algo que los modelos de trayectoria aislados no ofrecen.
- Integración en pipelines de investigación con Transformers: al cargarse mediante `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`, se puede insertar en flujos existentes de PyTorch con `device_map="auto"` y posprocesado a unidades físicas.
- Análisis de precipitación y campos de superficie asociados a ciclones: la predicción conjunta de precipitación y campos de superficie permite evaluar impactos en tierra más allá de la trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 215,4 millones de parámetros en safetensors y un repositorio de 4,0 GB, la inferencia en precisión nativa cabe holgadamente en GPUs de consumo, aunque el consumo real depende del tamaño de la rejilla (721x1440) y del número de miembros del ensemble evaluados simultáneamente.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de parámetros, una RTX 4090 o superior es suficiente para inferencia en precisión nativa, y A100/H100 resultan adecuadas para ensembles grandes o rollouts largos.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; el factor limitante es la memoria para lotes de ensemble y estados intermedios de la rejilla.
- Opciones de despliegue: transformers (rama `add-weathernext2` de kashif hasta que se fusione la pull request), con `device_map="auto"` y soporte de `generate()` para rollout y ensembles. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este dominio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones (model2) | 215,4 M | Rejilla 0,25°, paso de 6 h | Ciclones tropicales + estado atmosférico completo | CC-BY-4.0 | Hugging Face (weathernext-community) |
| WeatherNext 2 | No disponible | Rejilla 0,25°, paso de 6 h | Estado atmosférico completo + vientos a 100 m | No disponible | Hugging Face (weathernext-community) |
| WeatherNext Cyclones (revisiones `<2024` y `<2023`) | 215,4 M | Rejilla 0,25°, paso de 6 h | Misma arquitectura con cortes de entrenamiento anteriores | CC-BY-4.0 | Hugging Face (mismo repositorio) |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a modelos de trayectoria de ciclones de otras organizaciones.

## Limitaciones y advertencias

- Los diagnósticos de ciclón son salidas en rejilla, no trayectorias: la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El soporte en Transformers no está en una versión publicada; requiere instalar una rama de desarrollo, lo que implica riesgo de cambios incompatibles hasta la fusión de la pull request.
- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para la normalización, los forzamientos de reloj y la conversión a unidades físicas, y proporcionar dos marcos de análisis HRES cronológicos separados 6 horas con latitud ascendente y los niveles de presión del checkpoint.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara de atención sobre los miembros del ensemble provoca errores.
- En `generate()`, `seconds_since_epoch` debe ser el tiempo válido del primer pronóstico, no el del último marco de condicionamiento.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; como modelo numérico, el riesgo relevante es el error de pronóstico y la deriva en rollouts autorregresivos largos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; conviene revisar los términos de atribución exigidos por el autor.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones-model2
- WeatherNext 2 en Hugging Face: https://huggingface.co/weathernext-community/weathernext2
- Pull request de soporte en Transformers: https://github.com/huggingface/transformers/pull/47874
- Rama de Transformers con soporte WeatherNext 2: https://github.com/kashif/transformers.git@add-weathernext2
- Documentación del modelo en la rama: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
