# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente sobre ScienceWorld, un entorno de simulación de experimentos científicos en el que un agente debe ejecutar acciones textuales para resolver objetivos. La nomenclatura del nombre codifica el benchmark (`scienceworld`), el modelo base, la variante de entrenamiento (`SR`, self-reflection), el tamano de batch efectivo (32) y el estado del checkpoint (paso 500 de un calendario de 2.283).

El ajuste emplea la técnica de "Early Experience" con filas de auto-reflexión: el conjunto de entrenamiento combina 38.119 muestras de experto (con las respuestas previas sustituidas por su reflexión publicada cuando existe) y 34.925 reflexiones liberadas como objetivos, todo mezclado y barajado. El resultado es un modelo de 3.606.752.256 parámetros (3,6 mil millones) que hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia Llama 3.2.

Es relevante para investigadores que trabajan en agentes basados en modelos de lenguaje aplicados a razonamiento científico y planificación multi-paso, ya que proporciona un checkpoint intermedio (paso 500 de 2.283, aproximadamente 0,22 épocas sobre 73.044 filas) con un resultado medido de 43,5 de éxito en el conjunto de test de ScienceWorld. El repositorio ocupa 7,2 GB y contiene únicamente los pesos, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, del que se ha realizado un ajuste fino completo (no LoRA) de los 3.606.752.256 parámetros. El entrenamiento se llevó a cabo con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La innovación metodológica es la variante `SR` (self-reflection, "Early Experience"): en lugar de entrenar solo con trayectorias de experto, el dataset mezcla 38.119 muestras de experto —donde las respuestas anteriores se sustituyen por su reflexión publicada cuando existe— con 34.925 reflexiones liberadas como objetivos, sumando 73.044 filas barajadas. El checkpoint publicado corresponde al paso 500 de un calendario de 2.283 pasos (una actualización de optimizador por paso, 32 filas por paso), es decir, aproximadamente 0,22 épocas. Al ser un snapshot intermedio, el estado del optimizador no se incluye en el repositorio, lo que impide reanudar el entrenamiento desde este punto sin reinicializar el optimizador.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural heredados de Llama 3.2 3B Instruct.
- Ejecución de acciones de agente en entornos textuales: el modelo produce comandos de acción paso a paso para resolver tareas de ScienceWorld.
- Planificación multi-paso y razonamiento científico aplicado (experimentos, manipulación de objetos, objetivos de laboratorio).
- Auto-reflexión: el entrenamiento con filas de reflexión busca que el modelo razone sobre sus propias respuestas previas antes de emitir la siguiente acción.
- Soporte de conversaciones multi-turno con historial como contexto (hasta 4.096 tokens).
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de agentes en ScienceWorld: usar el checkpoint para reproducir el resultado de 43,5 de éxito en los 200 juegos de test de AgentGym (y los 139 no vistos) con 30 rondas y temperatura 0,4, como línea base para comparar variantes de entrenamiento.
- Investigación en self-reflection: comparar este checkpoint (paso 500) con el modelo base y con versiones de etapas posteriores para medir el efecto de las filas de reflexión en la planificación.
- Ablación de metodologías de SFT: al ser un snapshot intermedio con hiperparámetros documentados (lr 1e-5, bf16, batch 32), sirve para estudiar la dinámica de entrenamiento en las primeras 0,22 épocas.
- Generación de trayectorias sintéticas para entornos científicos: el modelo puede producir secuencias de acciones que sirvan como datos de entrenamiento o para aumentar la cobertura de estados en simuladores.
- Prototipado de asistentes de laboratorio: dado un objetivo y un inventario de objetos, el modelo propone pasos de manipulación y experimentación en texto.
- Fine-tuning posterior sobre dominios científicos específicos: al ser un ajuste completo con licencia Llama 3.2, se puede partir de estos pesos para especializar en otras tareas de razonamiento científico.
- Benchmarking de infraestructura de agentes: por su tamano de 3,6 B, cabe en GPUs de consumo y permite iterar rápidamente sobre pipelines de evaluación de agentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 juegos de test + 139 no vistos) | Tasa de exito | 43,5 | 30 rondas, temperatura 0,4, pesos en la actualizacion 500 de 2.283 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y cache KV; en la practica se recomienda 10-12 GB para contexto corto y más para 4.096 tokens.
- Cuantizacion: aunque el repo solo publica safetensors, al derivar de Llama 3.2 3B es convertible a GGUF/AWQ/GPTQ con herramientas estándar; en 4 bits cabria en GPUs de 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16; en 4 bits, en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (tras convertir a GGUF), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283 | 3,6 B | 4.096 | Agente ScienceWorld (self-reflection) | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Instrucciones generales | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Instrucciones generales, razonamiento | MIT | Hugging Face |

La comparación con alternativas especializadas en agentes ScienceWorld no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 2.283, ~0,22 épocas): el rendimiento está por debajo del que probablemente alcance el modelo al final del calendario; no debe tratarse como un modelo terminado.
- El repositorio no incluye estado del optimizador, por lo que no se puede reanudar el entrenamiento desde este punto sin reinicializarlo.
- Especialización estrecha: está entrenado para ScienceWorld y puede degradar su rendimiento en tareas generales respecto al Llama 3.2 3B Instruct original.
- Riesgo de alucinación en la generación de acciones: puede proponer comandos no válidos en el entorno o inventar objetos y estados.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés (ScienceWorld es un benchmark en inglés), por lo que el rendimiento en castellano no está garantizado.
- Contexto limitado a 4.096 tokens, insuficiente para historiales de agente muy largos sin truncamiento.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de desplegar en producción.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o robustez; el modelo hereda los sesgos del base y del dataset de entrenamiento.
- Trazabilidad limitada: el autor es un usuario individual, con 0 likes y 29 descargas; no hay paper ni revisión por pares asociada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ScienceWorld (benchmark): https://github.com/allenai/scienceworld
- AgentGym: https://github.com/WooooDyy/AgentGym
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
