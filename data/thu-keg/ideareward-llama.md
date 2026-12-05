# THU-KEG/IdeaReward-Llama

## Resumen

IdeaReward-Llama es un modelo de recompensa (reward model) de 8B parámetros desarrollado por THU-KEG (Knowledge Engineering Group de la Universidad de Tsinghua) para evaluar la calidad de ideas de investigación generadas por modelos de lenguaje. Parte de Llama-3.1-8B-Instruct y se entrena sobre datos de preferencias del conjunto IdeaReward para devolver una puntuación escalar por secuencia, orientada a servir como señal de recompensa en pipelines de RLHF o como filtro de selección de propuestas científicas.

El modelo acompaña al artículo "IdeaReward: Benchmarking and Training Reward Models for Research Idea Generation" (arXiv:2611.36487) y se publica junto a los datasets `THU-KEG/IdeaRewardTrain` e `IdeaRewardBench`. Su relevancia actual radica en que aborda una tarea poco cubierta por los reward models generalistas: la evaluación automática de la novedad, viabilidad y relevancia de ideas de investigación, un cuello de botella habitual en sistemas de generación asistida de hipótesis científicas.

Arquitectura transformer decoder-only de 7.504.928.768 parámetros, con una cabeza de regresión (`score`) sobre el modelo base. Se distribuye en safetensors bajo licencia Llama 3.1 y está pensado para cargarse con la API de OpenRLHF, no como modelo generativo de uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1-8B-Instruct) con cabeza de regresión escalar para reward modeling |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.1-8B-Instruct: 128K tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama-3.1 soporta principalmente ingles y varios idiomas, pero no se declara oficialmente) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de Llama-3.1-8B-Instruct (transformer decoder-only con atención por grupos, RoPE y SwiGLU) y sustituye la cabeza de lenguaje por una cabeza de regresión que produce una puntuación escalar por secuencia. Es la arquitectura de reward model estándar de OpenRLHF, cargable mediante `get_llm_for_sequence_regression(..., model_type="reward")`. El tokenizador y la plantilla de chat del modelo base se incluyen en el repositorio.

El entrenamiento se realiza sobre el conjunto de preferencias IdeaReward (dataset `THU-KEG/IdeaRewardTrain`), orientado a pares de ideas de investigación con juicios de calidad. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO; esa información debe consultarse en el artículo arXiv:2611.36487. No se documentan innovaciones arquitectónicas más allá del uso de la cabeza de recompensa sobre el modelo base.

## Capacidades

- Puntuación escalar de ideas de investigación: recibe una secuencia (por ejemplo, una propuesta científica) y devuelve un único valor de recompensa.
- Evaluación comparativa de propuestas: útil para ordenar o filtrar múltiples ideas generadas por un LLM.
- Señal de recompensa para RLHF/PPO: integrable en pipelines de OpenRLHF como modelo de recompensa.
- Soporte de plantilla de chat: incluye el chat template del modelo base, lo que permite formatear entradas conversacionales.
- Herencia de comprensión del lenguaje del modelo base Llama-3.1-8B-Instruct (comprensión lectora, razonamiento en inglés), aunque orientada a la tarea de scoring.
- No es un modelo generativo: no produce texto, tool calling, agentes ni capacidades multimodales.
- Capacidades multilingües: no declaradas; dependen del modelo base y no están validadas para esta tarea.

## Casos de uso

- Filtrado de ideas generadas por LLM: dado un lote de propuestas de investigación generadas por un modelo, usar IdeaReward-Llama para puntuar cada una y seleccionar las mejores antes de una revisión humana.
- Señal de recompensa en RLHF: integrar el modelo en OpenRLHF como reward model para entrenar con PPO un generador de ideas de investigación, usando el score escalar como objetivo.
- Ranking en sistemas de recomendación científica: ordenar propuestas o resúmenes de proyectos según su calidad estimada para priorizar la revisión por parte de comités.
- Evaluación automática en investigación: emplear el modelo como métrica auxiliar en estudios sobre generación de hipótesis, comparando la calidad media de distintos generadores.
- Asistencia a la revisión por pares preliminar: usar el score como señal de triaje (no como juicio final) para detectar propuestas potencialmente débiles antes de la revisión humana.
- Destilación o reranking en pipelines de generación aumentada: combinar un generador de ideas con este reward model para hacer best-of-N sampling y mejorar la calidad media de las propuestas entregadas.
- Benchmarking interno de modelos generativos: usar `IdeaRewardBench` junto con este modelo para comparar sistemáticamente distintos LLM en la tarea de generación de ideas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo arXiv:2611.36487 y al dataset `THU-KEG/IdeaRewardBench` para los detalles de evaluación, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 15 GB solo para pesos, más overhead de activaciones y del tokenizador; en la práctica, 16-18 GB en GPU.
- Cuantización a 8 bits: alrededor de 8 GB de VRAM; a 4 bits: alrededor de 4-5 GB (aunque no se publican variantes cuantizadas oficiales).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs con 8-16 GB para versiones cuantizadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización (requiere convertir los pesos, ya que solo se distribuyen en safetensors).
- Opciones de despliegue: OpenRLHF (`get_llm_for_sequence_regression`) es la vía documentada; para inferencia directa puede cargarse con Transformers añadiendo la cabeza de score. No se documenta soporte nativo en vLLM, TGI, llama.cpp u Ollama para este checkpoint de reward model.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaReward-Llama (THU-KEG) | 7,5B | no disponible (base Llama-3.1: 128K) | Reward model para ideas de investigación | llama3.1 | Hugging Face |
| ArmoRM-Llama3-8B (RLHFlow) | 8B | 8K | Reward model generalista (helpfulness) | llama3 | Hugging Face |
| Skywork-Reward-Llama-3.1-8B | 8B | 8K | Reward model generalista | llama3.1 | Hugging Face |
| FsfairX-LLaMA3-RM-v0.1 | 8B | 8K | Reward model generalista | llama3 | Hugging Face |

La comparación con reward models generalistas es solo orientativa: IdeaReward-Llama está especializado en la evaluación de ideas de investigación, mientras que los alternativos cubren preferencias generales de conversación. No se dispone de cifras de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Los scores deben tratarse como señales de apoyo a la decisión, no como juicios autoritativos sobre el valor de una investigación; así lo advierte explícitamente la model card.
- Riesgo de sesgo hacia el estilo, formato o dominio de las ideas presentes en el dataset de entrenamiento (IdeaRewardTrain), que puede no representar todas las disciplinas científicas.
- Riesgo de alucinación y de sobreajuste a patrones superficiales del texto de las propuestas; no verifica la corrección factual ni la viabilidad real de una idea.
- No es un modelo generativo: no debe usarse para producir texto, sino solo para puntuar secuencias.
- Idiomas soportados no declarados; el rendimiento fuera del inglés no está validado.
- Licencia Llama 3.1: restricciones de uso comercial y de redistribución según los términos de Meta; revisar la licencia antes de integrarlo en productos.
- Dependencia de OpenRLHF para la carga estándar; no hay variantes cuantizadas ni soporte documentado en otros runtimes de inferencia.
- El número de descargas (114) y likes (2) es bajo, por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THU-KEG/IdeaReward-Llama
- Artículo (PDF): https://arxiv.org/pdf/2611.36487
- Dataset de entrenamiento: https://huggingface.co/datasets/THU-KEG/IdeaRewardTrain
- Dataset de evaluación: https://huggingface.co/datasets/THU-KEG/IdeaRewardBench
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Librería OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
