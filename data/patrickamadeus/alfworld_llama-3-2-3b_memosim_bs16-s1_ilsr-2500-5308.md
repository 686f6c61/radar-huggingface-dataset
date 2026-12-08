# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.2500.5308

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, especializado en la resolución de tareas de ALFWorld, un benchmark de entornos domésticos basados en TextWorld. El modelo forma parte de una línea de experimentos denominada MemoSim, cuyo objetivo es mejorar la capacidad de un LLM pequeño para planificar y actuar en entornos interactivos de múltiples pasos mediante el entrenamiento con filas de experto y filas de reflexión generadas y filtradas.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parámetros y se entrena con SFT supervisado (LlamaFactory) sobre 42.461 filas, combinando 21.335 filas de experto del dataset osunlp/early-experience y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim. El checkpoint publicado corresponde al paso 2.500 de un total de 5.308, es decir, un 0,94 de época sobre el conjunto de entrenamiento.

Su relevancia radica en que demuestra que un modelo de 3B puede alcanzar un 81,2 % de éxito en el split seen de ALFWorld (128 episodios, 50 pasos, temperatura 0,4) mediante ajuste fino con datos de reflexión, lo que resulta útil para investigar agentes ligeros desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta 8 idiomas, pero no se detalla en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (no LoRA), realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de una única etapa (ILSR) que mezcla y baraja 21.335 filas de experto del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. El checkpoint publicado es un snapshot del paso 2.500 de un schedule de 5.308 pasos, lo que equivale a 0,94 épocas sobre 42.461 filas. No se menciona RLHF ni DPO; el proceso es SFT supervisado con datos de reflexión.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos en entornos interactivos basados en texto.
- Planificación y ejecución de acciones en tareas domésticas de ALFWorld (TextWorld).
- Aprendizaje por reflexión: el modelo ha sido entrenado con filas de reflexión sobre alternativas y resultados simulados, lo que favorece la corrección de trayectorias.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: sí, es el propósito central del ajuste (ALFWorld requiere cadenas de acciones).
- Capacidades multilingües: no disponible (no se detalla; el modelo base es multilingüe, pero este ajuste se centra en texto en inglés de ALFWorld).
- Capacidad especial: no se documenta thinking mode, visión ni audio.

## Casos de uso

- Investigación en agentes de texto: el modelo sirve como referencia para estudiar cómo el ajuste fino con datos de reflexión mejora la tasa de éxito en ALFWorld (81,2 % en seen) frente al modelo base.
- Evaluación de técnicas de SFT con datos sintéticos: permite comparar la mezcla de filas de experto y filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) en un modelo pequeño de 3B.
- Despliegue en hardware de consumo: al tener 3,6B parámetros, puede ejecutarse en GPU de consumo con cuantización, lo que facilita experimentos de agentes en local.
- Reproducción de experimentos: el nombre del checkpoint documenta la configuración exacta (benchmark, modelo, ARM, batch, etapa y paso), lo que facilita la reproducibilidad.
- Generación de trayectorias para entrenamiento de otros agentes: el modelo puede producir secuencias de acciones en entornos TextWorld que sirvan como datos de imitación.
- Estudio de planificación a corto plazo: útil para analizar límites de contexto (4.096 tokens) en tareas de 50 pasos, donde la ventana puede ser restrictiva.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (seen split) | 128 episodios, 50 pasos, temperatura 0,4, pesos en update 2500/5308 | 81,2 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, unos 2,5 GB.
- GPU recomendadas: A100, H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16 o fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF, no publicada en el repo), transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 | 81,2 % | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros ajustes ALFWorld en la información proporcionada; la comparación con el modelo base no incluye cifra de éxito porque no se ha publicado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos del modelo base Llama 3.2.
- Riesgo de alucinación: presente como en cualquier LLM; en entornos ALFWorld puede generar acciones no válidas o inventar objetos.
- Limitación de contexto: la longitud máxima de entrenamiento es 4.096 tokens, insuficiente para tareas de muchos pasos o historiales largos sin truncamiento.
- Limitación de idioma: el ajuste se centra en texto en inglés de ALFWorld; el rendimiento en castellano no está evaluado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia open source pura.
- Caveat de producción: el checkpoint es un snapshot intermedio (paso 2.500 de 5.308), no el modelo final del schedule; el rendimiento puede diferir del modelo completamente entrenado.
- Repositorio con 40 descargas y 0 likes: no hay validación comunitaria ni issues documentados; usar con cautela en producción.
- No se publican cuantizaciones GGUF ni AWQ, por lo que el despliegue en llama.cpp u Ollama requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (benchmark): no disponible en la información proporcionada
- Repositorio LlamaFactory: no disponible en la información proporcionada
- Paper o blog de MemoSim: no disponible en la información proporcionada
