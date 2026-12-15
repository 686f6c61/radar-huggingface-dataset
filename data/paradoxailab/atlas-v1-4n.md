# paradoxailab/atlas-v1.4n

## Resumen

Atlas v1.4n es un modelo de forecasting de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar, Anupam Singh) dentro de la serie Paradox World Model, concretamente el modelo número 44 de 56 publicados (serie 01–59). Su tarea es predecir las siguientes 24 horas de concentración de PM2.5 en estaciones de monitorización, entrenado con datos de estaciones CPCB de toda la India (14 redes, 263 estaciones) procedentes del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)".

El modelo tiene 967.632 parámetros y se distribuye como un checkpoint de PyTorch de 3,9 MB. La model card indica explícitamente que su estado es "not adopted": la validación arrojó 9.106 frente a 9.104 de la versión anterior, por lo que no se adoptó como versión operativa. Se trata, por tanto, de un experimento de arquitectura con resultado negativo ("architecture test (negative)"), no de un modelo listo para producción.

Es relevante como registro abierto y reproducible de un proceso de desarrollo científico: la model card documenta el resultado fallido, los hashes de los ficheros y los logs de entrenamiento, y el código de arquitectura y las reglas de evaluación están publicados en GitHub bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (prueba de arquitectura; código en el repositorio de GitHub) |
| Parametros totales | 967.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de predicción de 24 horas sobre series temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 3.905.333 bytes, SHA-256 `c523d31b68b7b1c29e53fcd2a9a1c98cca8fd0d0acc3212378d7191eaa8783b9`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica únicamente que esta versión constituye una "architecture test (negative)" y que el código de arquitectura correspondiente está en el repositorio de GitHub `paradoxailab/paradox-world-model`, con la configuración de entrenamiento almacenada en el propio checkpoint bajo la clave `ck['cfg']`. El modelo se entrenó el 15 de noviembre de 2026 en Kaggle (run `atlas-v14n-s400`) y se publicó el 17 de noviembre de 2026.

Los datos de entrenamiento son las estaciones CPCB de toda la India (14 redes, 263 estaciones) del dataset de Kaggle "Time Series Air Quality Data of India (2010-2023)". Los datos no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`. No se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF o DPO (no aplica a un modelo de forecasting). El resultado registrado en validación es 9.106 frente a 9.104 de la versión previa, lo que motivó que no se adoptara.

## Capacidades

- Predicción de las siguientes 24 horas de PM2.5 en estaciones de monitorización de calidad del aire.
- Forecasting de series temporales espaciotemporales (etiqueta `spatiotemporal`) con enfoque en estaciones vecinas ("neighbours only").
- Integración en pipelines de PyTorch mediante `torch.load` y `huggingface_hub.hf_hub_download`.
- Acceso a metadatos, resultados registrados y logs de entrenamiento embebidos en el checkpoint (`ck['meta']`, `ck['results']`, `ck['cfg']`).
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: es un modelo numérico de series temporales.

## Casos de uso

- Monitorización de calidad del aire en la India: el modelo predice las próximas 24 horas de PM2.5 por estación, útil para sistemas de alerta temprana en redes CPCB. Adecuado por su entrenamiento específico sobre 263 estaciones de 14 redes, aunque su estado "not adopted" lo desaconseja para producción directa.
- Investigación reproducible en forecasting espaciotemporal: el checkpoint incluye configuración, resultados y logs, lo que permite reproducir y auditar el experimento de arquitectura fallido como referencia metodológica.
- Comparación de arquitecturas: al ser una prueba negativa documentada (9.106 vs 9.104), sirve como baseline para evaluar variantes de arquitectura en el mismo dataset y protocolo.
- Desarrollo de sistemas de interpolación entre estaciones: el enfoque "neighbours only" puede emplearse para estimar PM2.5 en estaciones con datos incompletos a partir de vecinas.
- Docencia y formación en ML aplicado: ejemplo real de registro científico abierto con resultados negativos, hashes y trazabilidad completa.
- Integración en cuadernos de Kaggle: el modelo se entrenó en Kaggle y su carga está documentada para ese entorno, lo que facilita su uso en experimentos sobre el dataset original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación (Atlas v1.4n) | 9.106 |
| Validación (versión previa) | 9.104 |
| Estado | no adoptado (architecture test negativo) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,9 MB y el modelo tiene 967.632 parámetros, por lo que cabe holgadamente en CPU.
- GPU recomendadas: no se requieren GPU; cualquier CPU moderna es suficiente. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas v1.4n | 967.632 | no disponible (predicción 24 h) | validación 9.106 (no adoptado) | Apache-2.0 | Hugging Face |
| Atlas-Delhi I1 (#46) | no disponible | no disponible | comparación operativa (referencia de la serie) | Apache-2.0 | Hugging Face (PARADOXAIlabs/atlas-delhi-i1) |
| Atlas-P (#48, decoder físico) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (PARADOXAIlabs/atlas-p) |

No se dispone de datos de modelos externos comparables en la información proporcionada; la comparativa se limita a versiones adyacentes de la misma serie.

## Limitaciones y advertencias

- Estado "not adopted": el modelo no superó a la versión previa en validación (9.106 frente a 9.104), por lo que no debe usarse como versión operativa.
- Es un experimento de arquitectura con resultado negativo; su valor es metodológico y de registro, no de rendimiento.
- Entrenado exclusivamente con estaciones CPCB de la India (2010-2023); no se garantiza generalización a otras regiones, contaminantes o periodos.
- Enfoque "neighbours only": depende de estaciones vecinas, lo que puede limitar su uso en zonas con red dispersa.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el estado no adoptado desaconseja su despliegue en producción.
- No se incluyen los datos de entrenamiento en el repositorio; hay que consultar `DATA_SOURCES.md` para los términos de las fuentes.
- No hay información sobre sesgos, alucinación (no aplica a forecasting numérico) ni métricas de calibración más allá del valor de validación registrado.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-v1.4n
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión previa (#46): https://huggingface.co/PARADOXAIlabs/atlas-delhi-i1
- Versión siguiente (#48): https://huggingface.co/PARADOXAIlabs/atlas-p
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
