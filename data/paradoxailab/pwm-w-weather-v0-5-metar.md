# paradoxailab/pwm-w-weather-v0.5-metar

## Resumen

PWM-W Weather v0.5 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar, Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 25 de los 56 publicados en la serie. Su tarea es predecir las próximas 24 horas de temperatura, humedad y viento a partir de informes METAR procedentes de seis aeropuertos de la India, incluido el de Delhi Palam.

Se trata de un modelo pequeño, de 932.348 parámetros, entrenado el 7 de noviembre de 2026 en un cuaderno de Kaggle y publicado el 17 de noviembre de 2026. La versión 0.5 amplía la versión anterior incorporando más predictores de un modelo global para la corrección: nubosidad, radiación, punto de rocío, presión y dirección del viento.

Su relevancia es limitada pero concreta: es un ejemplo de modelo de corrección estadística de predicciones meteorológicas de bajo coste computacional, distribuido con licencia Apache-2.0 y pesos en formato PyTorch. El repositorio de Hugging Face no contiene la model card completa ni los datos de entrenamiento; la documentación detallada reside en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el código de arquitectura está en el repositorio de GitHub; la configuración de entrenamiento se guarda en la clave `cfg` del checkpoint) |
| Parametros totales | 932.348 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de series temporales; ventana de predicción de 24 horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict; 3.945.293 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que es un modelo PyTorch de 932.348 parámetros con pipeline de `time-series-forecasting`, y que su configuración de entrenamiento se almacena en la clave `cfg` del checkpoint. El código de arquitectura está publicado en el repositorio de GitHub `paradoxailab/paradox-world-model`, en la rama `delhi-v0.5`.

Los datos de entrenamiento son informes METAR de seis aeropuertos de la India, incluido Delhi Palam. El modelo se entrenó el 7 de noviembre de 2026 en un cuaderno de Kaggle identificado como `pwm-weather-v05-metar`. La innovación de esta versión respecto a la 0.4 es el uso de más predictores de un modelo global para la corrección: nubosidad, radiación, punto de rocío, presión y dirección del viento. No se especifica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en este tipo de modelos). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`.

## Capacidades

- Predicción de las próximas 24 horas de temperatura, humedad y viento.
- Corrección de predicciones mediante predictores de un modelo global (nubosidad, radiación, punto de rocío, presión, dirección del viento).
- Modelado espacio-temporal aplicado a datos meteorológicos de aeropuertos de la India.
- Inferencia sobre series temporales en formato PyTorch; el checkpoint incluye metadatos (`meta`), pesos (`weights`), resultados (`results`) y configuración (`cfg`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción meteorológica aeroportuaria a corto plazo: el modelo puede generar las próximas 24 horas de temperatura, humedad y viento a partir de informes METAR de aeropuertos indios, útil para planificación operativa de vuelos y aviación general.
- Corrección de salidas de modelos meteorológicos globales: al incorporar predictores como nubosidad, radiación, punto de rocío y presión, puede usarse como capa de post-procesado estadístico sobre predicciones de un modelo global en una estación concreta.
- Monitorización operativa de aeródromos: integrar el modelo en un pipeline que consuma METAR en tiempo real y emita predicciones horarias para decisiones de handling, visibilidad y viento en pista.
- Investigación en modelos de mundo y forecasting espacio-temporal: con 932.348 parámetros y licencia Apache-2.0, es adecuado como banco de pruebas de bajo coste para experimentos de corrección estadística y comparación de arquitecturas.
- Prototipado de sistemas de alerta temprana: combinado con umbrales sobre temperatura, humedad o viento, puede alimentar alertas locales en entornos aeroportuarios o agrícolas cercanos a los aeropuertos cubiertos.
- Docencia y formación en series temporales: su tamaño reducido y su formato de checkpoint autocontenido (metadatos, pesos, resultados y configuración) lo hacen útil para enseñar flujos de entrenamiento y evaluación en PyTorch.
- Evaluación reproducible de modelos de corrección: el checkpoint incluye los resultados registrados y los logs de la ejecución, lo que facilita reproducir y comparar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la rama `delhi-v0.5` del repositorio de GitHub para consultar los resultados registrados, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos en precisión completa (932.348 parámetros en float32 equivalen a unos 3,7 MB), más el overhead de PyTorch.
- GPU recomendadas: no se requiere GPU; el modelo cabe y funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (corrección meteorológica espacio-temporal sobre METAR). Como referencia interna de la propia serie, la versión anterior es PWM-W Weather v0.4 (basada en datos WMO) y la siguiente es PWM-W Weather v0.6 (basada en datos CPCB); ambas comparten familia y licencia Apache-2.0.

## Limitaciones y advertencias

- Cobertura geográfica restringida: entrenado con METAR de seis aeropuertos de la India, incluido Delhi Palam; no hay garantía de generalización a otras regiones.
- Horizonte limitado: la predicción se limita a las próximas 24 horas de temperatura, humedad y viento.
- Documentación incompleta en Hugging Face: la model card no incluye arquitectura, métricas ni detalles de entrenamiento; parte de la información está solo en el repositorio de GitHub.
- Datos de entrenamiento no incluidos: las fuentes y términos están en `DATA_SOURCES.md`, pero no se distribuyen los datos, lo que dificulta la reproducción completa.
- Riesgo de alucinación no aplica en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de predicciones sesgadas o poco fiables fuera de la distribución de entrenamiento.
- Sin información sobre sesgos conocidos ni sobre evaluación independiente.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia; no se documentan restricciones adicionales.
- Estado del modelo: la model card indica "see branch" para el estado, sin más detalle; conviene revisar la rama `delhi-v0.5` antes de usarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.5-metar
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama delhi-v0.5 (resultados y reglas): https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.5/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (#24 PWM-W Weather v0.4): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.4-wmo
- Versión siguiente (#26 PWM-W Weather v0.6): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.6-cpcb
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
