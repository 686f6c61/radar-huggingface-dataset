# psy-ai-lab/Orienta-v2

## Resumen

Orienta v2 es un codificador de diagnostico cognitivo multilingue de aproximadamente 278 millones de parametros desarrollado por Psychology of AI Lab (autor: Danil Edalov). Se construye sobre `intfloat/multilingual-e5-base` mediante reestructuracion contrastiva con Supervised Contrastive Loss y Anchor Alignment, mas una post-calibracion Z-score aplicada solo en entrenamiento. No es un modelo generativo: proyecta enunciados de usuario y pasos de razonamiento de LLM en un espacio regulador-cognitivo de 5 dimensiones (`working_memory_deficit`, `attention_drift`, `critical_control_failure`, `rigid_emotional_framing`, `norm_regulated`).

El problema que aborda es la deteccion de fallos regulatorios cognitivos en interacciones humano-IA: perdida de condiciones iniciales, deriva atencional, conclusiones apresuradas o no verificadas y marcos emocionales categoricos. Es relevante ahora porque se publica un 18 de diciembre de 2026 con un salto medido frente a la linea base: Macro-F1 pasa de 0.258 a 0.697 y Cosine Silhouette de 0.025 a 0.247, con precision tras Z-score de 0.688 y una prueba de transferencia EN->RU de 5/5.

El repositorio ocupa 1.1 GB y no declara pipeline en Hugging Face. La model card presenta el modelo como orientado a investigacion y analitica de interaccion humano-IA, y advierte explicitamente de que no es un dispositivo de diagnostico medico o clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `intfloat/multilingual-e5-base`) con pooling por promedio enmascarado y normalizacion L2; reestructuracion contrastiva |
| Parametros totales | ~278M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como `encoder_state.pt` en PyTorch) |
| Idiomas soportados | Ingles, ruso y multilingue (base e5-base cubre 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `encoder_state.pt` (state dict de PyTorch); tokenizer en `local_dir` |

## Arquitectura y entrenamiento

Orienta v2 parte de `intfloat/multilingual-e5-base`, un encoder transformer de ~278M parametros, y sustituye su uso original de recuperacion por embedding contrastivo categorico. El pipeline de inferencia hace pooling promedio enmascarado sobre `last_hidden_state` y normaliza con L2, de modo que cada texto queda como un vector unitario en un espacio de 5 dimensiones reguladoras.

El entrenamiento emplea Supervised Contrastive Loss mas Anchor Alignment, seguido de Z-score post-calibracion ajustada unicamente con los datos de entrenamiento (el autor documenta que la calibracion con 460 proxies externos degrada el resultado, con Macro-F1 0.602 y Silhouette 0.184, por cambio de constructo). Datasets citados en la ficha: `psytechlab/cognitive_distortions_dataset_ru`, `tasksource/logical-fallacy`, `eth-nlped/mathdial` y `OpenAssistant/oasst2`. No se indica el numero total de tokens de entrenamiento ni si hubo optimizacion por preferencias (RLHF/DPO). La v2 añade 64 patrones en ingles con formato `Goal | Turn` respecto a la v1. Todo el pipeline es reproducible en un cuaderno de Google Colab publico.

## Capacidades

- Clasificacion regulatoria en 5 dimensiones: `working_memory_deficit`, `attention_drift`, `critical_control_failure`, `rigid_emotional_framing` y `norm_regulated`.
- Generacion de embeddings normalizados L2 para enunciados de usuario y para pasos intermedios de razonamiento de modelos generativos.
- Analisis de trayectorias de razonamiento multi-paso de LLM en entornos de evaluacion y guardrails.
- Soporte documentado de transferencia interlingue EN->RU; la ficha declara vocabulario multilingue heredado de e5-base.
- Etiquetado diagnostico de conversaciones (segun el cuaderno reproducible, con evaluacion zero-shot en ProcessBench y BIG-Bench Mistake).
- Telegram empleado en la arquitectonía: `contrastive-learning`, `metacognition`, `llm-guardrails`, `human-ai-interaction`.
- No dispone de generacion de texto, vision, audio, tool calling ni soporte de agentes: es un encoder de embedding.

## Casos de uso

- Guardrails en produccion para LLM: el modelo actua como clasificador que etiqueta cada turno y posiciona la conversacion en el espacio regulatorio, permitiendo abortar conversaciones cuando `attention_drift` o `critical_control_failure` superan umbral.
- Analitica de dialogos humano-IA: agrupar y visualizar (t-SNE, segun el cuaderno publicado) trayectorias regulatorias para detectar patrones de fallo en asistentes ya desplegados.
- Investigacion en interaccion humano-IA: comparar la coherencia de pasos intermedios de distintos LLM de un patron comun gracias a la normalizacion L2 y a la transferencia EN->RU documentada.
- Seleccion de prompts y A/B testing: cuantificar el efecto de cambios de prompt sobre `norm_regulated` frente a los fallos en una bateria de tareas.
- Cumplimiento y auditoria: identificar marcos emocionales categoricos o framing rigido en conversaciones con usuarios antes de escalar a revision humana.
- Sistemas de alerta para tutoria o coach conversacional: disparar un aviso cuando la pierda de memoria de trabajo (`working_memory_deficit`) o la deriva del objetivo sea persistente.
- Categorizacion de datos de entrenamiento: priorizar ejemplos con alta probabilidad de fallos regulatorios para RLHF/DPO o generacion de datos de correccion.

## Benchmarks y rendimiento

| Configuracion | Datos de calibracion | Macro-F1 | Cosine Silhouette | Notas |
|---|---|---:|---:|---|
| Baseline (`raw e5-base`) | None | 0.258 | 0.025 | Los estados regulatorios se solapan |
| Orienta v1 (`kocog_e5_base`) | Base clinical & dialog anchors | 0.699 | 0.238 | Salto de F1 ~2.7x |
| Orienta v2 (`kocog_e5_v2`) | +64 patrones EN (`Goal \| Turn`) | 0.697 | 0.247 | Z-score Acc = 0.688; EN->RU = 5/5 |
| Control Ablation (`v2_hf`) | +460 proxies externos | 0.602 | 0.184 | Cambio de constructo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona evaluacion zero-shot en ProcessBench y BIG-Bench Mistake, pero no proporciona las cifras.

## Requisitos de hardware

- El modelo es un encoder de ~278M parametros; el repo pesa 1.1 GB (cargado en float16 o bf16, el peso del encoder es aproximadamente 556 MB).
- VRAM estimada para inferencia: menos de 1 GB en FP16 (~550 MB de pesos mas activaciones por lote); cabe en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) y tambien en CPU con latencia aceptable.
- Despliegue recomendado: PyTorch via Hugging Face `transformers` y `huggingface_hub` (los pasos de carga estan documentados en la model card con `snapshot_download`). No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI porque el formato de pesos es un `state dict` de PyTorch, no un repositorio estandar de `AutoModel` de generacion.
- Latencia y throughput: no disponible. El tamaño del encoder y la naturaleza de embedding por lote sugiere decenas de miles de textos por segundo en una GPU moderna, pero el autor no publica mediciones.
- En CPU: el modelo puede ejecutarse sin CUDA, segun el snippet publicado que utiliza `cuda` si esta disponible y `cpu` en caso contrario.

## Comparativa con modelos similares

| Aspecto | Orienta v2 (`psy-ai-lab/orienta-v2`) | `intfloat/multilingual-e5-base` | `intfloat/multilingual-e5-large` |
|---|---|---|---|
| Parametros | ~278M | ~278M | ~560M |
| Dimensiones del embedding | 5 (espacio regulatorio) | 1024 | 1024 |
| Contexto | No disponible | 512 (e5 base) | 512 (e5 large) |
| Macro-F1 en tarea regulatoria | 0.697 | 0.258 (baseline) | No disponible |
| Licencia | Apache 2.0 | MIT | MIT |
| Idiomas | EN, RU, multilingue | Multilingue (~100 idiomas) | Multilingue (~100 idiomas) |

No se han encontrado en la informacion disponible otros encoders especificamente comparables por tarea (analitica regulatoria-cognitiva y guardrails de razonamiento). Se compara con e5 porque es su base y porque la model card reporta el baseline.

## Limitaciones y advertencias

- No es un dispositivo de diagnostico medico o clinico; la model card lo restringe a investigacion y analitica de interaccion humano-IA.
- Riesgo de uso indebido: las etiquetas (`working_memory_deficit`, `rigid_emotional_framing`) describen comportamiento del texto, no patologias, y usarlas sobre personas sin contexto puede estigmatizar.
- La ablation con 460 proxies externos degrada el rendimiento (Macro-F1 0.602, Silhouette 0.184), lo que indica sensibilidad al cambio de dominio y de constructo: los umbrales pueden no transferir entre aplicaciones.
- El espacio de salida es de 5 dimensiones; la incorporacion de objetos externos a esas etiquetas exige reentrenamiento parte del encoder, no un ajuste de umbral.
- No es un modelo generativo: no puede escribir respuestas, solo etiquetar y vectorizar textos.
- Limitaciones de idioma: la validacion explicita esta en EN y RU (`5/5` en EN->RU); el resto de idiomas hereda la cobertura de e5 pero no se reporta fiabilidad.
- La licencia Apache 2.0 permite uso comercial con retencion de avisos, pero la advertencia de la model card sobre no ser dispositivo medico deberia respetarse.
- El repositorio pesa 1.1 GB y los pesos se cargan como state dict: no es directamente compatible con APIs de `transformers` sin reconstruir la clase `CognitiveContrastiveEncoder` publicada.
- El numero de descargas es 0 y el modelo es reciente (18 de diciembre de 2026); se recomienda validar localmente antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psy-ai-lab/Orienta-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Cuaderno reproducible (entrenamiento contrastivo, Z-score, t-SNE y evaluacion zero-shot en ProcessBench y BIG-Bench Mistake): https://colab.research.google.com/drive/1XK9cITn-8hnRXJvgPRLWjXF1lc-AIXAv?usp=sharing
- Dataset `psytechlab/cognitive_distortions_dataset_ru`: https://huggingface.co/datasets/psytechlab/cognitive_distortions_dataset_ru
- Dataset `tasksource/logical-fallacy`: https://huggingface.co/datasets/tasksource/logical-fallacy
- Dataset `eth-nlped/mathdial`: https://huggingface.co/datasets/eth-nlped/mathdial
- Dataset `OpenAssistant/oasst2`: https://huggingface.co/datasets/OpenAssistant/oasst2
- Citacion (BibTeX): Edalov, Danil (2026), "Orienta v2: Contrastive Cognitive-Regulatory Anchoring for Human and LLM Dialogue Diagnostics", Psychology of AI Lab (Hugging Face).
