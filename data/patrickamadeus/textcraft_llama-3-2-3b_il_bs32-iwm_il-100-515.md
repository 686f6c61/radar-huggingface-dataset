# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.100.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.100.515 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea TextCraft, un entorno de tipo agente en el que el modelo debe ejecutar acciones sobre un estado textual para alcanzar objetivos concretos. El entrenamiento se ha llevado a cabo mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no mediante instrucciones generales, lo que lo convierte en un artefacto de investigación orientado a un benchmark específico.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso con 3.606.752.256 parámetros reales según los pesos en safetensors) y la licencia llama3.2. El checkpoint publicado corresponde al paso 100 de un schedule de 515 pasos, es decir, una instantánea intermedia de un entrenamiento que no llegó a completarse según la nomenclatura del autor. Con solo 34 descargas y ningún "like", es un modelo de nicho, útil fundamentalmente como referencia para quienes investigan agentes basados en modelos pequeños o reproducen experimentos de TextCraft.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino completo sobre un modelo de 3B para tareas de razonamiento multi-paso con acciones, con un resultado declarado de 47,1 de éxito en el conjunto de 170 objetivos sin trayectoria publicada. No es un modelo de propósito general ni está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 3B: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, sin datos declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención por causalidad estándar, y se somete a un ajuste fino completo (full fine-tune) mediante LlamaFactory SFT. La configuración declarada es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 32 filas por paso (bs32-iwm), donde cada paso equivale a una actualización del optimizador.

El entrenamiento es de aprendizaje por imitación sobre filas experto (estado -> acción) provenientes de 2.992 trayectorias expertas publicadas en osunlp/early-experience (textcraft/expert_sft.jsonl). El checkpoint corresponde al paso 100 de 515, lo que supone aproximadamente 1,07 épocas sobre las 2.992 filas. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional; se trata de un SFT supervisado convencional sobre un modelo base ya instruido.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas del entorno TextCraft.
- Ejecución de acciones sobre estados textuales (formato estado -> acción) aprendida por imitación de trayectorias expertas.
- Planificación de secuencias de acciones dentro de un episodio de hasta 20 rondas, según la evaluación declarada.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación, código, matemáticas básicas), aunque no han sido evaluadas ni preservadas explícitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma específica; heredado del base sin verificación.
- Capacidades multilingües: no disponibles (sin datos declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes basados en modelos pequeños: sirve como punto de partida reproducible para estudiar cómo un modelo de 3B aprende políticas de acción por imitación en entornos textuales como TextCraft.
- Reproducción de experimentos de TextCraft: el checkpoint permite comparar el rendimiento en el paso 100 frente a schedules completos o configuraciones alternativas de batch y learning rate.
- Evaluación de ajuste fino completo frente a LoRA: al ser un full fine-tune, es útil para medir el coste y el beneficio de actualizar todos los pesos en tareas de agente con pocos datos (2.992 filas).
- Generación de trayectorias sintéticas para aumentar datos: el modelo puede producir secuencias estado-acción que, filtradas por éxito, alimenten posteriores rondas de entrenamiento.
- Estudio de degradación de capacidades generales: permite analizar cuánto pierde un modelo instruido al especializarse en una tarea concreta mediante SFT.
- Docencia y demostraciones de pipelines LlamaFactory: la configuración declarada (bf16, paged AdamW 8-bit, schedule coseno) es un ejemplo práctico de receta de entrenamiento reproducible en una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada, un episodio cada uno, 20 rondas, temperatura 0.4, D-86) | Tasa de éxito | 47,1 (pesos en la actualización 100 de 515) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se distribuyen GGUF en el repo, habría que convertir los safetensors).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia de referencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; Transformers con PyTorch para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.100.515 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft por imitación | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Instrucciones generales y tool calling | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparación con alternativas especializadas en TextCraft no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 100 de 515, por lo que el modelo no ha completado el schedule de entrenamiento declarado.
- Especialización estrecha: entrenado exclusivamente sobre trayectorias de TextCraft; su comportamiento fuera de ese entorno no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: alto en tareas generales, ya que el ajuste fino sobre acciones puede degradar las capacidades instruidas originales.
- Idiomas: sin datos declarados; no se garantiza un rendimiento multilingüe más allá del heredado del base.
- Contexto: el entrenamiento usa 4.096 tokens, muy por debajo del contexto nativo del modelo base, lo que puede limitar tareas de contexto largo.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Sesgos: no documentados por el autor; hereda los del modelo base sin mitigación específica.
- Madurez: 34 descargas y ningún "like" indican un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.100.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
