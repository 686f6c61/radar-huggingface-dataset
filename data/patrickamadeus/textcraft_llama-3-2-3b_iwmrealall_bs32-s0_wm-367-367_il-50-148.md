# patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado específicamente a la tarea TextCraft, un entorno de fabricación basada en texto en el que un agente debe ejecutar acciones (recoger objetos, combinar ingredientes, fabricar productos) para alcanzar objetivos concretos. El nombre del repositorio codifica el proceso de entrenamiento por etapas y el punto exacto del schedule en el que se guardaron los pesos.

El entrenamiento tiene dos fases: una primera de modelado de mundo (world model), con 11.735 filas de transiciones (estado, acción) → siguiente observación, completada en 367 pasos, y una segunda de imitación de experto (imitation learning), sobre 2.992 trayectorias expertas del dataset `osunlp/early-experience`, de la cual solo se han ejecutado 50 de los 148 pasos previstos. Por tanto, los pesos publicados son una instantánea intermedia, no el resultado final de un entrenamiento completado.

La relevancia de este modelo es acotada: sirve como referencia reproducible para quienes investigan agentes basados en modelos de lenguaje en entornos de juego o simulación, y documenta una metodología de entrenamiento por etapas con etiquetado explícito del progreso. No está pensado para uso en producción ni para tareas generales de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); el modelo base soporta 128.000 |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, mayoritariamente inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y RoPE, sobre el que se ha realizado un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento usa learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en dos etapas secuenciales. La primera, `WM.367.367`, entrena el modelo como world model con 11.735 filas de transiciones reales del entorno TextCraft (resultados verdaderos más alternativas sincronizadas y transiciones de experto), durante 367 pasos de batch efectivo 32, lo que equivale a una época completa. La segunda, `IL.50.148`, parte de los pesos de la primera etapa y entrena con imitación de experto sobre 2.992 trayectorias publicadas, con un schedule de 148 pasos del que solo se han completado 50 (0,53 épocas). El checkpoint publicado corresponde a ese paso 50 intermedio. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de políticas de agente en el entorno TextCraft: dado un objetivo y el estado actual del mundo, el modelo predice la siguiente acción.
- Modelado de mundo: predicción de la siguiente observación a partir de un estado y una acción, gracias a la primera etapa de entrenamiento.
- Razonamiento multi-paso dentro de episodios de hasta 20 rondas en TextCraft.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada (el modelo base lo soporta, pero no se documenta para este ajuste).
- Capacidades multilingües: no documentadas; se asume el comportamiento del modelo base, con predominio del inglés.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo thinking explícito).

## Casos de uso

- Investigación en agentes de texto: el modelo sirve como política de referencia para reproducir experimentos en TextCraft y comparar variantes de entrenamiento (world model frente a imitación pura).
- Evaluación de metodologías de ajuste fino por etapas: el nombre del repo documenta pasos y épocas, lo que facilita el análisis de curvas de aprendizaje y la comparación entre checkpoints intermedios.
- Estudio de modelado de mundo en entornos simbólicos: la primera etapa permite analizar cómo un LLM de 3B aproxima transiciones de estado en un dominio de fabricación.
- Generación de trayectorias sintéticas: el modelo puede proponer secuencias de acciones que luego se filtran y se usan como datos de entrenamiento para otros agentes.
- Docencia y experimentación con LlamaFactory: la configuración (lr, bf16, paged AdamW, batch efectivo 32) es un ejemplo concreto y reproducible de SFT completo en una GPU de gama alta.
- Análisis de sensibilidad al checkpoint: al ser una instantánea en el paso 50 de 148, permite estudiar el efecto del entrenamiento parcial sobre el éxito en tareas de agente.
- Base para ajustes posteriores: al estar en safetensors y con licencia Llama 3.2, puede servir como punto de partida para fine-tunes adicionales en dominios similares.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada, 1 episodio por objetivo, 20 rondas, temperatura 0.4) | 46,5% de éxito | Pesos en la actualización 50 de 148 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB para contexto completo de 4.096 tokens.
- Cuantización a 8 bits: aproximadamente 4 GB de pesos; a 4 bits, en torno a 2 GB, aunque el repo no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) y, con cuantización, en tarjetas de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF, ya que el repo no incluye versiones cuantizadas), así como transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMrealall (este modelo) | 3,6B | 4.096 (entrenamiento) | Agente TextCraft (world model + imitación) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, safetensors |
| osunlp/early-experience (modelos asociados) | no disponible | no disponible | Agentes en entornos de texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, más allá del 46,5% de éxito en TextCraft de este checkpoint.

## Limitaciones y advertencias

- Los pesos corresponden al paso 50 de un schedule de 148 en la etapa de imitación; el modelo está infraentrenado respecto al plan completo y su rendimiento no representa el máximo alcanzable.
- El alcance es muy restringido: está especializado en TextCraft y no se han evaluado sus capacidades generales tras el ajuste, que pueden haberse degradado respecto al modelo base.
- No se documentan sesgos específicos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinación en la predicción de transiciones del world model: el modelo puede generar observaciones plausibles pero incorrectas, lo que afecta a la planificación.
- El contexto de entrenamiento es de 4.096 tokens, muy inferior a los 128.000 del modelo base; no se garantiza buen comportamiento más allá de esa longitud.
- Idiomas no documentados; el entrenamiento se realizó sobre datos en inglés, por lo que el rendimiento en castellano no está garantizado.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar la Llama 3.2 Community License antes de cualquier despliegue.
- El repositorio tiene 33 descargas y 0 likes, sin señales de validación por parte de la comunidad; la reproducibilidad depende de los datos y scripts no incluidos en el repo.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
