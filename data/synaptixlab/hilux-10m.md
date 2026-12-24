# SynaptixLab/Hilux-10M

## Resumen

Hilux-10M es un modelo de lenguaje causal de 9,85 millones de parametros desarrollado por SynaptixLab. Emplea una arquitectura decoder-only de estilo Llama, denominada `micro_llama` (`MicroLlamaForCausalLM`), implementada como codigo personalizado dentro del propio repositorio. El modelo se entreno desde cero sobre 2,2 mil millones de tokens y se distribuye en `float16` con un peso total de aproximadamente 19,7 MB.

Su interes principal radica en que concentra componentes propios de modelos mucho mayores —Grouped-Query Attention con ratio 4:1, QK-Norm, RoPE con theta 100.000, SwiGLU y embeddings atados— en un presupuesto de ~10M de parametros, lo que lo convierte en una plataforma de experimentacion arquitectonica y de despliegue en entornos con recursos muy limitados. La ventana de contexto es de 512 tokens y el vocabulario de 8.192 tokens con un tokenizador BPE propio.

Se trata de un modelo de preentrenamiento base, sin ajuste por instrucciones ni preferencias (no se documenta RLHF ni DPO), orientado a investigacion, pruebas de concepto y validacion de tuberias de entrenamiento e inferencia a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (`micro_llama`, `MicroLlamaForCausalLM`), estilo Llama |
| Parametros totales | 9.853.376 (~9,85M); 9.886.144 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `float16`) |
| Idiomas soportados | Ingles (`en` en la model card; campo de idiomas del Hub no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`float16`), descarga bajo `transformers` |

Datos adicionales de arquitectura: 11 capas, `hidden_size` 256, `intermediate_size` 704 (SwiGLU), 8 cabezas de atencion de dimension 32, 2 cabezas KV (ratio GQA 4:1), Pre-RMSNorm, QK-Norm con RMSNorm (epsilon 1e-6), RoPE con theta 100.000, embeddings atados (`embed_tokens` ↔ `lm_head`) y vocabulario de 8.192 tokens.

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only con los componentes habituales de la familia Llama modernizada: normalizacion Pre-RMSNorm, capas feed-forward SwiGLU con dimension intermedia 704, atencion con 8 cabezas de consulta y 2 cabezas clave-valor (GQA 4:1), QK-Norm por cabeza para estabilizar el entrenamiento y RoPE con base 100.000. Los embeddings de entrada y la cabeza de salida estan atados, lo que reduce el recuento de parametros unicos. Una innovacion destacable en el plano de datos es el enmascaramiento causal consciente de documento: se aplica una mascara de atencion cruzada entre documentos en los limites marcados por `<|endoftext|>`, evitando fugas de contexto entre secuencias empaquetadas.

El preentrenamiento cubrio 2,20 mil millones de tokens en 33.569 pasos de optimizacion, con un tamano de lote efectivo de 65.536 tokens por paso (`micro_batch_size` 16 x `grad_accum_steps` 8 x `seq_len` 512). Se utilizo AdamW fusionado (beta1 0,9, beta2 0,95, epsilon 1e-8, weight decay 0,1) con un calendario Warmup-Stable-Decay: 3 % de calentamiento lineal, LR pico constante de 1e-3 y decaimiento coseno del 15 % hasta 1e-5. Como regularizacion se aplicaron recorte de gradiente en 1,0, Z-loss de 1e-4 y proyecciones residuales de salida escaladas por profundidad (0,02 / raiz de 2 x numero de capas). El entrenamiento se ejecuto en una NVIDIA Tesla T4 con precision mixta FP16. Los conjuntos de datos citados en la model card son TinyStories, fineweb-edu y smollm-corpus; no se detalla la composicion porcentual de la mezcla.

## Capacidades

- Generacion de texto autoregresiva en ingles con vocabulario BPE de 8.192 tokens.
- Modelado causal de documentos largos de hasta 512 tokens, con atencion aislada entre documentos durante el entrenamiento.
- Razonamiento de secuencias cortas y completado de texto; el modelo es de tipo base, no ajustado a instrucciones.
- Capacidad emergente limitada en tareas de sentido comun, ciencia elemental y eleccion de alternativa, coherente con su escala de ~10M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible; el entrenamiento y la evaluacion se orientan al ingles.
- Modo de pensamiento (etiquetas think), vision, audio: no disponibles.

## Casos de uso

- Experimentacion arquitectonica a bajo coste: el modelo permite validar cambios en GQA, QK-Norm, RoPE o SwiGLU con ciclos de entrenamiento cortos en una unica GPU T4, ya que el preentrenamiento completo cabe en una tarjeta de consumo.
- Pruebas de tuberias de preentrenamiento: util para depurar el empaquetado de secuencias, el enmascaramiento entre documentos y los calendarios de learning rate antes de escalar a modelos mayores.
- Inferencia local en dispositivos con memoria reducida: con ~19,7 MB en `float16` (y potencialmente la mitad en cuantizacion de 8 bits) cabe en telefonos, Raspberry Pi o microcontroladores con `llama.cpp`.
- Generacion de texto para microaplicaciones y prototipos: completado de frases cortas, generacion de historias sencillas y demos educativas de modelos de lenguaje.
- Banco de pruebas de cuantizacion y despliegue: al ser pequeno, sirve para medir latencia, throughput y perdida de calidad al convertir de `float16` a formatos GGUF o de 8/4 bits.
- Investigacion sobre alucinacion y comportamiento de modelos diminutos: sus resultados en benchmarks cercanos al azar permiten estudiar los limites de la escala en modelos de lenguaje.
- Evaluacion comparativa en `lm-evaluation-harness`: util como linea base de escala minima en estudios de ley de escalado.

## Benchmarks y rendimiento

Evaluacion zero-shot con `lm-evaluation-harness` (dtype `float32`, `num_fewshot` 0, `batch_size` 64). `acc_norm` es exactitud normalizada por longitud.

| Benchmark | `acc` | `acc_norm` | Azar |
|---|---|---|---|
| HellaSwag | 26,94 ± 0,44 | 27,68 ± 0,45 | 25 |
| SWAG | 33,50 ± 0,33 | 40,13 ± 0,35 | 25 |
| PIQA | 56,80 ± 1,16 | 57,56 ± 1,15 | 50 |
| ARC-Easy | 34,34 ± 0,97 | 33,29 ± 0,97 | 25 |
| ARC-Challenge | 17,15 ± 1,10 | 21,93 ± 1,21 | 25 |
| SciQ | 59,50 ± 1,55 | 52,60 ± 1,58 | 25 |
| OpenBookQA | 14,40 ± 1,57 | 24,00 ± 1,91 | 25 |
| WinoGrande | 53,43 ± 1,40 | — | 50 |
| LAMBADA (OpenAI) | 19,37 ± 0,55 (ppl 219,88 ± 10,24) | — | — |

Progresion de validacion durante el entrenamiento:

| Paso | Tokens vistos | Learning rate | Perdida CE de validacion | Perplejidad |
|---|---|---|---|---|
| 18.000 | 1,180B | 1,00e-03 | 2,6493 | 14,14 |
| 19.000 | 1,245B | 1,00e-03 | 2,6356 | 13,95 |
| 29.000 | 1,901B | 9,79e-04 | 2,5864 | 13,28 |
| 33.000 | 2,163B | 3,95e-05 | 2,5009 | 12,19 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,7 MB en `float16`; aproximadamente 10 MB en cuantizacion de 8 bits (estimacion a partir del recuento de parametros). En `float32` rondaria los 40 MB.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizo en una NVIDIA Tesla T4. Cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100) la ejecuta sin problema.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en CPU. En Raspberry Pi o telefonos moviles de gama media es viable con cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por la definicion personalizada `micro_llama` en `modeling_microllama.py`), exportacion a GGUF para `llama.cpp` u Ollama tras la conversion; vLLM y TGI no proporcionan soporte nativo para arquitecturas personalizadas sin adaptar el codigo. ONNX es una via adicional tras la exportacion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Con 10M de parametros se espera inferencia en el orden de milisegundos por token en CPU moderna, pero no hay mediciones publicadas.
- Precision: los pesos se distribuyen en `float16`; la evaluacion se ejecuto en `float32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hilux-10M | ~9,85M | 512 | Perplejidad 12,19 en validacion; HellaSwag `acc` 26,94, PIQA 56,80, WinoGrande 53,43 | Apache 2.0 | Hugging Face (`SynaptixLab/Hilux-10M`) |
| GPT-2 small | 124M | 1.024 | No comparable en la informacion disponible; ampliamente publicado (HellaSwag ~31) | MIT | OpenAI / `gpt2` en HF |
| TinyLlama-1.1B | 1.100M | 2.048 | No disponible en la informacion; ~20x parametros que Hilux-10M | Apache 2.0 | `TinyLlama/TinyLlama-1.1B` en HF |
| SmolLM2-135M | 135M | 2.048 | No disponible en la informacion | Apache 2.0 | `HuggingFaceTB/SmolLM2-135M` en HF |

Nota: los datos de comparativa de los modelos alternativos no se han extraido de la informacion proporcionada en esta busqueda y se indican como no disponibles cuando aplica. La comparativa destructaca es que Hilux-10M esta un orden de magnitud por debajo en parametros y en ventana de contexto respecto a GPT-2 small y SmolLM2-135M, a cambio de un tamano de artefacto ~19,7 MB frente a cientos de megabytes.

## Limitaciones y advertencias

- Modelo base sin ajuste a instrucciones: no respeta formatos de chat ni sigue instrucciones complejas; produce texto plausible pero no respuestas factuales.
- Riesgo de alucinacion elevado: los benchmarks zero-shot estan muy cerca del nivel de azar en HellaSwag, ARC-Easy y ARC-Challenge (17,15 % en ARC-Challenge, por debajo del 25 % de azar), lo que refleja capacidad de conocimiento muy limitada.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o dialogos multi-turno extensos.
- Entrenado en ingles; rendimiento en castellano u otros idiomas no disponible y presumiblemente muy degradado.
- Sesgos: no se han publicado analisis de sesgos ni de distribucion del corpus; los datasets fuente (TinyStories, fineweb-edu, smollm-corpus) pueden introducir sesgos propios.
- Dependencia de codigo personalizado (`trust_remote_code=True`): cargar el modelo ejecuta la implementacion `modeling_microllama.py` del repositorio, lo que debe revisarse antes de uso en produccion.
- Tokenizador BPE propio de 8.192 tokens: no es compatible con otros modelos y puede penalizar cobertura de vocabulario en lenguas no inglesas.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales documentadas, pero la utilidad practica del modelo en produccion es muy limitada por su calidad.
- Fundamentos de hardware: entrenado en una T4; no se reportan mediciones de latencia ni de throughput en produccion.
- No apto para tareas donde se exija fiabilidad factual (medicina, derecho, finanzas).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/SynaptixLab/Hilux-10M
- Repositorio de SynaptixLab en Hugging Face: https://huggingface.co/SynaptixLab
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Paper de referencia de Llama (arquitectura base): https://arxiv.org/abs/2302.13971
- `lm-evaluation-harness`: https://github.com/EleutherAI/lm-evaluation-harness
