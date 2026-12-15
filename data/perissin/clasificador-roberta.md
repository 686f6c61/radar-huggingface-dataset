# perissin/clasificador-ROBERTA

## Resumen

`perissin/clasificador-ROBERTA` es un modelo de clasificación de texto publicado en Hugging Face por el usuario `perissin`. A pesar del nombre, no está construido sobre RoBERTa sino sobre `distilbert-base-multilingual-cased`, un transformer destilado y multilingüe de 135.328.517 parámetros. El modelo se ha afinado con la librería `transformers` (versión 5.27.1) y el flujo `Trainer` (`generated_from_trainer`), lo que indica un ajuste supervisado estándar sobre un conjunto de datos de clasificación.

El modelo resuelve una tarea de clasificación de texto genérica: recibe una secuencia y devuelve una etiqueta. Su relevancia práctica es limitada fuera del contexto del autor, porque la model card no documenta el dataset de entrenamiento, las etiquetas ni el dominio de aplicación. Se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,5 GB.

La información disponible procede únicamente de los metadatos del Hub y de la model card autogenerada, por lo que numerosos apartados (idiomas, dataset, etiquetas, benchmarks) quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT), base `distilbert-base-multilingual-cased` |
| Parametros totales | 135.328.517 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la arquitectura base DistilBERT admite hasta 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es multilingüe con vocabulario cased, pero la ficha no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Otros metadatos relevantes: pipeline `text-classification`, etiquetas `classification` y `generated_from_trainer`, compatible con `text-embeddings-inference` y `endpoints_compatible`. Descargas: 0. Likes: 0. Creado y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT multilingüe con casing (`distilbert-base-multilingual-cased`), un encoder transformer destilado a partir de BERT multilingüe. El modelo tiene 135.328.517 parámetros y se ha afinado como clasificador de secuencias mediante la clase `Trainer` de `transformers`.

Los hiperparámetros declarados en la model card son: learning rate 5e-05, `train_batch_size` 8, `eval_batch_size` 16, `gradient_accumulation_steps` 4 (batch total efectivo 32), semilla 42, optimizador `ADAMW_TORCH_FUSED` con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, 2 épocas y precisión mixta nativa (Native AMP). El dataset de entrenamiento aparece como `None` en la model card, por lo que no se conoce su composición, tamaño ni número de tokens. No se menciona RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto de secuencia única (pipeline `text-classification`).
- Modelo encoder multilingüe heredado del base, aunque la ficha no declara idiomas concretos.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-turno.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio.
- No se documenta la lista de etiquetas de salida ni el número de clases.

## Casos de uso

- Filtrado de spam o contenido no deseado: el modelo puede clasificar mensajes cortos en un pipeline de moderación, siempre que se conozca la taxonomía de etiquetas con la que se afinó (no documentada).
- Enrutamiento de tickets de soporte: clasificar la categoría de una incidencia entrante para asignarla a un equipo, aprovechando el carácter multilingüe del modelo base.
- Análisis de sentimiento en reseñas: clasificación binaria o multiclase de opiniones, adecuada por el bajo coste de inferencia de un DistilBERT.
- Detección de intención en un chatbot: etiquetar la intención del usuario antes de derivar a un flujo concreto.
- Moderación de comentarios en plataformas UGC: clasificación rápida en CPU o GPU pequeña para decidir si un comentario requiere revisión humana.
- Clasificación de documentos cortos (asuntos de correo, titulares): tarea típica de un encoder destilado con buena relación coste/precisión.
- Etiquetado previo en pipelines de datos: preanotar grandes volúmenes de texto para revisión posterior.

En todos los casos, la aplicación real depende de conocer las etiquetas del ajuste, dato que la model card no proporciona; habría que inspeccionar `config.json` o el tokenizer para recuperar el número de clases.

## Benchmarks y rendimiento

La model card declara métricas de evaluación del ajuste (no benchmarks estándar como MMLU o GLUE):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0.0252 |
| Accuracy (evaluacion final) | 0.9954 |
| Loss (epoca 1) | 0.0872 |
| Accuracy (epoca 1) | 0.9796 |

El `model-index` del Hub aparece con `results: []`, es decir, sin resultados de benchmarks estándar publicados. No se han publicado resultados de benchmarks comparables (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,54 GB solo de pesos (135 M de parámetros), más overhead de activaciones; en FP16/BF16 alrededor de 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU.
- GPU recomendadas para producción de alto throughput: T4, L4, A10, A100 o H100, aunque el modelo es pequeño y no requiere aceleradores de gama alta.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (marcado como compatible), y en general cualquier servidor compatible con modelos encoder de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (135 M de parámetros) se espera latencia de milisegundos por secuencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `perissin/clasificador-ROBERTA` | 135.328.517 | No disponible | Apache 2.0 | Fine-tune de DistilBERT multilingüe; etiquetas y dataset no documentados |
| `distilbert-base-multilingual-cased` | 135 M aprox. | 512 tokens | Apache 2.0 | Modelo base sin ajustar; requiere cabecera de clasificación |
| `bert-base-multilingual-cased` | 178 M aprox. | 512 tokens | Apache 2.0 | Encoder multilingüe de referencia, más grande que DistilBERT |
| `xlm-roberta-base` | 278 M aprox. | 512 tokens | MIT | Encoder multilingüe alternativo, mayor tamaño |

La comparativa se limita a encoders multilingües de la misma familia; no hay datos de rendimiento del modelo afinado frente a estas alternativas más allá del accuracy declarado sobre su propio conjunto de evaluación.

## Limitaciones y advertencias

- La model card está autogenerada y sin completar: no documenta dataset, etiquetas, dominio ni usos previstos.
- El nombre del repositorio menciona "ROBERTA" pero el modelo base es DistilBERT; conviene no asumir arquitectura RoBERTa.
- El accuracy de 0.9954 corresponde a un conjunto de evaluación no descrito; no es extrapolable a otros dominios y sugiere un posible sobreajuste o un dataset muy sencillo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- No se declaran idiomas soportados; el modelo base es multilingüe, pero el ajuste puede haber degradado el rendimiento en idiomas no representados en el dataset.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el usuario debe verificar el cumplimiento de la licencia del modelo base.
- Para producción, es imprescindible recuperar la configuración de etiquetas (`id2label`) y validar el modelo sobre datos propios antes de desplegarlo.
- Sin descargas ni likes en el Hub: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/perissin/clasificador-ROBERTA
- Modelo base: https://huggingface.co/distilbert-base-multilingual-cased
