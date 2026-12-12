# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que un agente debe ejecutar secuencias de acciones en lenguaje natural para completar objetivos como encontrar, mover o examinar objetos. El checkpoint corresponde al paso 4.500 de un programa de entrenamiento de 5.312 pasos, por lo que se trata de una instantánea intermedia y no de un modelo final.

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parámetros, con contexto de 128.000 tokens en el modelo original. Este ajuste no modifica la arquitectura, sino que especializa los pesos para la toma de decisiones secuencial en entornos de agente. El entrenamiento combina filas de experiencia experta del dataset osunlp/early-experience con filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas y resultados reales del propio modelo base.

Su relevancia es acotada pero específica: sirve como referencia para investigar el ajuste fino de modelos pequeños en tareas de agente con planificación multi-paso, y para reproducir experimentos de entrenamiento con datos de reflexión filtrados. No es un modelo de propósito general ni está pensado para producción fuera del entorno ALFWorld. El repo ocupa 7,2 GB y acumula 26 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante entrenamiento; 128.000 en el modelo base (no verificado en este ajuste) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar. No se introducen cambios arquitectónicos: se reutilizan los pesos del modelo base y se entrenan todos los parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la etapa ILSR combina 21.335 filas de experiencia experta (osunlp/early-experience, alfworld/expert_sft.jsonl) con 21.147 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de resultados reales, mezcladas entre estados y filtradas con el modelo base. En total, 42.482 filas, lo que equivale a 1,69 épocas sobre el dataset con batch efectivo de 16 filas por paso. El checkpoint publicado corresponde al paso 4.500 de 5.312, es decir, una instantánea a mitad de schedule. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generación de texto y razonamiento secuencial en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Planificación multi-paso y ejecución de acciones en entornos de agente con observaciones en lenguaje natural.
- Toma de decisiones basada en reflexión: el entrenamiento incorpora filas de reflexión sobre alternativas y resultados, lo que favorece la corrección de trayectorias.
- Soporte de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Capacidades multilingües: no verificadas en este ajuste; el modelo base está orientado principalmente al inglés.
- Tool calling y function calling: no documentado en este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de texto: el modelo permite reproducir y extender experimentos de planificación en ALFWorld, comparando el efecto de datos de reflexión frente a datos exclusivamente expertos.
- Evaluación de ajuste fino con datos sintéticos: sirve para estudiar cómo afecta la mezcla de filas expertas y filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) al rendimiento en tareas de agente.
- Baseline para entrenamiento con SFT: al ser un full fine-tune documentado paso a paso, se puede usar como punto de partida para comparar otras recetas (LoRA, DPO, RL) en el mismo entorno.
- Estudio de checkpoints intermedios: al publicarse una instantánea en el paso 4.500 de 5.312, permite analizar la evolución del rendimiento a mitad de schedule frente al modelo final.
- Docencia y divulgación: ejemplo concreto de pipeline de datos (expertos + reflexión + filtrado) aplicado a un modelo de 3B parámetros.
- Pruebas de despliegue de agentes pequeños: con 3,6B parámetros, puede ejecutarse en una GPU de consumo para prototipar bucles de agente en entornos simulados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen) | 86,7 de éxito | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 4.500 de 5.312 |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc. no disponibles).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantización no publicada por el autor, requeriría conversión propia).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs con 8 GB o más si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312 | 3,6B | 4.096 en entrenamiento | ALFWorld (agente de texto) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Propósito general | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Propósito general | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | Propósito general | MIT | Hugging Face |

La comparación directa con modelos de propósito general no es del todo justa: este ajuste está especializado en ALFWorld y no se han publicado resultados en benchmarks generales. Frente al modelo base, la diferencia principal es la especialización en tareas de agente; frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia está en la licencia (llama3.2 frente a Apache 2.0 y MIT) y en el dominio de uso.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.312, no al modelo final; el rendimiento puede diferir del modelo completamente entrenado.
- Dominio muy restringido: el ajuste está orientado a ALFWorld y no se han documentado capacidades fuera de ese entorno.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; en entornos de agente puede traducirse en acciones inválidas o bucles.
- Limitaciones de contexto e idioma: el entrenamiento usó 4.096 tokens; el soporte multilingüe no está verificado y el modelo base está orientado al inglés.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Uso en producción: no recomendado fuera de investigación o entornos simulados; no hay pipeline declarado ni documentación de robustez.
- Reproducibilidad: el autor documenta la receta, pero no se incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno y benchmark): https://github.com/alfworld/alfworld
- verl-agent (referencia de validación): https://github.com/volcengine/verl
