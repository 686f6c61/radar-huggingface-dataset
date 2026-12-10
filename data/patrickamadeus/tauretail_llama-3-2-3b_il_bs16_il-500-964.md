# patrickamadeus/tauretail_Llama-3.2-3B_IL_bs16_IL.500.964

## Resumen

tauretail_Llama-3.2-3B_IL_bs16_IL.500.964 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus dentro de un proyecto de investigación sobre agentes conversacionales. El modelo está especializado en tareas de atención al cliente en el dominio retail, concretamente sobre el benchmark tau-bench, y se ha entrenado mediante aprendizaje por imitación (imitation learning) a partir de trayectorias de experto generadas con APIGen-MT-5k.

El checkpoint publicado corresponde al paso 500 de un schedule de 964 pasos, es decir, un snapshot intermedio (aproximadamente 1,65 épocas sobre 4.838 filas de experto) y no el modelo final del entrenamiento. Esto es relevante para cualquier evaluador: los pesos representan un estado parcial del proceso formativo, no el resultado convergido.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB, el modelo hereda la arquitectura, el tokenizador y la licencia Llama 3.2 del modelo base de Meta. Su interés principal es metodológico: documenta de forma muy detallada el proceso de entrenamiento, la convención de nombres y las decisiones de diseño, lo que lo convierte en un artefacto útil para reproducibilidad de experimentos con agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantización | no disponible (el repo contiene safetensors en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card; hereda los del modelo base) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni adaptadores) del Llama-3.2-3B-Instruct de Meta, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros. El entrenamiento se realizó con LlamaFactory en modalidad SFT, con learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada es de aprendizaje por imitación sobre filas de experto (estado a acción): 4.838 trayectorias de retail generadas con APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por cada respuesta del agente. El batch efectivo es de 16 filas por paso, y el schedule completo consta de 964 pasos; el checkpoint publicado corresponde al paso 500 (1,65 épocas). No se documentan etapas de RLHF ni DPO en la información disponible. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio de atención al cliente retail.
- Ejecución de tareas de agente con llamadas a herramientas (tool calling) en el entorno tau-bench, con hasta 30 pasos de agente por episodio.
- Razonamiento secuencial orientado a la resolución de tareas de soporte (consultas de pedidos, devoluciones, cambios, etc., según el dominio de tau-bench retail).
- Aprendizaje por imitación de políticas de experto: el modelo reproduce el estilo de acción de las trayectorias de entrenamiento.
- Capacidades multilingües: no documentadas en la model card; dependen del modelo base.
- No se documentan modos de razonamiento explícito (thinking), visión ni audio.

## Casos de uso

- Agente de atención al cliente en retail: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas para consultar pedidos, procesar devoluciones o modificar direcciones, aprovechando su entrenamiento específico sobre trayectorias de tau-bench retail.
- Evaluación de políticas de agente: sirve como checkpoint intermedio para estudiar la curva de aprendizaje en imitación (paso 500 de 964) y comparar con el modelo final del schedule.
- Reproducción de experimentos: junto con el directorio `resume/` (configuración, hashes y commit), permite replicar el pipeline de entrenamiento y verificar resultados.
- Generación de datos sintéticos de soporte: puede producir respuestas de agente plausibles en el dominio retail para aumentar datasets de entrenamiento de otros modelos.
- Baseline en investigación de agentes: útil como referencia de un ajuste fino supervisado de bajo coste (3B parámetros) frente a modelos mayores en tareas de tool calling.
- Pruebas de integración de pipelines de agentes: al ser un modelo pequeño, se puede desplegar en entornos de desarrollo para validar orquestadores y formatos de herramientas antes de pasar a modelos mayores.
- Estudio de robustez conversacional: permite analizar cómo un checkpoint intermedio maneja clientes simulados (en el paper se usa un Qwen3.8-27B-FP8 local como cliente).

## Benchmarks y rendimiento

La model card reporta un único resultado sobre tau-bench retail (115 tareas de test, 4 trials, pass^1 y pass^4, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8):

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail | success (pass^1/pass^4, según redacción de la card) | 24,8 (checkpoint paso 500 de 964) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Tampoco se ofrece comparación con el modelo base ni con el checkpoint final del schedule.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-12 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 o H100 para throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; GPUs consumer de 8 GB o menos solo con cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el repo contiene safetensors compatibles con el ecosistema Llama).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_IL_bs16_IL.500.964 | 3,6 B | 4.096 (entrenamiento) | Agente retail (tau-bench), checkpoint intermedio | llama3.2 | Hugging Face (26 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación con los modelos de propósito general es orientativa: el modelo de patrickamadeus está especializado en un único dominio y representa un checkpoint parcial, por lo que no es directamente intercambiable con los anteriores fuera de tareas de agente retail.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 964; no es el modelo final del entrenamiento y su rendimiento puede mejorar con el checkpoint completo.
- Dominio muy restringido: entrenado exclusivamente sobre trayectorias de retail de tau-bench; el rendimiento fuera de ese dominio no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo de 3B ajustado por imitación, puede generar acciones o respuestas plausibles pero incorrectas, especialmente ante estados no vistos durante el entrenamiento.
- Sesgos: no documentados; hereda los sesgos del modelo base y de las trayectorias sintéticas de APIGen-MT-5k.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se realizó sobre un dataset en inglés (tau-bench), por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Reproducibilidad: el autor documenta configuración, hashes y commit, pero el estado del optimizador no se publica (permanece en la máquina de entrenamiento), lo que limita la reanudación exacta del entrenamiento.
- Sin datos de benchmarks generales: no hay evidencia de rendimiento en tareas fuera de tau-bench retail.
- Cliente simulado: los resultados de tau-bench se obtuvieron con un Qwen3.8-27B-FP8 local como cliente; el rendimiento con clientes reales puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_IL_bs16_IL.500.964
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Benchmark tau-bench: no disponible en la información proporcionada
- Dataset APIGen-MT-5k: no disponible en la información proporcionada
