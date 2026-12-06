# tahamajs/bert-comp-awq-sst2

## Resumen

`tahamajs/bert-comp-awq-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el compresor AWQ de la librería NeuralOps. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps Compressed & LoRA-Healed Model Zoo, un banco de pruebas de técnicas de compresión de modelos. El modelo resuelve una tarea acotada: clasificación binaria de sentimiento (positivo/negativo) en inglés, con 2 etiquetas de salida.

La relevancia del artefacto no está en la tarea en sí, sino en su carácter de demostración metodológica: documenta una evaluación multi-rango (k=256, 128, 64, 32) con AWQ sobre un transformer BERT-base de 12 capas y dimensión oculta 768, midiendo el impacto en accuracy frente al modelo profesor. En el rango publicado (k=32) la compresión física es de 1.00x, es decir, no se reduce el número de parámetros (109.483.778 en ambos casos), y la accuracy declarada en validación es 92,09% frente al 91,63% del profesor.

El modelo es de uso muy específico: no es un modelo generativo ni conversacional, sino un clasificador de secuencia con licencia MIT, publicado únicamente en inglés y con un tamaño de repositorio de 0,6 GB. Su interés práctico es servir como referencia reproducible para quien quiera evaluar el pipeline de compresión AWQ de NeuralOps sobre BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768), cabeza de clasificacion de secuencia con 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base soporta 512 tokens por diseno, pero no se declara en la model card) |
| Tipos de cuantizacion | AWQ (AWQCompressor de NeuralOps), rango k=32 en el checkpoint publicado; evaluado tambien en k=256, 128 y 64 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado); assets de tokenizer en vocab.txt, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, afinado previamente para clasificación de sentimiento en GLUE SST-2. Sobre ese checkpoint se aplica el compresor `AWQCompressor` de NeuralOps, registrado con la clave `awq` y perteneciente a la familia de cuantización, con soporte para compressed-tensors. El checkpoint serializado corresponde al rango k=32, que según la model card no aplica recuperación LoRA (`LoRA Recovery Applied: False`) y mantiene un ratio de compresión física de 1.00x, sin reducción de parámetros.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El pipeline de NeuralOps contempla una fase de "healing" con LoRA de rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos, que se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En este caso, los cuatro rangos evaluados (256, 128, 64 y 32) arrojan idénticos resultados de accuracy y ratio de compresión, por lo que el healing no llega a aplicarse en el checkpoint publicado.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni si hubo RLHF o DPO (procedimientos, por otra parte, poco habituales en un clasificador BERT).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con salida de logits de 2 clases.
- Afinado específico sobre GLUE SST-2, lo que la limita a esa distribución de texto (reseñas).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula más allá del inglés declarado.
- No dispone de modo thinking, visión ni audio.
- Integración con la librería NeuralOps mediante `compress_model` y `load_surgeried_model` para reconstruir la topología comprimida y cargar los pesos.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica texto corto en inglés en positivo o negativo; su ventana de 512 tokens (heredada de BERT-base) cubre la mayoría de reseñas, y su tamaño de 109 M de parámetros permite desplegarlo en CPU con latencia baja.
- Moderación de comentarios en foros anglófonos: se puede usar como filtro previo para marcar mensajes con sentimiento negativo extremo antes de una revisión humana, dado su bajo coste de inferencia.
- Monitorización de opinión en redes sociales: procesamiento por lotes de tuits o posts en inglés para agregar métricas de sentimiento por período, aprovechando que el modelo es un clasificador ligero apto para throughput alto en GPU consumer.
- Baseline reproducible para investigación en compresión: sirve como referencia para comparar el efecto de AWQ en distintos rangos (k=256 a k=32) sobre la accuracy de SST-2, con telemetría incluida en `compression_summary.json`.
- Evaluación de pipelines de cuantización en CI: al ser un checkpoint pequeño (0,6 GB) y con licencia MIT, se puede integrar en tests automatizados que verifiquen que una nueva versión del compresor NeuralOps mantiene la accuracy declarada del 92,09%.
- Clasificación de encuestas de satisfacción: para respuestas abiertas cortas en inglés, el modelo puede etiquetar automáticamente el tono y alimentar dashboards de NPS, siempre con revisión humana por el riesgo de alucinación de etiqueta en dominios alejados de SST-2.
- Docencia y demostraciones de quantization: su reducido tamaño y su model card detallada lo hacen adecuado para talleres prácticos sobre AWQ y LoRA healing sin requerir hardware de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0%) | 92,09% | 92,09% | +0,46% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 92,09% | 92,09% | +0,46% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 92,09% | 92,09% | +0,46% |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0%) | 92,09% | 92,09% | +0,46% |

La métrica declarada en el model-index es accuracy sobre GLUE SST-2, split de validación: 92,09 (campo `verified: false`). El profesor de referencia obtiene 91,63%. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un clasificador BERT.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (109 M de parámetros), aproximadamente 0,5 GB; en fp16 alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se hizo en una RTX 3090 (24 GB), pero es sobredimensionada para este modelo. También funciona en CPU.
- Cabe en GPU consumer: sí, en todas las RTX (2060 en adelante), GTX 1650 y superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card documenta el flujo nativo con `transformers` + `neuralops` (`compress_model` y `load_surgeried_model`). Al ser un BERT estándar en `pytorch_model.bin`, también es convertible a otros runtimes, aunque no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU (miles de secuencias por segundo en batch), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-awq-sst2 | 109.483.778 | no disponible | 92,09% (validacion, declarado) | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor, afinado SST-2) | 109.483.778 | 512 tokens | 91,63% (referencia del autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased afinado SST-2 | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base afinado SST-2 | ~125 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con DistilBERT y RoBERTa no puede completarse con cifras porque la información proporcionada no incluye sus resultados en SST-2. La diferencia clave frente al profesor es que el checkpoint comprimido declara una mejora de +0,46 puntos, aunque con ratio de compresión 1,00x (sin reducción real de parámetros), por lo que la ventaja práctica en tamaño es nula.

## Limitaciones y advertencias

- El ratio de compresión es 1,00x: no hay reducción de parámetros ni de tamaño respecto al BERT-base original, pese a estar etiquetado como modelo comprimido. El beneficio de eficiencia es inexistente en el checkpoint publicado.
- Los resultados de accuracy (92,09%) están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y de GLUE SST-2, un corpus de reseñas de cine en inglés; puede comportarse mal en otros dominios (redes sociales, atención al cliente, texto técnico).
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre emite una predicción positiva o negativa, incluso ante entradas ambiguas, sarcásticas o fuera de dominio, sin señal de confianza calibrada documentada.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: MIT, permite uso comercial y modificación, pero el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que conviene revisar en despliegues comerciales.
- Dependencia de la librería NeuralOps para reconstruir la topología comprimida: el `state_dict` no se carga directamente con `from_pretrained` estándar, sino que requiere aplicar `compress_model` antes de `load_state_dict(strict=False)`, lo que añade fragilidad en producción.
- No hay información sobre calibración de la cuantización AWQ, ni sobre el dataset de calibración empleado, lo que dificulta reproducir el resultado.
- El repositorio tiene 88 descargas y 0 likes en el momento de la consulta: es un artefacto de demostración, no un modelo con adopción comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-awq-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor AWQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/awq.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
