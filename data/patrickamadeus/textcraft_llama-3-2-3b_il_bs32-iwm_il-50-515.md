# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.50.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.50.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo se ha entrenado mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas del entorno TextCraft, un benchmark de fabricación de objetos en Minecraft expresado en lenguaje natural. El objetivo es que el modelo actúe como agente que, dado un estado del entorno y un objetivo, genere la siguiente acción correcta (state -> action).

Se trata de un checkpoint intermedio: el nombre indica que corresponde al paso 50 de un calendario de 515 pasos de entrenamiento, es decir, aproximadamente 0,53 épocas sobre las 2.992 trayectorias expertas liberadas del conjunto osunlp/early-experience textcraft/expert_sft.jsonl. No es, por tanto, un modelo final convergido, sino una instantánea tomada a mitad del entrenamiento.

El modelo conserva la arquitectura original de Llama 3.2 3B (transformer decoder-only denso, 3.606.752.256 parámetros) y hereda la licencia Llama 3.2. Su relevancia es acotada: sirve como referencia para estudiar el comportamiento de agentes de talla pequeña en tareas de planificación con acciones discretas y como punto de partida para reproducir o continuar el entrenamiento de imitación en TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: 131.072 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion publicada) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | SFT full fine-tune (LlamaFactory) |
| Checkpoint | paso 50 de 515 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606.752.256 parámetros con atención causal estándar. El ajuste se realizó con LlamaFactory en modalidad SFT de ajuste completo (no LoRA), con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 32 filas por paso, donde cada fila corresponde a un par (estado, acción) extraído de trayectorias expertas.

Los datos de entrenamiento son las 2.992 trayectorias expertas liberadas en osunlp/early-experience (textcraft/expert_sft.jsonl), una fila por paso. El checkpoint publicado corresponde al update 50 de un calendario de 515 pasos, lo que equivale a 0,53 épocas sobre ese conjunto. No se documenta uso de RLHF, DPO ni ninguna innovación arquitectónica adicional; el interés técnico reside en el procedimiento de imitación sobre un entorno de acciones discretas y en el esquema de nomenclatura que codifica benchmark, modelo, algoritmo, batch y etapa de entrenamiento.

## Capacidades

- Generación de acciones de agente en el entorno TextCraft: dado un estado y un objetivo de fabricación, produce la siguiente acción (obtener, fabricar, etc.).
- Razonamiento secuencial de corto alcance para planificación de recetas de crafteo en Minecraft.
- Generación de texto y conversación general, heredadas del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no reentrenado específicamente para ello en este checkpoint).
- Capacidades multilingües heredadas del modelo base, sin evaluación específica publicada para este ajuste.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en aprendizaje por imitación: usar el checkpoint como referencia del estado del entrenamiento en el paso 50 para comparar curvas de éxito frente a checkpoints posteriores del mismo calendario.
- Agente de planificación en TextCraft: desplegar el modelo como política que recibe el estado textual del entorno y emite la siguiente acción, midiendo la tasa de éxito en los 170 objetivos sin trayectoria liberada.
- Reproducción de experimentos: continuar el entrenamiento desde este checkpoint con LlamaFactory para completar los 515 pasos y evaluar la mejora en éxito.
- Estudio de agentes de talla pequeña: analizar hasta qué punto un modelo de 3B puede resolver tareas de planificación con acciones discretas frente a modelos mayores.
- Generación de datos sintéticos de trayectorias: emplear las acciones generadas para aumentar el conjunto de entrenamiento y filtrar después por éxito en el entorno.
- Evaluación de robustez de políticas: medir la degradación del éxito al variar temperatura de muestreo (el autor reporta resultados a temperatura 0,4) y número de rondas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4) | Tasa de exito | 44,1 % (pesos en el update 50 de 515) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB para inferencia cómoda con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con el pipeline de generación.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.50.515 | 3,6 B | 4.096 (entrenamiento) | Agente TextCraft por imitacion | llama3.2 | Hugging Face (35 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 | Instrucciones generales | llama3.2 | Hugging Face (amplia) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 131.072 | Instrucciones generales, menor coste | llama3.2 | Hugging Face (amplia) |

No se dispone de datos de rendimiento comparables en TextCraft para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 515, por lo que el modelo no ha completado su calendario de entrenamiento y su rendimiento no representa el máximo alcanzable.
- Especialización estrecha: el ajuste está orientado a TextCraft; fuera de ese entorno puede degradarse su comportamiento respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones no válidas o inventar objetos y recetas inexistentes en el entorno.
- Contexto de entrenamiento limitado a 4.096 tokens, aunque el modelo base soporte ventanas mucho mayores.
- Idiomas: no hay evaluación específica de capacidades multilingües tras el ajuste.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de un despliegue en producción.
- Sin datos de sesgos, evaluación de seguridad ni pruebas de robustez publicadas para este checkpoint.
- El modelo no incluye visión, audio ni herramientas de razonamiento extendido más allá de lo heredado del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.50.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
