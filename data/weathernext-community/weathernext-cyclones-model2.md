# weathernext-community/weathernext-cyclones-model2

## Resumen

WeatherNext Cyclones (model2) es la variante especializada en ciclones tropicales de WeatherNext 2, el sistema de predicción meteorológica desarrollado por Google DeepMind. El modelo es una red neuronal generativa funcional (Functional Generative Network, FGN) que predice el estado de la atmósfera en una rejilla de 0,25° de latitud/longitud, con un paso temporal de 6 horas por cada forward pass. Cubre 13 niveles de presión para temperatura, geopotencial, viento y humedad, además de campos de superficie, precipitación y 17 diagnósticos específicos de ciclones tropicales.

La relevancia del modelo radica en que fue el sistema que operó en vivo durante la temporada de huracanes del Atlántico de 2025 (conocido públicamente como FNV3, y GDMI en la versión postprocesada del NHC). Con 215,4 millones de parámetros, es un modelo compacto que emplea una arquitectura de red neuronal de grafos (graph neural network) sobre rejilla esférica, idéntica a la de WeatherNext2, diferenciándose únicamente en el entrenamiento y en que no predice vientos a 100 m.

El modelo se distribuye bajo licencia CC-BY-4.0, con pesos en formato safetensors e integración nativa en Transformers (versión 5.26.0 o superior) mediante las clases `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`. Su enfoque generativo basado en ruido modulante permite generar ensembles de forma eficiente, donde cada miembro del ensemble es simplemente una dimensión del batch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (Functional Generative Network, FGN) |
| Parámetros totales | 215.419.937 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo meteorológico; ventana de 2 pasos de 6 h como condición inicial) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeatherNext Cyclones es una Functional Generative Network (FGN). En lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de **todas** las capas de normalización. Una extracción produce un pronóstico autoconsistente, y un ensemble es simplemente varias extracciones, que aquí equivalen a la dimensión del batch. Esta innovación elimina la necesidad de un proceso iterativo de difusión y reduce el coste computacional de generar ensembles.

La arquitectura es idéntica a la de WeatherNext2 (red neuronal de grafos sobre rejilla esférica de 0,25°), diferenciándose únicamente en la ejecución de entrenamiento y en que WeatherNext 2 predice además vientos a 100 m. El modelo se entrena sobre análisis HRES del ECMWF y produce pronósticos autoregresivos: cada paso avanza 6 horas y el estado predicho se realimenta como condición para el siguiente paso. El repositorio incluye tres revisiones entrenadas con distintos cortes temporales: `main` (datos hasta 2024, operativo en la temporada 2025), `<2024` (datos hasta 2023, reproduce los resultados del paper para 2024) y `<2023` (datos hasta 2022, reproduce los resultados para 2023). No se dispone de información detallada sobre el número exacto de tokens de entrenamiento ni sobre si se empleó RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Predicción meteorológica global a 0,25° de resolución con paso temporal de 6 horas.
- Predicción de 13 niveles de presión para temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie y precipitación.
- Predicción de 17 diagnósticos de ciclones tropicales: existencia, velocidad del viento, radios de vientos de 34/50/64 nudos por cuadrante, radio de viento máximo y presión central.
- Generación de ensembles mediante ruido modulante: cada miembro recibe un vector de ruido independiente de 32 dimensiones.
- Rollout autoregresivo multi-paso mediante `generate()` (por ejemplo, 20 pasos = 5 días).
- Soporte de múltiples condiciones iniciales y ensembles multimodelo (cuatro checkpoints entrenados de forma independiente).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo puramente meteorológico.
- No dispone de capacidades multilingües ni de visión, audio o thinking mode.

## Casos de uso

- **Predicción operativa de trayectoria e intensidad de ciclones tropicales**: el modelo genera diagnósticos de existencia, presión central y radios de viento por cuadrante, que pueden alimentar sistemas de alerta temprana. Su resolución de 0,25° y su paso de 6 horas permiten actualizaciones frecuentes con coste computacional bajo (215 M de parámetros).
- **Generación de ensembles probabilísticos para gestión de riesgos**: con `generate(num_members=8)` se obtienen 8 pronósticos autoconsistentes en una sola pasada, lo que permite estimar la incertidumbre de trayectoria e intensidad para aseguradoras, gestores de emergencias y operadores de infraestructuras críticas.
- **Evaluación retrospectiva y validación científica**: las revisiones `<2024` y `<2023` permiten evaluar el modelo en años no vistos durante el entrenamiento, facilitando la comparación con modelos numéricos tradicionales (HRES, GFS) y la reproducibilidad de resultados publicados.
- **Rollout de pronóstico a medio plazo**: mediante `generate(num_steps=20)` se obtienen pronósticos a 5 días, útiles para planificación logística, aviación y operaciones marítimas que requieren horizontes de varios días con incertidumbre cuantificada.
- **Investigación en modelos generativos meteorológicos**: la arquitectura FGN con ruido modulante en capas de normalización es un objeto de estudio para investigadores que exploran alternativas a la difusión y a los ensembles tradicionales por perturbación de condiciones iniciales.
- **Integración en pipelines de investigación con Transformers**: al estar integrado en la librería Transformers (versión 5.26.0+), puede incorporarse en flujos de trabajo existentes de PyTorch y Accelerate, facilitando la experimentación académica y la comparación con otros modelos meteorológicos.
- **Análisis de impactos sectoriales**: los campos de precipitación y viento a 13 niveles pueden alimentar modelos de impacto en agricultura, energía eólica o gestión de embalses, aunque el modelo no está diseñado específicamente para downscaling local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 215,4 M de parámetros en precisión completa (fp32), el modelo ocupa aproximadamente 0,86 GB; en fp16/bf16, unos 0,43 GB. A ello hay que sumar el estado de la atmósfera (rejilla de 721×1440 con 13 niveles y múltiples variables), que puede requerir varios GB adicionales según el número de miembros del ensemble y los pasos de rollout.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en fp16. Para ensembles grandes o rollouts largos se recomiendan GPUs con 16-24 GB (RTX 4090, A10G, L4) o superiores (A100, H100) para mayor throughput.
- **Compatibilidad con GPU de consumo**: sí, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB), especialmente en fp16 y con batch_size=1.
- **Opciones de despliegue**: Transformers (5.26.0+) con PyTorch y Accelerate. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext Cyclones (model2) | 215,4 M | 0,25° | Paso de 6 h, rollout autoregresivo | CC-BY-4.0 | Hugging Face, Transformers |
| WeatherNext2 | No disponible | 0,25° | Paso de 6 h, rollout autoregresivo | No disponible | Hugging Face |
| GraphCast (DeepMind) | No disponible | 0,25° | Paso de 6 h, rollout autoregresivo | No disponible | No disponible en la información |
| Pangu-Weather (Huawei) | No disponible | 0,25° | Paso de 6 h, rollout autoregresivo | No disponible | No disponible en la información |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con análisis HRES, puede heredar sesgos del sistema de asimilación del ECMWF.
- **Riesgo de alucinación**: en el contexto meteorológico, el equivalente es la generación de pronósticos plausibles pero físicamente inconsistentes, especialmente en rollouts largos donde los errores se acumulan. No se han publicado métricas de calibración en la información disponible.
- **Limitaciones de contexto o idioma**: el modelo no procesa texto ni lenguaje; su "contexto" es la condición inicial de dos fotogramas HRES separados 6 horas. No soporta dominios distintos de la meteorología.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales sobre los datos de entrenamiento (HRES) que podrían afectar a la redistribución de derivados.
- **Caveats para producción**: los diagnósticos de ciclones son campos en rejilla, no trayectorias; la extracción de trayectorias requiere un paso adicional no incluido en el modelo. La versión operativa (FNV3/GDMI) puede diferir de los checkpoints públicos. El modelo requiere Transformers 5.26.0 o superior y una preparación cuidadosa de las condiciones iniciales (latitud ascendente, niveles de presión del checkpoint, campos estáticos incluidos).
- **Dependencia de datos HRES**: el modelo no es autónomo; necesita análisis HRES del ECMWF como condición inicial, lo que introduce dependencia de un proveedor externo y posibles costes de licencia de datos.

## Enlaces

- [Hugging Face: weathernext-community/weathernext-cyclones-model2](https://huggingface.co/weathernext-community/weathernext-cyclones-model2)
- [WeatherNext2 en Hugging Face](https://huggingface.co/weathernext-community/weathernext2)
- [Documentación del modelo en Transformers](https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2)
- [Demo oficial en GitHub](https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb)
- [Paper (arXiv:2506.10772)](https://arxiv.org/abs/2506.10772)
