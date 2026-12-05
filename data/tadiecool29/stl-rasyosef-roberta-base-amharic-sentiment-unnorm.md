# tadiecool29/STL-rasyosef-roberta-base-amharic-sentiment-UnNorm

## Resumen

STL-rasyosef-roberta-base-amharic-sentiment-UnNorm es un modelo de clasificación de sentimiento en amhárico obtenido mediante fine-tuning supervisado del checkpoint base rasyosef/roberta-base-amharic, una adaptación de RoBERTa-base al idioma amhárico. Lo publica el usuario tadiecool29 en Hugging Face y está generado automáticamente con la librería Trainer de Transformers, por lo que la model card es un esqueleto sin documentación sustantiva sobre el dataset de entrenamiento, los usos previstos o las limitaciones.

El modelo cuenta con 110.618.883 parámetros (aproximadamente 110,6 millones), lo que corresponde a la arquitectura encoder-only de RoBERTa-base, y está orientado a una tarea discriminativa de tres o más clases de sentimiento (el nombre sugiere polaridad, aunque el número exacto de etiquetas no se especifica). El sufijo "UnNorm" en el identificador apunta a que los datos de entrada no fueron normalizados durante el entrenamiento, un detalle relevante para la reproducibilidad.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación de bajo perfil (cero descargas y cero likes en el momento de la consulta) que puede resultar útil como referencia para experimentos de análisis de sentimiento en amhárico, pero que carece de documentación, licencia declarada y benchmarks comparativos publicados. No es un modelo generativo ni conversacional: es un clasificador de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-base adaptado a amhárico) |
| Parametros totales | 110.618.883 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no disponible (por el modelo base, presumiblemente amhárico; no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de RoBERTa-base, un transformer encoder-only con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, adaptado al amhárico por rasyosef en el checkpoint base rasyosef/roberta-base-amharic. Sobre esa base se añade una cabeza de clasificación de secuencias para la tarea de sentimiento. El modelo se ha entrenado con la librería Trainer de Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

Los hiperparámetros documentados son: learning rate de 1e-05, batch de entrenamiento de 16, batch de evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 300 pasos de warmup, 10 épocas y precisión mixta nativa (AMP). El dataset de entrenamiento no se especifica ("unknown dataset" según la model card), y no se documenta el número de tokens, la composición del corpus ni si hubo técnicas de regularización adicionales. No se reporta RLHF, DPO ni ninguna innovación técnica destacable; es un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de sentimiento de texto en amhárico (encoder-only, salida de etiquetas, no generación).
- Inferencia de polaridad a nivel de secuencia; el número exacto de clases no está documentado.
- Compatible con la API de Transformers (pipeline de text-classification potencialmente, aunque el pipeline no está declarado en la metadata).
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el modelo base está orientado al amhárico.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opiniones en redes sociales en amhárico: el modelo puede clasificar publicaciones o comentarios como positivos o negativos, aprovechando el entrenamiento específico en este idioma de bajos recursos.
- Monitorización de reseñas de productos: integrado en un pipeline de preprocesado, permite etiquetar automáticamente reseñas escritas en amhárico para alimentar dashboards de satisfacción.
- Investigación lingüística comparativa: sirve como checkpoint de referencia para estudiar el comportamiento de RoBERTa adaptado al amhárico en tareas de sentimiento frente a otros fine-tunings.
- Moderación de contenido: puede emplearse como señal auxiliar para detectar tono negativo en foros o canales de atención al cliente en amhárico.
- Análisis de encuestas abiertas: clasificación por lotes de respuestas de texto libre recogidas en encuestas en amhárico para segmentar por polaridad.
- Baseline en experimentos académicos: útil como punto de partida para comparar técnicas de normalización de texto (el sufijo "UnNorm" sugiere datos sin normalizar) en tareas de sentimiento en amhárico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,6644 |
| Sentiment Precision | 0,7266 |
| Sentiment Recall | 0,7258 |
| F1 | 0,7261 |
| Sentiment Accuracy | 0,7319 |

Evolución por épocas (extracto de la tabla de entrenamiento):

| Epoca | Step | Validation Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 377 | 0,7237 | 0,6974 | 0,6816 | 0,6707 | 0,6808 |
| 3 | 1131 | 0,6846 | 0,7386 | 0,7384 | 0,7380 | 0,7406 |
| 4 | 1508 | 0,7967 | 0,7429 | 0,7439 | 0,7433 | 0,7481 |
| 7 | 2639 | 1,6644 | 0,7266 | 0,7258 | 0,7261 | 0,7319 |

No se han publicado comparaciones con otros modelos en la información disponible. El model-index oficial está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (110,6 M de parámetros, ~0,44 GB de pesos), y alrededor de 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; incluso CPU es viable para lotes pequeños.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia puntual.
- Opciones de despliegue: Transformers con PyTorch, ONNX Runtime, o exportación a GGUF para llama.cpp (aunque no hay conversión oficial publicada). vLLM y TGI no son adecuados para un encoder-only de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU (miles de secuencias por segundo en lotes grandes), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-rasyosef-roberta-base-amharic-sentiment-UnNorm | 110,6 M | no disponible | Clasificación de sentimiento (amhárico) | no disponible | Hugging Face |
| rasyosef/roberta-base-amharic (base) | ~110 M | ~512 tokens (típico) | Modelo base (MLM) | no disponible | Hugging Face |
| Modelos de sentimiento multilingües (p. ej. XLM-R base fine-tuned) | ~278 M | 512 tokens | Clasificación multilingüe | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa es estructural y de disponibilidad, no de calidad.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica explícitamente "unknown dataset", lo que impide evaluar sesgos de dominio y composición.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal en producción.
- Sin documentación de sesgos: no hay análisis de sesgos demográficos, dialectales ni de género.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas fuera de distribución (texto no amhárico, ruido, jerga).
- El sufijo "UnNorm" sugiere entrenamiento con texto sin normalizar; el rendimiento puede degradarse si se aplica normalización en inferencia, y viceversa.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de robustez en producción.
- Longitud de contexto no confirmada: secuencias superiores a la ventana del tokenizador serán truncadas.
- Modelo base adaptado a un idioma de bajos recursos: cobertura léxica limitada y posible sesgo hacia el registro del corpus de adaptación.
- Sin benchmarks comparativos publicados: el F1 de 0,7261 no es interpretable sin conocer la distribución de clases del conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-rasyosef-roberta-base-amharic-sentiment-UnNorm
- Modelo base: https://huggingface.co/rasyosef/roberta-base-amharic
