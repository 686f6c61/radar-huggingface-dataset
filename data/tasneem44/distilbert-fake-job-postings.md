# tasneem44/distilbert-fake-job-postings

## Resumen

`tasneem44/distilbert-fake-job-postings` es un modelo de clasificación de texto publicado en Hugging Face por el usuario tasneem44, orientado por su nombre a la detección de ofertas de empleo fraudulentas. Está construido sobre la arquitectura DistilBERT, una versión destilada de BERT con 66.955.010 parámetros, y se distribuye en formato safetensors dentro de la librería transformers con pipeline `text-classification`.

El modelo es relevante como ejemplo de ajuste fino ligero para una tarea binaria o multiclase muy concreta (clasificación de anuncios de empleo), un caso de uso frecuente en moderación de marketplaces laborales. Su tamaño reducido permite inferencia en CPU y en GPU de consumo, y es compatible con Text Embeddings Inference y endpoints de Hugging Face.

La model card está generada automáticamente y no contiene información sustantiva: no documenta datos de entrenamiento, métricas, licencia ni idiomas. Cualquier evaluación en producción debe hacerse con cautela y validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar admite hasta 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base (paper arXiv:1910.09700). El recuento de parámetros del Hub (66.955.010) es coherente con un cabezal de clasificación añadido sobre el backbone DistilBERT (~66,9 M), lo que sugiere una tarea de clasificación por secuencia.

No hay información en la model card sobre el conjunto de datos de ajuste fino, el número de épocas, la composición del dataset, el régimen de precisión ni si se aplicó algún tipo de optimización posterior. Tampoco se documenta el número de clases ni la nomenclatura de las etiquetas de salida.

## Capacidades

- Clasificación de texto por secuencia (pipeline `text-classification`).
- Detección de ofertas de empleo fraudulentas, según indica el identificador del modelo (no verificado con documentación).
- Inferencia rápida en CPU y GPU gracias al tamaño reducido del modelo.
- Compatible con la librería transformers y con Text Embeddings Inference.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Moderación de ofertas de empleo en portales y marketplaces: el modelo clasifica cada anuncio como fraudulento o legítimo antes de publicarlo, reduciendo la exposición de candidatos a estafas.
- Filtrado previo en agregadores de empleo: se ejecuta como paso de cribado sobre miles de anuncios al día, descartando los sospechosos para revisión humana.
- Sistemas de alerta para usuarios: integrado en un backend, puede etiquetar ofertas sospechosas y mostrar avisos al candidato antes de que aplique.
- Análisis de reputación de plataformas: procesamiento batch de anuncios históricos para medir la prevalencia de fraude en un portal concreto.
- Investigación académica sobre fraude laboral: como baseline ligero para comparar con modelos más grandes en tareas de detección de ofertas falsas.
- Pipelines de anonimización y triaje: combinado con reglas heurísticas, prioriza qué anuncios requieren revisión manual en equipos de confianza y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090), T4, A10 o incluso CPU moderna para lotes pequeños.
- Cabe en GPU de consumo y en CPU; el cuello de botella será el throughput de preprocesado, no la memoria.
- Opciones de despliegue: transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face; también es convertible a ONNX o a formatos GGUF mediante herramientas externas, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tasneem44/distilbert-fake-job-postings | 66,9 M | no disponible | Clasificacion de ofertas de empleo | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base generalista | MIT | Hugging Face |

La comparativa se limita a modelos base de tamaño similar porque no se dispone de información sobre alternativas específicas de detección de fraude en ofertas de empleo en la documentación proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta datos de entrenamiento, métricas ni evaluación: no es posible verificar la calidad del ajuste fino.
- No se especifica la licencia, por lo que el uso comercial queda sin garantías legales claras.
- No se declaran los idiomas soportados; si el ajuste se hizo con datos en inglés (lo habitual en DistilBERT), el rendimiento en castellano será probablemente pobre.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos en la detección de fraude, con impacto directo en candidatos y empresas.
- Sesgos: al no documentarse el dataset, no se puede evaluar el sesgo respecto a sectores, países o tipos de contrato.
- Longitud máxima de entrada limitada a 512 tokens en arquitecturas DistilBERT estándar (no confirmado en la ficha), lo que puede truncar descripciones largas de ofertas.
- No apto para tareas generativas, razonamiento ni uso como modelo conversacional.
- Recomendación: validar con un conjunto etiquetado propio antes de cualquier despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tasneem44/distilbert-fake-job-postings
- Paper de DistilBERT referenciado en los tags: https://arxiv.org/abs/1910.09700
