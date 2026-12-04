# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176

## Resumen

textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en la resolución de tareas del benchmark TextCraft, un entorno de planificación y ejecución de recetas donde el agente debe combinar objetos y seguir secuencias de acciones para alcanzar un objetivo textual. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a investigación en agentes y razonamiento multi-paso.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parámetros (3,6 mil millones) y se entrena mediante supervisión fina (SFT) con LlamaFactory, combinando trayectorias expertas liberadas del dataset early-experience de osunlp con filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas por MemoSim. El checkpoint publicado corresponde al paso 150 de un schedule de 176 pasos, es decir, una instantánea a mitad de entrenamiento (0,85 épocas sobre 5.623 filas).

Su relevancia es acotada pero concreta: documenta un experimento reproducible sobre cómo las "experiencias imaginadas" (reflexiones predichas desde memoria sin rewind) afectan al rendimiento en tareas de planificación. El modelo reporta un 48,8 % de éxito en TextCraft sobre 170 objetivos sin trayectoria liberada, un dato útil para investigadores que comparan estrategias de aumento de datos en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (no LoRA), con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se realizó con LlamaFactory SFT.

La etapa publicada (ILSR.150.176) combina dos fuentes de datos: 2.992 trayectorias expertas liberadas del dataset early-experience de osunlp (textcraft/expert_sft.jsonl) y 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base, con sus resultados predichos por MemoSim desde memoria (sin rewind) y filtradas por el modelo base. En total, 5.623 filas mezcladas y barajadas, con 32 filas por paso de optimización. El checkpoint corresponde al paso 150 de 176, equivalente a 0,85 épocas. La innovación metodológica es el uso de "experiencias imaginadas" (reflexiones con resultados simulados desde memoria) como aumento de datos para SFT, en lugar de reejecutar el entorno.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a planificación de acciones.
- Ejecución de tareas secuenciales en el entorno TextCraft (combinación de objetos, seguimiento de recetas).
- Razonamiento basado en reflexión: el entrenamiento incluye filas de reflexión sobre alternativas y resultados predichos.
- Capacidad de seguir instrucciones heredada de Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint.
- Soporte de agentes: sí, orientado a episodios de hasta 20 rondas en TextCraft.
- Capacidades multilingües: no documentadas; presumiblemente limitadas al inglés por el dataset de entrenamiento.
- Capacidades especiales: no se documentan vision, audio ni thinking mode.

## Casos de uso

- Investigación en agentes de planificación: el modelo sirve como referencia reproducible para medir el efecto de experiencias imaginadas en tareas de planificación secuencial, usando el protocolo de 170 objetivos y 20 rondas descrito.
- Evaluación de aumento de datos sintéticos: permite comparar el rendimiento de un SFT con reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) frente a SFT solo con trayectorias expertas.
- Reproducción de experimentos: el repo incluye resume/ con la configuración exacta, hashes del dataset y commit de git, lo que facilita la replicación del entrenamiento en otras máquinas.
- Baseline para fine-tuning en entornos tipo TextCraft: sirve como punto de partida para quien quiera ajustar Llama-3.2-3B a dominios de planificación similares.
- Estudio de checkpoints intermedios: al ser una instantánea al paso 150 de 176, permite analizar la evolución del rendimiento a mitad de schedule.
- Docencia y divulgación: ejemplo concreto de pipeline LlamaFactory + MemoSim + filtrado por modelo base para enseñar flujos de SFT con datos sintéticos.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Contexto |
|---|---|---|---|
| TextCraft | Tasa de éxito | 48,8 | 170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en el update 150 de 176 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) también válida.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16; en GPUs de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con LlamaFactory.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176 | 3,6 B | 4.096 | 48,8 % éxito | llama3.2 | Hugging Face (22 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | no disponible | llama3.2 | Hugging Face |
| Modelos de la familia Qwen3 de ~3-4 B | ~3-4 B | variable | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en TextCraft para los modelos alternativos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 150 de 176), no el modelo final del schedule; el rendimiento puede no ser el óptimo del entrenamiento.
- Especialización estrecha en TextCraft; el rendimiento en tareas generales de lenguaje no está evaluado y probablemente se haya degradado respecto al modelo base.
- Idiomas soportados no documentados; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación en la predicción de resultados de acciones (MemoSim predice desde memoria sin rewind), lo que puede introducir sesgos en el aprendizaje.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar los términos antes de cualquier despliegue en producción.
- Solo 22 descargas y 0 likes: modelo de investigación sin validación comunitaria.
- Sin información sobre sesgos específicos, pero hereda los del modelo base Llama-3.2-3B-Instruct.
- No apto para producción generalista: su uso previsto es experimental y de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: osunlp/early-experience (textcraft/expert_sft.jsonl)
