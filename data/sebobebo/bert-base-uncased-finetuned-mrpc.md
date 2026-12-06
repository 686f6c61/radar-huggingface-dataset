# sebobebo/bert-base-uncased-finetuned-mrpc

## Resumen

`sebobebo/bert-base-uncased-finetuned-mrpc` es un ajuste fino de BERT base (versión uncased) sobre la tarea de clasificación de pares de frases del corpus MRPC (Microsoft Research Paraphrase Corpus). Lo publica el usuario `sebobebo` como un artefacto derivado del entrenador de Hugging Face, con 109.483.778 parámetros y un peso de repositorio de 0,4 GB. No es un modelo de nueva generación ni un lanzamiento de laboratorio: es un checkpoint de clasificación binaria entrenado para decidir si dos oraciones son paráfrasis.

El modelo resuelve un problema acotado y clásico: la detección de equivalencia semántica entre pares de textos. Su relevancia es, por tanto, la de un baseline de referencia para tareas de sentence-pair classification, útil para evaluación rápida de pipelines, comparación de técnicas de ajuste fino o como componente ligero en sistemas de deduplicación y filtrado.

La información publicada por el autor es mínima: la model card fue generada automáticamente y no documenta el dataset exacto, los idiomas ni los usos previstos. Los únicos datos verificables son la arquitectura heredada (BERT base, transformer encoder de 12 capas), el número de parámetros y las métricas de validación reportadas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, uncased) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base admite típicamente 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión completa) |
| Idiomas soportados | no disponible (el modelo base es predominantemente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base uncased: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con una cabeza de clasificación de una sola etiqueta añadida sobre el token `[CLS]`. El modelo base es `google-bert/bert-base-uncased` y el ajuste se realizó con la librería Transformers (versión 5.24.0), PyTorch 2.14.1 y Datasets 4.8.5.

Los hiperparámetros documentados son: learning rate 2,6176655097040075e-05, batch de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 4 épocas y entrenamiento con precisión mixta nativa (AMP). El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; en una tarea de clasificación supervisada como MRPC estos pasos no son habituales. No se documenta ninguna innovación técnica adicional (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Clasificación binaria de pares de frases: determina si dos oraciones son paráfrasis (etiqueta positiva) o no.
- Extracción de embeddings contextuales del encoder BERT, reutilizables para tareas de similitud semántica.
- Ajuste fino posterior sobre otras tareas de clasificación o de sentence-pair classification.
- Procesamiento de texto en inglés, heredado del modelo base uncased.
- No dispone de generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para uso agéntico ni para conversaciones multi-turno.
- Capacidades multilingües: no disponibles; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Detección de paráfrasis en pipelines de datos: el modelo clasifica pares de oraciones y puede integrarse en procesos de deduplicación de preguntas frecuentes o de títulos de noticias, donde dos formulaciones distintas expresan el mismo contenido.
- Filtrado de duplicados en bases de conocimiento: dado un par de entradas candidatas, el clasificador decide si son equivalentes semánticamente antes de fusionarlas, reduciendo coste frente a comparaciones manuales.
- Evaluación de sistemas de reescritura o resumen: se compara la salida de un generador con la referencia original para medir si preserva el significado, usando la probabilidad de la etiqueta positiva como señal.
- Baseline en experimentos de ajuste fino: sirve como punto de partida reproducible (semilla 42, hiperparámetros documentados) para comparar técnicas de entrenamiento sobre MRPC.
- Componente ligero en sistemas de moderación o agrupación de incidencias: agrupa tickets de soporte con texto similar para enrutarlos al mismo equipo, dado su bajo coste computacional (109 M de parámetros).
- Extracción de características para recuperación semántica: los embeddings del encoder pueden alimentar un índice vectorial en buscadores internos, aunque para producción conviene un modelo específico de embeddings.
- Validación de pares pregunta-respuesta en sistemas de QA: comprobar si una respuesta candidata reformula correctamente la pregunta de referencia.

## Benchmarks y rendimiento

La model card declara una única métrica en el conjunto de evaluación: pérdida 0,4414 y accuracy 0,8554. El model-index no contiene resultados adicionales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable en un modelo de clasificación.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,4414 |
| Accuracy (evaluacion) | 0,8554 |

Evolución por época reportada por el autor:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 115 | 0,5728 | 0,4710 | 0,8015 |
| 2.0 | 230 | 0,3814 | 0,3658 | 0,8505 |
| 3.0 | 345 | 0,2287 | 0,4227 | 0,8529 |
| 4.0 | 460 | 0,1366 | 0,4414 | 0,8554 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (109,5 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB en total.
- En FP16/BF16 los pesos ocupan unos 0,22 GB; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para lotes grandes conviene una GPU con más memoria, pero el modelo no la exige.
- Cabe en CPU para inferencia por lotes pequeños; el throughput será menor pero suficiente para clasificación offline.
- Opciones de despliegue: Transformers con PyTorch, Text Embeddings Inference (el repo está marcado como compatible con endpoints), ONNX Runtime y despliegues serverless en Hugging Face Inference Endpoints. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebobebo/bert-base-uncased-finetuned-mrpc | 109,5 M | no disponible | Clasificación de pares (MRPC) | apache-2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | apache-2.0 | Hugging Face |
| RoBERTa base ajustado en MRPC (referencia de la literatura) | ~125 M | 512 tokens | Clasificación de pares (MRPC) | MIT (repo original) | Hugging Face |
| DistilBERT ajustado en MRPC | ~66 M | 512 tokens | Clasificación de pares (MRPC) | apache-2.0 | Hugging Face |

No se dispone de métricas comparativas verificadas para estas alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card fue generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos; el autor indica "More information needed" en varias secciones.
- El modelo está entrenado sobre MRPC, un corpus en inglés; su rendimiento fuera de ese dominio o idioma no está validado.
- Riesgo de sobreajuste al dominio de paráfrasis de noticias: la accuracy de validación se estabiliza en la época 4 mientras la pérdida de validación repunta (0,3658 en la época 2 frente a 0,4414 en la 4), lo que sugiere que el checkpoint final no es necesariamente el mejor.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negaciones.
- Sesgos heredados de BERT base uncased: el modelo base se entrenó con corpus web y puede reflejar sesgos de género, raza o ideología presentes en esos datos.
- Licencia apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base y del dataset MRPC original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación externa.
- No se publican pesos cuantizados ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/sebobebo/bert-base-uncased-finetuned-mrpc
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Dataset MRPC (referencia): https://huggingface.co/datasets/glue
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
