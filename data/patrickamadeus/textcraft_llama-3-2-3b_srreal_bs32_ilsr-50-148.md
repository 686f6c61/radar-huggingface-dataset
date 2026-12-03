# patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.50.148

## Resumen

textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.50.148 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos TextCraft del proyecto osunlp/early-experience. El modelo está especializado en actuar como agente dentro del entorno TextCraft, un benchmark de crafting por pasos donde el agente debe ejecutar comandos para obtener objetos a partir de recetas. No es un modelo de propósito general: es un checkpoint intermedio de un entrenamiento de 148 actualizaciones, liberado en la actualización 50.

La relevancia del modelo es metodológica más que práctica. Implementa la técnica de "early experience" descrita en Zhang et al. (arXiv 2510.08558), en la que el modelo base genera reflexiones sobre acciones alternativas ejecutadas realmente en el entorno, y esas reflexiones se mezclan con las trayectorias expertas para el ajuste supervisado. El resultado es un agente de 3.606 millones de parámetros con una tasa de éxito del 32,9% en 170 objetivos de test retenidos.

Se distribuye únicamente como pesos (sin estado del optimizador), en formato safetensors, con licencia llama3.2, y está pensado para investigación en agentes y aprendizaje por experiencia temprana, no para despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parámetros con atención causal estándar. El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing, sobre 2 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usa el optimizador paged AdamW de 8 bits con learning rate 5e-06, schedule coseno con 3% de warmup y semilla 0. El batch es de 32 filas por actualización (16 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre todos los turnos del asistente en filas multiturno.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del conjunto textcraft de osunlp/early-experience (374 trayectorias de AgentTraj-L de AgentGym, una fila por paso) con 1.726 filas de reflexión generadas por el propio modelo base. Para generar cada reflexión, el modelo propuso acciones alternativas a cada estado experto, cada una se ejecutó en el entorno y el modelo escribió cinco reflexiones con el prompt de la sección 4.3 del paper; se conservó la primera reflexión completa, sin palabras prohibidas y que llevaba al mismo modelo a la acción experta. El checkpoint liberado corresponde a la actualización 50 de 148 (0,34 épocas sobre 4.718 filas), y no incluye el estado del optimizador.

## Capacidades

- Generación de texto y razonamiento paso a paso dentro del entorno TextCraft: interpretar el estado del juego, elegir comandos y encadenar acciones.
- Ejecución de acciones de agente multi-paso con hasta 20 rondas por episodio en la evaluación.
- Aprendizaje por experiencia temprana: el modelo ha sido entrenado con reflexiones sobre resultados reales de acciones alternativas, no solo con imitación de trayectorias expertas.
- Capacidades heredadas del base Llama-3.2-3B-Instruct (generación de texto, código, matemáticas básicas, multilingüismo), aunque no se han evaluado en este checkpoint.
- No se documenta soporte específico de tool calling, function calling ni visión en la información proporcionada.

## Casos de uso

- Investigación en agentes con experiencia temprana: usar el checkpoint como referencia para reproducir o comparar la técnica de Zhang et al. sobre TextCraft, ya que el autor documenta el pipeline completo de generación de reflexiones y el protocolo de evaluación.
- Evaluación de checkpoints intermedios: al liberarse en la actualización 50 de 148, permite estudiar la curva de aprendizaje del agente y comparar con el checkpoint final del mismo schedule.
- Entorno de crafting como banco de pruebas de planificación: el modelo sirve para experimentar con políticas de exploración y selección de acciones en un dominio con estado discreto y recompensa verificable.
- Estudio de la mezcla datos expertos/reflexiones: el modelo permite analizar cómo afecta la proporción de filas de reflexión (1.726 frente a 2.992 pasos expertos) al rendimiento del agente.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Llama-3.2-3B-Instruct, puede servir como punto de partida para RL o DPO sobre el mismo entorno.
- Reproducción de resultados con hardware modesto: con 3.606 millones de parámetros y pesos en safetensors, se puede cargar en una sola GPU de 24 GB en bf16 para inferencia y evaluación del agente.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| TextCraft (tasa de éxito) | 32,9% | 170 objetivos retenidos sin trayectoria de entrenamiento, 1 episodio por objetivo, máximo 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y superiores; también en GPUs de 12 GB si se cuantiza a 8 bits o 4 bits, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el modelo está pensado para evaluación de agente y no para serving de propósito general.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TextCraft (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.50.148 | 3.606 M | 4.096 | 32,9% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.606 M | 128 K (nativo) | no disponible | llama3.2 | Hugging Face |
| Modelos de la familia early-experience (osunlp) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de resultados de TextCraft para el modelo base ni para otros checkpoints de la misma familia en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 50 de 148; el autor no garantiza que sea el mejor punto del schedule.
- Evaluación optimista: no hay conjunto de validación separado; los checkpoints se comparan sobre el mismo test, lo que infla la métrica del mejor checkpoint.
- Protocolo de test no estándar: el paper de referencia no incluye TextCraft, por lo que el protocolo de evaluación (170 objetivos, 20 rondas, temperatura 0,4) es una elección del autor, no un estándar de la literatura.
- Especialización estrecha: el modelo está ajustado para TextCraft y puede degradar capacidades generales del base; no se han evaluado MMLU, código ni matemáticas en este checkpoint.
- Idiomas no documentados: la model card no declara idiomas soportados; se asume el multilingüismo del base, pero sin verificación.
- Sin estado del optimizador: solo se publican pesos, por lo que no se puede reanudar el entrenamiento desde este punto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Riesgo de alucinación: como todo modelo de 3B, puede generar comandos inválidos o razonamientos incorrectos dentro del entorno; el agente debe validar las acciones contra el estado real.
- Sesgos: no documentados por el autor; se heredan los del base Llama-3.2-3B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRreal_bs32_ILSR.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- Entorno de agente: AgentGym / AgentTraj-L (https://github.com/WooooDyy/AgentGym)
