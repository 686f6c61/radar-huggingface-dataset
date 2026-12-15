# paradoxailab/atlas-w-v1-pretrain

## Resumen

Atlas-W v1 (pre-training) es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 44 de la serie y el 41 de 56 publicados. Su tarea es predecir las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire en India.

Se trata de un modelo extremadamente pequeño, con 14.043 parámetros, entrenado sobre datos de estaciones CPCB de toda India (14 redes, 263 estaciones, según la model card; 13 redes según la fuente de datos citada, procedente del conjunto de Kaggle "Time Series Air Quality Data of India (2010-2023)"). El resultado registrado en validación agrupada es de 8,83-8,86, aunque la model card no especifica la métrica exacta asociada a ese valor.

El modelo se publica en fase de pre-entrenamiento, con pesos en formato PyTorch (.pt) y licencia Apache-2.0. Su relevancia es limitada fuera de su dominio específico: es un artefacto de investigación de un proyecto de modelado del mundo, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espaciotemporal; código en repositorio GitHub del autor) |
| Parametros totales | 14.043 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de predicción de 24 horas hacia adelante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, 86.701 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica que el código de arquitectura de esta versión está en el repositorio de GitHub del proyecto (paradoxailab/paradox-world-model) y que la configuración de entrenamiento se almacena en el propio fichero de pesos bajo la clave `cfg`. La tarea es de forecasting espaciotemporal: predicción de las próximas 24 horas de PM2.5 en estaciones de monitorización.

Los datos de entrenamiento provienen de estaciones CPCB de toda India, con 14 redes y 263 estaciones según la model card (13 redes según la referencia al conjunto de Kaggle de calidad del aire de India 2010-2023). El entrenamiento se realizó el 13 de noviembre de 2026 en la ejecución "Kaggle atlasw-v13-s320". La model card indica que esta versión se entrenó "a la manera v1.3" y que su estado es "stage" (pre-entrenamiento). No se especifica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, algo que en cualquier caso no aplica a un modelo de forecasting numérico.

## Capacidades

- Predicción de las próximas 24 horas de concentración de PM2.5 en estaciones de calidad del aire.
- Modelado espaciotemporal sobre redes de estaciones (263 estaciones, 14 redes).
- Salida numérica de series temporales; no genera texto ni mantiene conversaciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingües ni de visión, audio o modo de razonamiento.
- El checkpoint incluye metadatos (`meta`), pesos (`weights`), resultados registrados (`results`) y configuración (`cfg`) accesibles al cargarlo con `torch.load`.

## Casos de uso

- Predicción operativa de calidad del aire en India: el modelo estima el PM2.5 de las próximas 24 horas en estaciones CPCB, útil para sistemas de alerta temprana de contaminación.
- Investigación en modelado espaciotemporal: sirve como punto de partida (pre-entrenamiento) para experimentos de forecasting sobre redes de sensores ambientales.
- Evaluación comparativa de arquitecturas: al ser un modelo de 14.043 parámetros y con resultados registrados, permite comparar enfoques de forecasting en un caso real de datos de India.
- Integración en pipelines de datos ambientales: los pesos en PyTorch se cargan con `torch.load` y pueden insertarse en scripts de predicción por lotes sobre series históricas de estaciones.
- Docencia y prototipado: su tamaño mínimo (86 KB) permite ejecutarlo en CPU sin requisitos de hardware, adecuado para demostrar conceptos de forecasting espaciotemporal.
- Reproducibilidad de la serie Paradox World Model: el checkpoint guarda configuración, resultados y registros de ejecución, lo que facilita reproducir y auditar el experimento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación agrupada (pooled validation) | 8,83-8,86 |

La model card registra el resultado como "pooled validation 8.83-8.86" sin especificar la métrica (por ejemplo, RMSE o MAE). No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo (14.043 parámetros, fichero de 86.701 bytes) cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia mínima en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de forecasting de PM2.5 ni de series temporales espaciotemporales con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo está en fase de pre-entrenamiento ("stage"); no se garantiza su calidad para uso en producción.
- La métrica del resultado registrado (8,83-8,86) no está identificada, lo que impide interpretar su rendimiento real.
- Dominio muy restringido: solo predice PM2.5 a 24 horas en estaciones de India; no es extrapolable a otros contaminantes, regiones o horizontes temporales.
- Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están en DATA_SOURCES.md del proyecto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es lingüístico; el riesgo principal es la posible degradación de predicciones fuera de la distribución de las estaciones CPCB.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no ofrece garantías de precisión para decisiones sanitarias o regulatorias.
- Existe una discrepancia en la model card entre "14 redes" y "13 redes" para los datos de entrenamiento, lo que conviene verificar en el repositorio.
- El identificador del autor aparece como "paradoxailab" en la URL de Hugging Face y como "PARADOXAIlabs" en el ejemplo de carga; puede afectar a la reproducibilidad del código.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w-v1-pretrain
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro del modelo Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#43 Atlas-W v0): https://huggingface.co/PARADOXAIlabs/atlas-w-v0
- Modelo siguiente (#45 Atlas-W v1 Delhi): https://huggingface.co/PARADOXAIlabs/atlas-w-v1-delhi
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
