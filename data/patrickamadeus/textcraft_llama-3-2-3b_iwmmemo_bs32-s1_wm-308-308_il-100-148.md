# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.100.148

## Resumen

`textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.100.148` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a una tarea concreta: el entorno TextCraft, un benchmark de planificación y ejecución de recetas de crafteo en texto. El modelo se entrena en dos etapas sucesivas, una primera de modelado del mundo (world model) y una segunda de imitación de trayectorias expertas (imitation learning).

El nombre del repositorio codifica el pipeline de entrenamiento: `WM.308.308` indica una primera etapa completada (308 pasos de 308 programados, una época sobre 9.855 filas de world model) e `IL.100.148` indica una segunda etapa en curso, con los pesos capturados en el paso 100 de 148 (1,07 épocas sobre 2.992 trayectorias expertas). Es, por tanto, un snapshot intermedio de un schedule de entrenamiento más largo, no un modelo final pulido.

Su relevancia es acotada pero interesante para investigadores: documenta de forma explícita la receta de entrenamiento (LlamaFactory SFT, lr 1e-5, bf16, AdamW 8-bit paginado, longitud máxima 4.096 tokens, semilla 0) y reporta un resultado concreto en TextCraft (48,2 de éxito sobre 170 objetivos sin trayectoria publicada). No está pensado para uso general ni para producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, sin documentar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct original: un transformer decoder-only con atención por grupos (GQA), RoPE y las mejoras estándar de la familia Llama 3. El ajuste es completo (todos los pesos), no LoRA ni QLoRA, realizado con LlamaFactory en precisión bf16 y optimizador paged AdamW 8-bit, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 32 filas efectivas (bs32-s1).

El entrenamiento se divide en dos etapas encadenadas. La primera, `WM.308.308`, entrena al modelo como world model sobre 9.855 filas de tipo (estado, acción) -> siguiente observación, compuestas por resultados de MemoSim-IWM (MemoSim r2) más transiciones expertas; se completan 308 pasos (una época). La segunda, `IL.100.148`, parte de los pesos de la primera etapa y entrena imitación sobre 2.992 trayectorias expertas liberadas (una fila por paso, del dataset `osunlp/early-experience` en `textcraft/expert_sft.jsonl`); el schedule prevé 148 pasos (1,07 épocas) y el checkpoint publicado es el del paso 100. No se documenta RLHF ni DPO; el pipeline es SFT puro.

## Capacidades

- Generación de texto y razonamiento de dominio restringido al entorno TextCraft (planificación de recetas de crafteo).
- Predicción de transiciones de estado: dado un estado y una acción, estimar la siguiente observación (etapa world model).
- Ejecución de políticas de imitación: reproducir secuencias de acciones propias de trayectorias expertas.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas.
- Herencia de las capacidades del Llama 3.2 3B Instruct base (conversación, código básico, multilingüismo), aunque el ajuste fino puede haber degradado parte de ellas.
- Tool calling / function calling: no documentado específicamente para este checkpoint; el modelo base lo soporta de forma parcial.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en world models para agentes: usar el checkpoint como componente que predice la siguiente observación dado un estado y una acción en TextCraft, para estudiar planificación con modelo aprendido.
- Reproducción de experimentos de imitación: servir como línea base de SFT sobre trayectorias expertas y comparar con checkpoints posteriores del mismo schedule (paso 100 frente a 148).
- Evaluación de agentes en entornos textuales: integrarlo en un bucle de agente que resuelva los 170 objetivos de TextCraft sin trayectoria publicada, con temperatura 0,4 y 20 rondas.
- Estudio de currículos de entrenamiento en dos fases: analizar el efecto de preentrenar con transiciones (world model) antes de imitar políticas expertas.
- Generación de datos sintéticos de trayectorias: emplear el modelo para proponer secuencias de acciones que luego se filtren o validen contra el entorno real.
- Docencia y divulgación: ejemplo reproducible de fine-tune completo de un modelo de 3,6 B con LlamaFactory, con hiperparámetros y nombres de checkpoint explícitos.
- No recomendado para atención al cliente, generación de código en producción ni asistentes generales: el ajuste está especializado y el checkpoint es intermedio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Contexto |
|---|---|---|---|
| TextCraft (170 objetivos sin trayectoria) | Tasa de éxito | 48,2 | 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualización 100 de 148 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,3 GB solo para pesos (3,6 B x 2 bytes), más KV cache y overhead; en la práctica, 10-12 GB.
- VRAM en cuantización de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB (no se publican GGUF, habría que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o serving de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para inferencia en bf16.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080 16 GB y superiores; en 8 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF), Transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (textcraft Llama-3.2-3B IWMmemo) | 3,6 B | 4.096 (entrenamiento) | TextCraft (world model + imitación) | llama3.2 | Hugging Face, 35 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | Propósito general, razonamiento | MIT | Hugging Face |

La comparación directa con los modelos de propósito general no es del todo justa: este checkpoint está especializado en un entorno concreto y su rendimiento fuera de TextCraft no está documentado. Frente a ellos pierde contexto efectivo (4.096 frente a 32.000-128.000) y generalidad, pero gana en la tarea específica para la que fue entrenado.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 100 de 148 de la segunda etapa, por lo que el modelo no ha completado su schedule de entrenamiento.
- Especialización estrecha: el ajuste fino sobre TextCraft puede degradar capacidades generales del modelo base (conversación, código, matemáticas).
- Contexto efectivo limitado a 4.096 tokens durante el entrenamiento, muy por debajo del contexto nativo del Llama 3.2 3B.
- Riesgo de alucinación alto fuera del dominio: el modelo puede generar transiciones o acciones plausibles pero incorrectas en el entorno.
- Sin datos publicados sobre sesgos; al heredar el modelo base, arrastra los sesgos de Llama 3.2.
- Idiomas soportados no documentados; el entrenamiento parece centrado en texto en inglés (TextCraft).
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribución "Built with Llama", políticas de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional).
- No apto para producción sin evaluación previa: sin benchmarks estándar, sin información de latencia y sin garantías de robustez.
- Solo se publican pesos; no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el paso 100.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
