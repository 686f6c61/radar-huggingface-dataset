# sebobebo/bert-base-uncased-finetuned-mrpc-run_1

## Resumen

`sebobebo/bert-base-uncased-finetuned-mrpc-run_1` es un ajuste fino de BERT base (versión uncased) sobre la tarea de clasificación de pares de frases MRPC (Microsoft Research Paraphrase Corpus), dentro del conjunto de tareas GLUE. Lo publica el usuario `sebobebo` como artefacto derivado del `Trainer` de Hugging Face, con fines aparentemente experimentales o de aprendizaje: la model card está generada automáticamente y deja sin cubrir secciones clave como descripción, usos previstos y datos de entrenamiento.

El modelo es un transformer encoder de tipo BERT con 109.483.778 parámetros, 12 capas y representaciones de 768 dimensiones (arquitectura estándar de `bert-base-uncased`). Su única tarea es clasificar si dos frases son paráfrasis (2 clases). No es un modelo generativo ni soporta tool calling ni razonamiento multi-paso.

Su relevancia es limitada: se trata de un checkpoint de bajo perfil con 155 descargas y 1 like, útil como referencia de un ajuste fino estándar sobre MRPC o como ejemplo de resultados de entrenamiento (accuracy 0.8015 en validación), pero no como componente de producción. La licencia Apache 2.0 permite uso comercial del artefacto, aunque las limitaciones del modelo base y la falta de documentación desaconsejan su uso directo en sistemas críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, tipo `BertForSequenceClassification`) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de `bert-base-uncased`; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés, pero la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo con `transformers`; también tensorboard) |

## Arquitectura y entrenamiento

BERT base es un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y 110 millones de parámetros. El modelo se ajustó para clasificación de secuencias con dos etiquetas (paráfrasis / no paráfrasis). La model card no documenta el dataset exacto ("unknown dataset"), aunque por el nombre y la métrica (accuracy sobre MRPC) se infiere que se entrenó sobre el split de entrenamiento de MRPC de GLUE.

Los hiperparámetros declarados son: learning rate 2e-5, batch size de entrenamiento y evaluación 32, 2 épocas, optimizador AdamW (variante `ADAMW_TORCH_FUSED`, betas 0.9/0.999, epsilon 1e-8), scheduler lineal y semilla 42. El entrenamiento consta de 230 pasos totales (115 por época). No se menciona RLHF, DPO ni ninguna innovación técnica adicional; es un ajuste fino supervisado convencional. Las versiones de framework reportadas son Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de pares de frases: determina si dos oraciones son paráfrasis (tarea binaria MRPC).
- Clasificación de texto general: al ser un `BertForSequenceClassification` ajustado, puede adaptarse a otras tareas de clasificación con reentrenamiento.
- Extracción de representaciones: el encoder subyacente sirve como extractor de embeddings contextuales.
- No soporta generación de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no declaradas; el modelo base es predominantemente inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de duplicados en bases de datos documentales: el modelo puede comparar pares de frases y marcar candidatos a paráfrasis para deduplicación semántica, aprovechando su ajuste específico sobre MRPC.
- Preprocesado en pipelines de búsqueda: clasificar pares consulta-resultado como equivalentes semánticos para reranking ligero antes de un modelo mayor.
- Filtrado de preguntas frecuentes: agrupar preguntas de usuarios que son reformulaciones de una misma consulta, reduciendo entradas redundantes en sistemas de soporte.
- Etiquetado de similitud en datasets de NLP: generar etiquetas preliminares de paráfrasis para curación de corpus de entrenamiento (con revisión humana posterior).
- Prototipado académico: servir como línea base reproducible en experimentos de clasificación de pares de frases, dado que documenta hiperparámetros y curvas de validación.
- Verificación de reformulaciones en generación aumentada: comprobar si una respuesta generada por otro sistema es una paráfrasis de una respuesta de referencia, como señal auxiliar de consistencia.
- Ejemplo docente de ajuste fino con `Trainer`: útil en cursos y tutoriales para ilustrar el flujo completo de fine-tuning de BERT sobre GLUE.

## Benchmarks y rendimiento

El model-index declarado por el autor no incluye resultados (`results: []`). Los únicos datos disponibles son las métricas de validación reportadas en la model card:

| Metrica | Valor |
|---|---|
| Loss de validacion (epoca 1) | 0.5235 |
| Accuracy de validacion (epoca 1) | 0.7353 |
| Loss de validacion (epoca 2) | 0.4840 |
| Accuracy de validacion (epoca 2) | 0.8015 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se ofrecen comparaciones oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (109,5 M de parámetros × 4 bytes), más activaciones y overhead; en la práctica, menos de 2 GB para batch pequeño.
- VRAM estimada en FP16/BF16: alrededor de 0,22 GB para pesos; menos de 1,5 GB en total con batch moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema (estas últimas sobredimensionadas para este modelo).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (Pipeline de text-classification), Text Embeddings Inference (el repo está marcado como `endpoints_compatible` y `text-embeddings-inference`), ONNX Runtime y cuantización dinámica con PyTorch. No se documenta soporte explícito para vLLM, llama.cpp u Ollama (no aplica a encoders de clasificación).
- Latencia y throughput: no disponible en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por par en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebobebo/bert-base-uncased-finetuned-mrpc-run_1 | 109,5 M | 512 (estandar BERT) | Clasificacion de pares (MRPC) | apache-2.0 | Hugging Face, 155 descargas |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| textattack/bert-base-uncased-MRPC | 110 M | 512 | Clasificacion de pares (MRPC) | apache-2.0 | Hugging Face, checkpoint de referencia de MRPC |
| roberta-base (fine-tune MRPC) | 125 M | 512 | Clasificacion de pares (MRPC) | mit | Hugging Face, múltiples checkpoints comunitarios |

La comparación cuantitativa de rendimiento no está disponible: este checkpoint no publica comparaciones con alternativas, y las cifras de validación (accuracy 0.8015) no son directamente comparables con otros checkpoints sin ejecutar la misma evaluación. Los modelos alternativos citados son referencias habituales para MRPC, pero sus métricas no se incluyen aquí por no formar parte de la información proporcionada.

## Limitaciones y advertencias

- Documentación incompleta: la model card está generada automáticamente y deja sin especificar descripción, usos previstos, datos de entrenamiento y limitaciones.
- Dataset de entrenamiento no declarado: se infiere MRPC por el nombre y la métrica, pero el autor indica "unknown dataset".
- Sesgos: al derivar de `bert-base-uncased`, hereda los sesgos de su corpus de preentrenamiento (predominantemente inglés y de fuentes web), no documentados ni mitigados.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero puede producir etiquetas erróneas con alta confianza en pares ambiguos o fuera de dominio.
- Limitación de idioma: no se declaran idiomas soportados; el modelo base es principalmente inglés, por lo que el rendimiento en castellano no está garantizado.
- Limitación de contexto: 512 tokens máximo (límite estándar de BERT, no confirmado explícitamente en la model card).
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de evaluación y documentación desaconseja su uso en producción sin validación propia.
- Sobreajuste potencial: 2 épocas sobre un dataset pequeño como MRPC y accuracy de validación de 0.8015 sugieren un margen de mejora limitado; no se reportan métricas de test.
- Repositorio de 34,2 GB: gran parte del tamaño probablemente corresponde a logs de TensorBoard, lo que complica la descarga y el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebobebo/bert-base-uncased-finetuned-mrpc-run_1
- Modelo base: https://huggingface.co/bert-base-uncased
- Modelo base (organización google-bert): https://huggingface.co/google-bert/bert-base-uncased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Dataset MRPC (GLUE): https://huggingface.co/datasets/glue
- Documentación de Transformers (`BertForSequenceClassification`): https://huggingface.co/docs/transformers/model_doc/bert
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
