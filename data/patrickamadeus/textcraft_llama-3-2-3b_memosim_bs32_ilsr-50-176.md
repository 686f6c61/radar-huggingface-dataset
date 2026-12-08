# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176

## Resumen

textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. El modelo está especializado en la resolución de tareas del entorno TextCraft, un benchmark de planificación y ejecución de objetivos expresados en lenguaje natural dentro de un mundo de crafting basado en texto. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a evaluar técnicas de memoria y simulación (MemoSim) aplicadas al razonamiento multi-paso.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros (3.606.752.256 parámetros reales según los pesos en safetensors) y ha sido entrenado mediante SFT con LlamaFactory sobre una mezcla de trayectorias expertas liberadas y filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8). El checkpoint publicado corresponde al paso 50 de un schedule de 176 pasos, es decir, aproximadamente 0,28 épocas sobre 5.623 filas de entrenamiento, por lo que los pesos representan una instantánea intermedia del entrenamiento.

Su relevancia es acotada y experimental: sirve como referencia para estudiar cómo el ajuste fino sobre datos de memoria simulada afecta al rendimiento en tareas de planificación con interacción. No está pensado para despliegue en producción ni para uso conversacional general, y su licencia hereda las restricciones de Llama 3.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2-3B: no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el repo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (no LoRA), realizado con LlamaFactory SFT en bf16, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en etapas identificadas en el nombre del modelo. La etapa publicada, ILSR.50.176, combina dos fuentes de datos mezcladas y barajadas: 2.992 trayectorias expertas liberadas (una fila por paso, procedentes de osunlp/early-experience textcraft/expert_sft.jsonl) y 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base, cuyos resultados fueron predichos por MemoSim desde memoria (sin rewind) y filtrados con el modelo base. En total, 5.623 filas, con batch efectivo de 32 filas por paso de optimizador. El checkpoint corresponde al paso 50 de 176, esto es, 0,28 épocas.

La innovación técnica destacable es el uso de MemoSim para predecir resultados de acciones sin necesidad de re-ejecutar el entorno, lo que permite generar datos de reflexión a escala y filtrarlos antes de incorporarlos al SFT. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a objetivos dentro del entorno TextCraft.
- Planificación de secuencias de acciones para obtener objetos de crafting a partir de recetas y recursos disponibles.
- Aprendizaje por imitación de trayectorias expertas y de reflexiones sintéticas sobre alternativas de acción.
- Capacidad conversacional heredada del modelo base Llama-3.2-3B-Instruct, aunque no es el foco del ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se documenta en la model card).
- Soporte de agentes: parcial, en el sentido de que el modelo está entrenado para episodios de hasta 20 rondas en TextCraft.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en planificación con LLM: el modelo sirve como punto de comparación para estudiar el efecto de datos de reflexión sintética y memoria simulada en tareas de planificación de horizonte corto (20 rondas).
- Evaluación de técnicas de data augmentation: permite reproducir el pipeline ILSR (expertos + reflexiones filtradas) y medir su impacto frente a SFT solo con expertos.
- Baseline en el benchmark TextCraft: útil para comparar arquitecturas o estrategias de entrenamiento sobre los 170 objetivos sin trayectoria liberada.
- Estudio de checkpoints intermedios: al ser una instantánea en el paso 50 de 176, permite analizar la evolución del rendimiento durante el entrenamiento.
- Generación de trayectorias sintéticas: puede emplearse para producir datos de interacción en entornos de crafting textual que luego se filtren con un modelo mayor.
- Reproducibilidad de experimentos académicos: al documentarse hiperparámetros, semilla y composición del dataset, facilita la réplica de resultados en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4) | Tasa de éxito | 36,5 (pesos en la actualización 50 de 176) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, en torno a 9-10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero realizables con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para inferencia concurrente; RTX 4090, RTX 3090 o RTX 4080 para uso individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 8-12 GB requeriría cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory para evaluación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176 | 3,6 B | 4.096 (entrenamiento) | TextCraft (planificación) | llama3.2 | Hugging Face (45 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación directa con los modelos de propósito general no es del todo justa, ya que este checkpoint está especializado en un único entorno. Frente al modelo base, pierde capacidad conversacional general a cambio de rendimiento específico en TextCraft (36,5% de éxito). Los datos de benchmarks de los modelos alternativos en TextCraft no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 176, por lo que no representan el modelo final del schedule de entrenamiento.
- Especialización estrecha: el ajuste está orientado a TextCraft; el rendimiento en tareas generales de conversación, código o matemáticas puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo LLM, puede generar acciones o recetas inexistentes en el entorno; el filtrado con el modelo base durante la generación de datos no elimina este riesgo en inferencia.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama 3.2-3B-Instruct y de los datos sintéticos generados por Qwen3.8-27B-FP8.
- Limitaciones de contexto: el entrenamiento usa 4.096 tokens; no se documenta el contexto nativo soportado tras el ajuste.
- Idiomas: no se especifican; se asume principalmente inglés por el benchmark y los datos de entrenamiento.
- Restricciones de licencia: hereda la licencia llama3.2, que impone condiciones de uso comercial, atribución "Built with Llama" y restricciones de redistribución; es necesario revisar los términos completos antes de cualquier uso en producción.
- Uso en producción: no recomendado; se trata de un artefacto de investigación con 45 descargas y sin validación externa.
- Trazabilidad de datos: parte de los datos de entrenamiento son sintéticos y generados por un modelo de terceros (Qwen3.8-27B-FP8), lo que introduce dependencias y posibles sesgos no auditados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: osunlp/early-experience (ruta textcraft/expert_sft.jsonl) — referencia citada en la model card, sin URL directa disponible en la información proporcionada.
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
