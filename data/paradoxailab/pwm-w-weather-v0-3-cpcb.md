# paradoxailab/pwm-w-weather-v0.3-cpcb

## Resumen

PWM-W Weather v0.3 (league run) es un modelo de predicción meteorológica espacio-temporal desarrollado por ParadoxAI Lab, presentado como el modelo número 21 de la serie Paradox World Model (56 modelos publicados sobre una numeración que llega hasta el 59). Su tarea concreta es predecir las próximas 24 horas de temperatura, humedad y viento en estaciones meteorológicas, entrenado sobre datos de estaciones de CPCB/DPCC en Delhi (25 estaciones).

Se trata de un modelo muy pequeño, con 932.348 parámetros, empaquetado en un único checkpoint PyTorch de 3,87 MB. La propuesta del autor es un "world model" de estaciones (station-only) que se compara contra modelos globales de predicción meteorológica con IA en una "weather league", cuyos resultados se remiten a un paper externo (sección v0.3 de paper-weather). Es relevante por su enfoque de forecasting local de alta resolución sobre series de estaciones, aunque la información pública disponible es mínima y no incluye resultados numéricos.

La versión cambia de dominio respecto a la anterior: pasa de calidad del aire a meteorología, manteniendo el enfoque de modelado de estaciones individuales frente a modelos globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (world model espacio-temporal; código en repositorio GitHub del autor) |
| Parametros totales | 932.348 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint `.pt` (state dict con metadatos, configuración y resultados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: indica que el código de arquitectura de esta versión está en el repositorio de GitHub del proyecto y que la configuración de entrenamiento está almacenada dentro del propio checkpoint (clave `ck['cfg']`). El modelo pertenece a la familia PWM-W (Paradox World Model - Weather), orientada a forecasting espacio-temporal de estaciones meteorológicas, y se describe como un "station-only world model" frente a los modelos globales de predicción meteorológica.

El entrenamiento se realizó el 7 de noviembre de 2026 en un entorno de Kaggle denominado `pwm-weather-league-gpu`, y el modelo se publicó el 17 de noviembre de 2026. Los datos son meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones). No se especifican el número de tokens, la composición del dataset, ni si hubo técnicas de ajuste como RLHF o DPO (poco habituales en modelos de series temporales). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos figuran en `DATA_SOURCES.md` del repositorio GitHub.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento en estaciones meteorológicas.
- Modelado espacio-temporal de series temporales sobre una red de 25 estaciones (Delhi, datos CPCB/DPCC).
- Forecasting a nivel de estación, planteado como alternativa a modelos globales de predicción meteorológica con IA.
- Metadatos y resultados embebidos en el checkpoint: el archivo contiene `meta`, `weights`, `results` y `cfg`, lo que facilita la trazabilidad de la ejecución.
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo: es un modelo numérico de series temporales.
- No se documentan modos especiales (thinking, visión, audio) ni soporte de function calling.

## Casos de uso

- Predicción meteorológica local a 24 horas en Delhi: el modelo genera las próximas 24 horas de temperatura, humedad y viento para las 25 estaciones CPCB/DPCC, útil para sistemas de alerta temprana a escala de ciudad con un coste computacional mínimo (menos de 1 millón de parámetros).
- Integración en cuadros de mando de calidad del aire: al predecir temperatura, humedad y viento en estaciones que también miden contaminantes, puede alimentar modelos o paneles de dispersión de contaminantes en Delhi.
- Prototipado e investigación en world models espacio-temporales: el checkpoint incluye configuración y resultados, y el código está en GitHub, lo que lo hace adecuado para reproducir experimentos y comparar enfoques station-only frente a modelos globales.
- Despliegue en entornos con recursos muy limitados: con 932.348 parámetros y un archivo de 3,87 MB, puede ejecutarse en CPU o en GPUs de gama baja para inferencia por lotes de series de estaciones.
- Benchmarking académico de predicción meteorológica con IA: el autor lo enmarca en una "weather league" contra modelos globales, por lo que sirve como línea base ligera en comparativas de forecasting.
- Educación y demostración de carga de checkpoints PyTorch: el flujo de carga documentado (`hf_hub_download` + `torch.load` con `weights_only=False`) permite inspeccionar metadatos y resultados registrados de una ejecución completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite los resultados de la "weather league" contra modelos globales de predicción meteorológica con IA a un paper externo (sección v0.3 de paper-weather) que no se incluye en la información proporcionada. El checkpoint contiene una clave `results` con los resultados registrados y los logs de la ejecución, pero sus valores no están disponibles en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 932.348 parámetros el checkpoint ocupa 3,87 MB, por lo que cabe holgadamente en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y el entrenamiento se realizó en una GPU de Kaggle (`pwm-weather-league-gpu`).
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre el archivo `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Weather v0.3 (league run) | 932.348 | no disponible | Forecasting 24 h de temperatura, humedad y viento en 25 estaciones de Delhi | Apache-2.0 | Hugging Face (checkpoint `.pt`) + GitHub |
| PWM-W Delhi v0.2 (#20 de la serie) | no disponible | no disponible | Calidad del aire (versión anterior de la serie) | no disponible | Hugging Face |
| PWM-W Weather v0.3 (league run, #22) | no disponible | no disponible | Meteorología (variante league run) | no disponible | Hugging Face |
| Modelos globales de predicción meteorológica con IA | no disponible | no disponible | Predicción meteorológica global | no disponible | Comparados en el paper del autor (no incluidos en la información) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito geográfico restringido: entrenado únicamente con datos de 25 estaciones CPCB/DPCC de Delhi; no hay evidencia de generalización a otras regiones.
- Variables limitadas: solo temperatura, humedad y viento; no cubre precipitación, presión u otras variables meteorológicas.
- Horizonte fijo de 24 horas: no se documenta soporte para horizontes más largos ni para resolución sub-horaria.
- Resultados no verificables en la información disponible: los benchmarks se remiten a un paper externo y a la clave `results` del checkpoint, sin cifras públicas en la model card.
- Documentación escasa: no se detalla la arquitectura, los datos de entrenamiento ni el proceso de validación; el código y la configuración deben consultarse en el repositorio GitHub.
- Riesgo de sobreajuste local: al ser un modelo muy pequeño (932.348 parámetros) entrenado en un único emplazamiento, es previsible una capacidad de generalización limitada.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, los datos de entrenamiento no se distribuyen y sus condiciones figuran en `DATA_SOURCES.md`, por lo que conviene revisarlas antes de un uso en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y sin validación independiente conocida.
- El código de carga documentado usa `weights_only=False` en `torch.load`, lo que implica ejecutar código arbitrario potencialmente contenido en el checkpoint; debe cargarse solo desde fuentes confiables.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.3-cpcb
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama delhi-v0.3 (reglas, predicciones y resultados): https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.3/README.md
- Índice de la serie de modelos: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes y términos de los datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación (CITATION.cff): https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#20 PWM-W Delhi v0.2): https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.2
- Modelo siguiente (#22 PWM-W Weather v0.3, league run): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.3-wmo
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
