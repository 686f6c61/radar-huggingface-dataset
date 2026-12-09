# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. No es un modelo de propósito general, sino un artefacto de investigación orientado a un único entorno: ALFWorld, el benchmark de tareas domésticas en mundo de texto construido sobre TextWorld. El objetivo es que el modelo actúe como agente que interpreta observaciones textuales y emite comandos de acción válidos para completar tareas del tipo "coloca la taza en el microondas".

La relevancia de esta publicación es metodológica más que de producto. El nombre codifica de forma explícita el pipeline de entrenamiento: benchmark (`alfworld`), modelo base (`Llama-3.2-3B`), método (`MemoSim`), batch efectivo (`bs16-s2`) y etapa de entrenamiento (`ILSR.1500.5308`, un snapshot intermedio del paso 1.500 de 5.308). Se trata, por tanto, de un checkpoint parcial, no del modelo final del schedule.

El checkpoint reporta una tasa de éxito del 78,9% en 128 episodios del split *seen* de ALFWorld, con 50 pasos por episodio y temperatura 0,4. Con 3.606.752.256 parámetros reales en safetensors y un repo de 7,2 GB, está pensado para ser evaluado y reproducido por investigadores de agentes basados en modelos de lenguaje, no para despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, full fine-tune de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (entrenado sobre datos de ALFWorld en inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Llama-3.2-3B-Instruct original: transformer decoder-only con atención por grupos (GQA), RoPE y tokenizador Llama 3. El ajuste es un full fine-tune, no un adaptador LoRA, realizado con LlamaFactory SFT en bf16, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la primera etapa (`ILSR`) combina dos fuentes: 21.335 filas expertas publicadas por osunlp (fichero `alfworld/expert_sft.jsonl` de early-experience) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas mezcladas y barajadas. El checkpoint corresponde al paso 1.500 de un schedule de 5.308 pasos, es decir, 0,57 épocas sobre ese conjunto. El batch efectivo es de 16 filas por paso (bs16-s2), donde un paso equivale a una actualización del optimizador.

La innovación metodológica que da nombre al modelo es MemoSim, un mecanismo de simulación de memoria que genera resultados simulados de las acciones alternativas del agente para producir filas de reflexión. El nombre del checkpoint indica también que el entrenamiento se interrumpió o se snapshoteó a mitad del schedule: los dos números de la etiqueta (`1500.5308`) no coinciden, por lo que los pesos no corresponden a un modelo convergido.

## Capacidades

- Generación de comandos de acción para el entorno ALFWorld (acciones como `go to`, `take`, `put`, `open`, `heat`, `clean`).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, con observaciones textuales del entorno.
- Interpretación de observaciones de mundo de texto (descripciones de habitaciones, objetos y estados).
- Reflexión sobre alternativas de acción, dado que fue entrenado con filas de reflexión generadas por MemoSim.
- Seguimiento de instrucciones de tarea en inglés, heredado del modelo base Instruct.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación en agentes para ALFWorld: el modelo sirve como política de referencia para comparar métodos de entrenamiento (SFT con reflexión frente a SFT puro) en el benchmark de tareas domésticas.
- Reproducción de experimentos de MemoSim: al estar publicado el checkpoint intermedio, permite estudiar la curva de aprendizaje en el paso 1.500 frente a checkpoints posteriores del mismo schedule.
- Evaluación de políticas intermedias: útil para analizar si un modelo a 0,57 épocas ya generaliza en el split *seen* (78,9% de éxito reportado) y cómo evoluciona con más entrenamiento.
- Generación de datos sintéticos de trayectorias: el modelo puede producir secuencias de acciones y reflexiones que alimenten pipelines de destilación o de aumento de datos para otros agentes.
- Baseline en estudios de estabilidad de agentes: con temperatura 0,4 y 50 pasos, sirve para medir varianza de éxito entre semillas y detectar modos de fallo (bucles, acciones inválidas).
- Docencia y divulgación: ejemplo compacto (3B) y reproducible de cómo se construye y evalúa un agente de texto con ajuste fino completo, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 78,9% de éxito (pesos en update 1500 de 5308) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general. Tampoco se reportan métricas del split *unseen* de ALFWorld.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (requiere cuantizar el checkpoint, no se publica en GGUF).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM o TGI para servir; llama.cpp u Ollama solo tras convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput: no disponibles. El autor no reporta tiempos de inferencia ni throughput en episodios por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308 | 3,6B | 4.096 | 78,9% (128 eps, 50 pasos) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de osunlp (early-experience) | variable | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados comparables de otros checkpoints ALFWorld bajo la misma configuración de evaluación (128 episodios, 50 pasos, temperatura 0,4), por lo que la comparación numérica con alternativas queda limitada al dato del propio modelo.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.308, no a un modelo convergido; el rendimiento final del schedule puede diferir del 78,9% reportado.
- Especialización estrecha: el modelo está ajustado para ALFWorld y su tokenizador y distribución de salida están sesgados hacia comandos de ese entorno; su uso como chatbot general degradará respecto al modelo base.
- Idiomas: el entrenamiento se realizó sobre datos en inglés de ALFWorld; no se documenta soporte multilingüe y el rendimiento en castellano no está evaluado.
- Contexto limitado: 4.096 tokens de longitud máxima de entrenamiento, insuficiente para tareas de agente con historiales largos o documentos extensos.
- Riesgo de alucinación de acciones: el modelo puede emitir comandos no válidos para el entorno o inventar objetos y ubicaciones, lo que provoca fallos de episodio; el 21,1% de fallos en el split *seen* es indicativo.
- Evaluación limitada: solo se reporta el split *seen* con 128 episodios; no hay datos del split *unseen* ni de robustez ante variaciones de prompt.
- Licencia: hereda la Llama 3.2 Community License, con restricciones de uso comercial, obligación de atribución "Built with Llama" y cláusulas de uso aceptable; revisar antes de cualquier despliegue productivo.
- Reproducibilidad: depende de datos externos (osunlp early-experience) y de un modelo generador de reflexiones (Qwen3.8-27B-FP8) cuyos detalles completos no se incluyen en la model card.
- Sin cuantizaciones publicadas ni pipeline declarado en Hugging Face, lo que añade fricción para despliegues ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas de osunlp: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (benchmark): https://alfworld.github.io/
- TextWorld (entorno subyacente): https://github.com/microsoft/TextWorld
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
