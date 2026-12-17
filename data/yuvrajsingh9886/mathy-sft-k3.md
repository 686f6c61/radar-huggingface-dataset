# YuvrajSingh9886/mathy-sft-k3

## Resumen

Mathy SFT K3 es un ajuste fino completo (full fine-tuning) del modelo SmolLM2-360M-Instruct de HuggingFaceTB, orientado a tareas de razonamiento matemático y evaluado en GSM8K. Lo publica el usuario YuvrajSingh9886 y se distribuye con licencia Apache 2.0. El modelo cuenta con 361.821.120 parámetros y un tamaño de repositorio de 1,4 GB en formato safetensors.

El ajuste se realizó con 3 demostraciones incluidas en los prompts de entrenamiento (de ahí la nomenclatura "k3") y una longitud máxima de secuencia de 2048 tokens. Se trata de un fine-tuning de todos los parámetros, no de un adaptador LoRA. El repositorio contiene únicamente el estado final del Trainer (`final/`).

Su relevancia es acotada: es un experimento de investigación sobre ajuste de modelos pequeños para matemáticas, con 38 descargas y sin resultados de benchmarks publicados en la información disponible. Resulta útil como referencia para quienes estudian fine-tuning de SmolLM2 en dominios específicos o necesitan un modelo de 360M parámetros ejecutable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 2048) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only de 361,8 millones de parámetros. El ajuste es de parámetros completos (full-FT), no LoRA, sobre un conjunto de datos orientado a matemáticas y evaluación GSM8K. Los prompts de entrenamiento incorporan 3 demostraciones (few-shot, k=3) con una longitud máxima de 2048 tokens.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. Los artefactos del ajuste y las ejecuciones de evaluación con `lm_eval` (3 semillas, k=3) se enlazan en el dataset Mathy del autor.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos (capacidad inferida del dominio de ajuste).
- Aprendizaje few-shot mediante demostraciones en el prompt (k=3).
- Capacidades generales heredadas de SmolLM2-360M-Instruct: generación de texto, instrucciones básicas y código elemental.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en fine-tuning de modelos pequeños: sirve como referencia reproducible para estudiar el efecto del número de demostraciones (k) en el ajuste de SmolLM2 para matemáticas.
- Evaluación de estrategias few-shot: permite comparar el rendimiento con k=3 frente a otros ajustes del mismo autor (variantes k1, k2, LoRA) en el dataset Mathy.
- Prototipado educativo de resolución de problemas aritméticos: modelo de 360M parámetros ejecutable en CPU o GPU de gama baja para demostraciones de razonamiento paso a paso.
- Experimentos de destilación o comparación de escalado: base pequeña para contrastar con modelos mayores en tareas GSM8K.
- Despliegue en entornos con restricciones severas de memoria: al tener 361,8M parámetros, cabe en GPUs consumer de gama baja o incluso en CPU para inferencia por lotes.
- Generación de datos sintéticos matemáticos: puede emplearse para producir soluciones paso a paso que luego se filtren y validen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza ejecuciones de `lm_eval` sobre GSM8K con 3 semillas en el dataset Mathy, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16 (361,8M parámetros × 2 bytes) y alrededor de 0,2-0,4 GB en cuantizaciones de 4-8 bits.
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobradas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), llama.cpp u Ollama si se convierte a GGUF; vLLM y TGI son compatibles con arquitecturas Llama/SmolLM2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT K3 | 361,8M | no disponible (entrenamiento 2048) | no disponible | Apache 2.0 | Hugging Face (38 descargas) |
| SmolLM2-360M-Instruct (base) | 361,8M | 8192 tokens (según model card de referencia) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8192 tokens (según model card de referencia) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K tokens (según model card de referencia) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no hay datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base SmolLM2-360M-Instruct.
- Riesgo de alucinación: elevado en un modelo de 360M parámetros, especialmente fuera del dominio matemático ajustado.
- Limitaciones de contexto: la longitud máxima de entrenamiento fue de 2048 tokens; el contexto efectivo de inferencia no está documentado.
- Limitaciones de idioma: no se especifican idiomas soportados; el ajuste se centra en GSM8K, que es en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia del modelo base.
- Caveats para producción: sin benchmarks publicados, sin evaluación de robustez y con muy baja adopción (38 descargas, 0 likes); no se recomienda su uso en producción sin validación propia.
- El repositorio contiene solo el estado final del Trainer (`final/`); no incluye checkpoints intermedios ni scripts de entrenamiento en el propio repo.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-k3
- Dataset Mathy (artefactos sft/full-k3): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/full-k3
- Evaluaciones lm_eval (k3, 3 semillas): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/lm_eval/runs/mathy-sft-full-k3-gsm8k-k3-3seeds
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
