# ptvnck/qwen2.5-3b-agentic-grpo-lora

## Resumen

El modelo `ptvnck/qwen2.5-3b-agentic-grpo-lora` es un adaptador LoRA de tipo multi-turn tool-use desarrollado por el usuario ptvnck sobre la base `Qwen/Qwen2.5-3B-Instruct`. Se ha post-entrenado mediante un entrenador GRPO (Group Relative Policy Optimization) personalizado para tareas de question answering multi-hop en dominio abierto, concretamente sobre los conjuntos HotpotQA y MuSiQue, empleando dos herramientas: un buscador híbrido sobre Wikipedia (`wiki_search`, índice de 200 000 pasajes con BM25s + FAISS HNSW) y un intérprete Python aislado (`python_exec`). El checkpoint publicado es `step_00050`, seleccionado por el autor como óptimo de Pareto entre precisión, eficiencia de turnos y estabilidad del protocolo XML de llamadas a herramientas.

La relevancia del modelo radica en que demuestra que un ajuste fino con RL sobre un modelo pequeño (3B parámetros) puede reducir de forma sustancial fallos estructurales en agentes: los episodios sin respuesta por agotar turnos bajan del 22,8 % al 8,5 % y los errores de sintaxis por episodio del 19,1 % al 13,3 %, manteniendo una mejora ligera de precisión (EM 23,5 % → 24,3 %). Además, combinado con el PRM companion (`ptvnck/qwen2.5-3b-agentic-prm-lora`) bajo Best-of-4, alcanza 28,0 % EM y 37,89 % F1 en un subconjunto de test emparejado de 200 preguntas.

El adaptador se distribuye como pesos PEFT (safetensors) de aproximadamente 0,1 GB, con licencia Apache 2.0 y soporte declarado únicamente para inglés. No es un modelo autónomo: requiere cargar el base Qwen2.5-3B-Instruct y aplicar el adaptador, y su uso está pensado para pipelines agénticos con tool calling en formato XML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=32, α=64) |
| Parametros totales | 3B en el modelo base; adaptador LoRA de ~0,1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el base Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El entrenamiento se realizó con un entrenador Multi-Turn GRPO propio, con LoRA de rango 32 y alpha 64, sobre episodios agénticos multi-turno en los que el modelo debe intercalar llamadas a `wiki_search` y `python_exec` para resolver preguntas multi-hop. Los datos de entrenamiento provienen de HotpotQA y MuSiQue, con un índice de recuperación de 200 000 pasajes de Wikipedia (BM25s híbrido + FAISS HNSW) y un sandbox Python aislado para ejecución de código.

El autor documenta una progresión de checkpoints (step_00050, step_00075, step_00120) y justifica la elección de `step_00050` porque a partir del step 75 la divergencia KL frente a la política de referencia crece (kl ≈ 0,14 en step 120) y provoca deriva en el formato de las llamadas a herramientas (23,8 % de errores de sintaxis por episodio en step 120). No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las dos fuentes citadas. Tampoco se detalla si hubo RLHF/DPO adicional; el método principal es GRPO con recompensa basada en el resultado de la tarea.

## Capacidades

- Generación de texto conversacional multi-turno con protocolo de llamadas a herramientas en formato XML.
- Tool calling estructurado: invocación de `wiki_search` (búsqueda híbrida sobre Wikipedia) y `python_exec` (ejecución de código en sandbox).
- Razonamiento multi-hop y multi-step: encadena varias llamadas a herramientas antes de emitir la respuesta final.
- Question answering en dominio abierto con recuperación aumentada (RAG) sobre un índice de 200 000 pasajes.
- Reducción de errores de protocolo y de episodios sin respuesta respecto al modelo base zero-shot.
- Compatibilidad con decodificación especulativa no documentada; el autor cita compatibilidad con vLLM en los tags.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Atención al cliente con base de conocimiento externa: el adaptador puede orquestar búsquedas en un índice documental (`wiki_search`) y ejecutar cálculos puntuales (`python_exec`) para responder consultas que requieren varios saltos de información, reduciendo los episodios sin respuesta gracias a la mejora del 22,8 % al 8,5 % en fallos por agotamiento de turnos.
- Asistentes de investigación documental: para preguntas que exigen combinar hechos de varios artículos, el modelo encadena búsquedas y sintetiza la respuesta final, con una eficiencia media de 2,94 turnos por episodio.
- Pipelines RAG en producción: integrable en arquitecturas de recuperación aumentada donde el LLM decide cuándo y qué consultar; el menor porcentaje de errores de sintaxis (13,3 % por episodio) facilita el parseo robusto de las llamadas.
- Automatización de análisis de datos conversacional: el modelo puede invocar `python_exec` para calcular métricas o transformar datos dentro de un flujo de preguntas y respuestas multi-turno.
- Evaluación de agentes y benchmarks de QA multi-hop: sirve como baseline reproducible sobre HotpotQA y MuSiQue con protocolo de herramientas fijo, útil para comparar estrategias de RL y de test-time scaling.
- Despliegue con razonamiento test-time compute: combinado con el PRM companion y Best-of-4, adecuado para escenarios donde la precisión importa más que el coste, alcanzando 28,0 % EM y 37,89 % F1 en el subconjunto emparejado.
- Prototipado en hardware modesto: al ser un adaptador sobre un base de 3B, permite experimentar con agentes tool-use en GPUs de gama consumer sin renunciar al protocolo de herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el test completo de 1 000 preguntas (500 HotpotQA + 500 MuSiQue), decodificación greedy (`temperature=0.0`, `max_turns=5`):

| Checkpoint | EM global | F1 global | HotpotQA EM | MuSiQue EM | Turnos medios | Err. sintaxis/ep. | Sin resp. por turnos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zero-shot Qwen2.5-3B-Instruct | 0.2350 | 0.3141 | 0.3380 | 0.1320 | 3.419 | 19.1 % | 22.8 % |
| GRPO step_00050 (este repo) | 0.2430 | 0.3293 | 0.3420 | 0.1440 | 2.936 | 13.3 % | 8.5 % |
| GRPO step_00075 | 0.2260 | 0.3118 | 0.3140 | 0.1380 | 2.900 | 17.6 % | 13.0 % |
| GRPO step_00120 | 0.2020 | 0.2884 | 0.3020 | 0.1020 | 2.934 | 23.8 % | 17.4 % |

Resultados de test-time scaling en subconjunto emparejado de 200 preguntas (N=4 rollouts, `temperature=0.7`, `top_p=0.9`, reranking con PRM companion):

| Método | EM global | F1 global | HotpotQA EM | MuSiQue EM | Err. sintaxis/ep. |
|---|---:|---:|---:|---:|---:|
| Zero-shot greedy (T=0.0) | 0.2200 | 0.2879 | 0.3100 | 0.1300 | 22.0 % |
| GRPO step_00050 greedy (T=0.0) | 0.2200 | 0.2915 | 0.3000 | 0.1400 | 15.5 % |
| Majority Voting @4 (T=0.7) | 0.2200 | 0.3080 | 0.2900 | 0.1500 | 15.5 % |
| PRM Best-of-4 (product) | 0.2200 | 0.3137 | 0.3000 | 0.1400 | 5.0 % |
| PRM Best-of-4 (min) | 0.2300 | 0.3270 | 0.3000 | 0.1600 | 8.5 % |
| PRM Best-of-4 (mean) | 0.2650 | 0.3595 | 0.3100 | 0.2200 | 11.5 % |
| PRM Best-of-4 (last) | 0.2800 | 0.3789 | 0.3400 | 0.2200 | 11.0 % |
| Oracle Pass@4 | 0.3450 | 0.4732 | 0.4300 | 0.2600 | 18.0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB en disco; el modelo base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits (GGUF/AWQ/GPTQ) puede bajar a ~2-3 GB. Estas cifras son estimaciones estándar para un modelo de 3B y no aparecen en la información proporcionada.
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en FP16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en FP16 y en GPUs de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM (citado en los tags del modelo), llama.cpp/Ollama (aplicando el adaptador sobre el base cuantizado), TGI y Hugging Face PEFT para carga directa con `PeftModel`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-agentic-grpo-lora (este) | 3B + LoRA | no disponible | Agente multi-turn tool-use con GRPO sobre HotpotQA/MuSiQue | Apache 2.0 | Hugging Face (pesos PEFT) |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en la informacion | Instrucción generalista, sin entrenamiento agéntico específico | Apache 2.0 | Hugging Face |
| qwen2.5-3b-agentic-prm-lora (companion) | 3B + LoRA | no disponible | Process Reward Model para reranking de rollouts | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros modelos agénticos de 3B (por ejemplo, variantes de Llama 3.2 3B o Phi-3.5-mini) ni de resultados de benchmarks comunes como MMLU o HumanEval, por lo que la comparativa se limita a los modelos citados por el autor.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se declara soporte de otros idiomas.
- Especializado en QA multi-hop sobre HotpotQA y MuSiQue con un conjunto fijo de herramientas (`wiki_search`, `python_exec`); el rendimiento fuera de ese dominio o con otras herramientas no está documentado.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El checkpoint elegido (`step_00050`) es un punto temprano; el autor documenta que entrenamientos más largos degradan el formato de las llamadas a herramientas por deriva de KL.
- Riesgo de alucinación inherente a un modelo de 3B en tareas de QA en dominio abierto; el EM de 24,3 % en el test completo indica que la mayoría de respuestas no coinciden exactamente con la referencia.
- El porcentaje de errores de sintaxis por episodio sigue siendo del 13,3 %, lo que exige parseo tolerante a fallos en producción.
- El adaptador no es autónomo: requiere cargar el base Qwen2.5-3B-Instruct y aplicar los pesos PEFT; el rendimiento depende de la versión del base y del tokenizador.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen2.5-3B-Instruct.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ptvnck/qwen2.5-3b-agentic-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- PRM companion: https://huggingface.co/ptvnck/qwen2.5-3b-agentic-prm-lora
- Dataset: https://huggingface.co/datasets/ptvnck/agentic-multihop-prm-mc
- Repositorio GitHub: https://github.com/Pautovv/agentic_rl_prm
- Run de Weights & Biases: https://forge.coreweave.com/wandb/ch3romanii-ch3romanii/agentic-rl-prm/runs/fzzqesr9
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset MuSiQue: https://huggingface.co/datasets/bdsaglam/musique
