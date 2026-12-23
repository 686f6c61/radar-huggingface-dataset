# rossieRuby/nyaya-question-classifier

## Resumen

`rossieRuby/nyaya-question-classifier` es un modelo de clasificación de texto publicado en Hugging Face por el usuario rossieRuby. Según los metadatos del Hub, está construido sobre una arquitectura DistilBERT y contiene 66.956.548 parámetros en pesos, lo que lo sitúa en la categoría de modelos encoder pequeños orientados a tareas de clasificación y embeddings. El pipeline declarado es `text-classification` y el repositorio ocupa 0,3 GB en formato safetensors.

El nombre sugiere un clasificador de preguntas en el dominio "nyaya" (probablemente relacionado con la escuela filosófica india Nyaya o con un corpus de preguntas de ese ámbito), pero la model card está completamente sin rellenar: todos los campos aparecen con el marcador `[More Information Needed]`. No hay información sobre el conjunto de datos de entrenamiento, las etiquetas de salida, el idioma ni la licencia.

Su relevancia práctica es limitada tal como está publicado: se trata de un checkpoint sin documentación, con 0 descargas y 0 likes en el momento de la consulta. Resulta útil únicamente como artefacto para inspección o como base para un fine-tuning posterior, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (según tag `distilbert`) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es DistilBERT, un transformer encoder destilado a partir de BERT. DistilBERT reduce el número de capas respecto a BERT-base (6 capas frente a 12) y se entrena mediante destilación de conocimiento, lo que da lugar a un modelo de aproximadamente 66 millones de parámetros con una huella de memoria reducida y latencia inferior a la de BERT-base. El recuento de parámetros del Hub (66.956.548) es coherente con DistilBERT-base con una cabeza de clasificación.

No hay información sobre el procedimiento de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicó ajuste fino supervisado, RLHF o DPO. Tampoco se documenta el número de etiquetas de la tarea de clasificación ni la métrica objetivo. La model card es la plantilla por defecto de Hugging Face sin editar.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), presumiblemente de preguntas, según el nombre del modelo.
- Generación de embeddings de texto, dado el tag `text-embeddings-inference`.
- Compatible con `transformers` y con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta capacidad multilingüe ni multimodal.
- No se documenta la lista de etiquetas ni el formato de salida.

## Casos de uso

- Clasificación de preguntas en un corpus filosófico o educativo: el modelo podría asignar una categoría a cada pregunta entrante, siempre que se conozca el esquema de etiquetas, que no está documentado.
- Enrutamiento de consultas en un chatbot: usar la salida del clasificador para dirigir la pregunta a un módulo o base de conocimiento concreto.
- Filtrado previo en pipelines de recuperación (RAG): clasificar la consulta antes de decidir qué índice consultar.
- Análisis de encuestas o formularios: etiquetar preguntas abiertas por tipo para agregar resultados.
- Moderación o triaje de tickets: separar preguntas de incidencias en un sistema de soporte.
- Base para fine-tuning: al ser un DistilBERT pequeño, puede reentrenarse con datos propios en una GPU consumer para una tarea de clasificación específica.
- Extracción de embeddings para búsqueda semántica: usar las representaciones del encoder en un índice vectorial.

En todos los casos hay que advertir que, sin model card, el comportamiento real del modelo es desconocido y debe validarse empíricamente antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67 M parámetros × 4 bytes), más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (según tag), y potencialmente ONNX o llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput: no disponibles; para un DistilBERT-base en GPU moderna se espera del orden de milisegundos por lote pequeño, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rossieRuby/nyaya-question-classifier | 66,9 M | no disponible | text-classification | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66 M | 512 tokens | encoder general / fine-tuning | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-multilingual-cased | 134 M | 512 tokens | encoder multilingüe | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | encoder general | Apache 2.0 | Hugging Face |

El modelo es esencialmente un fine-tuning de DistilBERT sin documentar; frente a los checkpoints base de DistilBERT, carece de licencia declarada y de cualquier métrica de evaluación publicada.

## Limitaciones y advertencias

- Model card sin completar: no hay información sobre datos de entrenamiento, etiquetas, idioma ni evaluación.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos.
- Riesgo de alucinación no aplica directamente (es un clasificador, no generativo), pero sí riesgo de clasificaciones erróneas no calibradas.
- Longitud de contexto no documentada; para DistilBERT se espera 512 tokens, pero debe verificarse en la configuración del checkpoint.
- Idioma de entrenamiento desconocido; el nombre "nyaya" sugiere un dominio específico que puede no generalizar a otros temas.
- 0 descargas y 0 likes: sin evidencia de uso ni validación por la comunidad.
- No usar en producción sin una evaluación propia sobre un conjunto de validación representativo.

## Enlaces

- Hugging Face: https://huggingface.co/rossieRuby/nyaya-question-classifier
- Paper de referencia citado en los tags (DistilBERT): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la plantilla: https://mlco2.github.io/impact#compute
