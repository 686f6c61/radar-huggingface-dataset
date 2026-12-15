# paradoxailab/pwm-w-weather-v0.4-cpcb

## Resumen

PWM-W Weather v0.4 (variante CPCB) es un modelo de predicción meteorológica espacio-temporal desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 23 de 56 publicados. Su tarea es predecir las próximas 24 horas de temperatura, humedad y viento a partir de datos meteorológicos de estaciones terrestres.

El modelo se ha entrenado con datos de meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones) y cuenta con 2.385.504 parámetros, un tamaño muy reducido que permite su despliegue en entornos con recursos limitados. Según el autor, el modelo puro supera a los modelos IFS 0.25, IFS 9 km y GFS en las tres variables evaluadas, aunque pierde frente a Chronos-2 entre un 6,0 % y un 8,3 %.

Esta versión v0.4 incorpora una corrección híbrida aprendida y una regla de "emitido antes del inicio", además de un híbrido METAR que, según el registro, supera a ECMWF AIFS en un 4,4 % en temperatura. Es relevante porque propone un enfoque de predicción meteorológica de muy bajo coste computacional y código abierto (Apache-2.0), con pesos y registros de resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el código de arquitectura está en el repositorio de GitHub del autor) |
| Parametros totales | 2.385.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (predicción de horizonte fijo de 24 horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, 9.755.643 bytes, SHA-256 `3c05a7538662e4af7dd89400d2e8750420a35e041ab80d50f1c14f5dc2ac95f0`) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna; indica que el código de arquitectura de esta versión se encuentra en el repositorio de GitHub del autor (rama `delhi-v0.4`) y que la configuración de entrenamiento está almacenada dentro del propio archivo de pesos (`ck['cfg']`). El modelo pertenece a la familia PWM-W (Paradox World Model, variante Weather) y está orientado a forecasting espacio-temporal de series meteorológicas.

El entrenamiento se realizó el 7 de noviembre de 2026 en un entorno de Kaggle (`pwm-weather-v04-gpu`) y el modelo se publicó el 17 de noviembre de 2026. Los datos de entrenamiento son meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones); los datos en bruto no se incluyen en el repositorio, pero sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio de GitHub. Esta versión incorpora una corrección híbrida aprendida y una regla de "emitido antes del inicio". No se indica si hubo RLHF, DPO u otras técnicas de ajuste.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento a partir de datos de estaciones meteorológicas.
- Forecasting espacio-temporal sobre una red de 25 estaciones (CPCB/DPCC de Delhi).
- Funcionamiento como modelo puro o como componente de un esquema híbrido que combina su salida con predicciones de modelos externos (los modelos externos no se incluyen en el repositorio).
- Evaluación frente a referencias meteorológicas (IFS 0.25, IFS 9 km, GFS, Chronos-2, ECMWF AIFS).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción meteorológica local a corto plazo: el modelo genera las próximas 24 horas de temperatura, humedad y viento para las 25 estaciones de Delhi, lo que permite alimentar paneles de monitorización ambiental con un coste computacional mínimo (2,4 M de parámetros).
- Investigación en forecasting de series temporales: sirve como referencia reproducible y de código abierto para comparar métodos de predicción espacio-temporal frente a IFS, GFS o Chronos-2.
- Sistemas de alerta temprana de temperatura y humedad: al predecir 24 horas por adelantado, puede integrarse en pipelines que disparen avisos cuando se superen umbrales de temperatura o humedad en estaciones concretas.
- Validación de modelos híbridos: el modelo está diseñado para combinarse con predicciones de modelos externos (por ejemplo, METAR o AIFS), de modo que puede usarse como componente de un ensemble o de un esquema de corrección.
- Prototipado en entornos con recursos limitados: con menos de 10 MB de pesos, se puede cargar y ejecutar en CPU para experimentos rápidos o en cuadernos de Kaggle sin GPU dedicada.
- Benchmarking de modelos meteorológicos: los resultados registrados en el archivo (`ck['results']`) permiten reproducir y auditar comparaciones frente a IFS, GFS, Chronos-2 y AIFS en el mismo conjunto de estaciones.
- Educación y divulgación: al publicar pesos, configuración y registros de resultados, es útil como ejemplo didáctico de un pipeline completo de forecasting espacio-temporal de bajo coste.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles en la model card son cualitativos:

| Comparación | Resultado registrado |
|---|---|
| Frente a IFS 0.25, IFS 9 km y GFS | El modelo puro supera a los tres en las tres variables (temperatura, humedad y viento) |
| Frente a Chronos-2 | El modelo pierde por un 6,0–8,3 % |
| Híbrido METAR frente a ECMWF AIFS | Mejora del 4,4 % en temperatura |

No se han publicado valores numéricos de métricas (MAE, RMSE, etc.) en la información disponible; los resultados completos se almacenan en el archivo de pesos (`ck['results']`) y en el registro del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2.385.504 parámetros y un archivo de 9,76 MB, el modelo cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU (incluidas integradas) es suficiente. El entrenamiento se realizó en una GPU de Kaggle.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`) y `huggingface_hub.hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PWM-W Weather v0.4 (CPCB) | Forecasting espacio-temporal | 2.385.504 | 24 h | Supera a IFS 0.25, IFS 9 km y GFS; pierde 6,0–8,3 % frente a Chronos-2 | Apache-2.0 | Pesos en Hugging Face |
| Chronos-2 | Forecasting de series temporales | No disponible | No disponible | Supera al modelo en 6,0–8,3 % | No disponible | No disponible en la información |
| IFS 0.25 / IFS 9 km | Modelo numérico meteorológico | No aplica | No disponible | Inferior al modelo en las tres variables | No disponible | No disponible en la información |
| GFS | Modelo numérico meteorológico | No aplica | No disponible | Inferior al modelo en las tres variables | No disponible | No disponible en la información |
| ECMWF AIFS | Modelo meteorológico con IA | No disponible | No disponible | El híbrido METAR del modelo lo supera un 4,4 % en temperatura | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena solo con 25 estaciones de Delhi, por lo que su generalización fuera de esa región no está documentada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones pueden ser inexactas fuera de la distribución de entrenamiento; el autor reporta que pierde frente a Chronos-2 entre un 6,0 % y un 8,3 %.
- Limitaciones de contexto o idioma: el horizonte está fijado en 24 horas y no hay información sobre idiomas (es un modelo numérico).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; los datos de entrenamiento no se incluyen y sus términos se documentan en `DATA_SOURCES.md`.
- Caveats para producción: los resultados del híbrido METAR dependen de modelos externos que no se incluyen en el repositorio; el modelo se carga con `weights_only=False`, lo que requiere confiar en el archivo; el número de descargas y likes es 0 en el momento de la consulta; el identificador del repositorio en la model card (`PARADOXAIlabs/...`) difiere del ID de Hugging Face (`paradoxailab/...`).

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.4-cpcb
- Repositorio GitHub (rama delhi-v0.4): https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.4/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#22): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.3-wmo
- Modelo siguiente (#24): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.4-wmo
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
