# SarthakCh01/intent_model

## Resumen

`SarthakCh01/intent_model` es un modelo de clasificación de texto obtenido por fine-tuning de `distilbert-base-uncased`, la variante destilada de BERT con 6 capas y 66 millones de parámetros. Lo publica el usuario SarthakCh01 en Hugging Face y su propósito declarado es la clasificación de intenciones (intent classification), una tarea típica en sistemas de atención al cliente, asistentes conversacionales y enrutamiento de peticiones en pipelines de NLP.

El modelo tiene 67.012.685 parámetros en formato safetensors y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPUs de consumo. La model card es la generada automáticamente por el `Trainer` de Transformers y no documenta el dataset de entrenamiento (aparece como `None`), los idiomas soportados ni los usos previstos, por lo que buena parte de las especificaciones habituales no están disponibles.

Su relevancia práctica es limitada pero concreta: sirve como clasificador de intenciones de bajo coste con una precisión declarada del 91,03% y un F1 de 0,9094 sobre un conjunto de evaluación no especificado. Es un artefacto útil para prototipado rápido de clasificación de intenciones, pero no debe considerarse un modelo de propósito general ni un sistema conversacional completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 67.012.685 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (safetensors en fp32; cuantización dinámica INT8 posible vía PyTorch/ONNX, no documentada) |
| Idiomas soportados | No disponible (el modelo base es `uncased` en inglés; la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. La cabeza de clasificación se ha reentrenado para la tarea de clasificación de intenciones, con un número de etiquetas no especificado en la model card.

Los hiperparámetros de entrenamiento sí están documentados: learning rate de 2e-5, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 6 épocas. El entrenamiento se realizó con Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición del dataset (figura como `None`), ni si hubo técnicas de alineación como RLHF o DPO. Tampoco hay innovaciones técnicas destacables más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto en categorías de intención (número de clases no especificado).
- Salida de etiqueta predicha con distribución de probabilidad sobre las clases.
- Inferencia ligera: 67 millones de parámetros, apto para CPU y GPUs de consumo.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no documentadas; el modelo base es de vocabulario inglés `uncased`.

## Casos de uso

- Enrutamiento de intenciones en atención al cliente: clasificar el mensaje entrante de un usuario en categorías como "consulta de facturación", "cancelación" o "soporte técnico" para dirigirlo al flujo o agente adecuado, aprovechando el bajo coste computacional del modelo.
- Clasificación de tickets de soporte: etiquetar automáticamente tickets en un helpdesk para priorización y asignación a equipos, con inferencia en CPU que evita costes de GPU.
- Detección de intención en chatbots de reglas: actuar como primer clasificador antes de un sistema basado en reglas o de un LLM más caro, reduciendo el número de llamadas al modelo grande.
- Moderación y triaje de formularios: clasificar el motivo de contacto en formularios web o correos para poblar campos estructurados en un CRM.
- Prototipado rápido de clasificadores: servir como baseline entrenable en minutos para validar una taxonomía de intenciones antes de invertir en un modelo mayor.
- Filtrado previo en pipelines de búsqueda: clasificar la intención de una consulta para decidir si se resuelve con búsqueda léxica, búsqueda semántica o generación.
- Análisis de conversaciones grabadas: etiquetar transcripciones de turnos de usuario por intención para analítica de producto o detección de fricción.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación (dataset no especificado). El `model-index` no incluye resultados adicionales.

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,3476 |
| Accuracy | 0,9103 |
| F1 | 0,9094 |

Evolución por época según la model card:

| Epoca | Validation loss | Accuracy | F1 |
|---|---|---|---|
| 1 | 1,9766 | 0,7243 | 0,6894 |
| 2 | 0,8527 | 0,8461 | 0,8301 |
| 3 | 0,5234 | 0,8894 | 0,8855 |
| 4 | 0,4077 | 0,9047 | 0,9040 |
| 5 | 0,3641 | 0,9093 | 0,9079 |
| 6 | 0,3476 | 0,9103 | 0,9094 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos (67 M parámetros × 4 bytes), más activaciones; en la práctica menos de 1 GB.
- En cuantización INT8 dinámica: en torno a 70 MB de pesos, aunque no está documentada oficialmente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problema.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, GTX 1650, e incluso en Raspberry Pi o entornos serverless con CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (según tags), ONNX Runtime, o exportación a TorchScript. No se documenta soporte específico de vLLM, llama.cpp u Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por lote en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SarthakCh01/intent_model` | 67 M | 512 (no confirmado) | Clasificación de intenciones | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| `bert-base-uncased` | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| `roberta-base` | 125 M | 512 | Modelo base (MLM) | MIT | Hugging Face |

La comparación se limita a los modelos base de la misma familia, ya que no se dispone de información sobre clasificadores de intenciones comparables publicados por el mismo autor ni sobre resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento (aparece como `None`), lo que impide evaluar sesgos, cobertura de clases y dominios.
- No se especifica el número ni los nombres de las etiquetas de intención, por lo que el modelo no es reutilizable directamente sin inspeccionar `config.json`.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas: no declarados; el modelo base es inglés `uncased`, por lo que el rendimiento en castellano es incierto y probablemente pobre.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de datos.
- Modelo con 24 descargas y 0 likes: sin validación por parte de la comunidad; no recomendable como dependencia crítica en producción sin evaluación propia.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), lo que reduce la trazabilidad del entrenamiento.
- Fecha de creación inusual (2026-12-02) en los metadatos; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SarthakCh01/intent_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
