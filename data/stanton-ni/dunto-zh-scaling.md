# stanton-Ni/dunto-zh-scaling

## Resumen

dunto-zh-scaling (墩桶 / dunto) es un proyecto de escalado de modelos de lenguaje en chino de menos de 1.000 millones de parametros, entrenados desde cero en PyTorch puro y PyTorch-XLA por el autor stanton-Ni. La version publicada actualmente es de 0,1B (100,69M de parametros) con una arquitectura Transformer decoder-only, mientras que las variantes de 0,3B y 0,5B estan planificadas pero aun no entrenadas.

El objetivo del proyecto es construir un modelo de conversacion en chino con un tono natural y respuestas cortas, sin el estilo de atencion al cliente tipico de otros asistentes, y con la persona integrada directamente en los pesos en lugar de depender de un `system_prompt`. El modelo se entrena con un pipeline completo: preentrenamiento hasta 20B tokens unicos con una mezcla de datos de sentido comun en chino, una fase de decaimiento WSD, destilacion de dialogos generados por Qwen/Qwen3.5-9B y un parche SimPO de preferencias negativas.

Es relevante ahora porque demuestra que es viable entrenar modelos de chino conversacional de escala sub-1B desde cero en hardware modesto (una GPU L4 para las primeras fases y una TPU Spot v5e-1 para el resto), con tecnicas documentadas de precision (pesos maestros en FP32 con autocast bf16) y atencion optimizada en TPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 100,69M (con weight tying) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt), incluidos milestones en FP32 |

Detalles adicionales de la arquitectura del modelo de 0,1B: `d_model=768`, `ffn_hidden=2048` con SwiGLU, `n_layers=14`, atencion GQA con ratio 12:4, RoPE, RMSNorm y tokenizador BPE propio de 16.384 tokens orientado a chino (`tokenizer.json`).

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 100,69M de parametros con weight tying, SwiGLU, GQA (12 cabezas de query y 4 de key/value), RoPE y RMSNorm. El preentrenamiento cubre 20B tokens unicos en dos fases: de 0 a 8B tokens sobre `opencsg/chinese-fineweb-edu` en una NVIDIA L4 (~43,5k tok/s, loss de 7,80 a 2,28), y de 8B a 20B tokens con una mezcla de sentido comun cotidiano y anti-enciclopedica (Zhihu-KOL 27%, SkyPile filtrado 45%, chinese-fineweb-edu 25%, historias 3%) en una TPU Spot v5e-1 con pesos maestros FP32, `autocast(bf16)` y Pallas FlashAttention, alcanzando ~97.000 tok/s (2,23x respecto a la L4) y una loss de dominio desplazado de 4,67 a 2,45.

Tras el preentrenamiento se aplica una fase de decaimiento WSD (`anneal_20b`) de 2.000 pasos (~1,05B tokens, lr de 6e-4 a 0) que llega a una loss minima de 2,4503. El postentrenamiento incluye SFT sobre 29.962 conversaciones en chino destiladas de Qwen/Qwen3.5-9B (26.465 de un turno y 3.497 multiturno, con etiquetas think eliminadas y un tope del 5% de frecuencia de aperturas que reduce "哎呀" al 0,8%), 3 epocas en TPU v5e-1 con `seq_len=384` y mascara de loss solo sobre el asistente (loss 1,62-1,88). Finalmente se aplica un parche SimPO de preferencias negativas (`dunto_v3_1_simpo`) de 2 epocas, margin de 8,24 a 10,60, que elimina fugas de TinyStories en un conjunto de regresion de saludos cortos (0/10 alucinaciones).

## Capacidades

- Generacion de texto conversacional en chino con respuestas cortas y naturales, sin tono de atencion al cliente.
- Persona integrada en los pesos, sin necesidad de `system_prompt`.
- Dialogo multiturno con mascara de loss solo en turnos del asistente.
- Fase SimPO que reduce alucinaciones y fugas de datos ajenos al dominio conversacional.
- Preentrenamiento con mezcla orientada a sentido comun cotidiano (Zhihu-KOL, SkyPile, historias).
- No se documentan capacidades de codigo, matematicas avanzadas, tool calling, agentes, vision ni audio.
- Sin modo de razonamiento explicito: las etiquetas think se eliminan de los datos de destilacion.

## Casos de uso

- Chat conversacional en chino de baja latencia: con 100,69M de parametros y contexto de 1024 tokens, puede desplegarse en GPU de consumo o CPU para asistentes de conversacion cotidiana con respuestas breves.
- Prototipado educativo de entrenamiento desde cero: el repositorio incluye checkpoints intermedios (step 5000 a step 38000), logs de evaluacion y datasets, util para estudiar el efecto del escalado de tokens y del decaimiento WSD.
- Investigacion sobre destilacion de LLM grandes a modelos sub-1B: los 29.962 dialogos destilados de Qwen3.5-9B y el pipeline vLLM documentado sirven de referencia reproducible.
- Evaluacion de tecnicas SimPO en modelos pequenos: el parche v3.1 muestra un caso concreto de reduccion de alucinaciones en suites de regresion de saludos.
- Benchmarking de PyTorch-XLA y Pallas FlashAttention en TPU: las notas de ingenieria (pinning de jax 0.4.33, padding de head_dim de 64 a 128, de 65k a 97k tok/s) son aplicables a otros proyectos en TPU.
- Experimentos de tokenizacion BPE en chino: el tokenizador propio de 16.384 tokens puede evaluarse frente a tokenizadores genericos en tareas de dominio chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32: el checkpoint pesa 432 MB por snapshot, por lo que cabe holgadamente en cualquier GPU de consumo (RTX 3060, 4060, 4090) y en CPU.
- Entrenamiento completo de 20B tokens: documentado en NVIDIA L4 (~43,5k tok/s en las fases iniciales) y TPU Spot v5e-1 (~97.000 tok/s con Pallas FlashAttention).
- Destilacion de datos: ejecutada con vLLM en una A100 de Colab (~2.800 tok/s) para generar los dialogos desde Qwen3.5-9B.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repo distribuye checkpoints .pt de PyTorch y codigo propio en github.com/tonton-Ni/dunto-zh-scaling.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dunto-zh-scaling 0.1B | 100,69M | 1024 | Chat en chino desde cero, sin system prompt | MIT | Hugging Face y GitHub |
| Qwen2.5-0.5B | ~500M | 32.768 (segun documentacion publica de Qwen) | LLM generalista multilingue | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | ~1.1B | 2048 | LLM generalista en ingles | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (maestro de destilacion) | ~9B | no disponible | LLM generalista | no disponible | Hugging Face |

La comparativa se limita a tamano y disponibilidad porque no hay datos de benchmarks publicados para dunto. Frente a modelos generalistas como Qwen2.5-0.5B o TinyLlama-1.1B, dunto es mucho mas pequeno y especializado exclusivamente en chino conversacional.

## Limitaciones y advertencias

- Tamano muy reducido (100,69M): capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas muy limitados en comparacion con modelos de 0,5B a 9B.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta chino; no hay evidencia de calidad en castellano u otros idiomas.
- Sin datos de benchmarks publicados; el rendimiento real no esta cuantificado frente a alternativas.
- Riesgo de alucinacion persistente pese al parche SimPO, que solo se valido en una suite de regresion de saludos cortos (0/10 fugas de TinyStories).
- Depende de datos destilados de Qwen3.5-9B, por lo que hereda sesgos y estilo del modelo maestro; la licencia de esos datos no se detalla en la model card.
- Licencia MIT para el modelo y el codigo, pero la herramienta auxiliar tpu-spot-autopilot usa MITNC-1.0 (no comercial), lo que puede afectar a pipelines de entrenamiento comerciales.
- Los modelos de 0,3B y 0,5B solo estan planificados (estado TRC) y no disponibles.
- No se documentan formatos cuantizados (GGUF, AWQ, GPTQ) ni integraciones con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/stanton-Ni/dunto-zh-scaling
- Codigo (MIT): https://github.com/tonton-Ni/dunto-zh-scaling
- TPU Spot Autopilot (MITNC-1.0): https://github.com/tonton-Ni/tpu-spot-autopilot
