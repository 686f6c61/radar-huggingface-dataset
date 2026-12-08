# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.94.94

## Resumen

textcraft_Llama-3.2-3B_IL_bs32_IL.94.94 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea TextCraft, un entorno de tipo agente en el que el modelo debe ejecutar acciones (state -> action) para alcanzar objetivos expresados en lenguaje natural. El entrenamiento se ha llevado a cabo mediante aprendizaje por imitación (imitation learning) sobre trayectorias expertas del conjunto de datos osunlp/early-experience.

El nombre del repositorio codifica la receta de entrenamiento: benchmark textcraft, modelo Llama-3.2-3B, ARM IL (imitation learning), batch efectivo de 32 filas, y una única etapa de entrenamiento IL.94.94, lo que indica que se completaron 94 pasos de 94 programados, es decir, 1,01 épocas sobre 2.992 filas de un solo paso divididas de las trayectorias expertas publicadas.

Se trata de un modelo de nicho orientado a investigación en agentes y planificación multi-paso, no a uso general. Su relevancia radica en servir como referencia reproducible de ajuste fino de un modelo pequeño (3,2B parámetros) para tareas de imitación de comportamiento en entornos estructurados. El checkpoint se inicializa desde Llama-3.2-3B-Instruct y conserva la arquitectura transformer decoder-only original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de Llama, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3.212.749.824 parámetros. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, con learning rate 5e-6, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento provienen de osunlp/early-experience y consisten en 2.992 filas de un solo paso (state -> action) extraídas de las trayectorias expertas publicadas. Con un batch efectivo de 32 filas por paso, la etapa IL.94.94 supone 94 pasos de optimización, equivalentes a 1,01 épocas sobre ese conjunto. No se documenta uso de RLHF ni DPO; el paradigma es puramente aprendizaje por imitación supervisado. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Ejecución de acciones en el entorno TextCraft a partir de un estado y un objetivo en lenguaje natural (imitación de política experta).
- Razonamiento multi-paso orientado a planificación de acciones dentro del benchmark.
- Generación de texto heredada del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no disponible de forma verificada en este ajuste.
- Capacidades de agente: sí, en el dominio específico de TextCraft, no como agente general.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para reproducir y comparar recetas de SFT sobre trayectorias expertas en entornos tipo agente.
- Evaluación de políticas en TextCraft: permite medir la tasa de éxito en objetivos no vistos siguiendo el protocolo del autor (170 objetivos sin trayectoria publicada, 20 rondas).
- Línea base para experimentos de agentes: al ser un full fine-tune de 3,2B, se puede usar como punto de partida para comparar con variantes con más épocas o mayor batch.
- Estudio de sobreajuste en datasets pequeños: con solo 2.992 filas y 1,01 épocas, es útil para analizar el efecto de recetas mínimas en la generalización a objetivos nuevos.
- Prototipado de entornos de planificación: el formato state -> action facilita integrarlo en pipelines de evaluación de agentes antes de escalar a modelos mayores.
- Docencia y experimentación con LlamaFactory: el nombre del repositorio documenta explícitamente la receta, lo que lo hace útil como ejemplo reproducible de configuración SFT.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada, 20 rondas, protocolo del autor) | Tasa de éxito | 43,5 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,2B parámetros x 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 o H100 para evaluación a gran escala con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en 6 GB o más con cuantización de 8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32_IL.94.94 | 3,2B | 4.096 | TextCraft 43,5 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | No evaluado en TextCraft en la información disponible | llama3.2 | Hugging Face |
| Modelos comparables de la misma categoría (agentes TextCraft) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de alternativas en el mismo protocolo TextCraft dentro de la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a TextCraft; su rendimiento fuera de ese entorno no está caracterizado.
- Dataset de entrenamiento muy pequeño (2.992 filas, 1,01 épocas): alta probabilidad de sobreajuste a la distribución de las trayectorias expertas.
- Protocolo de evaluación propio del autor: el resultado de 43,5 no es directamente comparable con cifras publicadas bajo otros protocolos.
- Riesgo de alucinación: heredado del modelo base Llama-3.2-3B-Instruct, agravado por el ajuste sobre un dominio limitado.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Contexto limitado a 4.096 tokens en entrenamiento, aunque el modelo base soporta ventanas mayores.
- Sin datos de sesgos, evaluación de seguridad ni métricas de robustez publicadas.
- Uso previsto de investigación; no se recomienda como componente de producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.94.94
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
