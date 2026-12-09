# THU-KEG/IdeaReward-Qwen

## Resumen

IdeaReward-Qwen es un modelo de recompensa (reward model) de 8B parámetros desarrollado por el grupo THU-KEG (Universidad de Tsinghua) para evaluar la calidad de ideas de investigación generadas por modelos de lenguaje. Se trata de un fine-tuning de Qwen3-8B entrenado sobre datos de preferencias del dataset IdeaReward, y devuelve una puntuación escalar por cada secuencia de entrada en lugar de generar texto. Su propósito es servir como señal de entrenamiento (por ejemplo, en RLHF o en pipelines de generación con reranking) y como herramienta de evaluación automática de propuestas científicas.

El modelo se publica junto al paper "IdeaReward: Benchmarking and Training Reward Models for Research Idea Generation" (arXiv:2611.36487) y a los datasets asociados IdeaRewardTrain e IdeaRewardBench. Emplea la arquitectura de reward model de OpenRLHF, con una cabeza `score` sobre el backbone de Qwen3-8B, y está pensado para cargarse mediante la API `get_llm_for_sequence_regression(..., model_type="reward")` de dicha librería.

Es relevante porque aborda un problema poco cubierto: la evaluación automática y alineada con preferencias humanas de la calidad de ideas de investigación, un dominio donde las métricas clásicas de generación de texto no funcionan bien. Su licencia Apache 2.0 y su tamaño (7.568 millones de parámetros) lo hacen desplegable en infraestructura moderada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de regresión escalar (`score`) estilo OpenRLHF reward model |
| Parámetros totales | 7.568.409.600 (7,57B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (hereda el tokenizer y chat template de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone de Qwen3-8B, un transformer decoder-only denso, y sustituye la cabeza de lenguaje por una cabeza de regresión que produce un único valor escalar de recompensa por secuencia. La implementación sigue la arquitectura de reward model de OpenRLHF, con tokenizer y chat template incluidos en el repositorio para garantizar la coherencia de formato entre entrenamiento e inferencia.

El entrenamiento se realizó sobre los datos de preferencias del proyecto IdeaReward, orientados a comparar pares de ideas de investigación según su calidad. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de optimización; remite al paper y a los datasets IdeaRewardTrain e IdeaRewardBench para esos detalles. No se documentan innovaciones arquitectónicas propias más allá del fine-tuning del backbone preentrenado.

## Capacidades

- Puntuación de recompensa: devuelve un escalar por secuencia de entrada, útil para ranking y filtrado de candidatos.
- Evaluación de ideas de investigación: entrenado específicamente para discriminar calidad en propuestas científicas.
- Integración con OpenRLHF: cargable mediante `get_llm_for_sequence_regression(..., model_type="reward")`.
- Uso como reward model en RLHF/RLVR o en pipelines de generación con reranking.
- Chat template incluido, lo que facilita la construcción de prompts consistentes con el entrenamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Capacidades multilingües: no documentadas de forma específica; depende del tokenizer heredado de Qwen3-8B.

## Casos de uso

- Reranking de ideas generadas: dado un conjunto de propuestas producidas por un LLM generativo, usar IdeaReward-Qwen para puntuarlas y seleccionar las mejores antes de presentarlas a revisión humana.
- Entrenamiento por refuerzo de generadores de ideas: emplear el modelo como función de recompensa en pipelines de RLHF o DPO para alinear un generador hacia propuestas de mayor calidad.
- Evaluación automática en investigación: sustituir o complementar revisiones humanas costosas en experimentos académicos sobre generación de ideas, usando las puntuaciones como señal comparativa entre sistemas.
- Filtrado de datasets sintéticos: descartar ideas de baja calidad en la construcción de corpus de entrenamiento o benchmarks de razonamiento científico.
- Asistencia a comités de revisión: usar las puntuaciones como señal de apoyo (no decisoria) para priorizar propuestas antes de la revisión por pares.
- Selección de candidatos en sistemas de ideación asistida: integrar el modelo en un pipeline que genere N ideas y devuelva al usuario solo las que superan un umbral de recompensa.
- Análisis comparativo de modelos generativos: medir de forma estandarizada qué generador produce ideas mejor valoradas según el reward model, apoyándose en IdeaRewardBench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (arXiv:2611.36487) y al dataset IdeaRewardBench para los detalles de evaluación, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB de pesos (requiere cuantización propia, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para FP16 en consumer.
- Consumer GPU: cabe en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: OpenRLHF (vía `get_llm_for_sequence_regression`), vLLM y TGI para servir el backbone con cabeza de recompensa (requiere adaptación), llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaReward-Qwen | 7,57B | no disponible | Reward model para ideas de investigación | Apache 2.0 | Hugging Face (THU-KEG) |
| Qwen3-8B (base) | 8B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face (Qwen) |
| Reward models genéricos basados en Qwen/Llama | 7-8B | variable | Preferencias generales | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre IdeaReward-Qwen y otros reward models en la información proporcionada; la comparación cualitativa se limita a la especialización de dominio (ideas de investigación frente a preferencias generales).

## Limitaciones y advertencias

- Las puntuaciones deben tratarse como señales de apoyo a la decisión, no como juicios autoritativos sobre el valor de una idea de investigación (advertencia explícita del autor).
- Riesgo de sesgo hacia el estilo y la distribución de los datos de preferencia de IdeaRewardTrain, que puede no reflejar la diversidad de dominios científicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sobreajuste a patrones superficiales de las ideas bien valoradas.
- No es un modelo generativo: no produce texto, solo una puntuación escalar; no debe usarse como LLM de chat.
- Longitud de contexto no documentada; prompts largos pueden truncarse o comportarse de forma imprevisible.
- Idiomas soportados no documentados de forma explícita; el entrenamiento parece centrado en inglés según el paper y los datasets.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones tomadas a partir de las puntuaciones recae en el usuario.
- Sin cuantizaciones oficiales publicadas; el despliegue en GPUs pequeñas requiere trabajo adicional.
- Modelo de investigación con pocas descargas (114) y sin likes; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/THU-KEG/IdeaReward-Qwen
- Paper: https://arxiv.org/pdf/2611.36487
- Repositorio de código: https://github.com/THU-KEG/IdeaReward
- Dataset de entrenamiento: https://huggingface.co/datasets/THU-KEG/IdeaRewardTrain
- Dataset de evaluación: https://huggingface.co/datasets/THU-KEG/IdeaRewardBench
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
