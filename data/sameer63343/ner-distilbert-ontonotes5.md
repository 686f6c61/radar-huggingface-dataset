# Sameer63343/ner-distilbert-ontonotes5

## Resumen

El modelo `Sameer63343/ner-distilbert-ontonotes5` es un DistilBERT afinado para reconocimiento de entidades nombradas (NER) sobre el corpus OntoNotes 5.0. Lo publica el usuario Sameer63343 en Hugging Face y resuelve la tarea de etiquetado de tokens: identificar en texto personas, organizaciones, localizaciones, fechas, cantidades monetarias y otras categorías. Con 65,2 millones de parámetros y un repositorio de 0,3 GB, es un modelo compacto pensado para inferencia rápida en CPU o GPU modesta.

La relevancia práctica está en su tamaño reducido y su licencia MIT, que permiten integrarlo en pipelines de extracción de información sin coste de licencia y con requisitos de hardware mínimos. No es un modelo generativo ni tiene capacidades de razonamiento o tool calling: es un clasificador de tokens puro, y debe evaluarse como tal.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio. Los datos de benchmarks son los publicados por el autor; no se dispone de información sobre la composición exacta del dataset, el proceso de entrenamiento más allá de los hiperparámetros indicados, ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 65.219.365 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento a partir de BERT-base, con aproximadamente la mitad de parámetros que este último. Sobre esa base, el autor añade una cabeza de clasificación de tokens con 37 etiquetas en esquema BIO, que cubren 18 categorías de entidad más la etiqueta O (fuera de entidad). La longitud máxima de secuencia es de 256 tokens, lo que limita el procesamiento a fragmentos cortos de texto.

El afinamiento se realizó sobre OntoNotes 5.0 (versión `tner/ontonotes5` de Hugging Face) durante 2 épocas, con learning rate 2e-5, batch size 16 y optimizador AdamW con la configuración por defecto de Trainer. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de regularización o ajuste adicional. No se menciona RLHF, DPO ni ninguna innovación técnica más allá del propio proceso de destilación de DistilBERT.

## Capacidades

- Reconocimiento de entidades nombradas en inglés: personas, organizaciones, localizaciones, fechas, cantidades monetarias, eventos y otras categorías incluidas en OntoNotes 5.0.
- Etiquetado de tokens con esquema BIO y 37 etiquetas.
- Integración directa con la pipeline `token-classification` de Transformers, incluyendo `aggregation_strategy="simple"` para agrupar subtokens en entidades.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Extracción de entidades en artículos de prensa: dado que OntoNotes 5.0 incluye textos periodísticos, el modelo es adecuado para identificar personas, organizaciones y localizaciones en noticias en inglés, con un F1 de 86,84 % en el conjunto de test del dataset.
- Anonimización de documentos: detección de nombres de personas y organizaciones en textos en inglés antes de aplicar un reemplazo, aprovechando la etiqueta de persona y organización del esquema BIO.
- Enriquecimiento de metadatos en bases documentales: extracción de fechas, cantidades monetarias y localizaciones para poblar índices de búsqueda o campos estructurados en un pipeline ETL.
- Preprocesado para sistemas de búsqueda o RAG: etiquetar entidades en fragmentos de documentos antes de indexarlos, de modo que las consultas puedan filtrarse por entidad detectada.
- Análisis de conversaciones y correos en inglés: identificación de interlocutores, empresas y fechas mencionadas en hilos de correo o tickets de soporte, con inferencia rápida gracias al tamaño reducido del modelo.
- Clasificación de entidades en corpus académicos o jurídicos en inglés: siempre que el dominio se parezca al de OntoNotes; para dominios muy especializados conviene validar el rendimiento antes de producción.
- Prototipado y pruebas de concepto: al ser un modelo de 65 M de parámetros y 0,3 GB, puede ejecutarse en CPU o en una GPU consumer para validar una idea de extracción de información antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el conjunto de test de OntoNotes 5.0:

| Metrica | Valor |
|---|---:|
| Precision | 85,49 % |
| Recall | 88,24 % |
| F1-score | 86,84 % |
| Token accuracy | 97,99 % |

No se han publicado resultados comparativos con otros modelos en la información disponible, ni evaluaciones independientes. Los valores proceden exclusivamente del autor y no se han verificado de forma externa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos, más el overhead del runtime; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso interactivo basta una GPU de gama baja.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp no aplica (no hay GGUF publicado); sí es compatible con endpoints de Hugging Face y con ONNX Runtime si se exporta manualmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por secuencia corta en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en OntoNotes 5.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sameer63343/ner-distilbert-ontonotes5 | 65,2 M | 256 tokens | 86,84 % (autor) | MIT | Hugging Face |
| dslim/bert-base-NER | ~110 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoría (NER en inglés basado en encoders tipo BERT). No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor. La ventaja principal de este modelo frente a alternativas mayores es su tamaño reducido y su licencia MIT; la desventaja es la ventana de contexto de 256 tokens, inferior a la de los modelos BERT-base y RoBERTa-large, que suelen admitir 512.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: no debe esperarse buen rendimiento en castellano ni en otros idiomas.
- Ventana de contexto de 256 tokens: los textos más largos deben fragmentarse, con el riesgo de perder entidades que crucen los límites de fragmento.
- Entrenado sobre OntoNotes 5.0: el rendimiento puede degradarse en dominios especializados (biomedicina, legal, técnico) que difieren de la distribución del corpus.
- Riesgo de alucinación en sentido estricto no aplica (no es generativo), pero sí puede producir falsos positivos y falsos negativos en la detección de entidades.
- Sesgos: la model card no documenta análisis de sesgos; al derivar de OntoNotes 5.0, puede heredar los sesgos de anotación y de distribución del corpus original.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Solo 25 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación del repositorio: 2026-12-02, según los metadatos; conviene verificar la vigencia del artefacto antes de integrarlo.
- No se publican datos sobre el proceso de entrenamiento más allá de los hiperparámetros indicados, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sameer63343/ner-distilbert-ontonotes5
- Dataset utilizado: https://huggingface.co/datasets/tner/ontonotes5
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
