# yhavinga/dmbert-230m-fineweb2-optout

## Resumen

dmbert-230m-fineweb2-optout es un codificador (encoder) Transformer de tipo ModernBERT para neerlandés, desarrollado por yhavinga y publicado bajo licencia Apache 2.0. Se trata de un modelo base entrenado desde cero con modelado de lenguaje enmascarado (MLM) sobre la porción neerlandesa del corpus FineWeb-2, tras eliminar los documentos de sitios que habían reservado sus derechos de minería de texto y datos y tras sustituir por marcadores de posición varios tipos de datos personales. El objetivo es ofrecer un encoder neerlandés moderno, con atención rotatoria y ventanas locales, que sirva como base para tareas de clasificación, etiquetado de tokens, question answering extractivo y recuperación.

El modelo tiene 22 capas, tamaño oculto de 1.024, 16 cabezas de atención y un tamaño intermedio de 1.536, con un total de 230.110.592 parámetros reales (el Hub muestra unos 263M porque la matriz de embeddings se almacena dos veces al estar atada a la capa de salida). Se entrenó con secuencias de hasta 1.024 tokens y unos 163.300 millones de tokens, lo que supone aproximadamente 2,2 pasadas sobre el corpus, usando JAX/Flax sobre un Cloud TPU v4-32.

Su relevancia radica en dos factores: por un lado, aplica un filtrado explícito de reservas de minería de texto y datos (opt-out), lo que lo hace interesante para equipos que necesitan un encoder con mayor cautela respecto a los datos de preentrenamiento; por otro, emplea la arquitectura ModernBERT, que combina atención global y local alterna para reducir coste computacional frente a encoders clásicos como BERT o RoBERTa. El modelo se distribuye en float32 con safetensors y un tokenizador SentencePiece BPE de 32.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT: encoder Transformer pre-norm, RoPE, GeGLU, sin sesgos en el encoder, atención local y global alterna |
| Parametros totales | 230.110.592 (el Hub muestra ~263M por el almacenamiento duplicado de la matriz de embeddings atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; `max_position_embeddings` de 8.192 como límite arquitectónico, no entrenado |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT descrita en el paper arXiv:2412.13663. Consta de 22 capas con tamaño oculto de 1.024, 16 cabezas de atención de dimensión 64 y tamaño intermedio de 1.536. La atención es global en cada tercera capa (capas 0, 3, …, 21) y de ventana deslizante de 128 tokens en el resto. Usa embeddings posicionales rotatorios con base 160.000 en las capas globales y 10.000 en las locales, activación GeGLU y elimina los términos de sesgo en el encoder. La cabeza de MLM es una capa densa con GELU y LayerNorm, seguida del decodificador atado a los embeddings de entrada con un sesgo.

El preentrenamiento se realizó desde cero con modelado de lenguaje enmascarado sobre la parte neerlandesa de FineWeb-2, tras eliminar los documentos de sitios con reserva de minería de texto y datos detectada en noviembre de 2026 y tras reemplazar varios tipos de datos personales por marcadores. Se procesaron unos 163.300 millones de tokens en secuencias de hasta 1.024 tokens, lo que equivale a unas 2,2 pasadas sobre el corpus. El entrenamiento se ejecutó con JAX/Flax en un Cloud TPU v4-32. El tokenizador es SentencePiece BPE de tipo Llama (`LlamaTokenizerFast`) con byte fallback y 32.000 tokens, ampliado con `<mask>` (id 32.000) y 127 tokens sin uso hasta 32.128 entradas. No se menciona en la información disponible el uso de RLHF, DPO ni otras fases de alineamiento, algo coherente con un modelo base de tipo encoder.

## Capacidades

- Generación de texto enmascarado (fill-mask) en neerlandés, con ejemplos como completar "Amsterdam is de<mask>van Nederland." con "hoofdstad" (0,998).
- Codificación contextual de texto neerlandés para tareas posteriores de clasificación de secuencias.
- Etiquetado de tokens (token classification), adecuado para NER, POS tagging y tareas similares tras fine-tuning.
- Question answering extractivo tras fine-tuning sobre datasets de lectura comprensiva.
- Recuperación de información (retrieval) y representaciones densas tras ajuste, dado que es un encoder base.
- Soporte de pares de secuencias (sentence pairs) con el formato `<s> A <s> B`, útil para NLI y similitud semántica.
- Offsets de caracteres exactos con `return_offsets_mapping=True`, útil para alinear predicciones con el texto original.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es un encoder, no un modelo generativo.

## Casos de uso

- Clasificación de documentos neerlandeses: tras fine-tuning con `AutoModelForSequenceClassification`, puede usarse para moderación de contenido, filtrado de spam o categorización de tickets, aprovechando su ventana de 1.024 tokens y su entrenamiento sobre un corpus web amplio.
- Reconocimiento de entidades nombradas (NER) en neerlandés: con `AutoModelForTokenClassification` y los offsets exactos del tokenizador, se pueden extraer personas, organizaciones y localizaciones alineadas con el texto original.
- Question answering extractivo sobre documentación administrativa neerlandesa: fine-tuning sobre SQuAD-style permite responder preguntas localizando el fragmento relevante en contratos, normativas o manuales.
- Búsqueda semántica y recuperación: como encoder base, puede ajustarse con objetivos de similitud o contrastivos para construir índices vectoriales de contenido neerlandés, con la ventaja de un coste de inferencia contenido frente a decoders grandes.
- Análisis de sentimiento y clasificación de reseñas: el modelo se ha evaluado en SICK-NL y tareas afines; con fine-tuning ligero puede clasificar opiniones en comercio electrónico o encuestas.
- Detección de datos personales y anonimización: dado que el preentrenamiento sustituyó datos personales por marcadores, es una base razonable para pipelines de etiquetado y redacción de información sensible en neerlandés.
- Filtrado de corpus para minería de texto: equipos que construyen datasets pueden usar el modelo como clasificador de calidad o de temática sobre texto neerlandés extraído de la web.

## Benchmarks y rendimiento

La model card menciona que el modelo se incluye en una evaluación y en una prueba de memorización junto con `dmbert-230m-culturax`, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,1 GB (tamaño del repo), por lo que la inferencia cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre, incluyendo GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: para fine-tuning, una RTX 3090, RTX 4090, A100 o H100 permiten lotes mayores y secuencias de 1.024 tokens con comodidad; para inferencia, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más; incluso en CPU la inferencia es viable para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma habitual a encoders de fill-mask, TGI es compatible con modelos de embedding y clasificación, y ONNX Runtime o TorchScript son alternativas para producción de baja latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 230M parámetros y secuencias de 1.024 tokens, se espera un throughput alto en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| dmbert-230m-fineweb2-optout | 230M | 1.024 entrenado (8.192 arquitectónico) | Neerlandés | Apache 2.0 | Preentrenado sobre FineWeb-2 con filtrado opt-out |
| dmbert-230m-culturax | 230M | 1.024 entrenado (8.192 arquitectónico) | Neerlandés | Apache 2.0 | Misma arquitectura y receta, preentrenado sobre CulturaX sin filtrado opt-out |
| BERT-base neerlandés (p. ej. BERTje) | ~110M | 512 | Neerlandés | Varía según versión | Arquitectura BERT clásica, sin RoPE ni atención local |
| ModernBERT-base (multilingüe/inglés) | ~149M | 8.192 | Inglés principalmente | Apache 2.0 | Referencia arquitectónica; no específico de neerlandés |

La comparación directa con BERTje o RobBERT no está cubierta con cifras en la información disponible; la model card solo menciona la evaluación conjunta con `dmbert-230m-culturax`.

## Limitaciones y advertencias

- Es un modelo base: no está instruido ni alineado, por lo que su uso directo en producción requiere fine-tuning para la tarea concreta.
- La longitud de contexto entrenada es de 1.024 tokens; aunque `max_position_embeddings` sea 8.192, no se ha entrenado para secuencias más largas y el rendimiento puede degradarse por encima de 1.024.
- El tokenizador trunca por la izquierda por defecto (`truncation_side="left"`), lo que puede descartar el inicio del texto si no se ajusta manualmente.
- El formato de la máscara afecta mucho al resultado: escribir `de<mask>van` sin espacios reproduce el preentrenamiento, mientras que `de <mask> van` introduce tokens no vistos y degrada las predicciones.
- Solo cubre neerlandés; su uso en otros idiomas no está respaldado por el entrenamiento.
- Riesgo de sesgos heredados del corpus web FineWeb-2, pese al filtrado de reservas de minería de texto y a la sustitución de datos personales.
- Riesgo de alucinación limitado en tanto que encoder, pero pueden aparecer predicciones plausibles incorrectas en fill-mask y en tareas generativas derivadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo derivado del filtrado opt-out, que debe verificarse por el usuario.
- No se han publicado cifras de benchmarks ni de memorización en la información disponible, lo que limita la evaluación objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
- Modelo relacionado (CulturaX): https://huggingface.co/yhavinga/dmbert-230m-culturax
- Tokenizador: https://huggingface.co/yhavinga/dutch-llama-tokenizer
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper FineWeb-2 (referencia arXiv:2405.18392): https://arxiv.org/abs/2405.18392
- Paper de referencia sobre tokenización/byte fallback (arXiv:1910.00896): https://arxiv.org/abs/1910.00896
