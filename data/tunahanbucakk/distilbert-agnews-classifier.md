# tunahanbucakk/distilbert-agnews-classifier

## Resumen

`tunahanbucakk/distilbert-agnews-classifier` es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `distilbert-base-uncased` (66,96 millones de parámetros, transformer encoder-only) sobre el conjunto de datos AG News. Clasifica titulares y descripciones de noticias en cuatro categorías: World, Sports, Business y Sci/Tech. El autor lo acompaña de un motor de búsqueda semántica basado en Mean Pooling y similitud coseno.

El modelo resuelve una tarea acotada y bien definida: el etiquetado temático de noticias en inglés con baja latencia y huella de memoria reducida, lo que lo hace apto para entornos con recursos limitados. Su relevancia práctica radica en que, con 67 millones de parámetros y una ventana de 128 tokens, se puede desplegar en CPU o en GPU de consumo sin infraestructura pesada.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados declarados en el model-index están marcados como no verificados (`verified: false`). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT, transformer encoder-only (destilado de BERT) |
| Parámetros totales | 66.956.548 (66,96 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch/ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `distilbert/distilbert-base-uncased` |
| Pipeline | `text-classification` |
| Tamaño del repositorio | 0,3 GB |
| Etiquetas de salida | World (0), Sports (1), Business (2), Sci/Tech (3) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder-only de 6 capas obtenido por destilación de BERT-base, con vocabulario en minúsculas y sin distinción de mayúsculas. Sobre esa base se añade una cabeza de clasificación con `CrossEntropyLoss` para cuatro clases.

El fine-tuning se realizó sobre un subconjunto balanceado de `fancyzhx/ag_news` con 8.000 ejemplos de entrenamiento y 2.000 de test (`seed=42`). Hiperparámetros declarados: optimizador AdamW con `lr = 2e-5`, tamaño de lote 32, longitud máxima de 128 tokens, 3 épocas, gradient clipping con `max_norm = 1.0` y pérdida final de entrenamiento de 0,1485. El entrenamiento se ejecutó en hardware Apple Silicon mediante el backend MPS. No se documenta uso de RLHF, DPO ni datos adicionales fuera de AG News.

Como complemento, la model card describe un motor de búsqueda semántica que emplea Mean Pooling sobre las representaciones del encoder y similitud coseno para recuperar noticias similares. El autor advierte explícitamente que para RAG en producción sobre corpus diversos conviene usar modelos de embeddings contrastivos (BGE, E5, text-embedding-3) con búsqueda híbrida y reranking.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías temáticas de noticias (World, Sports, Business, Sci/Tech).
- Generación de probabilidades por clase mediante la pipeline `text-classification` de Transformers.
- Recuperación semántica auxiliar mediante Mean Pooling y similitud coseno, según la model card.
- Inferencia en CPU y en GPU de consumo gracias al tamaño reducido del modelo.
- Integración sencilla con la librería `transformers` y exportación a otros formatos (ONNX, TorchScript) no documentada pero técnicamente posible.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Clasificación automática de titulares en portales de noticias: el modelo asigna una de las cuatro categorías a cada titular o entradilla en una sola pasada, con una ventana de 128 tokens suficiente para titulares y sumarios breves.
- Enrutado de contenidos en agregadores RSS: al ingerir feeds de distintas fuentes, se etiqueta cada ítem para dirigirlo a la sección correspondiente (deportes, economía, tecnología, internacional) antes de almacenarlo.
- Filtrado previo en pipelines de análisis de medios: se descartan o agrupan noticias irrelevantes para un monitor de reputación centrado, por ejemplo, en Business o Sci/Tech, reduciendo el volumen que llega a etapas posteriores más costosas.
- Etiquetado de datasets para entrenamiento débilmente supervisado: el modelo puede preanotar grandes volúmenes de titulares en inglés y servir como punto de partida para revisión humana.
- Búsqueda semántica de noticias relacionadas: usando Mean Pooling y similitud coseno, se recuperan artículos temáticamente próximos a una consulta o a una noticia dada, útil en paneles de seguimiento de temas.
- Clasificación en entornos con recursos limitados: al tener 67 M de parámetros, cabe en CPU y en GPUs de gama baja, lo que permite desplegarlo en servidores sin acelerador o en dispositivos edge para tareas de etiquetado en tiempo real.
- Moderación o triaje de comentarios y titulares en inglés: como primera capa de categorización temática antes de aplicar reglas específicas por sección.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre un subconjunto de 2.000 muestras de test de AG News:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9085 |
| Macro F1 | 0,9094 |

Desglose por clase declarado en la model card (2.000 muestras de test):

| Categoría | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| World (0) | 0,9448 | 0,8954 | 0,9194 | 497 |
| Sports (1) | 0,9617 | 0,9876 | 0,9745 | 483 |
| Business (2) | 0,9050 | 0,8391 | 0,8708 | 522 |
| Sci/Tech (3) | 0,8324 | 0,9177 | 0,8730 | 498 |
| Macro Avg / Accuracy | 0,9110 | 0,9099 | 0,9094 | 2.000 (90,85 % Acc) |

El autor señala que Sports obtiene el F1 más alto (0,9745) por su vocabulario distintivo, y que la mayor parte de los errores se concentra entre Business y Sci/Tech (F1 en torno a 0,87) en artículos con temática solapada, como adquisiciones tecnológicas o resultados trimestrales de empresas de software.

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 270 MB de pesos más activaciones; en FP16 aproximadamente 135 MB. Cifras estimadas a partir de los 66,96 M de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se entrenó en Apple Silicon con MPS, lo que indica que también funciona en hardware de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), exportación a ONNX o TorchScript para servir con ONNX Runtime, y despliegue serverless (el autor publica una demo en Modal con Gradio). No se documenta compatibilidad con vLLM ni llama.cpp, que no son adecuados para este tipo de modelo encoder-only.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tunahanbucakk/distilbert-agnews-classifier` | 66,96 M | 128 tokens | Clasificación AG News (4 clases) | Apache 2.0 | Hugging Face, 0 descargas |
| `distilbert-base-uncased` (base sin fine-tuning) | 66,96 M | 512 tokens | Representaciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| `bert-base-uncased` | 110 M | 512 tokens | Representaciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| `text-embedding-3` (OpenAI) | no disponible | no disponible | Embeddings para RAG | Propietaria | API de pago |

La comparativa con `distilbert-base-uncased` y `bert-base-uncased` es directa por arquitectura y tamaño; este modelo añade una cabeza de clasificación específica para AG News. Frente a modelos de embeddings propietarios como `text-embedding-3`, el autor recomienda explícitamente estos últimos para RAG en producción sobre corpus diversos, dado que el fine-tuning aquí es de clasificación y no contrastivo.

## Limitaciones y advertencias

- Entrenado únicamente con noticias en inglés de AG News (titulares y descripciones); el rendimiento puede degradarse en texto no inglés o con jerga moderna.
- Ventana de contexto limitada a 128 tokens, insuficiente para artículos completos o documentos largos.
- Riesgo de confusión entre Business y Sci/Tech en artículos con temática solapada, como se refleja en el F1 de 0,87 de ambas clases.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden de un subconjunto de 2.000 muestras de test, no del conjunto completo.
- El modelo está fine-tuneado con `CrossEntropyLoss` para clasificación; no es un modelo de embeddings contrastivo y no se recomienda para recuperación RAG sobre corpus diversos sin sustituirlo por un modelo de embeddings específico.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan sesgos específicos más allá de los inherentes a AG News y al corpus de noticias históricas en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/tunahanbucakk/distilbert-agnews-classifier
- Demo interactiva (Modal Serverless + Gradio): https://tunahanbucak--distilbert-semantic-search-web-app.us-east.modal.run
- Repositorio GitHub: https://github.com/tunahanbucak/distilbert-semantic-search-
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
