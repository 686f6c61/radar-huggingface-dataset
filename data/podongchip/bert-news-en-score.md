# podongchip/bert-news-en-score

## Resumen

bert-news-en-score es un modelo de clasificación de texto en inglés desarrollado por el usuario de Hugging Face podongchip, obtenido mediante fine-tuning de google-bert/bert-base-uncased. Su función es evaluar el impacto que una noticia financiera tiene sobre una empresa objetivo concreta: devuelve dos logits por ítem, uno de relevancia (si la noticia trata realmente de la empresa) y otro de impacto (de -1, muy negativo, a +1, muy positivo). El modelo resuelve un problema clásico del análisis de noticias bursátiles: distinguir entre una mención pasada y una noticia realmente material para una compañía, y cuantificar su dirección.

Con 109.484.546 parámetros y un tamaño de repositorio de 0,4 GB, se trata de un BERT base estándar (arquitectura transformer encoder, 12 capas, 768 de dimensión oculta) adaptado a una tarea de regresión más clasificación binaria. La ventana de contexto de entrada es de 256 tokens, suficiente para un titular más un breve resumen. El modelo está publicado con licencia Apache 2.0 y solo soporta inglés.

Es relevante para pipelines de análisis de sentimiento financiero a escala, donde se necesita procesar grandes volúmenes de titulares con bajo coste computacional y una salida calibrada por empresa. Su enfoque de enmascaramiento con placeholders `[MASK]` y `[ORG]` permite reutilizar la misma noticia para múltiples empresas objetivo sin reentrenar, y su evaluación se realizó con una partición por empresa (ninguna compañía del test aparece en entrenamiento), lo que reduce el riesgo de sobreajuste a entidades concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), clasificación de secuencias con 2 logits |
| Parametros totales | 109.484.546 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-base-uncased, un transformer encoder de 12 capas y 768 dimensiones ocultas, y añade una cabeza de clasificación con dos salidas. La innovación principal está en la formulación de la tarea: el texto de entrada debe enmascarar la empresa objetivo con `[MASK]` y cualquier otra compañía con `[ORG]`, de modo que el modelo aprende a condicionar su juicio a la entidad enmascarada. El token `[ORG]` se añadió al tokenizador como token especial durante el fine-tuning.

El entrenamiento se realizó sobre un dataset privado no publicado, durante 3 épocas, con batch size 32, learning rate 2e-5 y longitud máxima de 256 tokens. La función de pérdida combina entropía cruzada binaria para la relevancia y error cuadrático medio para la puntuación de impacto, con un peso de 10 para esta última y calculada únicamente sobre los ítems relevantes. No se menciona el uso de RLHF ni DPO; es un fine-tuning supervisado clásico.

## Capacidades

- Clasificación de relevancia: determina si una noticia trata realmente de la empresa objetivo (sigmoide sobre el logit 0; umbral 0,5).
- Puntuación de impacto: regresión de -1 a +1 sobre el efecto esperado en la acción de la empresa objetivo.
- Clasificación en cuatro clases derivadas: unrelated, positive, negative y neutral, mediante reglas sobre los dos logits.
- Condicionamiento por entidad: la misma noticia produce resultados distintos según qué empresa se enmascare con `[MASK]`.
- Procesamiento de titular más resumen corto en inglés.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No es multilingüe: solo inglés.

## Casos de uso

- Análisis de sentimiento de noticias bursátiles a escala: procesar miles de titulares diarios y asignar relevancia e impacto por empresa, filtrando primero los ítems no relacionados para reducir ruido en las señales de trading.
- Monitorización de carteras: para cada valor en cartera, enmascarar la empresa y puntuar las noticias entrantes, generando alertas cuando el impacto supere umbrales (por ejemplo, score ≤ -0,25).
- Filtrado previo en pipelines de research: usar la salida de relevancia como etapa de cribado antes de modelos más costosos (LLMs) que analicen en profundidad solo las noticias materiales.
- Construcción de datasets etiquetados: generar etiquetas débiles de relevancia e impacto para alimentar modelos posteriores o para priorizar revisión humana.
- Análisis de eventos corporativos: contrastar el impacto estimado de un contrato, un profit warning o una donación sobre la empresa afectada, usando el mismo titular con distintos enmascarados.
- Investigación académica en finanzas computacionales: estudiar la relación entre impacto estimado por anotadores y reacción posterior del precio, con un modelo ligero que cabe en una sola GPU consumer.
- Enrutamiento de noticias en agregadores: clasificar titulares en unrelated/positive/negative/neutral por empresa para personalizar feeds financieros.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test de 10.024 ítems con partición por empresa (ninguna empresa del test en entrenamiento):

| Metrica | Valor |
|---|---|
| Exactitud 4 clases | 0,752 |
| F1 macro 4 clases | 0,717 |
| F1 unrelated | 0,843 |
| F1 positive | 0,708 |
| F1 negative | 0,687 |
| F1 neutral | 0,630 |
| Exactitud de relevancia | 0,845 |
| MAE de la puntuación (ítems relevantes) | 0,109 |
| Correlación de Pearson de la puntuación (ítems relevantes) | 0,863 |

No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en la práctica menos de 1 GB para batches pequeños.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); para throughput alto, A100 o H100 permiten batches grandes.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (tag presente), ONNX Runtime y llama.cpp no aplican directamente por ser BERT; vLLM y TGI no están optimizados para este tipo de cabeza de clasificación de dos logits.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (109 M parámetros) se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| podongchip/bert-news-en-score | 109,5 M | 256 tokens | Relevancia + impacto por empresa | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base general | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia clave de bert-news-en-score frente a FinBERT es la salida condicionada por empresa y la puntuación continua de impacto, frente a la clasificación de sentimiento global en tres clases.

## Limitaciones y advertencias

- Las puntuaciones están comprimidas hacia cero: los eventos fuertes se predicen aproximadamente un 20 % más débiles que la referencia (por ejemplo, una media de referencia de -0,76 sale como -0,61), y los ítems cerca del umbral ±0,25 suelen clasificarse como neutral.
- El error más frecuente es distinguir unrelated de neutral, es decir, si la empresa es el sujeto de la noticia o solo una mención.
- Las puntuaciones son estimaciones basadas en anotación, no reacciones medidas del precio de la acción.
- Solo procesa titular y resumen corto en inglés; no fue entrenado con artículos completos ni otros idiomas.
- El dataset de entrenamiento es privado y no se ha publicado, lo que dificulta la reproducibilidad.
- No debe usarse con el pipeline `text-classification` de transformers, ya que aplica softmax sobre los dos logits y produce resultados incorrectos.
- Es un modelo de investigación: no constituye asesoramiento financiero.
- Riesgo de sesgo derivado de los anotadores y de la cobertura del dataset privado; no se documentan sesgos específicos.
- La licencia Apache 2.0 permite uso comercial, pero la falta de transparencia sobre los datos de entrenamiento exige evaluación propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/podongchip/bert-news-en-score
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
