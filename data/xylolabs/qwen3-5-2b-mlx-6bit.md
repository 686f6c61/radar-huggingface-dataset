# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-2B (commit fijado `15852e8c1636`), publicada por Xylolabs. El artefacto pesa 1,602 GB (6,48 bits por peso) y se ha generado con cuantizacion OBS/GPTQ, un metodo que minimiza el error de reconstruccion capa por capa en lugar de aplicar un simple redondeo. El modelo base Qwen3.5-2B es un modelo de lenguaje causal de 2.000 millones de parametros con arquitectura hibrida (Gated DeltaNet mas atencion con compuertas) y vision encoder, disenado por el equipo Qwen para prototipado, ajuste fino por tarea e investigacion.

La relevancia de esta ficha radica en que permite ejecutar un modelo Qwen3.5 de 2B en Apple Silicon con una perdida de fidelidad muy contenida: el KL de WikiText-2 es 0,003406 y la concordancia top-1 con respecto al BF16 es del 95,65 %, frente a los 0,044418 y 87,91 % del formato de 4 bits. Es, por tanto, el punto de equilibrio entre tamano (1,6 GB) y calidad dentro de la familia de cuantizaciones MLX de Xylolabs, que cubre 3, 4, 6 y 8 bits.

El modelo incluye decodificacion especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1, lo que reduce la latencia en generacion autoregresiva sin cambiar los pesos. La licencia es Apache 2.0, lo que facilita el uso comercial, y el pipeline declarado es text-generation, aunque el modelo base soporta entrada multimodal de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con capas FFN intercaladas; modelo base con vision encoder |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no se declara que el modelo base sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group size 64 (OBS/GPTQ); embeddings y LM head en 8-bit affine; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B tiene 2.000 millones de parametros, dimension oculta de 2048, embedding de tokens de 248.320 (con padding), 24 capas y una disposicion hibrida de 6 bloques compuestos por 3 x (Gated DeltaNet -> FFN) seguidos de 1 x (Gated Attention -> FFN). Las Gated DeltaNet emplean 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las Gated Attention usan 8 cabezas de Q y 2 de KV con dimension de cabeza 256 y RoPE de dimension 64. La red feed-forward tiene dimension intermedia 6144. Esta combinacion de atencion lineal y atencion con compuertas busca alto rendimiento de inferencia con baja latencia y coste reducido.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales (vision-lenguaje), y un escalado de RL sobre entornos de millones de agentes con distribuciones de tarea progresivamente complejas. La cuantizacion de esta ficha se aplico con OBS/GPTQ sobre el commit `15852e8c1636` del modelo base, con un mapa de precision por grupos: proyecciones de atencion y GDN en 6-bit affine con group size 64, proyecciones MLP (gate/up/down_proj) en 6-bit affine con group size 64, embeddings de tokens y LM head (tied) en 8-bit affine con group size 64, y RMSNorms en BF16. El resultado son 1,602 GB y 6,48 bits por peso.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo, matematicas y agentes, segun los benchmarks del modelo base Qwen3.5.
- Comprension visual al nivel del modelo base (early fusion multimodal), aunque esta ficha cuantizada se publica con pipeline de generacion de texto.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados en el modelo base.
- Etiquetas think en el modelo base (modo de razonamiento), segun la model card de Qwen3.5.
- Decodificacion especulativa MTP mediante `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- Integracion con `mlx-lm` mediante `mlx_lm.generate`.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` o `omlx serve` en un Mac con memoria unificada moderada, aprovechando el formato MLX nativo y el tamano de 1,6 GB para iterar rapido en desarrollo.
- Asistentes conversacionales de bajo coste: el modelo base esta orientado a conversacion multi-turno y el formato de 6 bits conserva el 96,65 % de concordancia top-1 en el conjunto de chat, lo que permite desplegar chatbots locales con calidad cercana al BF16.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base cubre tareas de codigo y agentes; la cuantizacion de 6 bits mantiene el 95,57 % de concordancia top-1 en datos held-out, adecuado para autocompletado y explicacion de codigo en local.
- Ajuste fino por tarea: la model card del modelo base indica que el uso previsto incluye fine-tuning especifico de tarea; el checkpoint cuantizado sirve como punto de partida para experimentos de adaptacion (LoRA/QLoRA) sobre tareas concretas.
- Investigacion en eficiencia de inferencia: comparar la curva de calidad frente a tamano entre los formatos de 3, 4, 6 y 8 bits de Xylolabs, con datos de KL y concordancia top-1 publicados en BENCHMARKS.md.
- Despliegue en dispositivos con memoria limitada: el formato de 1,6 GB permite cargar el modelo en equipos donde un BF16 de 2B (alrededor de 4 GB) resulta incomodo, manteniendo una fidelidad superior al formato de 4 bits.
- Evaluacion de decodificacion especulativa MTP: usar `mtp_enabled = true` en oMLX para medir ganancias de latencia en generacion autoregresiva sobre Apple Silicon.

## Benchmarks y rendimiento

Datos de la model card de Xylolabs: divergencia KL (menor es mejor) y concordancia top-1 frente a Qwen/Qwen3.5-2B BF16 con `step=1024`.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,6 GB para los pesos en 6-bit mas overhead de activaciones y KV cache; el modelo esta pensado para memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no se declara compatibilidad con GPU NVIDIA/AMD en esta ficha.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada desde 8 GB; el formato de 4 bits (1,151 GB) o 3 bits (0,897 GB) reduce aun mas el requisito.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `omlx serve` (con soporte MTP en >= 0.8.6rc1); no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles; la model card menciona la decodificacion especulativa MTP como mecanismo para reducir latencia, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | no disponible | KL WikiText-2 0,003406; top-1 95,65 % | apache-2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | no disponible | KL WikiText-2 0,000400; top-1 98,77 % | apache-2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | no disponible | KL WikiText-2 0,044418; top-1 87,91 % | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-2B (BF16) | 2B | no disponible | Referencia BF16 | apache-2.0 | Hugging Face |

La comparativa con rivales de la comunidad y baselines RTN se remite a BENCHMARKS.md, no incluido en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una perdida medible frente al BF16: KL de 0,003406 en WikiText-2 y concordancia top-1 del 95,65 %, inferior al 8-bit (98,77 %) pero muy superior al 4-bit (87,91 %).
- El formato de 3 bits se etiqueta en la model card como uso para memoria limitada por estar por debajo de 4,5 bits por peso; no es recomendable para produccion con requisitos de calidad.
- El modelo base esta orientado a prototipado, ajuste fino por tarea e investigacion, no a despliegues de produccion de alta exigencia.
- No se dispone de datos de contexto maximo, sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- La cuantizacion solo es compatible con el ecosistema MLX (Apple Silicon); no se declara soporte para vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B y de los datos de entrenamiento.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Formatos MLX alternativos: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit, https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card, no incluido en la informacion proporcionada
