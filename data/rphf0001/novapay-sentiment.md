# rphf0001/novapay-sentiment

## Resumen

`novapay-sentiment` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased`, publicado por el usuario `rphf0001` en Hugging Face. Su nombre sugiere un uso orientado al análisis de sentimiento en el dominio de pagos o servicios financieros, aunque la model card no documenta el conjunto de datos de entrenamiento ni las clases objetivo. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con 66,95 millones de parámetros.

El modelo resuelve una tarea concreta de clasificación supervisada: asignar una etiqueta a un texto de entrada a partir de un ajuste fino sobre DistilBERT. Con 66,95 M de parámetros y una arquitectura encoder de tipo transformer, es adecuado para inferencia de baja latencia en CPU o GPU modestas, y es compatible con Text Embeddings Inference y endpoints de Hugging Face.

Su relevancia es limitada pero práctica: se trata de un checkpoint pequeño, ligero (0,3 GB de repositorio) y con métricas declaradas de precisión y F1 en torno a 0,885, lo que lo hace utilizable como clasificador rápido en pipelines de moderación, enrutado o etiquetado automático, siempre que se valide su comportamiento real en el dominio de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (modelo base entrenado en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilación de BERT-base, con vocabulario WordPiece en minúsculas y 66,95 M de parámetros. Sobre esa base se ha aplicado un fine-tuning de clasificación de secuencias con una cabeza de clasificación, entrenado con el `Trainer` de Transformers 5.24.1, PyTorch 2.14.1 y Datasets 5.0.1.

Los hiperparámetros documentados son: learning rate 2e-05, batch de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. El conjunto de datos de entrenamiento y evaluación no está documentado ("unknown dataset"). No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de ajuste adicionales como RLHF o DPO. En la época 1 (paso 313) se alcanzó una pérdida de validación de 0,4744 con accuracy 0,804 y F1 0,8296; en la época 2 (paso 626) la pérdida bajó a 0,2975 con accuracy 0,885 y F1 0,8856.

## Capacidades

- Clasificación de texto supervisada: asigna una etiqueta a una secuencia de entrada mediante la pipeline `text-classification`.
- Análisis de sentimiento: por el nombre del modelo, orientado a polaridad o categorías sentimentales en textos de dominio financiero o de pagos, aunque las etiquetas concretas no están documentadas.
- Extracción de representaciones: al ser un encoder, puede usarse para obtener embeddings de frases o documentos.
- Inferencia de baja latencia: 66,95 M de parámetros permiten ejecución rápida en CPU y en GPU consumer.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no documentadas; el modelo base está entrenado en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas o tickets de soporte: el modelo clasifica cada mensaje en una pasada de inferencia, con 66,95 M de parámetros, lo que permite procesar grandes volúmenes en CPU sin GPU dedicada.
- Enrutado de reclamaciones en atención al cliente: clasificar el texto entrante para dirigirlo al equipo adecuado (fraude, facturación, soporte técnico) antes de que lo vea un agente humano.
- Moderación de comentarios en plataformas de pago: filtrar mensajes con tono negativo o abusivo antes de su publicación, usando la etiqueta predicha como señal de priorización.
- Etiquetado automático de encuestas NPS: convertir respuestas abiertas en categorías de sentimiento para agregarlas en cuadros de mando sin revisión manual completa.
- Detección de quejas en tiempo real en canales de chat: integrar el clasificador en un pipeline de streaming que marque conversaciones con sentimiento negativo para escalado inmediato.
- Preprocesado para modelos mayores: usar la etiqueta de sentimiento como característica de entrada en un sistema de recomendación o en un clasificador de segundo nivel.
- Clasificación de correos o notificaciones transaccionales: separar comunicaciones positivas, neutras y negativas para priorizar la cola de revisión.

## Benchmarks y rendimiento

El model-index declarado por el autor no incluye resultados (`results: []`). Las únicas métricas disponibles son las de la model card, obtenidas en el conjunto de evaluación no documentado:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2975 |
| Accuracy | 0,885 |
| F1 | 0,8856 |

| Epoca | Paso | Validation Loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 313 | 0,4744 | 0,804 | 0,8296 |
| 2.0 | 626 | 0,2975 | 0,885 | 0,8856 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible, y no hay comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB para los pesos (66,95 M × 4 bytes), más overhead de activaciones; en fp16 alrededor de 0,13 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción de alto throughput: T4, L4, A10G o A100, aunque el modelo no las necesita para funcionar.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference` presente), endpoints de Hugging Face e `inference-endpoints`. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| novapay-sentiment | 66,95 M | no disponible | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens (base) | Apache 2.0 | Hugging Face |
| roberta-base fine-tuned en sentimiento | ~125 M | 512 tokens (base) | MIT/Apache 2.0 segun checkpoint | Hugging Face |

La comparativa se basa en modelos de la misma familia y tarea; no se dispone de datos de rendimiento comparativo para `novapay-sentiment` frente a esas alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que el dominio, las etiquetas y la composición del dataset son desconocidos.
- El modelo base es en inglés (`distilbert-base-uncased`); no hay evidencia de soporte multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea fuera de la distribución de entrenamiento.
- Sesgos: no documentados; al provenir de un modelo base entrenado en inglés, puede heredar sesgos de género, raza o dominio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Solo se ha entrenado durante 2 épocas y el conjunto de evaluación no está descrito, por lo que las métricas declaradas no son necesariamente representativas.
- No se documentan restricciones de contexto ni longitud máxima de entrada; conviene verificar el límite del tokenizador de DistilBERT (habitualmente 512 tokens) antes de usarlo con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/rphf0001/novapay-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
