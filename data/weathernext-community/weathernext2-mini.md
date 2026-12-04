# weathernext-community/weathernext2-mini

## Resumen

WeatherNext 2 Mini es un modelo de predicción meteorológica global desarrollado originalmente por Google DeepMind y redistribuido por la comunidad bajo el identificador `weathernext-community/weathernext2-mini`. Se trata de la variante ligera de WeatherNext Cyclones, publicada upstream como `WeatherNextCyclones_Mini`, que opera a una resolución de 1° en lugar de los 0,25° del modelo completo. Predice las mismas magnitudes que WeatherNext Cyclones: temperatura, geopotencial, viento y humedad en 13 niveles de presión, campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales, aunque no incluye los vientos a 100 m que añade WeatherNext 2.

La relevancia de este modelo reside en su arquitectura: es una Functional Generative Network (FGN), un diseño que evita el muestreo por difusión y, en su lugar, extrae un único vector de ruido de 32 dimensiones por miembro del ensemble que modula la escala y el desplazamiento de todas las capas de normalización. Esto permite generar pronósticos autoconsistentes con una sola pasada y construir ensembles simplemente repitiendo la dimensión de batch. Con 58,7 millones de parámetros y un repositorio de 3,6 GB, está pensado para pruebas locales y para máquinas que no pueden alojar el modelo completo de 0,25°.

El modelo se distribuye con licencia CC-BY-4.0, requiere Transformers 5.26.0 o superior y ofrece dos revisiones con distintos cortes temporales de entrenamiento (hasta 2023 y hasta 2022), lo que facilita la evaluación sobre años no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) basada en graph neural network; modulación de capas de normalización mediante vector de ruido de 32 dimensiones |
| Parametros totales | 58.694.571 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 2 marcos de análisis HRES separados 6 horas; rollout autorregresivo configurable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de datos geoespaciales, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Resolución espacial | 1° (rejilla de 181 x 360) |
| Niveles de presión | 13 |
| Variables de salida | temperatura, geopotencial, viento, humedad, campos de superficie, precipitación, 17 diagnósticos de ciclones tropicales |
| Librería | transformers >= 5.26.0 |
| Revisiones disponibles | `main` (entrenado hasta 2023), `<2023` (entrenado hasta 2022) |

## Arquitectura y entrenamiento

WeatherNext 2 Mini es una Functional Generative Network (FGN) que reproduce la arquitectura de los modelos de 0,25° con menor anchura y profundidad. En lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un vector de ruido de 32 dimensiones por cada miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce un pronóstico autoconsistente, y un ensemble no es más que varias extracciones dispuestas a lo largo de la dimensión de batch.

El modelo se inicializa a partir de dos marcos cronológicos de análisis HRES separados seis horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos. La normalización, los forzamientos de reloj y la conversión a unidades físicas los gestiona `WeatherNext2FeatureExtractor`. A diferencia de las versiones de 0,25°, los checkpoints Mini incluyen una única red entrenada por corte temporal en lugar de un ensemble de cuatro miembros, por lo que el ensemble es exclusivamente de ruido. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset en la documentación proporcionada.

## Capacidades

- Predicción meteorológica global determinista y por ensemble a resolución de 1°.
- Pronóstico de temperatura, geopotencial, viento y humedad en 13 niveles de presión.
- Predicción de campos de superficie, incluida la temperatura a 2 m.
- Predicción de precipitación.
- Generación de 17 diagnósticos de ciclones tropicales (salidas en rejilla, no trayectorias).
- Rollout autorregresivo mediante `generate()` con pasos de seis horas configurables (por ejemplo, 20 pasos equivalen a 5 días).
- Construcción de ensembles de ruido mediante `num_members`, compartiendo pesos entre miembros.
- Soporte de múltiples condiciones iniciales con indexación determinista de miembros.
- Integración con el ecosistema Transformers mediante `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción operativa de ciclones tropicales: el modelo genera 17 diagnósticos de ciclones sobre rejilla, útil para sistemas de alerta temprana que necesitan identificar regiones de riesgo sin depender de infraestructura de altas prestaciones.
- Evaluación de modelos meteorológicos en investigación: las revisiones con cortes temporales distintos permiten validar sobre años no vistos durante el entrenamiento, lo que facilita estudios de generalización y comparativas reproducibles.
- Pruebas locales de pipelines de pronóstico: al requerir solo 3,6 GB de repositorio y 58,7 millones de parámetros, se puede ejecutar en estaciones de trabajo para depurar flujos de datos antes de migrar al modelo completo de 0,25°.
- Generación de ensembles de bajo coste: la modulación por ruido permite obtener múltiples pronósticos autoconsistentes en una sola pasada, adecuado para estimar incertidumbre en prototipos y demos.
- Pronóstico a medio plazo con rollout autorregresivo: la función `generate()` permite producir secuencias de hasta varios días (por ejemplo, 5 días con 20 pasos) para análisis de tendencias en regiones concretas.
- Educación y divulgación: sirve como ejemplo didáctico de redes generativas funcionales aplicadas a ciencias del clima, con código de ejemplo disponible en la model card.
- Integración en cuadernos de análisis geoespacial: la conversión a unidades físicas mediante el feature extractor facilita el posprocesado con bibliotecas de análisis climático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 58,7 millones de parámetros en precisión de 32 bits, el peso de los pesos ronda los 235 MB, aunque el consumo real depende de la rejilla de 181 x 360, del número de miembros del ensemble y de la longitud del rollout.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder alojar los pesos, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: probable por el reducido número de parámetros, pero no confirmado en la documentación.
- Opciones de despliegue: Transformers 5.26.0 o superior con PyTorch y Accelerate; se menciona `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 Mini | 58,7 M | 1° | 2 marcos HRES, rollout configurable | CC-BY-4.0 | Hugging Face (weathernext-community) |
| WeatherNext Cyclones (0,25°) | no disponible | 0,25° | 2 marcos HRES, rollout configurable | no disponible en la información | Hugging Face (weathernext-community) |
| WeatherNext 2 (0,25°) | no disponible | 0,25° | 2 marcos HRES, rollout configurable | no disponible en la información | Hugging Face (weathernext-community) |

La comparativa se limita a las variantes de la misma familia, ya que no se proporcionan datos de modelos alternativos de otras organizaciones. El modelo Mini se distingue por su menor resolución, su menor número de parámetros y la ausencia de los vientos a 100 m, y no se espera que iguale la habilidad del modelo completo.

## Limitaciones y advertencias

- No se espera que iguale la habilidad del modelo completo de 0,25°; está pensado para pruebas locales y máquinas con recursos limitados.
- No incluye los vientos a 100 m que añade WeatherNext 2.
- Los diagnósticos de ciclones son salidas en rejilla, no trayectorias; la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El ensemble es exclusivamente de ruido, ya que cada corte temporal incluye una única red entrenada en lugar de un ensemble de cuatro miembros.
- No se dispone de información sobre sesgos conocidos ni sobre riesgo de alucinación en el sentido lingüístico; al ser un modelo de datos geoespaciales, los errores se manifiestan como desviaciones en las predicciones físicas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales.
- Requiere Transformers 5.26.0 o superior, lo que puede limitar la compatibilidad con entornos más antiguos.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- La documentación no detalla el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar su cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weathernext-community/weathernext2-mini
- Modelo completo WeatherNext 2: https://huggingface.co/weathernext-community/weathernext2
- Modelo WeatherNext Cyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Documentación de Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
