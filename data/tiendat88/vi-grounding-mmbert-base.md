# Tiendat88/vi-grounding-mmbert-base

## Resumen

vi-grounding-mmbert-base es un modelo de clasificación de texto en vietnamita desarrollado por el usuario Tiendat88, basado en el encoder multilingüe jhu-clsp/mmBERT-base. Su tarea es determinar si una afirmación en vietnamita está respaldada por un texto fuente, devolviendo una de tres etiquetas: `SUPPORTED`, `CONTRADICTED` o `NOT_IN_SOURCE`. Resuelve el problema de la verificación de grounding y la detección de alucinaciones en sistemas de generación aumentada por recuperación (RAG) y fact-checking.

El modelo cuenta con 307.532.547 parámetros y una ventana de contexto de 640 tokens para la fuente. Está entrenado con datos sintéticos y conjuntos de verificación de hechos en vietnamita (ViWikiFC y ViFactCheck), con una partición re-hecha por artículo para evitar fuga de datos entre entrenamiento y test. Su relevancia radica en cubrir el hueco de modelos de grounding específicos para vietnamita, un idioma con menos recursos que el inglés, con un rendimiento superior a mDeBERTa-v3-base-xnli en las pruebas publicadas.

La versión 0.1 es experimental y el propio autor advierte que no es adecuada para bloquear automáticamente respuestas de chatbots, ya que marca erróneamente el 29,2% de las respuestas correctas en un conjunto de estilo chatbot, por encima del objetivo del 15% fijado antes del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 307.532.547 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens para la fuente (el texto se trunca por el final) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-base, un encoder transformer de la familia ModernBERT adaptado a múltiples idiomas. Se presenta como un clasificador de pares (fuente, afirmación) que asigna una de tres etiquetas: `SUPPORTED`, `CONTRADICTED` o `NOT_IN_SOURCE`. La entrada debe pasarse como par en el orden (fuente, afirmación), y se recomienda verificar una sola frase por vez, dividiendo previamente los párrafos largos.

El entrenamiento utilizó los conjuntos ViWikiFC (High-Will/ViWikiFC) y ViFactCheck (tranthaihoa/vifactcheck), junto con datos sintéticos. El autor indica que las particiones originales de ambos conjuntos tenían casi todas las fuentes repetidas entre entrenamiento y test, por lo que se re-partieron por artículo para que ningún artículo de test aparezca en entrenamiento. Los checkpoints y umbrales se seleccionaron únicamente sobre validación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de afirmaciones en vietnamita frente a un texto fuente en tres etiquetas: `SUPPORTED`, `CONTRADICTED` y `NOT_IN_SOURCE`.
- Detección de alucinaciones y verificación de grounding en contextos de RAG y fact-checking.
- Soporte de inferencia por pares (fuente, afirmación) con la librería transformers.
- Integración con text-embeddings-inference y endpoints compatibles según los metadatos del Hub.
- Procesamiento de fuentes de hasta 640 tokens, con indicador `source_truncated` cuando el texto se corta.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- El helper `vi_grounding.py` incluido en el repo facilita el uso con la clase `ViGrounding`.

## Casos de uso

- Verificación de afirmaciones periodísticas: dado un artículo de noticias y una frase extraída, el modelo indica si está respaldada, contradicha o no aparece en la fuente, útil en redacciones para validar resúmenes automáticos.
- Fact-checking sobre artículos de Wikipedia en vietnamita: con fuentes enciclopédicas y afirmaciones candidatas, se obtiene una etiqueta de apoyo que ayuda a priorizar revisiones manuales.
- Auditoría de resúmenes generados: al comparar cada frase de un resumen con el documento original, el modelo señala frases que añaden información no presente (`NOT_IN_SOURCE`) o que contradicen el texto (`CONTRADICTED`).
- Control de calidad en pipelines RAG de documentación interna: verificar que las respuestas generadas están respaldadas por los fragmentos recuperados antes de mostrarlas al usuario, aunque con revisión humana por la tasa de falsos positivos del 29,2% en estilo chatbot.
- Validación de bases de conocimiento: comprobar pares (documento, afirmación) en procesos de curación de datos antes de publicarlos, usando el umbral de confianza como filtro previo.
- Investigación en PLN vietnamita: como baseline o componente de evaluación en experimentos de NLI y grounding en vietnamita, dado que el modelo está afinado en dos conjuntos públicos del idioma.
- Detección de citas incorrectas en informes: verificar si una cita atribuida a un documento realmente aparece en él o fue añadida por el generador.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 4.223 pares de ViWikiFC y ViFactCheck con partición re-hecha por artículo (no comparable con papers que usan las particiones originales).

| Macro-F1 | n | vi-grounding 0.1 | mDeBERTa-v3-base-xnli |
|---|---|---|---|
| Wikipedia | 2.923 | 0,806 | 0,662 |
| Noticias | 1.300 | 0,807 | 0,585 |

| Clase (test completo) | Precision | Recall | F1 | n |
|---|---|---|---|---|
| `SUPPORTED` | 0,760 | 0,857 | 0,806 | 1.421 |
| `CONTRADICTED` | 0,822 | 0,792 | 0,807 | 1.394 |
| `NOT_IN_SOURCE` | 0,849 | 0,771 | 0,808 | 1.408 |

Al agrupar `CONTRADICTED` y `NOT_IN_SOURCE` como "con problema": F1 de 0,892, recall de 2.418/2.802 = 86,3% y falsas alarmas sobre 203/1.421 = 14,3% de las afirmaciones correctas.

En el conjunto de estilo chatbot (240 respuestas sobre documentos cortos, nunca usadas en entrenamiento):

| Métrica | vi-grounding 0.1 | mDeBERTa-v3-base-xnli |
|---|---|---|
| Macro-F1 | 0,810 | 0,600 |
| Problemas detectados | 109/120 = 90,8% | 109/120 = 90,8% |
| Falsas alarmas sobre correctas | 35/120 = 29,2% | 80/120 = 66,7% |

El autor advierte de que el test se puntuó tres veces a lo largo de tres versiones sucesivas, por lo que las cifras pueden ser ligeramente optimistas, y que en artículos largos la fuente de test es una ventana alrededor de la evidencia, no el texto completo, por lo que los resultados reales pueden ser inferiores.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 307 millones de parámetros en fp32 serían aproximadamente 1,2 GB de pesos, y en fp16 unos 0,6 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño (307M parámetros), cabe en GPUs de consumo como RTX 3090 o RTX 4090, aunque el autor no lo indica.
- Opciones de despliegue: transformers (par fuente-afirmación), text-embeddings-inference y endpoints compatibles según los metadatos del Hub.
- Latencia: aproximadamente 50 ms por afirmación con fuente corta en CPU Apple M3 Max, según el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Wikipedia / noticias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-grounding-mmbert-base | 307,5M | 640 tokens | Macro-F1 0,806 / 0,807 | cc-by-4.0 | Hugging Face (Tiendat88) |
| mDeBERTa-v3-base-xnli | no disponible | no disponible | Macro-F1 0,662 / 0,585 | no disponible | Hugging Face (MoritzLaurer) |

El autor señala que mDeBERTa se usa tal cual, sin entrenamiento en estos conjuntos, por lo que vi-grounding parte con ventaja de familiaridad con las fuentes. No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Versión 0.1 experimental: no es adecuada para bloquear automáticamente respuestas de chatbot, con un 29,2% de falsas alarmas sobre respuestas correctas frente al objetivo del 15%.
- Solo modelo en vietnamita; no cubre otros idiomas.
- La fuente se trunca a 640 tokens por el final; en artículos largos hay que dividir y seleccionar el pasaje relevante, con indicador `source_truncated`.
- Verifica la relación entre la afirmación y la fuente proporcionada, pero no si la fuente es verdadera en el mundo real.
- En fuentes largas los resultados reales pueden ser inferiores a los de benchmark, ya que el test usaba ventanas alrededor de la evidencia y no el artículo completo. 623 fuentes excedían 640 tokens y se cortaron.
- El test se puntuó tres veces en tres versiones, lo que puede inflar ligeramente las métricas.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de reproducción de los datasets base (ViWikiFC, ViFactCheck).
- Riesgo de sesgo y de alucinación del propio clasificador no cuantificado en la información disponible.
- Se recomienda revisión humana en producción, en especial en dominios distintos a noticias y Wikipedia.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/vi-grounding-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset ViWikiFC: https://huggingface.co/datasets/High-Will/ViWikiFC
- Dataset ViFactCheck: https://huggingface.co/datasets/tranthaihoa/vifactcheck
- Paper de referencia (arxiv:2412.15308): https://arxiv.org/abs/2412.15308
- Modelo comparativo mDeBERTa-v3-base-xnli: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
