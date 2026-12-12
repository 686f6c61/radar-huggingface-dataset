# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2000.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2000.5312 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que un agente debe navegar por habitaciones, manipular objetos y completar instrucciones en lenguaje natural mediante acciones textuales. No es un modelo de propósito general: es un checkpoint intermedio de un pipeline de entrenamiento por imitación orientado a agentes.

El nombre codifica la receta completa: benchmark `alfworld`, modelo base Llama-3.2-3B, variante `Shuffled`, batch efectivo de 16 filas por paso y una etapa de entrenamiento `ILSR` (expert + reflection rows) que se detuvo en el paso 2.000 de un total de 5.312, es decir, aproximadamente 0,75 épocas sobre 42.482 filas. Los pesos publicados son solo los del modelo, sin estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un ajuste fino de Llama-3.2-3B para planificación y manipulación de objetos en entornos textuales, con un resultado declarado de 82,8% de éxito en 128 episodios del split *seen* de ALFWorld. Es útil para investigadores que trabajan en agentes LLM, aprendizaje por imitación y evaluación en ALFWorld, no como modelo de chat general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16/fp32; no se publican GGUF ni AWQ) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés; la model card no lo declara) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parámetros con atención causal estándar y RoPE. El ajuste fino es completo (no LoRA), realizado con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por actualización del optimizador.

Los datos de la etapa ILSR combinan 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.147 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas propias del modelo base y de resultados reales, mezcladas entre estados (variante *Shuffled*). Esas filas de reflexión se filtraron con el propio modelo base antes de incorporarlas. En total, 42.482 filas que el checkpoint ha recorrido en un 75% (paso 2.000 de 5.312). No se menciona RLHF ni DPO; el entrenamiento es SFT por imitación con datos aumentados por reflexión.

## Capacidades

- Generación de acciones textuales para el entorno ALFWorld: comandos como `go to`, `take`, `put`, `open`, `examine`.
- Planificación de tareas domésticas multi-paso en entornos textuales (localizar objetos, abrir receptáculos, colocar ítems).
- Razonamiento de corto alcance sobre el estado del entorno, condicionado a la observación textual recibida.
- Formato de salida orientado a agentes (una acción por turno), heredado del formato de instrucción de Llama-3.2-3B-Instruct.
- Capacidad multilingüe: no declarada en la model card; se asume la del modelo base, predominantemente inglés.
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación de agentes LLM en ALFWorld: usar el checkpoint como baseline reproducible para medir éxito en el split *seen* con 128 episodios, semillas 1000+ y 50 pasos, replicando la configuración declarada (temperatura 0,4).
- Investigación en aprendizaje por imitación con datos de reflexión: comparar esta variante *Shuffled* frente a otras recetas del mismo autor para aislar el efecto de mezclar filas expertas y de reflexión.
- Estudio de ajuste fino completo en modelos de 3B: analizar el coste y el rendimiento de un full fine-tune frente a LoRA en tareas de agente con contexto de 4.096 tokens.
- Generación de trayectorias sintéticas para destilación: ejecutar el modelo sobre estados de ALFWorld para producir acciones candidatas y filtrarlas posteriormente con un modelo mayor.
- Prototipado de agentes de manipulación de objetos en dominios textuales: adaptar el formato de acción a entornos tipo TextWorld propios y evaluar la transferencia del ajuste.
- Docencia y prácticas: ejemplo didáctico de pipeline completo (dataset experto + reflexión + SFT con LlamaFactory) con métricas de éxito publicadas.
- Análisis de robustez ante variaciones de estado: al haberse entrenado con filas mezcladas entre estados, sirve para estudiar sensibilidad al orden y a la distribución de observaciones.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en update 2000/5312 | 82,8% de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El dato de ALFWorld corresponde a un checkpoint intermedio, no al final del schedule de 5.312 pasos.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; presupuesto práctico de 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere convertir los safetensors a GGUF o AWQ, no publicado).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090, L40S o A10G para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin cuantizar; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) solo con cuantización.
- Opciones de despliegue: vLLM o TGI para serving con batching; llama.cpp u Ollama tras conversión a GGUF; transformers + accelerate para scripts de evaluación.
- Latencia y throughput: no disponibles. Al ser un modelo de 3B con contexto de 4.096, se espera un throughput alto en A100/H100, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled (este) | 3,6B | 4.096 | ALFWorld, SFT con reflexión | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos ALFWorld basados en LLaMA-2/7B (p. ej. trabajos de imitación con reflexión) | 7B | 4.096 | ALFWorld | varía | papers y repos académicos |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general | Apache 2.0 | Hugging Face |

La comparación directa con otros checkpoints de ALFWorld no está disponible en la información proporcionada; las alternativas de la tabla son referencias de categoría (mismo tamaño o misma tarea), no resultados medidos en las mismas condiciones.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.312, no al final del entrenamiento; el rendimiento puede no ser el óptimo de la receta.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este repo tal cual.
- Dominio muy restringido: entrenado exclusivamente para ALFWorld; el rendimiento fuera de ese entorno (chat general, código, matemáticas) no está evaluado y probablemente degrade respecto al modelo base.
- Riesgo de alucinación de acciones: puede emitir comandos no válidos o referirse a objetos inexistentes en el estado actual; el éxito del 82,8% implica un 17,2% de fallos en la configuración evaluada.
- Sesgos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados en esta ficha.
- Idiomas: la model card no declara idiomas; el entrenamiento es en inglés (ALFWorld y datasets en inglés), por lo que el uso en castellano no está soportado de forma fiable.
- Licencia llama3.2: impone restricciones de la Llama 3.2 Community License (atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos, políticas de uso aceptable); revisar antes de uso comercial.
- Dataset de reflexión generado por un modelo (`Qwen3.8-27B-FP8`) y filtrado por el base: posible propagación de errores y sesgos del generador en las trayectorias de entrenamiento.
- Reproducibilidad: el nombre del modelo codifica la receta, pero no se publican scripts de entrenamiento ni configuración completa más allá de los hiperparámetros de la model card.
- Trazabilidad: la fecha de creación indicada (2026-12-09) es futura respecto a la redacción habitual de fichas; conviene verificar la vigencia del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento citado (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluación citado (verl-agent): https://github.com/langfengQ/verl-agent
- ALFWorld (paper y entorno): https://alfworld.github.io/
