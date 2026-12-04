# patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148

## Resumen

`textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a la investigación sobre modelado del mundo implícito (implicit world modeling, IWM) en entornos de agente textual. El objetivo del experimento es que el modelo aprenda a predecir las consecuencias reales de acciones alternativas antes de imitar trayectorias expertas, una variante del paradigma de "experiencia imaginada" (Early Experience).

El modelo se entrena en dos etapas sobre el benchmark TextCraft: primero con 16.200 filas de modelado del mundo (pares estado-acción hacia la siguiente observación) durante una época completa, y después con 2.992 trayectorias expertas durante 0,53 épocas. Los pesos publicados corresponden a una instantánea intermedia de la segunda etapa (paso 50 de 148), por lo que no representan el modelo final del schedule.

Arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parámetros, contexto de entrenamiento de 4.096 tokens y licencia Llama 3.2. Su relevancia es fundamentalmente académica: sirve para reproducir y evaluar la hipótesis de que el modelado del mundo previo a la imitación mejora el rendimiento en tareas de agente con planificación multi-paso, como la elaboración de objetos en Minecraft que plantea TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación específica) |
| Licencia | Llama 3.2 (license: llama3.2) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Etapas de entrenamiento | 2 (WM.507.507 completa; IL.50.148 en curso) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atención causal estándar, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se divide en dos etapas secuenciales. La primera (etapa WM, pasos 507/507, una época) entrena al modelo para predecir la siguiente observación dado un estado y una acción, usando 16.200 filas de modelado del mundo del dataset `osunlp/early-experience` (fichero `textcraft/iwm_sft.jsonl`). La segunda (etapa IL, pasos 50/148, 0,53 épocas) entrena con 2.992 trayectorias expertas (`textcraft/expert_sft.jsonl`), una fila por paso. La innovación metodológica es el uso de "experiencia imaginada" con rewind para recolectar transiciones de acciones alternativas antes de la imitación, lo que en teoría dota al modelo de un modelo del mundo implícito que mejora la planificación. Los pesos publicados son una instantánea intermedia del paso 50 de la etapa IL, no el resultado final del schedule.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma del modelo base), sin evaluación multilingüe específica.
- Razonamiento multi-paso orientado a agentes en entornos textuales: el modelo está entrenado para emitir acciones dentro de un bucle de 20 rondas sobre el benchmark TextCraft.
- Modelado del mundo implícito: capacidad entrenada para predecir la siguiente observación dado un estado y una acción (etapa WM).
- Imitación de trayectorias expertas: reproducción de secuencias de acciones recogidas de un agente experto (etapa IL).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero no hay evidencia de que este ajuste lo preserve).
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación con modelado del mundo: el modelo sirve como artefacto reproducible para comparar la variante IWM frente a imitación pura en TextCraft, usando los mismos datos y semilla.
- Evaluación de agentes en entornos textuales restringidos: permite medir la tasa de éxito en las 170 metas de TextCraft sin trayectoria publicada, con protocolo de 20 rondas y temperatura 0,4.
- Reproducción de experimentos de "experiencia imaginada": los ficheros `resume/` del repositorio contienen la configuración exacta, hashes de dataset y commit de git, lo que facilita la replicación.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 50 de 148, permite analizar la evolución del rendimiento a mitad de la etapa de imitación.
- Generación de trayectorias sintéticas para aumentar datos de entrenamiento de otros agentes en dominios similares de planificación textual.
- Docencia y formación en ajuste fino de LLM: ejemplo real de full fine-tune con LlamaFactory, schedule coseno, bf16 y AdamW de 8 bits paginado sobre una GPU de consumo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 metas sin trayectoria, 1 episodio, 20 rondas, temperatura 0,4) | Tasa de éxito | 44,7 (pesos en el update 50 de 148) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 9-12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: ~4 GB de pesos, ~6-8 GB en total.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): ~2,5 GB de pesos, ~4-6 GB en total.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (cuantizado), RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, RTX 4090.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWM (este) | 3,6 B | 4.096 | Agente TextCraft | Llama 3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general | Llama 3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Propósito general | MIT | Hugging Face |

La comparación directa con modelos de propósito general no es del todo justa: este checkpoint está especializado en una única tarea de agente (TextCraft) y no se ha evaluado en benchmarks generales. Frente al Llama 3.2-3B-Instruct original, reduce el contexto efectivo de 128 K a 4.096 tokens por la configuración de entrenamiento, pero incorpora comportamiento específico de agente que el base no tiene.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 50 de 148 de la segunda etapa, por lo que el rendimiento está por debajo del que alcanzaría el modelo al completar el schedule.
- Especialización extrema: entrenado únicamente en TextCraft; su rendimiento fuera de ese dominio no está evaluado y probablemente sea degradado respecto al modelo base.
- Contexto reducido: la longitud máxima de entrenamiento es de 4.096 tokens, muy inferior a los 128 K del Llama 3.2-3B-Instruct original.
- Idiomas: no hay evaluación multilingüe; se asume herencia del modelo base, predominantemente inglés.
- Sesgos: no documentados en la información disponible; al derivar del modelo base, arrastra los sesgos de Llama 3.2.
- Riesgo de alucinación: no cuantificado; en tareas de agente, la alucinación de acciones inválidas puede provocar fallos en el bucle de 20 rondas.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad; el modelo es de uso fundamentalmente académico y de reproducción.
- Estado del optimizador no publicado: el repositorio contiene solo pesos, no el estado del optimizador; el entrenamiento no se puede reanudar exactamente desde estos ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de referencia: osunlp/early-experience (ficheros `textcraft/iwm_sft.jsonl` y `textcraft/expert_sft.jsonl`)
- Documentación de Llama 3.2: https://www.llama.com/
