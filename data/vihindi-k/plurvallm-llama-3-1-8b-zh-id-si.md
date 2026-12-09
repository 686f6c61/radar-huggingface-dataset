# Vihindi-K/PlurValLM-Llama-3.1-8B-ZH-ID-SI

## Resumen

PlurValLM-Llama-3.1-8B-ZH-ID-SI es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, desarrollado por Vihindi-K para la tarea compartida PlurVA-LLM 2026. Su objetivo es el alineamiento de valores pluralistas en tres lenguas: chino (ZH), indonesio (ID) y cingalés (SI). No es un modelo autónomo, sino un conjunto de pesos delta que debe cargarse junto al modelo base, lo que reduce el repositorio a unos 0,2 GB.

El modelo está especializado en tareas de elección múltiple y juicios de preferencia con condicionamiento cultural: recibe un valor a evaluar, un escenario y varias opciones, y debe responder con una única línea en formato "Answer: X" (o "Answer: Yes/No" en el caso binario del cingalés). Esta restricción de formato refleja un ajuste fino orientado a la evaluación comparativa de valores, no a la conversación abierta.

Su relevancia radica en abordar un problema poco cubierto: la alineación de valores en modelos multilingües suele estar dominada por perspectivas anglocéntricas, y este adaptador busca calibrar respuestas hacia normas culturales de China, Indonesia y Sri Lanka. La información pública disponible es limitada: no se detallan hiperparámetros de entrenamiento, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA/PEFT |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantización QLoRA/4-bit) |
| Idiomas soportados | Chino (zh), indonesio (id), cingalés (si) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only con atención por grupos (GQA) y ventana de contexto de 128 000 tokens. El ajuste se realizó mediante QLoRA, es decir, cuantización de 4 bits del modelo base con adaptadores de bajo rango entrenados en precisión superior. El entrenamiento utiliza supervisión específica por idioma proveniente de los conjuntos de datos de la tarea compartida PlurVA-LLM 2026.

No se especifican en la información disponible el número de tokens de entrenamiento, el rango de los adaptadores, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card indica que el modelo funciona mejor cuando las indicaciones de inferencia replican las plantillas de sistema y usuario usadas durante el ajuste fino, lo que sugiere un entrenamiento muy orientado al formato de la tarea.

## Capacidades

- Generación de texto y razonamiento sobre valores culturales en chino, indonesio y cingalés.
- Respuesta a tareas de elección múltiple con formato estricto ("Answer: A/B/C/D").
- Juicios binarios de candidatos en cingalés ("Answer: Yes/No").
- Comprensión de escenarios y dilemas con condicionamiento por valor a evaluar.
- Capacidades heredadas del modelo base: generación de código, matemáticas, tool calling y razonamiento multi-paso, aunque no se garantiza su preservación tras el ajuste.
- Multilingüismo limitado a los tres idiomas de entrenamiento para la tarea objetivo; el base conserva su cobertura multilingüe general.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de alineamiento cultural: el modelo responde a baterías de preguntas de elección múltiple sobre valores en chino, indonesio y cingalés, permitiendo medir la calibración cultural de LLMs en la tarea PlurVA-LLM.
- Investigación en pluralismo de valores: sirve como línea base ajustada para estudiar cómo difieren las preferencias normativas entre las tres culturas representadas en el dataset.
- Anotación asistida de preferencias: en proyectos de anotación de datos multilingües, puede predecir la opción preferida por anotadores de cada región para triaje previo.
- Auditoría de sesgos culturales: al comparar sus respuestas con las de otros modelos, se pueden identificar desviaciones hacia normas occidentales en escenarios sensibles.
- Prototipado de asistentes con sensibilidad cultural: en entornos de investigación, puede integrarse en un pipeline que cargue el adaptador para generar respuestas condicionadas por país.
- Validación de prompts en tareas de alineamiento: útil para comprobar que las plantillas de evaluación producen respuestas parseables en los tres idiomas antes de desplegar un estudio a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, F1 ni comparaciones numéricas con otros sistemas de la tarea compartida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en fp16 para el modelo base de 8B más el adaptador; unos 6-8 GB si se carga el base en 4 bits (QLoRA/bitsandbytes).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16; RTX 4060 Ti 16 GB o RTX 4070 Ti para cuantización 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en tarjetas de 8-16 GB; en fp16 requiere al menos 16-24 GB.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusionan los pesos del adaptador en el base.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlurValLM-Llama-3.1-8B-ZH-ID-SI | 8B + LoRA | 128k | zh, id, si | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Multilingüe general | llama3.1 | Hugging Face (gated) |
| Qwen2.5-7B-Instruct | 7B | 128k | Multilingüe (incluye zh) | Apache 2.0 | Hugging Face |
| SeaLLM-7B-v2 | 7B | 32k | Sudeste asiático (incluye id) | Apache 2.0 | Hugging Face |

La comparación con alternativas es aproximada: no hay datos de rendimiento publicados para este adaptador, y los modelos citados no cubren simultáneamente los tres idiomas con alineamiento de valores. El cingalés sigue siendo un idioma de bajos recursos con escasa cobertura en modelos abiertos.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar el modelo base gated y aceptar su licencia.
- El ajuste está orientado a un formato de respuesta muy concreto; fuera de esa plantilla el rendimiento puede degradarse.
- Riesgo de alucinación y de respuestas no parseables si el prompt no replica el formato de entrenamiento.
- Cobertura limitada a tres idiomas; no se garantiza un comportamiento adecuado en castellano ni en otras lenguas.
- Posibles sesgos derivados de los datos de anotación de cada país; el modelo puede sobrerrepresentar normas mayoritarias y omitir minorías.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus cláusulas antes de un despliegue en producción.
- No hay evidencia publicada de evaluación independiente; el uso en producción sin validación propia no está recomendado.
- El repositorio tiene pocas descargas (28) y ningún like, lo que indica escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vihindi-K/PlurValLM-Llama-3.1-8B-ZH-ID-SI
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Tarea compartida PlurVA-LLM 2026: https://plurvallm2026.github.io/shared-task.html
- Paper citado (arXiv): https://arxiv.org/abs/2609.32382
- SinhalaMMLU (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.1673/
