# shahriyar88/hc3-ai-text-detector

## Resumen

El modelo `shahriyar88/hc3-ai-text-detector` es un clasificador de texto basado en la arquitectura DistilBERT, publicado en Hugging Face por el usuario shahriyar88. Su nombre sugiere que está orientado a la detección de texto generado por inteligencia artificial, probablemente entrenado sobre el corpus HC3 (Human ChatGPT Comparison Corpus), aunque la model card no proporciona confirmación explícita de ello. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors con 66.955.010 parámetros totales.

El modelo se distribuye a través de la librería `transformers` con el pipeline `text-classification`, lo que permite integrarlo directamente en flujos de Hugging Face y en servidores compatibles con Text Embeddings Inference y endpoints. La model card está generada automáticamente y no contiene información sustantiva sobre entrenamiento, datos, licencia o evaluación, por lo que la mayoría de especificaciones deben tratarse como no disponibles.

Su relevancia radica en la creciente demanda de herramientas de detección de contenido sintético en contextos editoriales, académicos y de moderación, aunque la ausencia de documentación y de métricas publicadas limita seriamente su evaluación rigurosa antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, según tag `distilbert`) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `distilbert` indica que el modelo emplea una arquitectura transformer de tipo encoder derivada de BERT mediante destilación de conocimiento. DistilBERT reduce el número de capas respecto a BERT-base (habitualmente 6 capas frente a 12) manteniendo una dimensión de representación de 768, lo que da lugar a un modelo de aproximadamente 66 millones de parámetros, coherente con el recuento reportado por el Hub. La tarea declarada es `text-classification`, lo que implica una cabeza de clasificación superpuesta al encoder para producir etiquetas (presumiblemente binarias: texto humano frente a texto generado por IA).

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, la existencia de ajuste fino supervisado o de técnicas de alineación como RLHF o DPO. Tampoco se documentan hiperparámetros, régimen de precisión ni innovaciones técnicas. La referencia al paper arXiv:1910.09700 en los tags corresponde al artículo de Lacoste et al. sobre impacto ambiental del aprendizaje automático, citado en la plantilla de la model card, y no a un paper propio del modelo.

## Capacidades

- Clasificación de texto en dos o más clases mediante el pipeline `text-classification` de `transformers`.
- Detección presumible de texto generado por IA, según el identificador del modelo (`hc3-ai-text-detector`).
- Integración con servidores compatibles con Text Embeddings Inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el clasificador puede aplicarse a artículos o comentarios para asignar una probabilidad de origen sintético y activar revisiones humanas cuando la puntuación supere un umbral configurable.
- Filtrado en pipelines de curación de datos: al entrenar modelos propios, puede utilizarse para descartar muestras sospechosas de haber sido generadas por IA antes de incorporarlas al corpus de entrenamiento.
- Verificación en entornos académicos: como primera capa de triaje en la revisión de trabajos o resúmenes, señalando aquellos textos que requieran una inspección más detallada por parte del evaluador.
- Integración en APIs de detección: al ser compatible con `text-embeddings-inference` y endpoints, puede desplegarse como microservicio HTTP que reciba texto y devuelva la etiqueta y su puntuación.
- Análisis de foros y redes: procesamiento por lotes de publicaciones para estimar la proporción de contenido generado automáticamente en una comunidad o hilo.
- Sistemas de alerta temprana en medios: monitorización continua de contenidos publicados para detectar patrones de texto sintético y priorizar la verificación editorial.
- Evaluación comparativa de generadores: uso como discriminador auxiliar al comparar la naturalidad de distintos modelos de lenguaje sobre un mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en cualquier GPU moderna.
- VRAM estimada en fp16: aproximadamente 0,14 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: `transformers` (Python), Text Embeddings Inference (TEI), endpoints de Hugging Face, y exportación a ONNX para servidores ligeros.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de ~67 M de parámetros, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shahriyar88/hc3-ai-text-detector | 66,9 M | no disponible | Clasificacion de texto | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Clasificacion / embeddings | Apache 2.0 | Hugging Face |
| roberta-base-openai-detector | ~125 M | 512 tokens | Deteccion de texto IA | MIT | Hugging Face |
| Hello-SimpleAI/chatgpt-detector-roberta | ~125 M | 512 tokens | Deteccion de texto IA | no disponible | Hugging Face |

La comparativa se basa en modelos de la misma familia y tarea; los datos de los modelos alternativos provienen de sus respectivas fichas públicas y pueden variar. El modelo analizado comparte tamaño con DistilBERT-base, lo que sugiere un coste de inferencia bajo, pero carece de la documentación y las métricas publicadas de las alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no aporta información sobre sesgos, datos de entrenamiento ni evaluación.
- No se ha publicado licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No se especifican los idiomas soportados; el nombre sugiere inglés (HC3), pero no está confirmado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, sin métricas publicadas que permitan cuantificarlo.
- La detección de texto generado por IA es inherentemente frágil frente a parafraseo, edición humana o modelos más recientes; el modelo puede degradarse con el tiempo.
- No se documenta la longitud máxima de entrada; en arquitecturas DistilBERT suele ser de 512 tokens, pero debe verificarse en la configuración del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se han publicado resultados de benchmarks, por lo que no es posible comparar su rendimiento con alternativas establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/shahriyar88/hc3-ai-text-detector
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
