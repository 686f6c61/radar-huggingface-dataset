# YuvrajSingh9886/mathy-smollm2-sft-k3

## Resumen

`mathy-smollm2-sft-k3` es un ajuste fino completo (full fine-tuning) del modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, publicado por el usuario YuvrajSingh9886. Forma parte de una colección experimental denominada "Mathy" orientada a mejorar el rendimiento del modelo en tareas de razonamiento matemático, en particular sobre el conjunto de evaluación GSM8K. El ajuste se realizó con 3 demostraciones incluidas en las prompts de entrenamiento (de ahí el sufijo `k3`) y con una longitud máxima de secuencia de 2048 tokens.

El modelo cuenta con 361.821.120 parámetros en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación. Su relevancia radica en que explora cómo el fine-tuning supervisado (SFT) con ejemplos demostrativos en contexto puede mejorar capacidades matemáticas en modelos pequeños de menos de 500 millones de parámetros, un régimen útil para despliegues en hardware muy limitado. No obstante, la información publicada por el autor es mínima: no se detallan composición del dataset, hiperparámetros de entrenamiento ni resultados numéricos de benchmarks en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-360M-Instruct) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 2048 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de SmolLM2-360M-Instruct, un modelo denso de 361,8 millones de parámetros desarrollado por HuggingFaceTB. El proceso de adaptación consistió en un fine-tuning completo de todos los parámetros (no LoRA), según indica la model card, con prompts de entrenamiento que incluían 3 demostraciones (few-shot, `k3`) y una longitud máxima de 2048 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card únicamente enlaza a artefactos de entrenamiento y a ejecuciones de `lm_eval` sobre GSM8K con 3 semillas (`mathy-sft-full-k3-gsm8k-k3-3seeds`), pero no se incluyen los valores numéricos resultantes en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K (aritmética de varios pasos expresada en lenguaje natural).
- Capacidad de seguir instrucciones heredada del modelo base instruct.
- Soporte de prompts few-shot (el modelo fue entrenado explícitamente con 3 demostraciones en contexto).
- Capacidades multilingües: no disponibles (la model card no las documenta).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas aritméticos escolares: el modelo está ajustado específicamente sobre GSM8K, por lo que puede emplearse para resolver enunciados de matemáticas de primaria y secundaria con razonamiento paso a paso, siempre que se le proporcione el formato few-shot con el que fue entrenado.
- Evaluación comparativa de técnicas de SFT: sirve como referencia en experimentos que comparen full fine-tuning frente a LoRA o distintos valores de `k` (número de demostraciones) en modelos pequeños, gracias a los artefactos y ejecuciones de `lm_eval` publicados.
- Prototipado educativo en entornos con recursos muy limitados: con 361 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para construir tutores matemáticos interactivos en local sin depender de la nube.
- Generación de datasets sintéticos de problemas matemáticos: puede utilizarse para producir variaciones de problemas aritméticos que después se filtren y revisen, aprovechando su especialización en el dominio.
- Investigación sobre el efecto de demostraciones en contexto durante el entrenamiento: el sufijo `k3` documenta un diseño experimental concreto que puede replicarse o compararse con otros valores de `k`.
- Despliegue en dispositivos periféricos o edge: su tamaño reducido permite integrarlo en aplicaciones offline de asistencia matemática en dispositivos con poca memoria, aunque la calidad estará acotada por el tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a ejecuciones de `lm_eval` sobre GSM8K con 3 semillas (`mathy-sft-full-k3-gsm8k-k3-3seeds`), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,5 GB para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4 GB; en 4 bits: aproximadamente 0,2 GB (estimaciones teóricas, no verificadas en la información disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer y en placas integradas con al menos 2-4 GB de memoria disponible.
- Opciones de despliegue: al ser un modelo transformers con pesos safetensors, es compatible con `transformers`, vLLM, TGI y, tras conversión a GGUF, con llama.cpp y Ollama. No se documentan recetas específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-smollm2-sft-k3 | 361,8 M | no disponible (entrenamiento a 2048) | Matemáticas (GSM8K) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 361,8 M | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~500 M | no disponible en esta ficha | Instrucciones generales y matemáticas | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y rango de tamaño; no se dispone de datos de rendimiento numérico para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, es probable que arrastre sesgos de SmolLM2-360M-Instruct, pero no se detallan.
- Riesgo de alucinación: alto en un modelo de 361 M de parámetros, especialmente fuera del dominio matemático para el que fue ajustado.
- Limitaciones de contexto e idioma: la model card no especifica idiomas soportados ni longitud de contexto efectiva; el entrenamiento se realizó con `max_length=2048`, pero no se garantiza un rendimiento fiable más allá de ese límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo está especializado en GSM8K y entrenado con un formato few-shot concreto (3 demos); usarlo fuera de ese formato puede degradar el rendimiento. No hay métricas publicadas que respalden su calidad en producción, y el número de descargas (39) y likes (0) sugiere que es un experimento de investigación más que un modelo validado.
- El repositorio contiene únicamente el estado `final/` del entrenador; no se incluyen checkpoints intermedios ni scripts de entrenamiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Artefactos de entrenamiento: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/full-k3
- Evaluación lm_eval (GSM8K, 3 semillas): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/lm_eval/runs/mathy-sft-full-k3-gsm8k-k3-3seeds
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
