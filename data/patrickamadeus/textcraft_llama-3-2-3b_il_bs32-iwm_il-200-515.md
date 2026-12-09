# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.200.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.200.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea TextCraft, un entorno de texto donde un agente debe ejecutar secuencias de acciones (recetas de crafting) a partir de instrucciones en lenguaje natural. El entrenamiento se realizó mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no mediante instrucciones generales.

El modelo parte de la arquitectura Llama 3.2 de 3.600 millones de parámetros (3.606.752.256 exactos según los pesos en safetensors) y conserva la ventana de contexto nativa del modelo base. Su relevancia es acotada: se trata de un experimento de investigación sobre agentes en entornos textuales, con solo 35 descargas y sin métricas publicadas más allá del éxito en la tarea TextCraft (51,2 sobre 170 objetivos). No es un modelo de propósito general ni está pensado para producción.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor; cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max length 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar. No se introducen cambios arquitectónicos: se reutiliza la estructura del modelo base y se entrenan todos los pesos. El entrenamiento se realizó con LlamaFactory en modo SFT (supervised fine-tuning), con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada es de aprendizaje por imitación sobre filas experto (estado → acción): 2.992 trayectorias expertas liberadas (osunlp/early-experience, textcraft/expert_sft.jsonl), una fila por paso, con batch efectivo de 32 filas. El checkpoint publicado corresponde al paso 200 de un schedule de 515 pasos, es decir, 2,14 épocas sobre las 2.992 filas; los pesos son una instantánea a mitad del schedule. No se documentan etapas de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a la ejecución de acciones en el entorno TextCraft.
- Aprendizaje por imitación de políticas experto: dado un estado del entorno en texto, produce la siguiente acción.
- Planificación multi-paso dentro de un episodio (hasta 20 rondas por episodio en la evaluación).
- No hay evidencia de soporte de tool calling o function calling en la información disponible.
- No hay evidencia de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el ajuste se realizó sobre un dataset específico en inglés presumiblemente, sin confirmación.

## Casos de uso

- Investigación en agentes textuales: servir como política de referencia en el entorno TextCraft para comparar algoritmos de aprendizaje por imitación frente a otras estrategias (RL, búsqueda).
- Evaluación de recetas de crafting: el modelo puede generar secuencias de acciones para objetivos de crafting a partir de instrucciones en lenguaje natural, útil para estudiar la generalización a objetivos no vistos.
- Baseline en experimentos de imitación: al ser un checkpoint intermedio (paso 200 de 515), permite analizar el efecto del número de pasos de entrenamiento sobre el éxito en la tarea.
- Reproducción de experimentos: el nombre del modelo codifica benchmark, modelo base, algoritmo, batch y schedule, lo que facilita la trazabilidad en estudios comparativos.
- Estudio de sobreajuste y generalización: con solo 2.992 trayectorias y 2,14 épocas, es un caso útil para medir cómo la imitación escala con datos limitados.
- Docencia y divulgación: ejemplo didáctico de full fine-tune con LlamaFactory sobre un modelo de 3B en una tarea acotada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada) | 51,2 de éxito | 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en el update 200 de 515 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para secuencias de 4.096 tokens.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se distribuyen versiones cuantizadas en el repo, habría que generarlas).
- GPU recomendadas: A100 o H100 para evaluación a gran escala; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) igualmente válida.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), Transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL (este) | 3,6B | no disponible (entrenado a 4.096) | Agente TextCraft (imitación) | llama3.2 | Hugging Face, 35 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente en TextCraft (p. ej. variantes de osunlp/early-experience) | variable | variable | Agente TextCraft | variable | no disponible en detalle |

La comparación directa con alternativas de la misma categoría (agentes TextCraft) no está disponible con datos numéricos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 35 descargas y 0 likes: no hay validación comunitaria ni garantías de robustez.
- Es un checkpoint intermedio (paso 200 de 515), no el final del schedule; el rendimiento podría no ser el óptimo del entrenamiento.
- Especializado exclusivamente en TextCraft: no es adecuado para tareas generales de texto, código o matemáticas.
- Riesgo de alucinación en acciones fuera de la distribución del dataset experto (2.992 trayectorias).
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, sin evaluación específica.
- Idiomas: no confirmados; el ajuste se realizó sobre un dataset concreto sin evaluación multilingüe.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de Meta antes de cualquier uso en producción.
- No se distribuyen cuantizaciones ni formatos GGUF; habría que generarlos.
- Sin soporte documentado de tool calling ni agentes generales fuera de TextCraft.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.200.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience (referenciado en la model card)
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
