# weathernext-community/weathernext-cyclones-model4

## Resumen

WeatherNext Cyclones (model4) es una variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo es una red neuronal generativa funcional (Functional Generative Network, FGN) que avanza el estado de la atmósfera en pasos de 6 horas sobre una rejilla global de 0,25° de latitud/longitud, prediciendo variables atmosféricas en 13 niveles de presión, campos de superficie, precipitación y 17 diagnósticos específicos de ciclones tropicales.

La relevancia de este checkpoint radica en que es la versión que operó en vivo durante la temporada de huracanes del Atlántico de 2025 (denominada públicamente FNV3, con la versión postprocesada del NHC conocida como GDMI). A diferencia de los modelos de difusión convencionales, emplea una arquitectura que inyecta un vector de ruido de 32 dimensiones en las capas de normalización, lo que permite generar un ensemble completo tratando cada miembro como una fila del batch.

Con 215 millones de parámetros y una licencia CC-BY-4.0, el modelo está pensado para investigación y evaluación en predicción de ciclones tropicales. Su arquitectura es idéntica a la de WeatherNext 2, diferenciándose únicamente en el entrenamiento y en que no predice vientos a 100 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) basada en transformer con modulación por ruido en capas de normalización |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre dos fotogramas de análisis HRES separados 6 horas; el rollout autorregresivo se controla con `num_steps`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de predicción meteorológica, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network: en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalización. Una extracción produce un pronóstico autoconsistente, y un ensemble se genera simplemente repitiendo la condición inicial a lo largo del eje de batch con ruidos independientes. La arquitectura es idéntica a la de WeatherNext 2; las diferencias estriban en la ejecución de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

El modelo se entrena con datos hasta un año de corte distinto según la revisión: `main` entrena hasta 2024 (corresponde al modelo operativo de la temporada 2025), `<2024` hasta 2023 (reproduce los resultados del artículo para 2024) y `<2023` hasta 2022 (reproduce los resultados para 2023). Esto permite evaluar sobre años no vistos. Un pase forward avanza el estado atmosférico 6 horas sobre una rejilla de 0,25°, prediciendo temperatura, geopotencial, viento y humedad en 13 niveles de presión, campos de superficie, precipitación y 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central. El modelo predice campos normalizados y el `WeatherNext2FeatureExtractor` gestiona la normalización, los forzamientos de reloj y la conversión a unidades físicas. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Predicción meteorológica global a 6 horas por paso sobre rejilla de 0,25° de latitud/longitud (721×1440 puntos).
- Predicción de temperatura, geopotencial, viento y humedad en 13 niveles de presión.
- Predicción de campos de superficie y precipitación.
- 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles mediante ruido: cada miembro recibe un vector de ruido independiente de 32 dimensiones.
- Rollout autorregresivo multi-paso mediante `generate()`, con muestreo de ruido fresco en cada paso de 6 horas.
- Soporte de múltiples condiciones iniciales y ensembles combinados (miembro `m` de la condición `i` es la fila `i * num_members + m`).
- Integración con la librería Transformers mediante `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnósticos de existencia, presión central y radios de viento por cuadrante que alimentan sistemas de alerta temprana, con la ventaja de producir ensembles completos en una sola pasada por batch.
- Evaluación retrospectiva de temporadas de huracanes: las revisiones `<2024` y `<2023` permiten evaluar el modelo sobre años no vistos y comparar con los resultados publicados en el artículo, útil para validación científica y calibración.
- Investigación en ensembles meteorológicos: la generación de múltiples miembros mediante ruido independiente permite estudiar la dispersión del ensemble y la incertidumbre de la predicción sin coste de muestreo difusivo.
- Análisis de riesgo de vientos por cuadrante: los radios de vientos de 34/50/64 nudos por cuadrante son directamente utilizables en modelos de impacto costero y planificación de evacuaciones.
- Predicción de precipitación asociada a sistemas tropicales: el modelo predice precipitación junto con los diagnósticos de ciclón, permitiendo evaluar riesgos de inundación en regiones afectadas.
- Benchmarking de modelos meteorológicos de IA: al ser un checkpoint abierto con licencia permisiva y revisiones con cortes temporales distintos, sirve como referencia reproducible para comparar arquitecturas de predicción neuronal.
- Docencia y prototipado en ciencias atmosféricas: la integración con Transformers y el ejemplo de la model card facilitan la experimentación en entornos académicos con datos HRES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215 millones de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 0,86 GB; en fp16/bf16, unos 0,43 GB. A ello hay que sumar las activaciones de la rejilla de 721×1440 con 13 niveles de presión, que pueden dominar el consumo de memoria.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM debería poder ejecutar un pase forward; para ensembles grandes o rollouts de varios pasos conviene una GPU con 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 y tarjetas con 16 GB o más, aunque el consumo real depende del tamaño del batch y del número de miembros del ensemble.
- Opciones de despliegue: Transformers (requiere la rama `add-weathernext2` de kashif hasta que se fusione el PR huggingface/transformers#47874) con `device_map="auto"`, torch y accelerate. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeatherNext Cyclones (model4) | 215 M | 0,25°, pasos de 6 h, 17 diagnosticos de ciclon | CC-BY-4.0 | Hugging Face (requiere rama de Transformers) |
| WeatherNext 2 | no disponible (arquitectura identica) | 0,25°, pasos de 6 h, incluye vientos a 100 m | no disponible | Hugging Face (weathernext-community) |
| Alternativas de prediccion meteorologica neuronal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los diagnósticos de ciclón son campos en rejilla, no trayectorias; la extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El modelo predice campos normalizados y requiere el `WeatherNext2FeatureExtractor` para la conversión a unidades físicas; un uso incorrecto de la normalización invalida los resultados.
- El soporte en Transformers no está en una versión publicada; hasta que se fusione el PR correspondiente hay que instalar una rama de desarrollo, lo que implica riesgo de inestabilidad de la API.
- Las revisiones están entrenadas hasta distintos años de corte; usar la revisión incorrecta para un año de evaluación puede contaminar los resultados con datos vistos durante el entrenamiento.
- No se dispone de información sobre sesgos del modelo, riesgo de alucinación en el sentido lingüístico, ni sobre limitaciones idiomáticas (el modelo no es lingüístico).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan restricciones adicionales ni garantías de idoneidad para uso operativo crítico.
- No se dispone de información sobre cuantizaciones soportadas ni sobre latencia/throughput en producción, lo que dificulta planificar despliegues a gran escala.
- El modelo no predice vientos a 100 m (a diferencia de WeatherNext 2), lo que limita su uso en aplicaciones que requieran ese campo.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones-model4
- WeatherNext 2 (modelo base): https://huggingface.co/weathernext-community/weathernext2
- PR de Transformers: https://github.com/huggingface/transformers/pull/47874
- Rama de Transformers con soporte: https://github.com/kashif/transformers/tree/add-weathernext2
- Documentación del modelo en Transformers: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Repositorio de Google DeepMind: https://github.com/google-deepmind/weathernext
- Artículo (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
