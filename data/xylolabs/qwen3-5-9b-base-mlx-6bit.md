# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-9B-Base-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, de los pesos del modelo base Qwen/Qwen3.5-9B-Base. Lo publica Xylolabs, un tercero que convierte y cuantiza modelos de Qwen para su ejecucion en Apple Silicon mediante la libreria MLX (mlx-lm, oMLX). El modelo resuelve el problema de desplegar un modelo multimodal de 9.000 millones de parametros en hardware de Apple con una perdida de precision minima frente a la referencia en BF16.

La relevancia de esta publicacion es doble. Por un lado, el modelo original Qwen3.5-9B-Base combina un encoder de vision con un language model causal de 9B, arquitectura hibrida con Gated Delta Networks y Mixture-of-Experts disperso, y entrenamiento multimodal con fusion temprana; el autor de Qwen lo describe como paridad con Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Por otro, esta variante ofrece pesos listos para inferencia local en Mac con cuantizacion selectiva por capas (8 bits en embeddings y proyecciones criticas, 6 bits en attention y MLP) y un drafter MTP para decodificacion especulativa.

El repositorio ocupa 8,1 GB y se publico el 11 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026. La licencia es Apache 2.0. No es un modelo afinado para chat: el modelo base esta pensado para fine-tuning, experimentos de in-context learning y desarrollo, no para interaccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; hybrid Gated Delta Networks + sparse MoE (segun model card del base) |
| Parametros totales | 9B (modelo base); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (affine, group_size=64) con capas selectivas en 8-bit y norm/gates en BF16/FP32; variantes 4-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | 201 idiomas y dialectos (segun model card de Qwen3.5); lista concreta no disponible en este repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un causal language model con vision encoder entrenado en dos fases, pre-training y post-training. La arquitectura descrita combina Gated Delta Networks (un mecanismo de atencion lineal) con un Mixture-of-Experts disperso, lo que reduce latencia y coste de inferencia frente a un transformer denso equivalente. El entrenamiento multimodal emplea fusion temprana sobre tokens de imagen y texto, y la model card del base menciona RL escalado a entornos de millones de agentes. El vocabulario es grande, por lo que Qwen entrena tokens de control como los delimitadores de mensaje para permitir LoRA-style PEFT sin reentrenar embeddings.

La cuantizacion de Xylolabs no es uniforme. Los embeddings y el `lm_head` (no atados), asi como las proyecciones `in_proj_a` e `in_proj_b` del modulo de atencion lineal, se mantienen en 8 bits con grupo de 64; las proyecciones de self-attention, `in_proj_qkv`, `in_proj_z`, `out_proj` y las tres proyecciones del MLP pasan a 6 bits con grupo de 64. Los pesos de normalizacion y los parametros `A_log`, `dt_bias` y `conv1d` del Gated DeltaNet se conservan en BF16 o FP32. El 20 de diciembre de 2026 se anyadio un drafter MTP de 290 MB con 29 tensores `language_model.mtp.*`, que permite decodificacion especulativa en oMLX >= 0.8.6rc1 activando `mtp_enabled = true`.

## Capacidades

- Generacion de texto y razonamiento sobre texto e imagen, heredados del modelo base multimodal.
- Comprension visual: el pipeline declarado es image-text-to-text.
- Codigo y matematicas: Qwen posiciona la familia Qwen3.5 en paridad o superioridad frente a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y vision.
- Soporte de agentes y razonamiento multi-paso, fruto del RL a escala con entornos de agentes.
- Capacidades multilingues: 201 idiomas y dialectos segun la model card del base.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Pensamiento extendido o etiquetas think: no confirmado en la informacion disponible.
- Base para fine-tuning: tokens de control entrenados para LoRA-style PEFT con la plantilla de chat oficial.
- Decodificacion especulativa MTP mediante drafter incluido (oMLX >= 0.8.6rc1).

## Casos de uso

- Inferencia local en Mac: cargar los pesos con `mlx_lm.generate` para generar texto en Apple Silicon con 8,1 GB de repositorio, usando la cuantizacion 6-bit como equilibrio entre precision (97,87 % top-1 en WikiText-2) y tamano.
- Fine-tuning de dominio: el modelo base puede adaptarse con LoRA en Qwen3.5 para tareas especificas (por ejemplo, extraccion de informacion de documentos escaneados) gracias a los tokens de control entrenados que evitan reentrenar embeddings.
- Asistente multimodal de escritorio: procesar capturas de pantalla o imagenes junto con texto en una aplicacion local, aprovechando el encoder de vision y el pipeline image-text-to-text.
- Experimentacion de investigacion con in-context learning: uso del modelo base, tal como recomienda Qwen, para estudiar comportamiento few-shot o evaluar tecnicas de prompting sin los sesgos de un modelo afinado con RLHF.
- Prototipado de agentes: integrar el modelo en un scaffold de agentes con multiples pasos de razonamiento, apoyandose en que el base fue entrenado con RL en entornos de agentes.
- Evaluacion de cuantizacion: usar el repo como referencia para comparar KL y top-1 entre 4-bit, 6-bit y 8-bit en distintos corpus, con el drafter MTP habilitado para medir throughput real.
- Generacion de codigo en pipelines de desarrollo: el base puede llamarse desde scripts via mlx-lm para autocompletado o generacion de tests, aunque sin tool calling confirmado no conviene tratarlo como un agente de codigo completo en produccion.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion disponible corresponden a la evaluacion de la cuantizacion frente al modelo base en BF16 (medido en fp16 para 8 bits), sobre WikiText-2 (80x512) y prosa retenida (40x512), con decodificacion greedy en mlx-lm. La referencia BF16 obtiene 7/7 en la comprobacion de respuestas completadas.

| Variante MLX | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Comprobacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | no disponible |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,1 GB, de modo que la memoria necesaria para inferencia en 6 bits se situa en el rango de 8-10 GB una vez cargados pesos, cache KV y drafter MTP (290 MB). El autor del benchmark reporta 8,076 GB para esta variante.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 12-16 GB para trabajar con holgura (Mac con M2/M3/M4 Pro o Max). El formato MLX no esta pensado para GPUs NVIDIA; los pesos en safetensors MLX deben convertirse para vLLM, SGLang o llama.cpp.
- Cabe en consumer GPU: si se convierte a GGUF o se usa la version en Transformers del modelo base, es razonable asumir que cabe en una RTX 4090 (24 GB) en 6-8 bits; no se confirma este punto en la informacion disponible.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y oMLX (>= 0.8.6rc1 con MTP). El modelo base es compatible con Hugging Face Transformers, vLLM y SGLang, pero no se garantiza compatibilidad directa con vLLM o llama.cpp para pesos MLX sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el drafter MTP esta disenado para reducir latencia mediante decodificacion especulativa, pero no hay cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-6bit | 9B (base) | no disponible | 97,87 % top-1 WikiText-2 frente a BF16; sin benchmarks estandar | Apache 2.0 | MLX (Apple), repo 8,1 GB |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B (base) | no disponible | 97,94 % top-1 WikiText-2; KL 0,000765 | Apache 2.0 | MLX (Apple), repo 9,8 GB |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B (base) | no disponible | 90,88 % top-1 WikiText-2; KL 0,026754 | Apache 2.0 | MLX (Apple), repo 5,3 GB |
| Qwen/Qwen3.5-9B-Base (original) | 9B (base) | no disponible | referencia BF16 (7/7 en comprobacion) | Apache 2.0 | Transformers, vLLM, SGLang |

La comparativa se limita a las variantes publicadas en la misma familia. No hay datos en la informacion disponible sobre modelos de 9B alternativos (Llama, Gemma, Mistral) en tareas comparables para este base multimodal.

## Limitaciones y advertencias

- No es un modelo para uso directo: la model card del base advierte explicitamente que el uso previsto es fine-tuning, in-context learning e investigacion, no interaccion conversacional directa. No se ha aplicado post-training de chat en este repo.
- Especificidad de plataforma: los pesos estan en formato MLX, orientados a Apple Silicon; su uso fuera de Mac requiere conversion.
- Precision reducida frente a BF16: aunque la perdida es baja (KL 0,001747 en WikiText-2), no es cero; para tareas sensibles conviene evaluar la variante 8-bit.
- Benchmarks ausentes: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones especificas de multimodalidad en la informacion disponible, por lo que el rendimiento en tareas reales debe medirse caso por caso.
- Longitud de contexto desconocida: no se indica en la informacion disponible, por lo que no se debe asumir un contexto largo sin verificacion.
- Riesgo de alucinacion: propio de un modelo de lenguaje de 9B sin post-training; debe mitigarse con verificacion externa y, si procede, fine-tuning.
- Sesgos: no disponibles datos especificos sobre sesgos de esta cuantizacion; heredados del modelo base Qwen3.5, que no los documenta en la informacion dada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones de Qwen y Xylolabs.
- Contexto de idiomas: aunque el base declara 201 idiomas, no hay evaluacion por idioma en este repo; el castellano no se menciona de forma especifica.
- Repositorio susceptible de cambio: es una publicacion reciente (diciembre de 2026) con actualizaciones en curso (el drafter MTP se anyadio el 20 de diciembre), por lo que los archivos puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Benchmark completo: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit/blob/main/BENCHMARKS.md
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
