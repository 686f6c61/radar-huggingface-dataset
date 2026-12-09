# nerun/PentaCoder-9B-i1-MTP-GGUF

## Resumen

PentaCoder-9B-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario nerun a partir de los quants imatrix de mradermacher/PentaCoder-9B-i1-GGUF, un merge basado en Qwen3.5-9B orientado a generacion de codigo y flujos agénticos. La aportacion principal de este repositorio no es el modelo en si, sino la incorporacion de un bloque MTP (Multi-Token Prediction) extraido de Qwen3.5-9B y trasplantado tensor a tensor, sin reentrenamiento, para habilitar decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`.

El modelo base PentaCoder-9B deriva de la familia Qwen3.5-9B, con arquitectura transformer densa de aproximadamente 9.000 millones de parametros (el dato de safetensors del repo, 456 millones, corresponde solo al bloque MTP y proyectores, no al modelo completo). El repositorio incluye 24 cuantizaciones que van desde IQ1_S (2,7 GiB) hasta Q6_K (7,1 GiB), con el bloque MTP cuantizado de forma independiente en Q4_K_M o Q5_K_M segun el fichero, y proyectores de vision (mmproj) heredados de Qwen3.5-9B.

La relevancia actual reside en dos factores: por un lado, permite obtener aceleracion por decodificacion especulativa sin cargar un modelo draft separado, ya que el bloque MTP comparte `token_embd` y `output` con el modelo principal y solo anade unos 0,2 GiB; por otro, el autor publica mediciones propias en su benchmark 3L2Mark que situan a PentaCoder como la segunda mejor variante de Qwen 3.5 9B, con una tasa de aceptacion del draft de aproximadamente 0,6-0,7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B, con bloque MTP anadido para decodificacion especulativa |
| Parametros totales | ~9B (modelo base PentaCoder-9B); 456.010.480 en safetensors del repo (bloque MTP y proyectores) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso fija `-c 0` y `-fitc 32768`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con bloque MTP embebido y chat template en metadatos) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5-9B, resultado de un merge de pesos (no de un entrenamiento desde cero) que da lugar a PentaCoder-9B. Sobre esa base, mradermacher genero cuantizaciones imatrix (prefijo `i1-`), y nerun las copio tensor a tensor sin modificar los pesos. El bloque MTP (`blk.32.*`) se trasplanto desde a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, un subconjunto MTP-only extraido del Qwen3.5-9B original; no hubo entrenamiento ni ajuste fino del cabezal MTP sobre PentaCoder.

La innovacion tecnica clave es la integracion del bloque MTP dentro del mismo fichero GGUF que el modelo principal, compartiendo `token_embd` y `output`, lo que permite decodificacion especulativa en llama.cpp sin cargar un draft separado y con un coste adicional de VRAM de aproximadamente 0,2 GiB. La tasa de aceptacion del draft medida por el autor es de 0,6-0,7, pese a que el cabezal fue entrenado sobre Qwen3.5-9B y no sobre PentaCoder. Ademas, el chat template de todos los ficheros se sustituyo por froggeric/Qwen-Fixed-Chat-Templates v22.5, embebido en `tokenizer.chat_template`. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun los tags del repositorio (`conversational`, `reasoning`).
- Generacion de codigo y asistencia en tareas de programacion (`code`).
- Flujos agénticos y razonamiento multi-paso (`agentic`).
- Vision: incluye proyectores mmproj, aunque proceden de Qwen3.5-9B y no fueron entrenados con los pesos del merge, por lo que las descripciones de imagen pueden ser menos precisas.
- Decodificacion especulativa nativa mediante bloque MTP embebido (`--spec-type draft-mtp` en llama.cpp).
- Chat template Qwen corregido (v22.5) embebido en metadatos, sin necesidad de pasar `--chat-template-file`.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede emplearse como copiloto o generador de parches en un IDE o CLI, ejecutandose en llama.cpp con cuantizaciones Q4_K_M o Q5_K_M que caben en GPU de consumo; el bloque MTP acelera la generacion sin cargar un draft aparte.
- Despliegue en hardware limitado: las variantes IQ1_S a IQ2_M (2,7-3,5 GiB) permiten ejecutar el modelo en equipos con poca VRAM o RAM, manteniendo el bloque MTP en Q4_K_M para conservar la aceleracion especulativa.
- Pipelines agénticos multi-paso: los tags `agentic` y `reasoning` sugieren uso en bucles de herramientas y planificacion; el autor reporta que PentaCoder es 3x menos propenso al overthinking que Qwopus3.5-9B-v3 y consume un 50% menos de tokens cuando no entra en bucles.
- Servidor de inferencia con llama-server: el ejemplo de uso del autor (`llama-server` con `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-np 1`) esta pensado para servir una unica sesion con KV cache cuantizada, adecuado para prototipos o uso personal.
- Tareas con entrada de imagen: gracias a los proyectores mmproj incluidos se puede hacer captioning o descripcion de imagenes, asumiendo la perdida de precision advertida por el autor al no haberse entrenado esos proyectores con el merge.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve como banco de pruebas para medir tasas de aceptacion MTP en un modelo de 9B con distintas cuantizaciones.

## Benchmarks y rendimiento

El autor publica resultados en su benchmark propio 3L2Mark, no en benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor reportado |
|---|---|
| Posicion en 3L2Mark (variantes Qwen 3.5 9B) | 2.a mejor variante |
| Diferencia con Qwopus3.5-9B-v3 | 3,7 puntos (dentro del margen de error de 4 puntos) |
| Puntuacion sin bucles ni exceso de presupuesto (PentaCoder) | 56,3 |
| Puntuacion sin bucles ni exceso de presupuesto (Qwopus3.5-9B-v3) | 48,9 |
| Tokens medios de respuesta (sin bucles) | 4054 frente a 8120 de Qwopus (50% menos) |
| Tasa de bucles respecto a Qwopus | 2,54x mas bucles, pero 3x menos overthinking |
| Tasa de aceptacion del draft MTP | ~0,6-0,7 |
| Mejor coder de la categoria segun el autor | NVIDIA Nemotron 3.5 Bolt E4B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,9 GB (IQ1_S) hasta ~7,6 GB (Q6_K), mas el bloque MTP (~0,2 GiB adicionales) y la KV cache.
- Cuantizaciones recomendadas para uso general: Q4_K_M (~5,8 GB) o Q5_K_M (~6,7 GB), que caben en GPU de consumo de 8-12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100/H100 solo si se sirven multiples sesiones o contexto muy largo.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli) con soporte de `--spec-type draft-mtp`; el autor no menciona vLLM, TGI ni Ollama para estos ficheros.
- Parametros de inferencia sugeridos por el autor: `--temp 0.6 --top-k 20 --min-p 0.0`, `-fa on`, `-ctk q8_0 -ctv q8_0`, `-fit on -fitc 32768`.
- Latencia y throughput: no disponibles de forma absoluta; el autor indica que PentaCoder usa un 15% menos de tokens que Qwopus de media, lo que se traduce en respuestas mas rapidas, y que el MTP acelera la decodificacion con aceptacion 0,6-0,7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (3L2Mark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCoder-9B-i1-MTP (este) | ~9B | No disponible | 56,3 (sin bucles) | Apache 2.0 | GGUF en HF |
| Qwopus3.5-9B-v3 | ~9B | No disponible | 48,9 (sin bucles) | No disponible | No disponible en la informacion |
| NVIDIA Nemotron 3.5 Bolt E4B | E4B (MoE) | No disponible | Mejor coder de la categoria segun el autor | No disponible | GGUF via unsloth en HF |
| Qwen3.5-9B (base) | ~9B | No disponible | No disponible | No disponible | HF (Qwen/Qwen3.5-9B) |

## Limitaciones y advertencias

- El cabezal MTP fue entrenado sobre Qwen3.5-9B, no sobre PentaCoder-9B; la aceleracion funciona pero no esta optimizada para este merge.
- Los proyectores de vision (mmproj) provienen de Qwen3.5-9B y nunca se entrenaron con los pesos del merge, por lo que las descripciones de imagen pueden ser menos precisas.
- El autor reconoce que existen mejores modelos de codigo en la categoria 8-9B, citando NVIDIA Nemotron 3.5 Bolt E4B como el mas fuerte.
- PentaCoder tiene 2,54x mas bucles que Qwopus3.5-9B-v3, aunque es 3x menos propenso al overthinking; el riesgo de bucles en produccion debe monitorizarse.
- Requiere una build de llama.cpp con soporte de MTP draft (`--spec-type draft-mtp`); no funcionara en versiones antiguas ni en otros runtimes sin ese soporte.
- El dato de parametros totales en safetensors (456 millones) no corresponde al modelo completo y puede inducir a confusion; el modelo base es de ~9B.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y del merge PentaCoder, no detallada en la informacion disponible.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion medidas.
- El benchmark 3L2Mark es propio del autor y no es un estandar de la comunidad; la diferencia de 3,7 puntos con Qwopus esta dentro del margen de error declarado (4 puntos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/PentaCoder-9B-i1-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/PentaCoder-9B-i1-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Chat templates corregidos: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Proyectores de vision: https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Benchmark 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- NVIDIA Nemotron 3.5 Bolt E4B (GGUF): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
