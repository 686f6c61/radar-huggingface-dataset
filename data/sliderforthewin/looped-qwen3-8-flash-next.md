# sliderforthewin/Looped-Qwen3.8-Flash-Next

## Resumen

Looped-Qwen3.8-Flash-Next es un adaptador (adapter) publicado por el usuario `sliderforthewin` sobre el modelo base Qwen/Qwen3.8-Flash-Next (y su variante FP8), que introduce un esquema de transformer con profundidad recurrente ("looped transformer"): las 16 capas centrales (L16..31) se ejecutan dos veces por defecto (T=2) mientras que el preludio L0..15 y la cola L32..47 se mantienen en una sola pasada. El adaptador fusiona dos líneas de trabajo previas —el andamiaje de recurrencia con etiquetas think mediante GSPO RLVR de `@superalesha` y un ajuste continuo "Direct" con protección de lectura— en un único fichero de 268 MB (132 MB en BF16 sobre MLX en Mac).

El objetivo es mejorar el razonamiento en modo think (matemáticas, código, ciencia) reduciendo el número de tokens generados, sin degradar la generación de código en modo directo. Según la model card, con el adaptador fusionado se obtienen mejoras de +23,33 pp en AIME 2025, +12,00 pp en GPQA-Diamond y +22,50 pp en LiveCodeBench v6 respecto al modelo base con T=1, con reducciones de tokens de entre el 31,5 % y el 38,3 %.

El modelo está etiquetado con `mlx`, `vllm`, `apple-silicon`, `cuda`, `moe`, `speculative-decoding` y `dflash`, y se distribuye bajo licencia MIT. El repositorio ocupa 1,1 GB e incluye sidecars pre-plegados para MLX y un plugin de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) sobre un modelo base MoE; las capas L16..31 se repiten T veces (T=2 por defecto) |
| Parametros totales | No disponible (el adaptador pesa 268 MB; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible (se menciona que el modelo base es MoE y que la tabla PLE 3-gram tiene 51,2B parametros) |
| Longitud de contexto | No disponible (los benchmarks se evaluan con ventanas de 24k en modo think y 2k-4k en modo direct) |
| Tipos de cuantizacion | FP8 (variante base FP8), BF16 (sidecars MLX), 3.3-bpw, 4.7-bpw y 8-bit para MLX en Apple Silicon |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Adapter (safetensors, 268 MB) con sidecars MLX pre-plegados; compatible con vLLM y PyTorch |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-Flash-Next, un modelo MoE con una tabla PLE (probablemente "positional language embedding" o similar, 3-gram) de 51,2B parametros. La innovacion principal es la profundidad recurrente: las capas centrales L16..31 se ejecutan dos veces (T=2) mientras que el preludio L0..15 y la cola L32..47 se ejecutan una sola vez, lo que incrementa la capacidad de razonamiento sin aumentar la huella de memoria del modelo base.

El entrenamiento combina dos fuentes: por un lado, el andamiaje de recurrencia con etiquetas think entrenado con GSPO RLVR por `@superalesha` (adaptador `v3`); por otro, un ajuste continuo "Direct" con protección de lectura (`sft_v21_direct`) orientado a preservar la generacion de codigo sin modo think. Ambos se fusionan en un unico adaptador `ckpt_final`. La model card menciona tambien decodificacion especulativa (`dflash`) y soporte para CUDA Graphs en vLLM.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think) con ventanas de hasta 24k tokens en los benchmarks.
- Razonamiento matematico (AIME 2025) y cientifico (GPQA-Diamond).
- Generacion de codigo en modo directo (sin think) y en modo think (LiveCodeBench v6, HumanEval+).
- Modo dual: think (recurrencia activada) y direct (generacion directa sin cadena de razonamiento).
- Profundidad recurrente configurable (T=1, T=2, T=3) para ajustar calidad frente a coste de tokens.
- Compatible con vLLM (plugin) y con MLX en Apple Silicon; soporte CUDA y Apple Silicon.
- Decodificacion especulativa (dflash) para acelerar la inferencia.
- No se mencionan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico competitivo: con T=2 y modo think a 24k tokens, el adaptador alcanza 86,67 % en AIME 2025 frente al 63,33 % del modelo base, siendo adecuado para tutoria o generacion de soluciones paso a paso.
- Evaluacion cientifica automatizada: en GPQA-Diamond obtiene 92,00 % con T=2, util para pipelines de respuesta a preguntas de nivel posgrado con verificacion posterior.
- Generacion de codigo en produccion (modo direct): con HumanEval+ Direct alcanza 93,90 % (154/164) y reduce un 11,3 % los tokens frente a la variante RLVR, por lo que es apto para autocompletado o generacion de funciones en IDE y CI/CD.
- Programacion competitiva y algoritmica: LiveCodeBench v6 al 80,00 % con T=2 y un 38,3 % menos de tokens, adecuado para asistentes de resolucion de problemas de algoritmos.
- Despliegue local en Apple Silicon: el instalador detecta la RAM del Mac (64-191 GB) y selecciona cuantizacion 3.3-bpw, 4.7-bpw u 8-bit, con la tabla PLE de 32 GB mapeada desde SSD, lo que permite chat local y API OpenAI en un Mac de 64 GB o mas.
- Servicio de inferencia de alto rendimiento en GPU: con vLLM 0.34.0 sobre 1x H200 se alcanzan 556,6 tok/s en modo batch, util para servir cargas concurrentes de razonamiento y codigo.
- Ajuste fino de codigo sin modo think: el especialista incluido `sft_v21_direct/ckpt_0024.safetensors` alcanza 61,54 % en LCB Medium Direct52, pensado para tareas donde no se quiere activar la cadena de razonamiento.

## Benchmarks y rendimiento

Resultados de la model card (temperatura 0.0, greedy):

| Benchmark | Stock T=1 | SFT `sft_v21_direct` T=3 | RLVR `v3` T=2 | Merged `ckpt_final` T=2 | Delta tokens vs T=1 |
|---|---:|---:|---:|---:|---:|
| AIME 2025 (n=30, think @ 24k) | 63,33 % | — | 80,00 % | 86,67 % | -31,5 % |
| GPQA-Diamond (n=50, think @ 24k) | 80,00 % | 86,67 %* | 90,00 % | 92,00 % | -36,0 % |
| LiveCodeBench v6 (n=40, think @ 24k) | 57,50 % | — | 80,0-82,5 % | 80,00 % | -38,3 % |
| HumanEval+ Direct (n=164, @ 2k) | 95,12 % | — | 91,46 % | 93,90 % | -11,3 % |
| LCB Medium Direct52 (n=52, @ 4k) | 55,77 % | 61,54 % | 51,92 % | 55,77 % (T=3) | -67,4 % |
| Pooled think (120 problemas) | 68,33 % | — | 84,17-85,00 % | 86,67 % | -35,8 % |
| Pooled total (336 problemas) | 79,46 % | — | 82,74-83,04 % | 85,12 % (T=2) / 85,42 % (T=3/2) | — |

\* Evaluado sobre el subconjunto de 30 items `xhigh @ 20.480` (Stock T=1 = 90,0 %).

Rendimiento de inferencia: 556,6 tok/s en batch con vLLM 0.34.0 sobre 1x NVIDIA H200 con Qwen3.8-Flash-Next-FP8, tabla PLE de 51,2B en RAM de host y CUDA Graphs; 470,6 tok/s con Cutlass FP8 en vLLM 0.34.0.

## Requisitos de hardware

- Apple Silicon: 64 GB o mas de memoria unificada; el instalador selecciona 3.3-bpw (~54 GB de RAM) para 64-95 GB, 4.7-bpw (~75 GB) para 96-191 GB y 8-bit (~138 GB) para 192 GB o mas. La tabla PLE de 32 GB se mapea desde SSD, por lo que no consume RAM.
- NVIDIA: 1x H200 (556,6 tok/s en batch) o configuracion de 2 GPUs; requiere vLLM 0.34.0 con wheel cu130.
- Cuantizacion FP8 disponible en la variante base Qwen3.8-Flash-Next-FP8.
- Opciones de despliegue: vLLM (plugin), MLX en Apple Silicon, PyTorch engine incluido en el repositorio `jasontitus/loopedqwen-next`.
- No se dispone de datos de VRAM exacta para consumer GPU ni de latencia en RTX 4090; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next (este) | No disponible (adaptador 268 MB sobre base MoE) | No disponible (benchmarks a 24k) | AIME 86,67 %, GPQA 92,00 %, LCB v6 80,00 % (T=2) | MIT | Hugging Face, GitHub |
| Qwen/Qwen3.8-Flash-Next (base, T=1) | No disponible | No disponible | AIME 63,33 %, GPQA 80,00 %, LCB v6 57,50 % | No disponible | Hugging Face |
| alesha-pro/Looped-Qwen3.8-Flash-Next (v3) | No disponible | No disponible | AIME 80,00 %, GPQA 90,00 %, LCB v6 80,0-82,5 % | MIT | Hugging Face |

## Limitaciones y advertencias

- El adaptador depende del modelo base Qwen/Qwen3.8-Flash-Next (y de su variante FP8); sin el modelo base no es utilizable.
- Los benchmarks publicados son de conjuntos pequenos (n=30 a n=164) y en modo greedy a temperatura 0.0, por lo que la varianza estadistica es relevante (la propia model card reporta p-valores de 0,012 a 0,031).
- El modo directo del adaptador fusionado (HumanEval+ 93,90 %) queda por debajo del modelo base (95,12 %), aunque recupera frente al adaptador RLVR (91,46 %).
- La profundidad recurrente T=2 o T=3 aumenta el coste computacional por token; el beneficio en tokens totales no implica menor latencia por token.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 75 likes en el momento de la consulta; es un proyecto reciente (creado el 2 de diciembre de 2026).
- La licencia MIT del adaptador no necesariamente cubre los terminos del modelo base; conviene verificar la licencia de Qwen3.8-Flash-Next antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Repositorio de codigo, plugin vLLM, engine PyTorch y helper MLX: https://github.com/jasontitus/loopedqwen-next
- Adaptador RLVR previo: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Repositorio Strata: https://github.com/alesha-pro/Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Referencia arXiv citada en tags: arxiv:2610.02185
