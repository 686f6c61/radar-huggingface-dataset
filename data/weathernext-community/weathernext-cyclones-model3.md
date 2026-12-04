# weathernext-community/weathernext-cyclones-model3

## Resumen

WeatherNext Cyclones (model3) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo ejecutó predicciones en vivo durante la temporada de huracanes del Atlántico de 2025 (denominado públicamente FNV3, y GDMI en la versión posprocesada del NHC). Resuelve el problema de la predicción determinista y probabilística de ciclones tropicales mediante un enfoque generativo que produce ensembles de forma nativa.

La arquitectura es una Functional Generative Network (FGN) con 215 millones de parámetros. En lugar de inyectar ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalización. Una pasada forward avanza el estado de la atmósfera 6 horas en una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales.

Es relevante ahora porque representa un cambio de paradigma en la predicción meteorológica basada en IA: la generación de ensembles sin coste computacional adicional significativo (el ensemble es simplemente la dimensión de batch) y la integración de diagnósticos de ciclones directamente en el modelo. La arquitectura es idéntica a WeatherNext2; solo difieren en las ejecuciones de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN), grafo de red neuronal con modulación por ruido en capas de normalización |
| Parametros totales | 215.419.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 2 pasos temporales de 6 h; rollout autorregresivo configurable) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Functional Generative Network (FGN): una red de grafos neuronales que opera sobre una rejilla esférica de 0,25° de latitud/longitud. La innovación clave es el mecanismo de generación estocástica: en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión iterativo, el modelo extrae un vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de todas las capas de normalización. Esto permite que una sola extracción produzca una predicción autoconsistente, y un ensemble se genera simplemente repitiendo la condición inicial a lo largo de la dimensión de batch con diferentes ruidos.

La arquitectura es idéntica a la de WeatherNext2; las dos variantes difieren únicamente en sus ejecuciones de entrenamiento y en que WeatherNext 2 predice adicionalmente vientos a 100 m. El modelo se entrena con datos hasta un año de corte específico por revisión: la revisión `main` entrena hasta 2024 (operacional para la temporada 2025), la revisión `<2024` hasta 2023 (reproduce los resultados del paper de 2024) y la revisión `<2023` hasta 2022 (reproduce los resultados de 2023). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset en la información proporcionada. El paper asociado es arXiv:2506.10772.

## Capacidades

- Predicción meteorológica global a 6 horas por paso en rejilla de 0,25° (721×1440 puntos).
- Predicción de 13 niveles de presión para temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y 17 diagnósticos de ciclones tropicales: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación nativa de ensembles: cada miembro recibe un vector de ruido independiente de 32 dimensiones; el ensemble es la dimensión de batch.
- Rollout autorregresivo mediante `generate()` con número de pasos configurable (p. ej., 20 pasos = 5 días).
- Soporte de múltiples condiciones iniciales y múltiples miembros por condición.
- No soporta tool calling, function calling ni agentes multi-step (no es un modelo de lenguaje).
- Capacidades multilingües no aplicables (modelo numérico).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción operativa de trayectoria e intensidad de ciclones tropicales: el modelo genera diagnósticos de existencia, velocidad del viento, radios de vientos y presión central directamente en cada pasada forward, lo que permite alimentar sistemas de alerta temprana con ensembles probabilísticos sin coste computacional adicional por miembro.
- Generación de ensembles probabilísticos para evaluación de riesgo: al ser el ensemble la dimensión de batch, se pueden generar 8 o más miembros con una sola llamada, adecuado para sistemas de gestión de emergencias que necesitan distribuciones de probabilidad de impacto.
- Investigación climática y evaluación de modelos: las revisiones con diferentes años de corte (`<2024`, `<2023`) permiten evaluar el modelo en años no vistos durante el entrenamiento, facilitando estudios de validación out-of-sample.
- Predicción a medio plazo (hasta 5 días con 20 pasos): el rollout autorregresivo con `generate()` permite producir secuencias temporales de campos atmosféricos para análisis sinóptico y verificación contra análisis HRES.
- Benchmarking de modelos meteorológicos de IA: al ser la arquitectura idéntica a WeatherNext2, permite aislar el efecto del entrenamiento especializado en ciclones frente al modelo generalista en tareas de predicción de ciclones tropicales.
- Integración en pipelines de investigación con Transformers: el modelo se integra en el ecosistema Hugging Face Transformers (rama en desarrollo), lo que facilita su uso en flujos de trabajo existentes de investigación en ciencias atmosféricas.
- Generación de campos de precipitación y superficie para modelos hidrológicos: las predicciones de precipitación y campos de superficie a 0,25° pueden alimentar modelos de inundaciones y recursos hídricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 215,4 millones de parámetros en safetensors (aproximadamente 862 MB en fp32, 431 MB en fp16/bf16). El repo completo ocupa 4,0 GB, lo que incluye pesos y posiblemente otros artefactos. La VRAM real necesaria depende del tamaño del batch (número de miembros del ensemble y condiciones iniciales) y de la resolución de la rejilla (721×1440 puntos por campo).
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia en fp16 con batches moderados. Para ensembles grandes o rollouts largos, se recomienda A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso RTX 4070 Ti (12 GB) para batches pequeños y fp16.
- Opciones de despliegue: Transformers (rama `add-weathernext2` de kashif/transformers hasta que se fusione el PR #47874), con soporte de `device_map="auto"` y `torch.no_grad()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Rejilla | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones (model3) | 215,4 M | 0,25°, 6 h/paso, 13 niveles | Ciclones tropicales (17 diagnósticos) | cc-by-4.0 | Hugging Face (Transformers, rama en desarrollo) |
| WeatherNext2 | no disponible | 0,25°, 6 h/paso, 13 niveles | Predicción general + vientos a 100 m | no disponible | Hugging Face (weathernext-community) |
| GraphCast (DeepMind) | no disponible | 0,25°, 6 h/paso | Predicción global determinista | no disponible | GitHub (google-deepmind/graphcast) |
| Pangu-Weather (Huawei) | no disponible | 0,25°, 6 h/paso | Predicción global determinista | no disponible | GitHub |

La comparativa se limita a nivel cualitativo porque no se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada. WeatherNext Cyclones se distingue por su enfoque generativo nativo (FGN) y por integrar diagnósticos de ciclones directamente en la salida del modelo, frente a los enfoques deterministas de GraphCast y Pangu-Weather.

## Limitaciones y advertencias

- El modelo produce diagnósticos de ciclones en rejilla, no trayectorias (tracks). La extracción de trayectorias sigue siendo un paso separado en el repositorio original.
- El soporte en Transformers no está en una versión publicada; requiere instalar una rama específica de GitHub hasta que se fusione el PR #47874.
- Las revisiones tienen años de corte distintos; usar la revisión incorrecta puede invalidar la evaluación out-of-sample.
- El ruido es muestreado por el procesador, no por el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara de atención sobre los miembros del ensemble produce errores.
- `seconds_since_epoch` debe ser el tiempo válido del primer pronóstico, no el último frame de condicionamiento.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación (en el sentido de predicciones no físicas) ni limitaciones de contexto o idioma en la información proporcionada.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales para uso operacional o en producción.
- El modelo está entrenado con datos hasta 2024 (revisión `main`); su rendimiento en condiciones climáticas fuera de la distribución de entrenamiento no está documentado en la información disponible.
- No se proporcionan métricas de calibración del ensemble ni de fiabilidad probabilística.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext-cyclones-model3
- Paper: https://arxiv.org/abs/2506.10772
- Repositorio oficial de DeepMind: https://github.com/google-deepmind/weathernext
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación del modelo en Transformers: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
- PR de Transformers: https://github.com/huggingface/transformers/pull/47874
- WeatherNext2 en Hugging Face: https://huggingface.co/weathernext-community/weathernext2
