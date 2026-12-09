# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea TextCraft, un entorno de razonamiento multi-paso basado en texto en el que el modelo debe ejecutar secuencias de acciones para alcanzar un objetivo. El entrenamiento se ha realizado mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no mediante instrucciones generales.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales y un contexto máximo de entrenamiento de 4.096 tokens. Su relevancia es acotada: se trata de un artefacto de investigación que demuestra un pipeline de SFT (supervised fine-tuning) sobre un benchmark concreto, no de un modelo de propósito general. El checkpoint publicado corresponde al paso 400 de un schedule de 515 pasos, por lo que los pesos son una instantánea intermedia del entrenamiento.

La model card documenta un resultado de éxito del 59,4 % en TextCraft sobre 170 objetivos sin trayectoria publicada, evaluados con una temperatura de 0,4 y 20 rondas por episodio. No se proporcionan datos de benchmarks generales como MMLU o HumanEval, ni información sobre idiomas soportados más allá del inglés implícito en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16/fp32 según el formato de Llama 3.2) |
| Idiomas soportados | no disponible (heredados del modelo base, predominantemente inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606.752.256 parámetros con atención causal estándar y RoPE. El ajuste fino se realizó con LlamaFactory mediante SFT (supervised fine-tuning) completo, no con LoRA ni adaptadores. Los hiperparámetros documentados son: learning rate 1e-5, schedule cosine con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se estructuró en etapas identificadas en el nombre del modelo. La etapa 1 (IL.400.515) corresponde a aprendizaje por imitación sobre filas experto (estado → acción) extraídas de 2.992 trayectorias expertas liberadas del dataset osunlp/early-experience (textcraft/expert_sft.jsonl). El batch efectivo fue de 32 filas por paso, y el checkpoint publicado corresponde al paso 400 de 515, es decir, 4,28 épocas sobre las 2.992 filas. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas TextCraft (secuencias de acciones estado → acción).
- Ejecución de planes de acción en entornos de texto estructurados, con hasta 20 rondas por episodio según la evaluación documentada.
- Aprendizaje por imitación de trayectorias expertas, lo que le permite replicar estrategias de resolución del benchmark.
- Capacidades generales heredadas del modelo base Llama 3.2 3B Instruct (generación de texto, instrucciones básicas), aunque el ajuste fino puede haber degradado parte de ellas.
- Soporte de tool calling / function calling: no disponible de forma específica; heredado potencialmente del modelo base, no verificado.
- Soporte de agentes y multi-step reasoning: orientado específicamente a agentes en el entorno TextCraft.
- Capacidades multilingües: no documentadas; el modelo base soporta principalmente inglés.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como referencia reproducible para estudiar cómo el SFT completo sobre trayectorias expertas afecta al rendimiento en un benchmark de agentes textuales, con hiperparámetros y schedule documentados.
- Evaluación de agentes en entornos TextCraft: permite comparar políticas entrenadas con imitación frente a baselines, usando los 170 objetivos sin trayectoria publicada como conjunto de test.
- Reproducción de experimentos: el nombre del modelo codifica benchmark, modelo base, método, batch y pasos, lo que facilita la trazabilidad en estudios comparativos de pipelines de SFT.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones que sirvan como datos adicionales para entrenar políticas más robustas o para análisis de errores.
- Estudio de degradación de capacidades generales: al ser un fine-tune completo sobre una tarea estrecha, es útil para medir la pérdida de rendimiento en tareas generales del modelo base (catastrophic forgetting).
- Docencia y divulgación: ejemplo práctico de cómo se documenta un checkpoint intermedio de un schedule de entrenamiento y cómo se interpreta su nomenclatura.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 59,4 % | 170 objetivos sin trayectoria publicada, 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos del paso 400 de 515 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere conversión a GGUF o GPTQ/AWQ, no incluida en el repo).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 con contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 (12 GB) con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515 | 3,6 B | 4.096 | 59,4 % éxito en TextCraft | llama3.2 | Hugging Face (26 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | No evaluado en TextCraft en esta ficha | llama3.2 | Hugging Face (amplia) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 | No evaluado en TextCraft en esta ficha | llama3.2 | Hugging Face (amplia) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | No evaluado en TextCraft en esta ficha | Apache 2.0 | Hugging Face (amplia) |

La comparación directa con alternativas en TextCraft no está disponible, ya que no se han publicado resultados de otros modelos en ese benchmark dentro de la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para TextCraft; su uso como modelo de propósito general probablemente degrade el rendimiento respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 400 de 515, no al final del schedule, por lo que el rendimiento puede no ser el óptimo del entrenamiento.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: elevado en tareas fuera de TextCraft, ya que el ajuste fino no refuerza la veracidad factual.
- Limitaciones de contexto: 4.096 tokens de entrenamiento, inferior a los 128.000 tokens del modelo base; el uso con contextos más largos no está validado.
- Idiomas: no documentados; probablemente limitado al inglés del dataset de entrenamiento.
- Licencia: Llama 3.2 Community License, con restricciones para uso comercial (requiere cumplir la política de uso aceptable y, en algunos casos, atribución).
- Uso en producción: no recomendado sin una evaluación específica; la model card no documenta pruebas de robustez, seguridad ni sesgos.
- Trazabilidad: el nombre del modelo codifica el pipeline, pero no se incluyen scripts de entrenamiento ni configuración completa en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
