# TheVeryhim/bert-base-uncased-finetuned-mrpc

## Resumen

`bert-base-uncased-finetuned-mrpc` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `google-bert/bert-base-uncased` sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo publica el usuario TheVeryhim en Hugging Face bajo licencia Apache 2.0. La tarea consiste en determinar si dos frases son paráfrasis semánticas entre sí (equivalencia de significado), devolviendo una etiqueta binaria: 0 = no equivalentes, 1 = equivalentes.

El modelo es un `BertForSequenceClassification` estándar: la arquitectura BERT base (encoder transformer de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención) con la representación del token [CLS] seguida de una capa de pooling y una cabeza lineal de clasificación. Cuenta con 109.483.778 parámetros totales y un repositorio de 0,4 GB en formato safetensors.

Es relevante como ejemplo de ajuste fino ligero y reproducible con búsqueda de hiperparámetros (Optuna, TPE) sobre un subconjunto del conjunto de entrenamiento, con resultados de validación documentados y una desviación estándar reportada entre semillas. No es un modelo de propósito general: es un clasificador especializado de paráfrasis en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, 12 capas, 768 dim., 12 cabezas) con cabeza de clasificación de secuencia |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de BERT base); entrenado con max_length = 96 |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según artefacto; no se documentan variantes GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer encoder de tipo BERT base preentrenada por Google y ajustada por el autor. La cabeza de clasificación es `[CLS] + pooler + linear head`, el esquema estándar de `BertForSequenceClassification` para clasificación binaria de pares de frases. La entrada se construye con `tokenizer(sentence1, sentence2, truncation=True, max_length=96)`.

El ajuste fino se realizó sobre el conjunto de entrenamiento de MRPC, con una búsqueda de hiperparámetros mediante Optuna (sampler TPE) sobre una partición estratificada del 10 % del conjunto de entrenamiento usada como dev. Los hiperparámetros seleccionados fueron: learning rate 4,415e-05, 3 épocas, longitud máxima de secuencia 96, dropout del clasificador 0,039, batch size 32, weight decay 0,01, warm-up lineal del 10 % y semilla 42. La evaluación se realizó sobre la partición oficial de validación de MRPC, empleada como conjunto de test. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste fino supervisado convencional con función de pérdida de entropía cruzada binaria.

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones son equivalentes semánticamente (paráfrasis) o no.
- Detección de paráfrasis en inglés, con salida de etiqueta 0 (not_equivalent) o 1 (equivalent).
- Comprensión semántica de pares de frases a nivel de representación contextual (encoder bidireccional).
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes ni planificación.
- Capacidad multilingüe limitada al inglés (modelo base uncased en inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de duplicados y near-duplicates en bases de datos documentales: dado un par de frases, el modelo devuelve la probabilidad de equivalencia semántica, lo que permite deduplicar FAQs, tickets o artículos con reformulaciones distintas.
- Agrupación de preguntas frecuentes: comparar cada pregunta entrante contra el catálogo de preguntas existentes y fusionar las que el modelo clasifique como equivalentes.
- Evaluación de sistemas de resumen o traducción: medir si una frase candidata es semánticamente equivalente a una referencia, como métrica auxiliar de calidad.
- Moderación de contenido y detección de reformulaciones evasivas: identificar si un mensaje reescrito mantiene el mismo significado que uno previamente marcado.
- Análisis de similitud en atención al cliente: emparejar la consulta de un usuario con respuestas o artículos de la base de conocimiento ya redactados con otras palabras.
- Filtrado en pipelines de datos de entrenamiento: detectar pares de ejemplos casi idénticos para reducir redundancia en corpus supervisados.
- Verificación de consistencia en bases de conocimiento: comprobar si dos descripciones de una misma entidad son equivalentes semánticamente.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre MRPC (GLUE), con validación oficial usada como test:

| Conjunto | Accuracy | F1 |
|---|---|---|
| dev (10 % del train) | 0,8447 | 0,8862 |
| MRPC validation (test) | 0,8505 | 0,8943 |

Estabilidad entre semillas [42, 43, 44]: accuracy de test 0,8578 ± 0,0107.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en fp32 (109 M parámetros), aproximadamente 0,25 GB en fp16 y menos de 0,2 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para cargas moderadas.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, así como en portátiles con iGPU recientes.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, Text Embeddings Inference (para variantes de embedding), FastAPI + transformers para servicio HTTP. No se documentan artefactos GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por par de frases en GPU moderna y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheVeryhim/bert-base-uncased-finetuned-mrpc | 109,5 M | 512 (entrenado a 96) | Clasificación de paráfrasis (MRPC) | apache-2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base preentrenado (MLM) | apache-2.0 | Hugging Face |
| RoBERTa-base ajustado en MRPC (referencia GLUE) | ~125 M | 512 | Clasificación de paráfrasis | MIT (modelo base) | Hugging Face |
| Sentence-transformers all-MiniLM-L6-v2 | 22,7 M | 256 | Similitud semántica por embeddings | apache-2.0 | Hugging Face |

La comparación de rendimiento con alternativas concretas no está disponible en la información proporcionada; los resultados publicados de referencia en MRPC para BERT base ajustado suelen situarse en torno a 0,84-0,88 de accuracy, pero no se dispone de cifras verificadas de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- El modelo solo clasifica pares de frases en inglés; no genera texto ni responde preguntas.
- La longitud de entrada efectiva es de 96 tokens por par; frases más largas se truncan y pueden perder información relevante.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, especialmente en pares con solapamiento léxico alto pero significado distinto.
- Sesgos heredados del corpus MRPC y de BERT base: el corpus MRPC procede de noticias en inglés y puede no representar dominios técnicos, legales o conversacionales.
- El conjunto de validación oficial de MRPC se usó como test, por lo que las cifras reportadas pueden estar optimistas respecto a una evaluación en un conjunto externo.
- El ajuste fino se hizo con una búsqueda de hiperparámetros sobre el 10 % del train como dev; el rendimiento en dominios distintos al de MRPC no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base BERT también es Apache 2.0; conviene revisar las condiciones del dataset GLUE/MRPC para usos derivados.
- Descargas muy bajas (28) y sin likes: no hay evidencia de uso en producción ni validación independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TheVeryhim/bert-base-uncased-finetuned-mrpc
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
- Optuna (búsqueda de hiperparámetros): https://optuna.org
