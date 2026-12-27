# ufadev/Inkling-2-Mini-VQ4D-u8

## Resumen

Inkling-2-Mini-VQ4D-u8 es una compilación cuantizada y autocontenida del modelo Inkling 2 Mini (Thinking Machines), un transformer MoE con arquitectura looped de 26,4 B parámetros organizado en 24 capas y 128 expertos por capa, con un calendario de bucle de 48 visitas. El autor, ufadev, aplica una cuantización vectorial 4D de 2 bits (`VQ4D-u8`, 2,125 bits por peso) directamente desde los pesos NVFP4/MXFP8 del modelo base, y acompaña el paquete con un LoRA de recuperación destilado por KL que se fusiona en la atención al cargar el modelo.

La relevancia radica en que reduce el peso completo a unos 7,23 GiB de RAM cableada, permitiendo ejecutar un MoE de 26,4 B parámetros en un Mac de 16 GB y en GPUs de 8 GB, con un rendimiento declarado de 24,61 tok/s en un M1 Pro. El precio a pagar es la incompatibilidad total con el ecosistema estándar: el formato `VQ4D-u8` solo funciona con el motor `inkling-metal`, y no con llama.cpp, Ollama, vLLM ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle iterativo (looped-transformer), 24 capas x 128 expertos, calendario de 48 visitas |
| Parametros totales | 26,4 B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K por defecto; 128K con `--kv-k4v2` (KV cache de 6,375 KB/token) |
| Tipos de cuantizacion | VQ4D-u8: cuantizacion vectorial 4D de 2 bits (2,125 bpw), codebook de 256 centroides FP16, layout AoSoA16, escalas RMS FP16 cada 128; atencion en Q8_0 tras fusionar el LoRA |
| Idiomas soportados | Ingles, ruso, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | VQ4D-u8 propietario (`.vq4d`), safetensors para LoRA y componentes no-expertos, `codebook_vq4d.bin` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4 B parámetros con 24 capas de 128 expertos cada una y un bucle iterativo de 48 visitas (esquema "looped"), una variante en la que el mismo conjunto de capas se recorre varias veces por token en lugar de apilar una pila profunda de capas independientes. De las 9.216 matrices de expertos (24 capas x 128 expertos x 3 proyecciones) se derivan las métricas de cuantización: SQNR medio de 10,151 dB (rango 10,135-10,167 dB, uniforme entre las capas L00-L19 en NVFP4 y L20-L23 en MXFP8) y similitud coseno media de matvec de 0,9505. La cuantización se realiza en una sola pasada directamente desde los pesos NVFP4/MXFP8 del modelo original, evitando una doble cuantización intermedia a 1,72 bpw.

El proceso de recuperación consiste en un LoRA de rango 32 (`alpha=32`, `q/k/v/o_proj`, 51 MiB) destilado por divergencia KL durante 600 pasos en una sola H100 frente a un profesor de 3 pasadas. En el modelo piloto, la cuantización directa NVFP4→VQ4D-u8 alcanza un 95,83 % de acuerdo top-1 con el profesor (100 % en código, 95,83 % en chat, 91,67 % en matemáticas) con una KL media de 0,0693. El LoRA reduce la KL estudiante→profesor de 0,625 a 0,18-0,21 (unas 3 veces menos) y eleva el acuerdo top-1 del 81,5 % al 88-93 %. El motor fusiona el LoRA en los pesos de atención Q8_0 al cargar, sin despachos adicionales en tiempo de ejecución.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, con plantilla de chat y tokenizador BPE o200k).
- Razonamiento de multiples pasos dentro del bucle iterado de 48 visitas.
- Generacion de codigo y resolucion de problemas matematicos (el acuerdo top-1 del piloto es del 100 % en codigo y 91,67 % en matematicas).
- Capacidades multilingues: ingles, ruso y otras lenguas.
- Servidor HTTP compatible con las APIs de OpenAI y Anthropic en `inkling_serve`.
- Decodificacion con fusion del LoRA de recuperacion en Q8_0 sin sobrecoste en inferencia.
- Cuantizacion vectorial VQ4D-u8 con codebook de 256 centroides en SRAM de 2 KB y transformada ortogonal FWHT exacta (H_768 / H_384 con signos SU/SV).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Ejecucion local de un MoE de 26,4 B en un Mac Apple Silicon de 16 GB: con 7,23 GiB de RAM cableada y decodificacion a 24,61 tok/s en un M1 Pro, es viable como asistente de chat de escritorio sin coste de nube.
- Servidor OpenAI/Anthropic autoalojado en Mac o workstation Apple: `inkling_serve` expone la API en el puerto 8089 con contexto de 64K y decodificacion especulativa (`--spec 1`), util para integrar el modelo en clientes existentes sin cambios de codigo.
- Asistentes conversacionales con contexto largo: la cache KV K4V2 ocupa 6,375 KB por token (0,41 GiB a 64K y 0,83 GiB a 128K), lo que permite mantener conversaciones extensas y documentos largos en una maquina de 16 GB.
- Pruebas de software y generacion de codigo en local: el acuerdo top-1 del 100 % en codigo frente al profesor y el tokenizador BPE o200k lo hacen apto para autocompletado y generacion de codigo fuera de entornos en la nube.
- Investigacion de cuantizacion y MoE: el repositorio incluye el codebook de 256 centroides, los signos FWHT empacados y el LoRA destilado, lo que permite reproducir y evaluar compresiones a 2 bpw con metricas de SQNR y coseno.
- Experimentos de decodificacion especulativa con `--loop-passes 2` (36 visitas): el autor mide 27,57 tok/s con 7,21 GiB, un modo interesante para medir el impacto de reducir pasadas de bucle en la calidad.
- Evaluacion de despliegue en NVIDIA: los kernels CUDA `sm_89` estan listos para benchmarking, pero el cargador completo de chat esta en desarrollo; sirve para comparativas de rendimiento en RTX 4060+ de 8 GB.
- Comparativas contra GGUF: los datos del autor muestran 24,61 tok/s frente a 10,51 tok/s de Ollama con UD-Q2_K_XL y 3,88 tok/s de llama.cpp con Metal, relevantes para justificar un motor propio frente al estandar.

## Benchmarks y rendimiento

| Motor / modelo | RAM cableada | `wall_decode` | Notas |
|---|---:|---:|---|
| `inkling-metal` (`VQ4D-u8` + `lora/`, 3 pasadas) | 7,23 GiB | 24,61 tok/s (40,6 ms/tok) | Este repo |
| `inkling-metal` (`VQ4D-u8` + `--loop-passes 2` + LoRA) | 7,21 GiB | 27,57 tok/s (36,3 ms/tok) | 36 visitas |
| `inkling-metal` (`Majorana-1` FP32, trellis 1,72 bpw) | 5,57 GiB | 14,71 tok/s (68,0 ms/tok) | Limitado por ALU |
| `inkling-metal` (`oQ2.5e-mtp`, `--spec 6`) | 9,64 GiB | 12,12 tok/s (82,5 ms/tok) | MLX 2,5 bits + DSpark |
| `Ollama 0.33.3` (`UD-Q2_K_XL.gguf`) | ~9,5 GiB | 10,51 tok/s | Baseline GGUF |
| Fermion `Neutrino-2` | 4,84 GiB | 10,10 tok/s | `.metallib` cerrado |
| `llama.cpp 1.1.0` (`UD-Q2_K_XL.gguf`, Metal) | ~9,5 GiB | 3,88 tok/s | Baseline GGUF |

Mediciones de calidad (no benchmarks estandar):

| Metrica | Valor |
|---|---|
| SQNR medio de pesos (9.216 matrices de expertos) | 10,151 dB (min 10,135, max 10,167) |
| Similitud coseno media de matvec | 0,9505 |
| Acuerdo top-1 con profesor (NVFP4→VQ4D-u8) | 95,83 % (codigo 100 %, chat 95,83 %, matematicas 91,67 %) |
| KL media profesor→VQ4D | 0,0693 |
| KL estudiante→profesor sin LoRA | 0,625 |
| KL estudiante→profesor con LoRA | ~0,18-0,21 |
| Acuerdo top-1 sin LoRA | 81,5 % |
| Acuerdo top-1 con LoRA | 88-93 % |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 7,23 GiB de RAM cableada para las 24 capas residentes, sin lecturas de SSD (0,00 ms), mas 0,41 GiB de cache KV a 64K y 0,83 GiB a 128K con `--kv-k4v2`.
- Apple Silicon: M1-M5 con macOS 15+ y 16 GB o mas de memoria; estado "production ready" con CLI y servidor HTTP OpenAI/Anthropic. No soportado en Macs de 8 GB.
- NVIDIA CUDA: `sm_89` (RTX 4060 o superior, 8 GB o mas) con kernels y benchmark zero-SDK listos, pero el cargador completo de chat esta en desarrollo; Windows y Linux.
- No soportado: CPU sin GPU, GPUs AMD, GPUs Intel y Macs de 8 GB.
- Despliegue: exclusivamente mediante `inkling-metal` (Zig 0.17+, `make inkling_run inkling_serve`); no compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Rendimiento medido en M1 Pro 16 GB (`MacBookPro18,3`): 24,61 tok/s con decodificacion voraz (`temp=0`, `--effort 0`, `--spec 1`) y 27,57 tok/s con 2 pasadas de bucle.
- Tamano del repositorio: 7,2 GB aproximadamente; `vq4d/` ocupa 6,05 GiB, `packed/` unos 1,0 GiB, `lora/` 51 MiB y los archivos de configuracion y tokenizador unos 44 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (M1 Pro 16 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-VQ4D-u8 (este) | 26,4 B (MoE) | 64K / 128K | 24,61 tok/s, 7,23 GiB | Apache 2.0 | Solo `inkling-metal` |
| Inkling 2 Mini (base, thinkingmachines) | 26,4 B (MoE) | no disponible | no disponible en la ficha | Apache 2.0 (heredada segun el repo) | Pesos NVFP4/MXFP8 originales |
| `Majorana-1` FP32, trellis 1,72 bpw | 26,4 B (formato inkling-metal) | no disponible | 14,71 tok/s, 5,57 GiB | no disponible | `inkling-metal` |
| `oQ2.5e-mtp` MLX 2,5 bits + DSpark | 26,4 B (formato inkling-metal) | no disponible | 12,12 tok/s, 9,64 GiB | no disponible | `inkling-metal` |
| GGUF `UD-Q2_K_XL` en Ollama | 26,4 B (MoE) | no disponible | 10,51 tok/s, ~9,5 GiB | no disponible | Ollama / llama.cpp |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato VQ4D-u8 solo se ejecuta en `inkling-metal`; cualquier intento de usarlo con llama.cpp, Ollama, vLLM, LM Studio o TGI fallara.
- Perdida de calidad: la cuantizacion a 2,125 bpw introduce una KL media de 0,0693 frente al profesor y un acuerdo top-1 del 95,83 %; con el LoRA de recuperacion el acuerdo sube al 88-93 %, pero sigue habiendo degradacion medible, mas acentuada en matematicas (91,67 % en el piloto).
- La GPU NVIDIA esta en estado parcial: los kernels CUDA estan listos, pero el cargador de chat no, por lo que no es produccion en CUDA.
- No funciona en Macs de 8 GB, CPU sola, AMD ni Intel; requiere 16 GB o mas en Apple Silicon.
- Idiomas: la model card declara ingles, ruso y multilingue; no hay evaluacion de calidad por idioma ni del multilingue fuera de esos dos.
- Riesgo de alucinacion inherente a un modelo base de 26,4 B cuantizado a 2 bits; no hay datos de evaluacion de veracidad ni de seguridad publicados.
- El LoRA de recuperacion solo se entrena sobre `q/k/v/o_proj` durante 600 pasos con datos de UltraChat SFT; es un ajuste ligero y no garantiza recuperar el comportamiento del modelo original en dominios fuera de distribucion.
- Licencia Apache 2.0 declarada en el repo, pero la model card no incluye texto legal ni condiciones adicionales; conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el soporte, mantenimiento y auditoria de terceros son limitados.
- El servidor HTTP expone funcionalidad compatible con OpenAI/Anthropic, pero no se documentan limites de concurrencia, seguridad de la API ni autenticacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-u8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor `inkling-metal`: https://github.com/neolite/inkling-metal
- Componentes no expertos citados (`SyzygyResearch/Majorana-1`): citado en la model card sin URL directa
