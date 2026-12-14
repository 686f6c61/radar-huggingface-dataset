# oneiron-dev/Ouro-2.6B-LoopMax-Fast

## Resumen

Ouro-2.6B-LoopMax-Fast es un runtime de inferencia en Triton y CUDA Graphs estáticas, publicado por oneiron-dev, diseñado específicamente para ejecutar en una única GPU RTX 4090 el modelo ByteDance/Ouro-2.6B combinado con el drafter LoopMax de Haiquan Lu, Zigeng Chen y Xinchao Wang. No contiene pesos: el CLI descarga en tiempo de ejecución los repositorios upstream ByteDance/Ouro-2.6B y haiquanlu/Ouro-2.6B-LoopMax, ambos con licencia Apache-2.0, y construye en memoria de GPU el nivel de cuantización seleccionado.

El modelo base Ouro-2.6B es un transformer con bucles (looped transformer) de 48 capas físicas que se aplican de forma recurrente en 4 pasadas, lo que da lugar a una profundidad efectiva mucho mayor que la física. LoopMax añade un drafter de backbone compartido que propone bloques de 16 tokens y los extiende en función del acuerdo en la primera pasada superficial, antes de verificar las cuatro pasadas recurrentes de forma conjunta. El problema que resuelve este runtime es la pérdida de paridad bit a bit que introducen los kernels cuBLAS estándar al variar el orden de reducción en coma flotante entre la decodificación autorregresiva (M=1) y la verificación de bloques (M=16..128).

La relevancia actual del proyecto radica en que demuestra decodificación especulativa con paridad exacta token a token sobre hardware de consumo: en el tier w4a16_sym_g64head alcanza 910,07 tok/s de decodificación con 4,89 GiB de VRAM pico, lo que supone 21,79 veces la velocidad de decodificación del modelo autorregresivo en BF16 (41,76 tok/s) sobre la misma GPU, con 48 de 48 prompts verificados bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (48 capas físicas, 4 pasadas recurrentes) con drafter especulativo LoopMax de backbone compartido |
| Parametros totales | 2,6 mil millones (modelo base Ouro-2.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, W4A16 simétrico G128 con cabeza G64, W4A16 con drafter FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos descargados en runtime desde los repos upstream; el runtime construye el tier cuantizado en memoria de GPU (no distribuye safetensors ni GGUF propios) |

## Arquitectura y entrenamiento

El modelo base Ouro-2.6B emplea una arquitectura de transformer con bucles: 48 capas físicas que se recorren en 4 pasadas recurrentes, de modo que la profundidad efectiva de cálculo es de 192 aplicaciones de capa sobre un mismo conjunto de pesos. LoopMax, el drafter, utiliza un backbone compartido con atención especulativa que genera bloques de 16 tokens, extiende bloques consecutivos cuando detecta acuerdo en la primera pasada superficial y finalmente verifica las cuatro pasadas recurrentes en una sola operación. Este esquema aprovecha la estructura recurrente del modelo para amortizar la verificación.

El runtime de oneiron-dev no entrena ni afina pesos: es un motor de ejecución. Su innovación técnica es la invariancia de fila (row invariance) en coma flotante, que garantiza que cada proyección lineal, kernel de atención y cabeza LM con argmax fusionado produzca resultados idénticos bit a bit independientemente del tamaño de lote M. Para ello usa GEMM Triton con plan fijo (BLOCK_N, SPLIT_K) ajustado a sm_89 de Ada, desempaquetado INT4 mediante truco de bits BF16 0x4300, pipeline de tres etapas con acumulador único, atención tileada Split-KV8 y una cabeza LM con argmax fusionado invariante de fila. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto autorregresiva con decodificación greedy determinista.
- Razonamiento matemático y resolución de problemas de múltiples pasos (evaluado sobre GSM8K).
- Razonamiento de sentido común y preguntas de opción múltiple (evaluado sobre ARC-Challenge).
- Decodificación especulativa con verificación exacta de bloques de hasta 16 tokens.
- Ejecución con paridad bit a bit entre decodificación autorregresiva y verificación especulativa en los cuatro tiers de precisión.
- Soporte de cuantización INT4 (W4A16) y FP8 sobre GPU de consumo Ada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de bajo coste en una RTX 4090: el tier w4a16_sym_g64head ocupa 4,89 GiB de VRAM pico, lo que permite ejecutar el modelo junto con otras cargas en una GPU de consumo de 24 GB y obtener 910 tok/s de decodificación.
- Evaluación reproducible de modelos con decodificación greedy: la invariancia de fila garantiza que la salida especulativa coincida bit a bit con la autorregresiva, lo que resulta adecuado para pipelines de evaluación que exigen resultados deterministas.
- Investigación en decodificación especulativa: el runtime sirve como banco de pruebas para medir el factor de aceleración (tau medio entre 11,8 y 13,4 según tier) y la tasa de aceptación del drafter sobre prompts retenidos.
- Servicio de generación de texto interactivo con latencia baja: con 809,93 tok/s extremo a extremo en el tier más rápido, es viable para aplicaciones de chat o autocompletado donde el tiempo hasta el primer token y el throughput importan.
- Razonamiento matemático en producción: el modelo resuelve problemas GSM8K (21 de 32 en el tier W4A16) y puede integrarse en pipelines de verificación de respuestas aritméticas con contexto de generación de hasta 384 tokens.
- Clasificación y respuesta a preguntas de opción múltiple: con 11 de 16 aciertos en ARC-Challenge en el tier W4A16, es aplicable a tareas de selección de respuesta sobre un conjunto cerrado de opciones.
- Prototipado en hardware de consumo sin clúster: al no requerir A100 ni H100, permite a desarrolladores individuales experimentar con arquitecturas de transformer con bucles y decodificación especulativa en su propia estación de trabajo.

## Benchmarks y rendimiento

Resultados de la ejecución `LP-103b-ouro26b-loopmax-v3-release` sobre una RTX 4090 (PyTorch 2.14.1+cu130), 48 prompts retenidos (32 de GSM8K test y 16 de ARC-Challenge test), hasta 384 tokens generados, batch size 1, decodificación greedy.

| Tier | Metodo | Decode tok/s | E2E tok/s | vs AR del tier | Ratio decode vs BF16 AR | Mean tau | Exacto vs AR del tier | Precision retenida (GSM8K / ARC) | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---|---:|
| w4a16_sym_g64head (k=15) | LoopMax | 910,07 | 809,93 | 8,1071x | 21,7945x | 12,451 | 48/48 | 32/48 (21/32 / 11/16) | 4,89 GiB |
| w4a16_sym_g64head_fp8draft (k=14) | LoopMax | 897,92 | 800,87 | 8,0157x | 21,5037x | 13,356 | 48/48 | 32/48 (0,6667) | 5,27 GiB |
| fp8 (k=15) | LoopMax | 571,69 | 482,16 | 8,0177x | 13,6910x | 11,814 | 48/48 | 31/48 (18/32 / 13/16) | 6,44 GiB |
| bf16 (k=14) | LoopMax | 343,99 | 299,88 | 8,2379x | 8,2379x (referencia) | 12,502 | 48/48 | 31/48 (18/32 / 13/16) | 9,52 GiB |

Referencias autorregresivas del mismo runtime: W4A16 AR 112,26 tok/s, FP8 AR 71,30 tok/s, BF16 AR 41,76 tok/s. La velocidad de decodificación se calcula dividiendo los tokens generados tras el prefill por el tiempo de decodificación; la E2E divide todos los tokens generados por el tiempo total incluyendo prefill. Todas las variantes LoopMax coincidieron con su propia decodificación autorregresiva en 48 de 48 prompts bit a bit (`all_row_invariant_bit_exact = true`, `all_greedy_exact = true`).

## Requisitos de hardware

- VRAM estimada para inferencia: 4,89 GiB (W4A16), 5,27 GiB (W4A16 con drafter FP8), 6,44 GiB (FP8), 9,52 GiB (BF16).
- GPU objetivo: una única NVIDIA RTX 4090 (Ada, sm_89), sobre la que se han medido todos los resultados.
- Cabe en GPU de consumo: sí, en RTX 4090; no se han publicado mediciones para otras GPU de consumo.
- Opciones de despliegue: runtime propio en Triton con CUDA Graphs estáticas; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: hasta 910,07 tok/s de decodificación y 809,93 tok/s extremo a extremo en el tier W4A16.
- Latencia de kernels: proyecciones INT4-G128 simétricas a 718,3 GB/s (8,28 us), cabeza LM INT4-G64 asimétrica a 728,2 GB/s (8,91 us), MLP SwiGLU fusionado a 769,4 GB/s (15,46 us), atención Split-KV8 a 4,13 us con M=1 y 4,90 us con M=16.
- Requiere PyTorch 2.14.1+cu130 y compilación de kernels Triton para sm_89.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-LoopMax-Fast (este) | 2,6 mil millones | No disponible | Runtime de decodificación especulativa con paridad exacta para RTX 4090 | Apache-2.0 | Hugging Face (runtime, sin pesos) |
| ByteDance/Ouro-2.6B | 2,6 mil millones | No disponible | Transformer con bucles, modelo base | Apache-2.0 | Hugging Face |
| haiquanlu/Ouro-2.6B-LoopMax | 2,6 mil millones | No disponible | Modelo base con drafter LoopMax | Apache-2.0 | Hugging Face |
| Modelos comparables de otro tipo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas de la misma categoría (runtimes de decodificación especulativa para GPU de consumo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la disponibilidad y de las revisiones concretas de ByteDance/Ouro-2.6B (`1ed04250da1a9936042725d302e81c8fa2ab5abd`) y haiquanlu/Ouro-2.6B-LoopMax (`26fcffa395752ac4e9906e7e83a3691644a278a5`) en el Hub.
- Los resultados están medidos exclusivamente en una RTX 4090 con PyTorch 2.14.1+cu130; el rendimiento en otras GPU no está documentado.
- La evaluación se limita a 48 prompts de GSM8K y ARC-Challenge con hasta 384 tokens generados y decodificación greedy; no cubre muestreo, conversación multi-turno ni contextos largos.
- La precisión retenida es modesta (32/48 en el mejor tier, 31/48 en FP8 y BF16), lo que refleja las capacidades del modelo base de 2,6 mil millones de parámetros y no debe extrapolarse a tareas de razonamiento complejo.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de idioma en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de los repositorios upstream en el momento de la descarga.
- El runtime está atado a la arquitectura Ada (sm_89) y a kernels Triton con planes fijos; cambios de GPU o de versión de CUDA pueden invalidar la invariancia de fila.
- Las etiquetas del repositorio incluyen referencias a `arxiv:2612.11533` y a `triton`, `fp8`, `w4a16` y `cuda-graphs`, pero no se proporciona documentación adicional sobre el entrenamiento del modelo base.

## Enlaces

- Repositorio del runtime: https://huggingface.co/oneiron-dev/Ouro-2.6B-LoopMax-Fast
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Modelo con drafter LoopMax: https://huggingface.co/haiquanlu/Ouro-2.6B-LoopMax
- Repositorio LoopMax: https://github.com/haiquanlu/LoopMax
- Paper LoopMax: https://arxiv.org/abs/2612.11533
