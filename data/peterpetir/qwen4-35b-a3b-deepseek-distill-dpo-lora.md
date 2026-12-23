# PeterPetir/Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA

## Resumen

Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA es un adaptador LoRA de 4,1 MB publicado por el usuario PeterPetir sobre el modelo base Qwen/Qwen4-35B-A3B, un MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El adaptador se entreno mediante destilacion de conocimiento basada en respuestas (1.408 filas "doradas" generadas por deepseek-v4.1-flash), QLoRA en 4 bits con tecnicas seguras para MoE y una fase posterior de DPO (Direct Preference Optimization) en Google Colab con una A100 de 40 GB.

El objetivo declarado es un enfoque "reasoning-first": reducir la verbosidad, eliminar fugas de etiquetas think y bucles de generacion, y acortar el tiempo de respuesta sin degradar la precision. Segun la model card, el adaptador mantiene un 10/10 de aciertos en un conjunto de 10 preguntas identicas antes y despues del ajuste, reduce el total de tokens de respuesta un 38,5 % (de 1.131 a 696) y acelera el tiempo de respuesta 1,6 veces en las preguntas 2 a 10.

Es relevante porque demuestra un flujo de trabajo reproducible y de bajo coste (adaptador de apenas 4,1 MB sobre un MoE grande) para especializar modelos de razonamiento con destilacion y DPO, y porque el modelo base Qwen4-35B-A3B combina atencion lineal y dispersa con 1M de contexto nativo y capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base MoE Qwen4 con atencion hibrida lineal + dispersa |
| Parametros totales | ~35B en el modelo base; adaptador LoRA de 4,1 MB |
| Parametros activos | ~3B por token (modelo base MoE) |
| Longitud de contexto | 1M nativo (modelo base, segun Jetson AI Lab) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (QLoRA); bfloat16 en la evaluacion |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de ~35B parametros totales y ~3B activos por token, construido sobre una arquitectura Qwen4 que combina atencion lineal y atencion dispersa (sparse attention) y que, segun las fuentes del modelo base, soporta contexto nativo de 1M tokens, razonamiento controlable y tool calling. El adaptador en si es un LoRA de 4,1 MB entrenado con QLoRA en 4 bits (NF4, doble cuantizacion) con una configuracion declarada como "MoE-Safe".

El entrenamiento tuvo dos fases: primero, destilacion de conocimiento basada en respuestas usando 1.408 filas "doradas" generadas por deepseek-v4.1-flash; segundo, DPO (Direct Preference Optimization) para alinear las preferencias de formato y concision. Todo se ejecuto en una Google Colab A100 de 40 GB. La model card indica explicitamente que no se aplico ningun procedimiento de "uncensoring" ni abliteration, y que no se uso "NKC". El modelo base no es una version uncensored.

## Capacidades

- Generacion de texto y razonamiento en modo "reasoning-first", con salida estructurada del tipo "Langkah → Jawaban:" (pasos → respuesta).
- Razonamiento multi-paso y resolucion de problemas, con reduccion de verbosidad y de tokens de salida tras el DPO.
- Soporte de tool calling / function calling heredado del modelo base Qwen4-35B-A3B.
- Capacidades multimodales (vision) heredadas del base, que se carga con AutoModelForImageTextToText.
- Contexto largo de hasta 1M tokens (modelo base).
- Multilingue limitado a indonesio e ingles segun los metadatos del adaptador.
- Razonamiento controlable (caracteristica del base Qwen4).

## Casos de uso

- Razonamiento conciso en produccion: el adaptador reduce un 38,5 % los tokens de respuesta y elimina fugas de etiquetas think, lo que abarata la inferencia en tareas de QA y razonamiento donde la verbosidad es un coste directo.
- Asistentes en indonesio e ingles: el adaptador esta entrenado sobre filas en indonesio, por lo que es adecuado para chatbots y soporte en esos dos idiomas con el modelo base multimodal.
- Pipelines de agentes con tool calling: al heredar el soporte de function calling del base Qwen4-35B-A3B, puede integrarse en flujos de agentes que requieran llamadas a herramientas y contexto largo (hasta 1M tokens).
- Evaluacion de tecnicas de destilacion y DPO: el repositorio incluye notebook de reproduccion y scripts de benchmark, por lo que sirve como referencia para investigadores que quieran replicar el flujo QLoRA + DPO sobre un MoE.
- Generacion de respuestas estructuradas: el formato consistente "Langkah → Jawaban:" facilita el parseo en aplicaciones que necesitan separar razonamiento y respuesta final.
- Despliegue en GPU de 24 GB: al ser un adaptador de 4,1 MB sobre un base cuantizado en 4 bits, permite experimentar con un MoE de 35B en hardware consumer de gama alta (RTX 3090/4090, L4).

## Benchmarks y rendimiento

Datos publicados en la model card (A100-SXM4-40GB, bfloat16, 4-bit NF4, max_new_tokens=180, do_sample=False, 10 preguntas identicas incluyendo 3 holdout):

| Metrica | BEFORE (base Qwen4-35B-A3B) | AFTER (DeepSeek-Distill + DPO) | Cambio |
|---|---:|---:|---|
| Aciertos (10 preguntas, 3 holdout) | 10/10 | 10/10 | 0 % |
| Tokens totales de respuesta | 1.131 (2 preguntas truncadas a 180) | 696 (10/10 completas) | -38,5 % |
| Tiempo preguntas 2-10 | 333,1 s | 206,9 s | 1,6x mas rapido |
| Fugas de etiquetas think / LaTeX / bucles | Presentes | 0 | Eliminadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: >= 24 GB para inferencia en 4 bits del modelo base de 35B (la model card indica explicitamente GPU >= 24 GB).
- GPU recomendadas: A100 40 GB (entrenamiento y evaluacion), L4 24 GB, RTX 3090/4090 24 GB.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizacion 4-bit NF4.
- Opciones de despliegue: transformers >= 5.26.0 + peft + bitsandbytes + accelerate + xgrammar; el modelo base tiene soporte day-0 en AMD Ryzen AI Max y Radeon, y aparece en Jetson AI Lab para AGX Thor.
- Latencia y throughput: la model card reporta 206,9 s para 9 preguntas (preguntas 2-10) en A100 40 GB con 4-bit y max_new_tokens=180, frente a 333,1 s del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B MoE (~3B activos) | 1M | Referencia (10/10, 1.131 tokens) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA (este) | Adaptador 4,1 MB sobre el base | 1M (heredado) | 10/10, 696 tokens, 1,6x mas rapido | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o destilaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre indonesio e ingles; el rendimiento en castellano no esta evaluado.
- La evaluacion se basa en 10 preguntas, un conjunto muy pequeno; los resultados no garantizan generalizacion.
- El modelo base no es uncensored ni abliterated; puede rechazar peticiones sensibles segun sus politicas.
- Riesgo de alucinacion inherente al modelo base; el DPO no elimina este riesgo.
- Requiere el modelo base Qwen4-35B-A3B y >= 24 GB de VRAM en 4 bits; no es un modelo autonomo.
- Dependencias de versiones muy concretas (transformers >= 5.26.0, huggingface-hub >= 1.32.0 < 2.0) que pueden romper la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/PeterPetir/Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub (notebook de reproduccion y scripts de benchmark): https://github.com/peterpetir123/qwen4-35b-a3b-deepseek-distill-dpo
- Portfolio del autor: https://peterpetir123.github.io
- ModelScope: https://www.modelscope.ai/models/Qwen/Qwen4-35B-A3B
- Alibaba Cloud Model Studio: https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b
- Jetson AI Lab: https://www.jetson-ai-lab.com/models/qwen4-35b-a3b/
- AMD blog: https://www.amd.com/en/blogs/2026/run-qwen4-35b-a3b-on-amd-ryzen-ai-max-agentic-and-pcs-radeon-gpus.html
