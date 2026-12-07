# weathernext-community/weathernext-cyclones-model4

## Resumen

WeatherNext Cyclones (model4) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. Este checkpoint concreto es el que operó en vivo durante la temporada de huracanes del Atlántico de 2025, conocido públicamente como FNV3, y cuya versión postprocesada por el NHC recibió el nombre de GDMI. Resuelve un problema muy específico: predecir la existencia, intensidad y estructura de ciclones tropicales junto con el estado general de la atmósfera en una sola pasada hacia delante.

Técnicamente es una red neuronal de grafos (graph neural network) de 215,4 millones de parámetros que avanza el estado atmosférico en pasos de 6 horas sobre una rejilla de 0,25° de latitud/longitud. Predice 13 niveles de presión de temperatura, geopotencial, viento y humedad, además de campos de superficie, precipitación y 17 diagnósticos de ciclón tropical (existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central).

La innovación clave es su naturaleza de *Functional Generative Network* (FGN): en lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de cada capa de normalización. Una extracción produce un pronóstico autoconsistente, y un ensemble es simplemente varias extracciones, lo que en la práctica se reduce a la dimensión de batch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (Functional Generative Network, FGN) |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de 2 frames HRES separados 6 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo meteorologico, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Resolucion de rejilla | 0,25° latitud/longitud (721 x 1440 celdas) |
| Paso temporal | 6 horas por pasada hacia delante |
| Niveles de presion | 13 |
| Variables de salida | temperatura, geopotencial, viento, humedad, superficie, precipitacion, 17 diagnosticos de ciclon |
| Dimension del vector de ruido | 32 |
| Libreria | transformers >= 5.26.0 |
| Tamano del repo | 4,0 GB |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de WeatherNext2; ambos checkpoints difieren únicamente en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m. Se trata de una red neuronal de grafos que opera sobre una rejilla regular de 0,25° y que procesa dos frames de análisis HRES separados 6 horas como condición inicial. El modelo predice campos normalizados y es el `WeatherNext2FeatureExtractor` quien gestiona la normalización, los forzamientos de reloj y la conversión de vuelta a unidades físicas.

El mecanismo generativo es la innovación principal: en vez de un esquema de difusión, cada miembro del ensemble recibe un vector de ruido de 32 dimensiones que modula la escala y el desplazamiento de todas las capas de normalización. Esto permite generar ensembles de forma barata, ya que cada miembro es una fila del batch. El repositorio publica tres revisiones entrenadas con distintos cortes temporales (`main` hasta 2024, `<2024` hasta 2023, `<2023` hasta 2022), lo que permite evaluar el modelo en años que no ha visto durante el entrenamiento. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Predicción meteorológica global a 6 horas por paso sobre rejilla de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie y precipitación.
- 17 diagnósticos de ciclón tropical: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles mediante ruido: `generate(num_members=8)` produce 8 miembros autoconsistentes en una sola llamada.
- Despliegue autorregresivo multi-paso con `generate(num_steps=20)` para pronósticos de hasta 5 días.
- Soporte de ensembles multi-modelo combinando los cuatro checkpoints entrenados de forma independiente.
- No soporta tool calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües; es un modelo puramente numérico de dominio meteorológico.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo produce directamente diagnósticos de presión central, viento máximo y radios de viento por cuadrante, lo que permite alimentar sistemas de alerta temprana con pronósticos a 5 días mediante rollout autorregresivo de 20 pasos.
- Generación de ensembles probabilísticos de ciclones: con `num_members=8` o superior se obtiene una distribución de escenarios de intensidad y trayectoria sin coste de un muestreador de difusión, útil para estimar incertidumbre en avisos de evacuación.
- Investigación climática y evaluación retrospectiva: las revisiones `<2024` y `<2023` permiten evaluar el modelo en años no vistos, reproduciendo los resultados del paper de 2024 y 2023, lo que facilita estudios de atribución y validación.
- Predicción de precipitación asociada a ciclones: la salida incluye campos de precipitación junto con los diagnósticos de ciclón, lo que permite modelar inundaciones costeras e interiores en cuencas afectadas.
- Simulación de escenarios de riesgo para reaseguro y sector energético: los ensembles multi-miembro permiten generar catálogos sintéticos de eventos de ciclón con estructura física consistente (radios de viento, presión central) para modelos de pérdidas.
- Integración en pipelines de investigación con Transformers: al cargarse con `WeatherNext2ForWeatherForecasting.from_pretrained`, se integra en flujos existentes de PyTorch y `accelerate`, facilitando experimentos reproducibles y comparaciones con otros modelos meteorológicos.
- Análisis de estructura de vientos por cuadrante: los radios de 34/50/64 nudos por cuadrante son directamente utilizables en protocolos de aviación y navegación marítima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 215,4 millones de parámetros en fp32 el peso de los pesos ronda los 0,86 GB, y el repo completo ocupa 4,0 GB, por lo que la inferencia cabría holgadamente en GPUs de consumo con suficiente memoria para los tensores de la rejilla (721 x 1440 x 13 niveles x variables).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 o superior sería suficiente para una sola pasada, y A100/H100 para ensembles grandes o rollouts de 20 pasos.
- Cabe en GPU de consumo: sí, por el número de parámetros; el cuello de botella es la memoria de los tensores de la rejilla y el batch de miembros del ensemble.
- Opciones de despliegue: `transformers >= 5.26.0` con `torch` y `accelerate`; `device_map="auto"` está soportado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de predicción de ciclones con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Las salidas de ciclón son diagnósticos en rejilla, no trayectorias; la extracción de tracks sigue siendo un paso separado en el repositorio original.
- El modelo predice campos normalizados y requiere el `WeatherNext2FeatureExtractor` para normalización y conversión a unidades físicas; un uso incorrecto produce salidas sin sentido.
- Requiere dos frames HRES cronológicos separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos.
- El ruido lo muestrea el procesador, no el forward; no debe pasarse un segundo argumento `noise` ni repetir la máscara de atención sobre los miembros del ensemble.
- `seconds_since_epoch` debe ser el tiempo válido del primer pronóstico, no el último frame de condicionamiento.
- Las revisiones están entrenadas con cortes temporales distintos; usar la revisión incorrecta invalida la evaluación en años no vistos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales ni garantías.
- Riesgo de alucinación en el sentido de pronósticos físicamente plausibles pero incorrectos; no se han publicado métricas de calibración en la información disponible.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni agentes.
- Solo se ha verificado su funcionamiento con `transformers >= 5.26.0`; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones-model4
- WeatherNext2 (arquitectura base): https://huggingface.co/weathernext-community/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
