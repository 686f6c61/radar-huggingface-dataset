# xavier-guyard/my-sentiment-classifier

## Resumen

My Sentiment Classifier es un modelo de clasificación de sentimiento binario (POSITIVE / NEGATIVE) publicado por el usuario xavier-guyard en Hugging Face. Se trata de un fine-tuning de DistilBERT, la variante destilada de BERT desarrollada originalmente por Hugging Face, reempaquetado y republicado como ejercicio de despliegue. El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de polaridad a un texto corto, devolviendo además una puntuación de confianza.

Con 66.955.010 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para inferencia ligera y de baja latencia. Su relevancia es limitada en el panorama actual de modelos generativos: no es un modelo conversacional ni soporta generación de texto, tool calling ni razonamiento multi-paso. Su interés práctico reside en ser un ejemplo de pipeline de clasificación listo para usar con la librería transformers y en su reducido coste computacional.

La información publicada por el autor es muy escasa: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni resultados de evaluación. La model card se limita a describir la tarea y a mostrar un ejemplo de uso con la función pipeline. Todo ello debe tenerse en cuenta a la hora de evaluar su idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite por diseño hasta 512 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (según el frontmatter YAML de la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de tipo BERT reducido mediante destilación de conocimiento: conserva aproximadamente el 60 % de los parámetros de BERT-base y mantiene 6 capas en lugar de 12. Sobre esta base, el autor ha añadido una cabeza de clasificación para la tarea de análisis de sentimiento binario, tal y como indica la model card. El pipeline declarado es text-classification con la etiqueta sentiment-analysis.

No se dispone de información sobre el proceso de fine-tuning: ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en tareas de clasificación). Tampoco se documenta la existencia de una fase de validación o de selección de checkpoint. El modelo se presenta explícitamente como un "ejercicio de despliegue", lo que sugiere que el objetivo del autor era demostrar el flujo de publicación más que obtener un rendimiento estado del arte.

## Capacidades

- Clasificación de sentimiento binario: devuelve la etiqueta POSITIVE o NEGATIVE junto con una puntuación de confianza entre 0 y 1.
- Procesamiento de texto corto: adecuado para frases, reseñas breves, tuits o comentarios.
- Integración directa con la librería transformers mediante la función pipeline.
- Inferencia ligera: al ser un modelo de 67 millones de parámetros, puede ejecutarse en CPU con latencias bajas.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el autor no especifica idiomas de entrenamiento.

## Casos de uso

- Análisis de opiniones en reseñas de producto: el modelo puede clasificar en lote reseñas cortas de e-commerce y agregar la polaridad por producto, aprovechando su bajo coste por inferencia y su capacidad de ejecutarse en CPU.
- Monitorización de menciones en redes sociales: clasificación de tuits o comentarios en tiempo real para detectar sentimiento negativo y activar alertas, dado que el modelo es lo bastante pequeño para desplegarse en contenedores ligeros.
- Enrutado de tickets de soporte: uso de la etiqueta de sentimiento como señal auxiliar para priorizar tickets negativos hacia agentes humanos, integrándolo como paso previo en un pipeline de atención al cliente.
- Filtrado de feedback en encuestas: clasificación automática de respuestas abiertas breves para separar comentarios positivos de negativos antes de un análisis cualitativo manual.
- Moderación de comunidades: detección de comentarios con tono negativo en foros o chats como primera capa de un sistema de moderación, siempre con revisión humana posterior.
- Etiquetado de datos para entrenamiento: uso del modelo como anotador débil (weak labeler) para preetiquetar grandes volúmenes de texto y acelerar la creación de datasets supervisados.
- Prueba de concepto y docencia: ejemplo mínimo de fine-tuning y despliegue de un clasificador con transformers, útil en talleres o tutoriales sobre MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precisión FP32 (tamaño del repo), y del orden de 70-150 MB si se aplica cuantización a INT8 o se convierte a formatos ligeros.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente. En CPU, la inferencia por frase es del orden de milisegundos.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: transformers (pipeline nativa), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o FastAPI con batching. La conversión a GGUF para llama.cpp no es el flujo habitual para un encoder de clasificación.
- Latencia y throughput: no disponibles como cifras publicadas; por el tamaño del modelo, se espera un throughput alto con batching en CPU y aún mayor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| my-sentiment-classifier | 66,9 M | no disponible | Clasificación de sentimiento binario | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Clasificación de sentimiento binario | apache-2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Clasificación de sentimiento (3 clases) | no disponible | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | Sentimiento financiero (3 clases) | no disponible | Hugging Face |

La comparación se basa en la categoría y el tamaño, no en resultados medidos, ya que el autor no publica métricas. El modelo de distilbert-base-uncased-finetuned-sst-2-english es el referente más directo por arquitectura y tarea, pero no se dispone de datos para afirmar cuál rinde mejor.

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento: imposible evaluar sesgos de dominio, idioma o demografía.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos fuera de distribución (sarcasmo, negaciones complejas, dominios especializados).
- No se especifican los idiomas de entrenamiento; el uso en castellano no está garantizado.
- El modelo se publica como "ejercicio de despliegue", lo que sugiere que no ha pasado por un proceso de validación riguroso.
- Con solo 36 descargas y 0 likes, no hay evidencia de uso en producción ni de validación por la comunidad.
- Aunque la licencia declarada es apache-2.0, conviene verificar que el autor tenga derechos sobre los datos de fine-tuning, algo que no se documenta.
- No apto para decisiones automatizadas de alto impacto sin supervisión humana.
- La longitud de contexto no está confirmada por el autor; no asumir 512 tokens sin verificar la configuración del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xavier-guyard/my-sentiment-classifier
- Documentación de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de la función pipeline: https://huggingface.co/docs/transformers/main_classes/pipelines
