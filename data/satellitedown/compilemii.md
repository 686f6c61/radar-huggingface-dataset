# satellitedown/CompileMii

## Resumen

CompileMii es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador independiente satellitedown (bajo la organización satellitedown en Hugging Face) para una tarea muy concreta: traducir código C a ensamblador x86-64 en sintaxis AT&T, compilando una función cada vez. No es un modelo de propósito general, sino un compilador neuronal especializado que se integra en un motor de inferencia propio escrito en C, cuantizado a enteros, sin dependencia de libc y capaz de auto-compilarse hasta un punto fijo bit a bit idéntico.

El modelo tiene 94.394.112 parámetros (configuración denominada M), una arquitectura transformer de 12 capas, 12 cabezas de atención, anchura 768 y FFN de 3072, con vocabulario BPE propio de 4.096 tokens y ventana de contexto de 4.096 tokens. Se entrenó exclusivamente sobre la salida de `clang -O0`, lo que lo convierte en un artefacto de investigación sobre bootstrapping de compiladores y compilación neuronal reproducible, más que en una herramienta de uso general.

Su relevancia actual reside en la demostración de un ciclo completo de auto-hospedaje: el modelo genera el código C de su propio motor de inferencia, ese código se compila en un contenedor sin compilador y el binario resultante vuelve a generar exactamente el mismo código, alcanzando un punto fijo verificado mediante Diverse Double-Compile. Es un caso poco habitual de modelo pequeño, cuantizado a int8 sin degradación medible, con métricas de exactitud byte a byte publicadas sobre funciones C reales no vistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (12 capas, 12 cabezas, DH=64, D=768, F=3072) |
| Parámetros totales | 94.394.112 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | int8 por fila (pesos simétricos), activaciones int16 estáticas calibradas, acumuladores int64 (R=13); checkpoint float32 también disponible |
| Idiomas soportados | code (C y ensamblador x86-64 AT&T; sin soporte de lenguaje natural declarado) |
| Licencia | MIT |
| Formato de pesos | `selfcc.scw` (formato cuantizado propio, 133,5 MiB), `compilemii-M.pt` (PyTorch float32, 360,1 MiB), `tokenizer.json` (BPE Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clásico con normalización RMSNorm, activación ReLU, embeddings de token y de posición aprendidos y matriz de salida no atada (`tok_emb` y `lm` independientes). El vocabulario de 4.096 tokens es un BPE entrenado específicamente para esta tarea, con dígitos individuales, y el contexto máximo es de 4.096 tokens. La inicialización fue gaussiana aleatoria con `Normal(0, 0.02)` y no se partió de ningún checkpoint preentrenado: el entrenamiento es 100% from scratch.

El corpus de entrenamiento consiste únicamente en pares de función C canónica y su salida de `clang -O0` en ensamblador x86-64 AT&T, normalizada (etiquetas renumeradas secuencialmente, tamaños de frame diferidos a `.set .Lframe, N` al final de la función). El autor declara un proceso estricto de descontaminación: cero ventanas de 32 tokens compartidas entre el corpus de entrenamiento y `engine.c` o los programas de demostración no vistos (`collatz.c`, `fib.c`, `primes.c`, `gcd.c`). No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO; en un modelo de esta naturaleza y tamaño es plausible que el ajuste sea puramente supervisado, pero no se confirma.

La innovación técnica destacable no está en la arquitectura sino en el pipeline de cuantización y auto-hospedaje: la cuantización int8 por fila con activaciones int16 y acumuladores int64 (R=13, tabla LUT con T=0.7) logra 0,0 puntos de degradación frente al modelo float en 500 prompts retenidos (44,4% de coincidencia exacta greedy en ambos casos). El motor de inferencia (`engine.c`) se compila a sí mismo en cuatro etapas hasta un punto fijo con SHA-256 idéntico, verificado mediante Diverse Double-Compile con semillas `gcc 16.2.1 -O0` y `clang 23.1.3 -O0`.

## Capacidades

- Traducción de C a ensamblador x86-64 AT&T: genera ensamblador normalizado para una función C canónica por muestra, incluyendo declaraciones `extern`, prototipos de funciones llamadas y definiciones de variables globales.
- Generación de código de sistema de bajo nivel: el modelo ha producido código C para su propio motor de inferencia entero, incluyendo funciones como `load_model` y `generate`.
- Compilación de programas completos sin libc: los binarios generados son ELF estáticos que enlazan contra una base de runtime escrita a mano de 69 líneas (`start.s` + `syscalls.s`).
- Razonamiento procedimental acotado: resuelve tareas algorítmicas cerradas (Collatz, Fibonacci iterativo, criba de Eratóstenes, GCD euclídeo) cuando se le presenta el C correspondiente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el flujo de compilación por chunks con reintentos lo orquesta el runtime `selfcc`, no el modelo.
- Capacidades multilingües: limitadas al dominio de código C y ensamblador; no se declara soporte de lenguaje natural.
- Capacidad especial: modo de compilación determinista con decodificación greedy, pensado para reproducibilidad byte a byte.

## Casos de uso

- Investigación en bootstrapping de compiladores: usar el modelo como generador del código fuente de su propio motor de inferencia y verificar el punto fijo con Diverse Double-Compile, reproduciendo el experimento del autor en un contenedor sin compilador.
- Enseñanza de compiladores y traducción de bajo nivel: generar ensamblador x86-64 a partir de funciones C sencillas para comparar con la salida de `clang -O0` y estudiar las diferencias de convención de llamada, frames y etiquetas.
- Auditoría de reproducibilidad de binarios: emplear el pipeline cuantizado int8 para producir binarios ELF deterministas y verificar hashes SHA-256 entre ejecuciones, útil en cadenas de suministro que exigen builds reproducibles.
- Compilación en entornos restringidos sin toolchain: desplegar el motor `selfcc` en sistemas embebidos o contenedores mínimos sin gcc/clang, donde el modelo genera el C del runtime y el propio motor lo compila a binario estático sin libc.
- Generación de código para pruebas de seguridad: producir variantes de funciones C y su ensamblador para fuzzing diferencial de compiladores o validación de ensambladores, aprovechando la tasa de ensamblado válido del 94,0% en `exebench_valid`.
- Prototipado de compiladores neuronales: utilizar el modelo como baseline de 94M parámetros para experimentos de compilación neuronal, midiendo exactitud byte a byte y tasa de ensamblado sobre funciones C reales retenidas.
- Docencia de cuantización de modelos: estudiar el esquema int8/int16/int64 con R=13 y la degradación nula medida, como caso práctico de cuantización post-entrenamiento en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con el motor entero cuantizado (`selfcc.scw`, R=13):

| Benchmark | Muestras | Coincidencia exacta greedy | Tasa de ensamblado | Pass@1 | Pass@8 |
|---|---:|---:|---:|---:|---:|
| `exebench_valid` (C real retenido) | 200 | 79,0% | 94,0% | — | — |
| `safe_eval` (C aleatorio, 4 casos golden) | 200 | 9,5% | 61,0% | 35,0% | 40,0% |
| `synth_heldout` (puerta `evalint`) | 500 | 44,4% int / 44,4% float (0,0 pt de diferencia) | — | — | — |

Resultados del bootstrap sin compilador (contenedor Arch Linux `--require-nocc`, GNU Binutils 2.47):

| Etapa | Semilla | SHA-256 de `engine.s` | SHA-256 de `engine` ELF | Intentos | Minutos |
|---|---|---|---:|---:|---:|
| `stage1` | `gcc 16.2.1 -O0` | `3e6f96568830` | `c726510442dc` | 280 | 4,80 |
| `stage1-ddc` | `clang 23.1.3 -O0` | `3e6f96568830` | `c726510442dc` | 295 | 8,00 |
| `stage2` | `stage1/engine` | `3e6f96568830` | `c726510442dc` | 288 | 13,60 |
| `stage3` | `stage2/engine` | `3e6f96568830` | `c726510442dc` | 294 | 13,40 |

Punto fijo declarado: `FIXPOINT stage2 == stage3 c726510442dc1020f094cd523fa93f99674d98eadcfc822189aa47d5285f8a4b`. Aceptación por chunks de `engine.c`: 34/36 en el intento greedy 0 (29/36 byte-exactos frente a `clang -O0`), `load_model` en el intento 1 y `generate` en el intento 8.

Programas no vistos compilados por `stage3/engine` en el intento greedy 0:

| Programa | Descripción | Tamaño ELF estático | Salida impresa |
|---|---|---:|---|
| `collatz.c` | Número de pasos de Collatz para n = 27 | 9.088 B | 111 |
| `fib.c` | `fib(40)` iterativo | 9.112 B | 102334155 |
| `primes.c` | Criba de Eratóstenes (≤ 1000, array global BSS) | 9.192 B | 168 |
| `gcd.c` | Suma de GCD euclídeo sobre 1..64 × 1..64 | 9.120 B | 11576 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float32 ocupa 360,1 MiB y el cuantizado int8 133,5 MiB; la inferencia entera puede ejecutarse en CPU sin GPU, ya que el motor `engine` es un binario x86-64 estático.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU ni soporte CUDA para el motor entero. El checkpoint `.pt` puede cargarse en PyTorch con cualquier GPU con al menos 1 GB de VRAM.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU con 1-2 GB de VRAM es suficiente para el checkpoint float32, y el motor entero funciona en CPU.
- Opciones de despliegue: motor propio `selfcc` (binario x86-64 estático sin libc), PyTorch para el checkpoint float32 (`selfcc export` y `selfcc evalint`), y el ecosistema Hugging Face `tokenizers` para el tokenizador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor solo reporta tiempos de bootstrap (4,80 a 13,60 minutos por etapa) y número de intentos, no latencia de inferencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CompileMii | 94,4M | 4.096 | C a x86-64 AT&T | MIT | Hugging Face |
| Modelos de compilación neuronal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |
| LLM de código de propósito general (p. ej., CodeLlama, DeepSeek-Coder) | 1.000M+ | 16.000+ | Generación de código multilingüe | licencias variables | Hugging Face |

No se dispone en la información proporcionada de modelos directamente comparables en la tarea específica de compilación neuronal C a ensamblador x86-64 con bootstrap verificable. La comparación con LLM de código de propósito general no es homogénea: CompileMii es entre uno y dos órdenes de magnitud menor y está especializado en una única transformación, mientras que aquellos cubren generación de código general con contextos mayores y no ofrecen garantías de reproducibilidad byte a byte.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo traduce C canónico a ensamblador x86-64 AT&T con la normalización concreta del autor; no genera código en otros lenguajes ni otras arquitecturas.
- Sin capacidades de lenguaje natural: el vocabulario y el corpus son de código; no debe esperarse diálogo, explicaciones ni razonamiento en castellano.
- Tasa de exactitud byte a byte limitada: 79,0% en `exebench_valid` y 9,5% en `safe_eval`; un 6,0% de las salidas en `exebench_valid` ni siquiera ensambla, por lo que requiere validación y reintentos en producción.
- Riesgo de alucinación de instrucciones y etiquetas: puede emitir ensamblador sintácticamente plausible pero semánticamente incorrecto, especialmente en construcciones C no representadas en el corpus.
- Dependencia de un pipeline externo: el flujo de compilación por chunks, los reintentos y el enlazado los gestiona el runtime `selfcc`, no el modelo; desplegarlo exige adoptar ese runtime.
- Sesgos de corpus: entrenado únicamente con salida de `clang -O0`, por lo que reproduce las convenciones y limitaciones de ese compilador y nivel de optimización.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución y sin garantía; no obstante, el autor no documenta implicaciones de la licencia del corpus de entrenamiento (salidas de `clang`), lo que conviene verificar antes de uso comercial.
- Madurez: repositorio creado en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Datos no disponibles: no se publican número de tokens de entrenamiento, composición exacta del dataset, detalles de RLHF/DPO, latencia de inferencia ni requisitos de GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satellitedown/CompileMii
- Pesos cuantizados `selfcc.scw`: https://huggingface.co/satellitedown/CompileMii/blob/main/selfcc.scw
- Checkpoint float32 `compilemii-M.pt`: https://huggingface.co/satellitedown/CompileMii/blob/main/compilemii-M.pt
- Tokenizador `tokenizer.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/tokenizer.json
- Configuración `config.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/config.json
- Prueba de bootstrap `report.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/report.json
- Métricas de evaluación `evalint.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/evalint.json
- Diagnósticos `diag.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/diag.json
- Benchmarks `bench.json`: https://huggingface.co/satellitedown/CompileMii/blob/main/bench.json
