# ubayram/RiskBERTurk

## Resumen

RiskBERTurk es un modelo de clasificación binaria de texto en turco, obtenido mediante fine-tuning del checkpoint `dbmdz/bert-base-turkish-uncased`. Lo publica el usuario `ubayram` en Hugging Face bajo licencia MIT. El modelo resuelve una tarea de clasificación de dos clases (etiquetas 0 y 1), presumiblemente orientada a evaluación de riesgo, aunque la model card no explicita la semántica exacta de cada clase.

Arquitectura BERT base (transformer encoder bidireccional) con 110.618.882 parámetros totales y pesos en formato safetensors. El repositorio ocupa 0,4 GB. Está entrenado exclusivamente para turco (`tr`) y deriva de un modelo base sin casing, lo que simplifica el preprocesado al no requerir distinción entre mayúsculas y minúsculas.

Su relevancia es acotada: se trata de un fine-tune de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni datos de benchmarks comparativos publicados. Resulta útil como punto de partida para tareas de clasificación binaria en turco, pero no como modelo generativo ni conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parametros totales | 110.618.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-uncased`, un BERT base entrenado para turco sin distinción de mayúsculas. Sobre ese checkpoint se aplica un fine-tuning de clasificación con una cabeza de dos clases. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables habitualmente en clasificación).

El único dato de entrenamiento aportado es que se reservó un 0,15 % de los datos para validación, con 857 ejemplos en ese conjunto. No se especifica el tamaño total del corpus ni el desglose de clases en entrenamiento. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa u otras), lo cual es esperable en un fine-tune de clasificación estándar.

## Capacidades

- Clasificación binaria de texto en turco (etiquetas 0 y 1), con salida de probabilidad por clase.
- Procesamiento de texto sin distinción de mayúsculas gracias al tokenizador uncased del modelo base.
- Aplicable a tareas de detección de riesgo, filtrado o etiquetado binario, según la semántica que el autor haya asignado a cada clase (no explicitada).
- No soporta generación de texto, razonamiento multi-paso ni tool calling.
- No dispone de capacidades multimodales (visión, audio) ni de modo thinking.
- Capacidad multilingüe limitada al turco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Clasificación de riesgo en textos turcos: el modelo asigna una probabilidad a cada clase, útil para priorizar revisiones manuales en flujos de moderación o análisis documental en turco.
- Filtrado previo en pipelines de contenido: al ser un BERT base, permite inferencia rápida en CPU o GPU modesta para descartar o marcar textos antes de un análisis más costoso.
- Etiquetado de tickets o mensajes de soporte: clasificación binaria de entradas de usuarios turcos para enrutar a colas de atención según el nivel de riesgo detectado.
- Análisis de sentimiento o polaridad binaria: reutilizable como base para tareas de dos clases tras reentrenar la cabeza de clasificación con datos propios.
- Extracción de señales en investigación académica: punto de partida para experimentos de clasificación en turco con licencia permisiva (MIT).
- Componente en sistemas de alerta temprana: integrado como clasificador auxiliar que emite una puntuación de riesgo por documento, combinable con reglas de negocio.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (857 ejemplos, 0,15 % del dataset):

| Metrica | Valor |
|---|---|
| Accuracy | 0,75 |
| Precision (macro) | 0,750 |
| Recall (macro) | 0,750 |
| F1 (macro) | 0,750 |
| AUC | 0,834 |

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| 0 | 0,72 | 0,71 | 0,71 | 369 |
| 1 | 0,78 | 0,79 | 0,79 | 488 |

Matriz de confusión: [[263, 106], [104, 384]]. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 110,6 M de parámetros; menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, o exportación a TorchScript. No se documenta soporte específico para vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiskBERTurk | 110,6 M | no disponible | Clasificación binaria (tr) | MIT | Hugging Face |
| dbmdz/bert-base-turkish-uncased | ~110 M | 512 tokens (BERT base) | Modelo base (MLM) | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 tokens (BERT base) | Modelo base (MLM) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores turcos en la información proporcionada.

## Limitaciones y advertencias

- Dataset de validación muy reducido (857 ejemplos, 0,15 % del total), lo que limita la fiabilidad de las métricas reportadas.
- Accuracy del 0,75 y F1 macro de 0,75: rendimiento moderado, con 210 errores sobre 857 ejemplos en validación.
- La model card no define la semántica de las etiquetas 0 y 1, lo que dificulta su uso directo sin documentación adicional del autor.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí riesgo de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Sesgos desconocidos: no se documenta la composición del dataset ni posibles sesgos demográficos o temáticos.
- Licencia MIT permisiva para uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- Sin descargas ni validación comunitaria: no hay evidencia externa de robustez.
- Idiomas: únicamente turco; no se garantiza comportamiento en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ubayram/RiskBERTurk
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-uncased
