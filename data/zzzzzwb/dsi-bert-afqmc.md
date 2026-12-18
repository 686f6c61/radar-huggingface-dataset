# zzzzzwb/DSI-BERT-AFQMC

## Resumen

DSI-BERT-AFQMC es un modelo de clasificación de pares de frases en chino desarrollado por el usuario zzzzzwb, orientado a la detección de similitud semántica entre preguntas financieras. La tarea consiste en determinar si dos preguntas expresan la misma intención, un problema clásico de sentence-pair classification aplicado al dominio de atención al cliente y FAQ bancarias.

El repositorio incluye dos variantes de pesos fine-tuneadas: E6_s2025, basada en Chinese RoBERTa-wwm-ext, y E4_s42, basada en BERT-base-Chinese. Ambas se entrenaron sobre el corpus AFQMC (Ant Financial Question Matching Corpus) y comparten una arquitectura BERT con una cabeza de clasificación personalizada que combina representaciones de ambos enunciados.

El modelo es relevante como ejemplo de pipeline completo de matching semántico en un dominio vertical: incluye umbrales de decisión calibrados, soporte para inferencia bidireccional con test-time augmentation (TTA) y una implementación de referencia con entrenamiento, evaluación y línea base TF-IDF. Su licencia no está declarada, lo que limita su uso comercial sin consulta previa al autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de clasificación personalizada DSIBertForMatching |
| Parámetros totales | no disponible (pesos de ~399,18 MiB por variante; coherente con BERT-base, ~110 M) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens en total para el par de preguntas |
| Tipos de cuantización | no disponible (se distribuyen pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (también incluye artefactos joblib para la línea base TF-IDF) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder BERT que codifica conjuntamente los dos enunciados. Tras eliminar los tokens especiales, se aplica average pooling sobre las representaciones de cada pregunta. La cabeza de clasificación concatena cinco características: el vector CLS, la representación de la primera pregunta, la representación de la segunda, su diferencia absoluta elemento a elemento y su producto elemento a elemento. Esta combinación es típica de modelos de sentence-pair matching y permite capturar tanto información global como interacciones locales entre ambos enunciados.

El entrenamiento incorpora tres técnicas destacables: manejo del sesgo por solapamiento léxico (literal overlap bias), una restricción de consistencia ante el intercambio de preguntas (question swap consistency) y adversarial training con FGM (Fast Gradient Method). Los datos provienen de AFQMC, divididos en 30.898 pares de entrenamiento y 3.434 pares de validación interna tras limpieza. El umbral de decisión se selecciona maximizando Macro-F1 sobre la validación interna. No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a un modelo discriminativo de este tipo).

## Capacidades

- Clasificación binaria de pares de preguntas en chino: similar (clase 1) o no similar (clase 0).
- Detección de similitud semántica con sensibilidad a diferencias de acción, negación, plazos, números y nombres de producto.
- Reordenación (reranking) de candidatos en pipelines de FAQ o búsqueda.
- Inferencia bidireccional con TTA: evalúa A→B y B→A y promedia las puntuaciones.
- Soporte de umbral de decisión configurable mediante `decision_threshold.json`.
- Ejecución en CPU o GPU con PyTorch y Transformers.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Atención al cliente bancaria: el modelo permite agrupar consultas de usuarios que llegan redactadas de forma distinta pero con la misma intención (por ejemplo, «cómo cancelar la domiciliación» y «cómo desactivar el cargo automático»), reduciendo duplicados en el sistema de tickets.
- Reordenación de candidatos en motores FAQ: tras una primera fase de recuperación con TF-IDF o búsqueda vectorial, el modelo puntúa los pares (consulta, candidato) y reordena los resultados por probabilidad de coincidencia semántica.
- Enrutamiento de consultas a departamentos: las preguntas se comparan con prototipos de cada área (tarjetas, préstamos, transferencias) y se asigna la consulta al equipo con mayor puntuación.
- Detección de preguntas duplicadas en foros o bases de conocimiento: el modelo identifica pares casi idénticos para fusionar hilos y evitar respuestas redundantes.
- Evaluación de calidad de chatbots: se comparan las preguntas del usuario con las preguntas de referencia del flujo conversacional para detectar desviaciones de intención.
- Filtrado previo en sistemas de retrieval aumentado: antes de invocar un LLM generativo, el modelo descarta candidatos con baja similitud semántica, ahorrando coste de inferencia.
- Docencia e investigación en NLP: el repositorio incluye código de entrenamiento, evaluación y línea base TF-IDF, útil para reproducir experimentos de sentence-pair classification en chino.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo oficial de AFQMC (4.316 pares), según la model card. Son resultados locales del autor, no evaluados sobre el conjunto de test oculto.

| Variante | Modo de inferencia | Umbral | Accuracy | Macro-F1 |
|---|---|---:|---:|---:|
| E6_s2025 | Bidireccional (TTA) | 0,430 | 75,53 % | 72,41 % |
| E6_s2025 | Unidireccional | 0,415 | 74,81 % | 71,82 % |
| E4_s42 | Unidireccional | 0,395 | 74,51 % | 71,76 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en FP32 para una variante BERT-base con pesos de ~400 MiB; alrededor de 800 MB-1 GB en FP16.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPUs de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU (la model card indica soporte explícito de inferencia en CPU).
- Opciones de despliegue: PyTorch + Transformers (versión 4.57.6 recomendada), con dependencias `huggingface_hub<1`, `safetensors`, `accelerate`, `scikit-learn`, `joblib` y `numpy`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al tratarse de un BERT-base con secuencia máxima de 128 tokens, la latencia esperada en GPU es de pocos milisegundos por par, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSI-BERT-AFQMC (E6_s2025) | ~110 M (no confirmado) | 128 tokens (par) | Matching de preguntas zh | no disponible | Hugging Face |
| BERT-base-Chinese | ~110 M | 512 tokens | Clasificación general zh | Apache 2.0 (según modelo base) | Hugging Face |
| Chinese RoBERTa-wwm-ext | ~110 M | 512 tokens | Clasificación general zh | Apache 2.0 (según modelo base) | Hugging Face |
| Sentence-BERT multilingüe | ~118 M | 128-512 tokens | Similitud semántica | Apache 2.0 | Hugging Face |

La ventaja del modelo frente a los BERT genéricos es que está fine-tuneado específicamente para matching de preguntas financieras en chino, con umbral calibrado y cabeza de clasificación adaptada. La desventaja es la ausencia de licencia declarada y la falta de evaluación en el test oficial de AFQMC, lo que dificulta comparar su rendimiento con el estado del arte publicado en ese benchmark.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor.
- Las puntuaciones son para clasificación y ordenación; no deben interpretarse como probabilidades calibradas de acierto.
- El umbral está calibrado para el dominio AFQMC; al cambiar de dominio conviene recalibrarlo sobre un conjunto de validación propio.
- La longitud máxima de 128 tokens para el par completo implica truncamiento frecuente en preguntas largas.
- Sensibilidad a cambios en números, plazos, negaciones y nombres de producto: la model card reporta un caso en el que se confundieron preguntas sobre pago en tres y doce plazos.
- Solo soporta chino; no hay capacidades multilingües.
- No es un modelo generativo: no produce respuestas ni recomendaciones financieras, solo puntuaciones de similitud.
- El repositorio no incluye el modelo TF-IDF ni las estadísticas completas necesarias para reproducir la demo web.
- La cabeza personalizada `DSIBertForMatching` depende de `train_tfidf.py` del proyecto; usar un clasificador genérico de Transformers puede fallar al cargar los pesos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzzzwb/DSI-BERT-AFQMC
- Repositorio del proyecto (código, entrenamiento, evaluación y demo): https://github.com/zsleeppppppy/NLP-DSI-BERT
