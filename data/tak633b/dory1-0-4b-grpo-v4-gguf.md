# tak633b/dory1.0-4b-grpo-v4-gguf

## Resumen

Dory 1.0-4B GRPO v4 (GGUF) es una cuantizacion en formato GGUF de `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, un modelo de 4B parametros basado en un looped transformer (nGPT con bucles) desarrollado por NVIDIA. La version publicada por el usuario tak633b incorpora un ajuste fino propio orientado a agentes locales, con RLVR/GRPO verificado por ejecucion, y se distribuye en cuantizaciones Q4_K_M de 2,43 GB.

El modelo resuelve el problema de ejecutar agentes de codigo y tareas de memoria de contexto largo en hardware modesto (Apple Silicon, GPU consumer o incluso CPU AVX2). Destaca por su gestion de memoria externa en la capa 0, compactacion de contexto con salida JSON valida, consolidacion de sesiones de memoria y soporte de modo "think" conmutable mediante `enable_thinking`. Su relevancia reciente viene de que, segun los benchmarks del autor, iguala a modelos locales de 22 GB en su benchmark de agente de 61 puntos a una fraccion del tamano.

El modelo soporta japones e ingles, esta orientado a generacion de texto conversacional y agente, y se distribuye bajo la licencia `nvidia-open-model-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (nGPT con bucles) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; la configuracion de ejemplo usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (variantes v4 y v4.1); el modelo base existe en BF16 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | GGUF (con archivo auxiliar `dory_gate.bin` para Adaptive-k) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Nemotron Labs Dory1.0-4B-BF16, un looped transformer basado en nGPT que recicla bloques mediante bucles internos y permite control dinamico del numero de iteraciones (Adaptive-k) mediante una puerta semantica evaluada por token (`dory_gate.bin`). Sobre esa base, el autor aplico una fase de SFT de 450 pasos orientada a "Memory-Mastery" seguida de 120 pasos de GRPO de codigo Python verificado por ejecucion (480 rollouts en vivo). La version v4.1 anade refuerzo dirigido a tareas de correccion de bugs con doble verificacion (el codigo con bug debe fallar y el corregido debe pasar), ademas de matematicas y logica con pensamiento conciso.

La condicion de recompensa incluye una penalizacion explicita de `-0.5` contra caracteres CJK no presentes en CP932, con el objetivo de eliminar fugas de caracteres chinos en salidas japonesas. El modo think se activa o desactiva con `enable_thinking` y se ha entrenado para permanecer estable bajo prompts de sistema largos de agente de codigo. El autor reporta decodificacion especulativa por ngramas (`--spec-type ngram-simple`) y soporte de Flash Attention en la configuracion de `llama-server`.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo think conmutable (`enable_thinking: true/false`) para tareas dificiles de matematica, esquema estricto y depuracion.
- Generacion y correccion de codigo Python, con verificacion por ejecucion heredada del entrenamiento RLVR.
- agentes locales multi-paso sobre cuatro pilares: codigo, memoria externa en capa 0, compactacion de contexto y consolidacion de sesiones de memoria.
- Citacion y recuperacion fiel de terminos de `[MEMORY_CONTEXT]` sin alucinacion segun el benchmark del autor.
- Emision de arrays JSON `KEEP / EXCERPT / DROP` para compactacion de registros de herramientas.
- Consolidacion de memoria con salida `<sleep_memory>` para IPs, puertos, rutas, propietarios y plazos.
- Salida estricta de esquema de negocio en japones (benchmark propio: 4/4).
- No se mencionan capacidades de vision, audio ni tool calling nativo aparte de las descritas.

## Casos de uso

- Agente de codigo local en portatiles Apple Silicon: el modelo puede ejecutar tareas de correccion y generacion de codigo Python en un Mac con Metal, con 2,43 GB de pesos Q4_K_M y 70,2 tok/s reportados, sin depender de nube.
- Atencion al cliente en japones: su entrenamiento entrenado contra fugas CJK y el esquema estricto de negocio (4/4 en el benchmark del autor) lo hacen adecuado para respuestas con formato controlado en japones sobre hardware modesto.
- Gestion de memoria de agentes: la capa 0 con citacion de `[MEMORY_CONTEXT]` (24/24 en benchmark) permite recuperar informacion previamente almacenada sin inventar terminos ni lecturas.
- Compactacion de contexto en pipelines de herramientas: la salida JSON `KEEP / EXCERPT / DROP` (4/4) permite comprimir logs ruidosos de tools antes de continuar una sesion agente.
- Consolidacion de sesiones nocturnas: la salida `<sleep_memory>` (8/8) permite destilar datos operativos relevantes y descartar conversacion trivial en agentes persistentes.
- Correccion automatica de bugs en CI local: v4.1 reporta 3/5 en bug-fixing con verificacion estricta; puede integrarse en un paso previo a la revision humana en entornos donde no se quiera enviar codigo a la nube.
- Despliegue en Windows sin GPU dedicada: la ejecucion via Vulkan o CPU AVX2 con `llama.cpp-dory` o el runner precompilado permite uso en equipos modestos.
- Tareas de matematica y logica concisa con think=ON para escenarios donde el presupuesto de computo por consulta sea reducido.

## Benchmarks y rendimiento

Resultados tal como los publica el autor (no verificados de forma independiente):

| Modelo | Tamano | Total (/61) | Coding (/25) | Layer 0 (/24) | Drexpactor (/4) | PHOTON Sleep (/8) | Velocidad (Metal) | Fugas CJK |
|---|---|---|---|---|---|---|---|---|
| Dory 1.0-4B v4.1 | 2,43 GB | 55 (90,2 %) | 19 | 24 | 4 | 8 | 70,2 t/s | 0 |
| Dory 1.0-4B v4 | 2,43 GB | 55 (90,2 %) | 19 | 24 | 4 | 8 | 68,1 t/s | 0 |
| Qwen3.6-35B-A3B (MLX 5-bit) | 22,0 GB | 55 (90,2 %) | — | — | — | — | — | 0 |
| Gemma 4 26B-A4B (MLX 4-bit) | 15,0 GB | 52 (85,2 %) | — | — | — | — | — | 0 |
| Dory 1.0-4B v3-Hybrid | 2,43 GB | 49 (80,3 %) | 19 | 22 | 0 | 8 | — | 0 |
| Qwen3.5-9B (MLX 4-bit) | 5,5 GB | 48 (78,7 %) | — | — | — | — | — | 0 |

| Modelo | Tamano / tier | Total (/30) | Coding (/10) | Math (/6) | Bug-Fix (/5) | Long-Ctx (/5) | JA Schema (/4) |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | Nube | 27 (90,0 %) | 8 | 6 | 5 | 5 | 3 |
| gpt-6-luna | Nube | 26 (86,7 %) | 8 | 6 | 4 | 5 | 3 |
| Gemma 4 26B-A4B | 15,0 GB local | 24 (80,0 %) | 6 | 5 | 5 | 5 | 3 |
| Qwen3.6-35B-A3B | 22,0 GB local | 21 (70,0 %) | 5 | 3 | 5 | 5 | 3 |
| Qwen3.5-9B | 5,5 GB local | 17 (56,7 %) | 3 | 4 | 3 | 5 | 2 |
| Dory 1.0-4B v4.1 (Think=ON) | 2,43 GB local | 16 (53,3 %) | 2 | 2 | 3 | 5 | 4 |
| Dory 1.0-4B v4.1 (Think=OFF) | 2,43 GB local | 15 (50,0 %) | 2 | 2 | 2 | 5 | 4 |
| Dory 1.0-4B v4 (Think=ON) | 2,43 GB local | 15 (50,0 %) | 5 | 1 | 1 | 4 | 4 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,5-3 GB con Q4_K_M; el archivo pesa 2,43 GB y el repo completo 4,9 GB (incluye ambas variantes y el archivo `dory_gate.bin`).
- GPU recomendadas: Apple Silicon con Metal, NVIDIA CUDA (Windows), Vulkan (Windows generico) y CPU con AVX2. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, con margen amplio; incluso en CPU AVX2 con el runner precompilado.
- Opciones de despliegue: `llama.cpp-dory` (binario especifico con soporte de Adaptive-k), `llama-server` con Flash Attention (`-fa on`) y decodificacion especulativa por ngramas, y el runner precompilado `tak633b/dory-runner` con releases para macOS Metal, Windows CUDA, Vulkan y CPU AVX2.
- Velocidad reportada: 70,2 tok/s en Apple Silicon Metal y 68,1 tok/s en la variante v4. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bench autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 1.0-4B v4.1 | 4B | no disponible (ejemplo: 4096) | 55/61 agente; 16/30 hard bench | nvidia-open-model-license | GGUF en HF, runner propio |
| Qwen3.5-9B | 9B | no disponible | 48/61 agente; 17/30 hard bench | no disponible | MLX 4-bit |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | 55/61 agente; 21/30 hard bench | no disponible | MLX 5-bit |
| Gemma 4 26B-A4B | 26B totales (MoE) | no disponible | 52/61 agente; 24/30 hard bench | no disponible | MLX 4-bit |

## Limitaciones y advertencias

- Solo soporta japones e ingles; no se documenta cobertura de castellano ni de otros idiomas.
- El modelo puede alucinar en tareas de codigo o matematica: el propio autor reporta 2/10 en codigo duro y 2/6 en matematicas en su hard bench, muy por debajo de modelos mayores o en nube.
- Las metricas provienen del benchmark propio del autor y no han sido verificadas externamente.
- La decodificacion especulativa, Flash Attention y Adaptive-k requieren un binario modificado (`llama.cpp-dory`) y, en el caso de Adaptive-k, el archivo `dory_gate.bin`; no funcionan con el llama.cpp estandar sin esas piezas.
- El modelo base se distribuye bajo `nvidia-open-model-license` y el derivado conserva licencia `other` (nvidia-open-model-license); conviene revisar las condiciones de uso comercial antes de produccion.
- El recuento de parametros es el indicado por el nombre del modelo base y no ha sido verificado; no se debe inferir tamano o VRAM a partir de el.
- La longitud de contexto real no esta publicada; la configuracion de ejemplo asume 4096 tokens.
- El modelo es un ajuste comunitario de terceros, no un lanzamiento oficial del modelo base, y puede arrastrar sesgos tanto de la base como del dataset de ajuste fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tak633b/dory1.0-4b-grpo-v4-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Runner precompilado: https://github.com/tak633b/dory-runner/releases/latest
