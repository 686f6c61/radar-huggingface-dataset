# OpenExplorer/Muse-Glimmer-1.5-30B

## Resumen
Muse-Glimmer-1.5-30B es un modelo de generacion de texto de 30B parametros desarrollado por meta-models y redistribuido/deployado por OpenExplorer para el hardware Horizon Matrix6P (J6P, `nash-p`). El repositorio desplega el modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF` (cuantizacion `UD-Q4_K_XL`) junto con un drafter de decodificacion especulativa propio, `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` (DFlash-2 de 5 capas con QAT-INT4 y `Block=16`).

La relevancia del modelo radica en que se logra inferencia completa (prefill y decode) sobre la BPU del SoC, con las 52 capas residentes en memoria ION cacheable (11.89 GiB en W4A8) y sin operadores en CPU, en un espacio de 16 GiB de IOVA. El repo incluye una estrategia de KV Cache comprimida en Packed-INT4 para las 13 capas Global NoPE, lo que permite alcanzar los 1.048.576 tokens de contexto en una unica placa mediante cinco buckets dinamicos (10K, 256K, 512K, 768K y 1024K) con conmutacion en caliente.

Ademas, el paquete ofrece una interfaz OpenAI-compatible (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic Messages (`/v1/messages`), junto con una Web UI de monitorizacion. Por su perfil, es una propuesta orientada a sistemas embebidos AI on-board y a despliegues edge de alto contexto mas que a inferencia en datacenter GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso de 52 capas (39 capas Local SWA=2048 con RoPE `theta=500.000` + 13 capas Global NoPE); `H=6656`, `FFN=19968` SwiGLU, GQA 32Q/2KV (16:1), `head_dim=128`, `vocab=202.048` |
| Parametros totales | 30B (segun nomenclatura del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), con buckets de 10K, 256K, 512K, 768K y 1.024K |
| Tipos de cuantizacion | W4A8 por capas (`b30.load4bit`); KV Cache INT8 por bucket 10K/256K; KV Global Packed-INT4 por buckets 512K/768K/1M; drafter DFlash-2 QAT-INT4; LM Head Q4_K (16 hilos ARMv8.2-A SDOT) en bucket 1M |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) segun tags del repositorio |
| Licencia | `other` (no especificada en detalle en la informacion disponible) |
| Formato de pesos | Pesos BPU en HBM con layout propio (`muse_s1_m512_i4kv_l4b.hbm`), LM Head en `lm_head.q4k.bin`; repositorio base asociado `Muse-Glimmer-1.5-30B-GGUF` (UD-Q4_K_XL) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only densa de 52 capas con una mezcla inusual: 39 capas con atencion local de ventana deslizante (SWA=2048) con RoPE `theta=500.000` y 13 capas globales sin codificacion posicional (NoPE). Las dimensiones internas son `H=6656`, `FFN=19968` con activaciones SwiGLU y GQA con 32 cabezas query y 2 cabezas KV (proporcion 16:1), `head_dim=128` y un vocabulario de 202.048 entradas.

En este repositorio, el entrenamiento propiamente dicho no se documenta; lo que si se describe es la pipeline de despliegue y las optimizaciones sobre BPU:

- Cuantizacion W4A8 por capas con `b30.load4bit`, compartiendo el mismo slab de pesos (245,5 MB por capa, 11,89 GiB totales) entre todos los rangos (`M` en `{1, 16, 64, 128, 256, 512}`), INT8 y Packed-INT4, con conmutacion por constantes de 1,8 KB.
- KV Cache Global en Packed-INT4 para 1M: los pares 4-bit `(q0, q1)` se empaquetan en un `si8` de forma `[1, 1048576, 128]` con `b = q0*16 + (q1+8)`, reduciendo el KV Global de 6,50 GiB a 3,25 GiB; el prefill lo genera el kernel `muse_s1_m512_i4kv_l4b.hbm` y el VPU desempaqueta en el grafo de atencion sin operadores en CPU.
- LM Head offload a CPU ARMv8.2-A `SDOT` en 16 hilos con `vdotq_s32`, reduciendo el tiempo por token de 79,6 ms (NEON FP32) a 14,75 ms, lo que libera 650 MiB de IOVA BPU para el bucket de 1M.
- Decodificacion especulativa mediante un drafter de 5 capas DFlash-2 con QAT-INT4, `NKV=8`, KV FP16 SWA-2048 de 40 MiB y un selector de ruta bilineal Rank-256. El tokenizer se alinea con el original `inkling2` (regex y `ignore_merges=True`) para manejar correctamente las etiquetas tool calling `<atem:function_calls>`.
- Prefill y decode se ejecutan completamente en BPU con pipeline mega-prefill en 156 instrucciones y doble buffer asincrono (`build = 0,0 ms`).

## Capacidades
- Generacion de texto multilingue en ingles y chino.
- Razonamiento y generacion de codigo, con benchmarks internos propios (Merge Sort, Fibonacci) reportados en la model card.
- Atencion de contexto ultra largo hasta 1.048.576 tokens con KV comprimido (INT8 y Packed-INT4).
- Tool calling y function calling mediante etiquetas `atem:function_calls` alineadas con el tokenizer oficial.
- Compatibilidad con agentes multi-paso a traves de las APIs OpenAI Chat Completions, OpenAI Responses (compatible con Codex CLI y su `apply_patch`) y Anthropic Messages (compatible con Claude Code).
- Decodificacion especulativa de bloque (`Block=16`) con verificacion greedy 100% identica al baseline autoregresivo.
- Interfaz de servidor unificada con Web UI de medicion de velocidad en el mismo puerto, con control de concurrencia mediante `req_id` y cola de espera.

## Casos de uso
- Atencion al cliente on-board de contexto largo: el modelo puede atender conversaciones multi-turno de hasta 1M tokens si se usa el bucket 1024K, lo que permite introducir manuales y transcripciones completas sin trocear.
- Asistentes de codigo integrados en IDE o CLI: la compatibilidad explicita con Codex CLI (`apply_patch`) y Claude Code permite insertarlo como backend local en flujos de edicion y parcheado de codigo en un dispositivo embebido.
- Copiloto de agente autonomo en robotica o automocion: las APIs OpenAI/Anthropic y el tool calling habilitan planificacion multi-paso con herramientas en un dispositivo que no depende de la nube.
- Generacion de codigo en pipelines de CI en edge: los buckets 10K-INT8-TURBO y su soporte de DFlash-2 ofrecen baja latencia (hasta 101,7 tok/s en picos) para autocompletar y evaluar fragmentos cortos.
- Analisis de documentos extensos (informes, expedientes, logs largos): el bucket 512K Packed-INT4 con DFlash-2 y el bucket 768K-INT4-BPULM cubren escenarios de hasta 786K tokens con costes de memoria contenidos (2,438 GiB de KV Global).
- Resumen y extraccion sobre transcripciones de reunion en ingles o chino: el soporte bilingue y la ventana extensa permiten meter horas de audio transcrito con identificacion de hablantes y extraer acciones.
- Serving local de inferencia sobre una placa J6P para prototipos y demos: la Web UI incluida y las APIs estandar permiten exponer un endpoint compatible con clientes OpenAI existentes sin infraestructura de datacenter.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones internas de rendimiento en hardware Horizon Matrix6P:

| Escenario | Metrica | Valor |
|---|---|---|
| 4K Prefill (INT8 KV) | Velocidad | 1.501,0 tok/s (2.728,8 ms) |
| 4K Prefill (INT8 KV + DFlash-2) | Velocidad | 1.429,9 tok/s |
| 4K Prefill (1M Packed-INT4 KV) | Velocidad | 1.423,1 tok/s (2.878,2 ms) |
| Decodificacion especulativa (Merge Sort) | Velocidad / AL | 45,67 tok/s / `AL=7,16` |
| Decodificacion especulativa (Fibonacci) | Velocidad / AL | 41,17 tok/s / `AL=6,50` |
| Decodificacion especulativa (pico) | Velocidad | 101,7 tok/s (16/16) |
| Decodificacion AR baseline | Velocidad | 8,02 tok/s |
| 4K e2e con DFlash-2 (segmento codigo) | Velocidad / AL | 31,26 tok/s / `AL=4,97` |
| 4K e2e AR baseline | Velocidad | 7,73 tok/s |
| Sparsity efectiva del drafter | Factor | Hasta 5,65x sobre AR en Merge Sort |
| 1M contexto (100% residente) | Velocidad | 3,05 tok/s (327,6 ms/tok) |
| 512K contexto | Velocidad | 4,29 tok/s |
| 4K AR en bucket 1M | Velocidad | 7,22 tok/s (138,5 ms/tok) |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM/IOVA objetivo: 16,0 GiB BPU SMMU IOVA sobre Horizon Matrix6P (J6P `nash-p`) con 20 GiB de ION fisico. No esta pensado para GPUs convencionales.
- Pesos del modelo: 11,89 GiB en W4A8 residentes permanentemente en ION cacheable.
- KV Cache: 0,06 GiB (bucket 10K INT8), 1,625 GiB (256K INT8 o 512K Packed-INT4), 2,438 GiB (768K Packed-INT4) y 3,25 GiB (1M Packed-INT4).
- LM Head: BPU (4,3 ms) en los buckets 10K, 256K, 512K y 768K; 16 hilos ARMv8.2-A SDOT (14,75 ms/tok) en el bucket 1024K, con 721,4 MiB en RAM Linux.
- Opciones de despliegue: ejecutables `aarch64` precompilados incluidos (`run.sh`), servidor HTTP con Web UI y APIs OpenAI/Anthropic; no aplica vLLM, llama.cpp, Ollama ni TGI en este hardware.
- GPU recomendadas: no aplica; la model card no documenta ejecucion sobre GPUs.
- Ajuste en GPU consumer: no aplica en la configuracion descrita (orientado a BPU del SoC).
- Latencia y throughput estimados: los descritos en la tabla de benchmarks (prefill hasta 1.501 tok/s en 4K; decode AR entre 3 y 8 tok/s con variacion de contexto; decode con DFlash-2 hasta 45 tok/s en codigo, con picos de 101,7 tok/s).

## Comparativa con modelos similares
No se han publicado comparaciones con modelos de la misma categoria en la informacion disponible. Como referencia interna del propio paquete, se pueden contrastar el modelo objetivo (30B denso, W4A8, 52 capas) con su drafter DFlash-2 (5 capas QAT-INT4) que es un componente auxiliar y no una alternativa independiente. Otras alternativas comerciales o abiertas de 30B (por ejemplo, familia Qwen/Llama equivalente) no estan referenciadas ni medidas en el repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (OpenExplorer, deploy Matrix6P) | 30B densos | hasta 1.048.576 tokens | `other` | Hugging Face (esta repo) |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | 30B densos | segun configuracion GGUF | no disponible | Hugging Face (base) |
| Muse-Glimmer-1.5-30B-INT4-assistant (meta-models) | 5 capas drafter DFlash-2 QAT-INT4 | SWA-2048 | no disponible | Hugging Face (base) |
| Otras alternativas 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo se ha validado sobre Horizon Matrix6P (J6P `nash-p`); fuera de ese SoC la gran mayoria de los binarios (`libhbrt4.so`, kernels HBM) no son aplicables.
- Idiomas limitados a ingles y chino segun la metadata; el rendimiento en otros idiomas (incluido castellano) no esta documentado.
- Licencia `other` sin terminos publicados en el repo: es imprescindible revisar la licencia original de `meta-models` y `unsloth` antes de uso comercial.
- En el bucket 1M la decodificacion especulativa DFlash-2 se desactiva y el LM Head migra a CPU ARM (`SDOT`), por lo que el throughput cae a 3,05 tok/s.
- El modelo puede alucinar igual que cualquier modelo generativo de 30B; no hay documentacion de mitigaciones especificas ni de evaluaciones de seguridad.
- La cuantizacion W4A8 y la KV Packed-INT4 implican perdida frente a precision completa, y la model card no cuantifica el impacto en calidad (solo se afirma verificacion greedy identica en codigo del drafter).
- El servidor expone APIs compatibles OpenAI/Anthropic sin autenticacion descrita; deberia protegerse con red cerrada o proxy antes de exponerlo.
- La ausencia de benchmarks academicos (MMLU, HumanEval, GSM8K) dificulta comparar su calidad con modelos equivalentes en GPU.

## Enlaces
- Repositorio principal: https://huggingface.co/OpenExplorer/Muse-Glimmer-1.5-30B
- Modelo base (GGUF, UD-Q4_K_XL): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Drafter de decodificacion especulativa (DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
