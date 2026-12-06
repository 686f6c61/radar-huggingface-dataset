# tahamajs/bert-soa-attn-sst2

## Resumen

`tahamajs/bert-soa-attn-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que el autor (Taha Majlesi, proyecto NeuralOps) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo propio denominado `soa_attn`, con complejidad operativa subcuadrática (O(N) u O(N log N) según la model card). El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE y se publica como un complemento modular: solo se distribuyen los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), mientras que el cuerpo base de BERT se reconstruye en tiempo de carga desde el repositorio original.

La relevancia del artefacto es fundamentalmente metodológica: demuestra un flujo de destilación de representaciones en caché (NeuralOps Cached Representation Distillation Protocol) que evita asignar VRAM al modelo profesor, permitiendo completar el entrenamiento en 280 pasos y 51,5 segundos sobre una única RTX 3090. El resultado reportado es un 91,97 % de accuracy en el split de validación de SST-2, frente al 91,63 % del profesor BERT-base y al 89,33 % del estudiante antes de la destilación.

Se trata, por tanto, de un modelo de nicho orientado a investigación sobre mecanismos de atención eficientes y a la validación empírica de la librería NeuralOps, no de un modelo de propósito general: su alcance se limita a clasificación binaria de sentimiento en inglés y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención subcuadrática `soa_attn` en las 12 capas |
| Parametros totales | ~110 M (heredados de bert-base-uncased); se distribuyen ~55 MB de pesos de atención + cabeza en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite 512 tokens; la model card no especifica el contexto efectivo de `soa_attn`) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serialización attention-only) con shim de código remoto `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (con compatibilidad declarada para `transformers` vía `trust_remote_code`) |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE / SST-2 (split de validación, 872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de la topología estándar de BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas), pero reemplaza la atención multi-cabeza softmax de complejidad O(N²) por el mecanismo `soa_attn`, descrito por el autor como de complejidad efectiva O(N) u O(N log N). La serialización es modular: el repositorio no contiene los ~450 MB de pesos congelados del encoder, sino únicamente los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB); un shim de código remoto inicializa el cuerpo base desde `bert-base-uncased` y aplica los pesos destilados al vuelo.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, en dos etapas: primero una alineación de subespacio oculto (Stage 1 Subspace Hidden Alignment) y después una combinación de KL sobre logits y entropía cruzada de tarea (Stage 2). La destilación se realizó con representaciones del profesor precalculadas y cacheadas en disco, lo que elimina la necesidad de mantener el profesor en VRAM. La ejecución física se llevó a cabo en una NVIDIA GeForce RTX 3090 (24 GB), con 280 pasos de optimización, 51,5 segundos de duración, un throughput efectivo de 44.560,5 tokens/s y un pico de VRAM de 7.319 MB.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos de longitud moderada.
- Aprovechamiento de atención subcuadrática: el autor declara mejor escalado asintótico que la atención cuadrática estándar, lo que en principio favorece secuencias largas.
- Compatibilidad con la API `AutoModelForSequenceClassification` de `transformers` mediante `trust_remote_code=True`.
- Carga mediante la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- Multilingüismo: limitado a inglés; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica polaridad positiva/negativa en inglés con un accuracy reportado del 91,97 % en SST-2, adecuado para pipelines de moderación o análisis de opinión a escala media.
- Monitorización de reputación en redes sociales: integrado como clasificador por lotes sobre textos cortos en inglés, con la ventaja de que los pesos de atención (~55 MB) se pueden desplegar junto al base BERT sin duplicar almacenamiento.
- Filtrado previo en pipelines de atención al cliente: clasificación rápida de tickets o mensajes como positivos o negativos para enrutado y priorización, usando la inferencia estándar de `transformers`.
- Investigación en atención eficiente: banco de pruebas reproducible para comparar `soa_attn` frente a atención softmax en una tarea GLUE con métricas publicadas y telemetría de entrenamiento detallada (pasos, tokens/s, VRAM).
- Validación de técnicas de destilación sin VRAM de profesor: el protocolo de representaciones cacheadas permite reproducir el experimento en una única GPU de consumo (RTX 3090), útil para laboratorios con recursos limitados.
- Docencia y experimentación con arquitecturas alternativas: ejemplo práctico de sustitución modular de bloques de atención en un transformer preentrenado sin reentrenar desde cero.
- Benchmark interno de clasificadores ligeros: como línea base de 110 M parámetros con licencia MIT para comparar contra otros clasificadores de sentimiento en inglés.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (soa_attn) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 89,33 % | 91,97 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2695 |
| Delta de accuracy vs profesor | — | −2,30 pp | +0,34 pp |

Telemetría de entrenamiento declarada: 280 pasos, 51,5 s, 44.560,5 tokens/s, pico de VRAM de 7.319 MB en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros clasificadores SST-2 de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un BERT-base de ~110 M parámetros, la inferencia en FP16 requiere del orden de 0,5–1 GB, aunque el shim de carga debe instanciar el cuerpo base completo.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el entrenamiento documentado se ejecutó en una RTX 3090 (24 GB) con un pico de 7.319 MB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia por lotes de baja frecuencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (44.560,5 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-soa-attn-sst2` | ~110 M (atención ~55 MB) | No disponible | 91,97 % (validación) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (validación, según la model card) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en esta información | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en esta información | Apache 2.0 | Hugging Face |

No se dispone de datos verificables de benchmarks para las alternativas en la información proporcionada; las cifras de SST-2 de terceros deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ámbito muy restringido: solo clasificación binaria de sentimiento en inglés; no sirve para generación, razonamiento, código ni tareas multilingües.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor (`modeling_neuralops_bert.py`); conviene auditar el shim antes de usarlo en producción.
- Dependencia de la librería `neuralops` y de la disponibilidad del repositorio base `bert-base-uncased` para reconstruir los pesos; si el shim o el repo base cambian, la carga puede romperse.
- El checkpoint solo contiene pesos de atención y cabeza; no es autocontenido y no puede cargarse con `transformers` sin el código remoto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas); no se documenta calibración fuera de ese dominio (la entropía cruzada post-KD, 0,2695, es superior a la del profesor, 0,2428).
- No se documentan sesgos demográficos, culturales o de dominio; al entrenarse sobre SST-2, hereda los sesgos de ese corpus.
- La comparación de accuracy (91,97 % vs 91,63 %) procede de una única partición de validación de 872 muestras; la diferencia de +0,34 pp está dentro del ruido estadístico esperable y no debe interpretarse como superioridad robusta.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0 y conserva sus propias condiciones.
- No hay validación independiente de las afirmaciones de complejidad subcuadrática ni de la equivalencia funcional con atención estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-soa-attn-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Paper de BERT: https://arxiv.org/abs/1810.04805
