# OpenSiOQ/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B (SiOQ v0.9.8) es un repack cuantizado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por OpenSiOQ. Se trata de un modelo vision-language de tipo image-text-to-text con 29,78B de parametros totales, compuesto por un backbone de texto denso de 52 capas y una torre de vision de 50 capas, con una longitud de contexto maxima de 1M de tokens. El repack emplea el formato propietario SiOQ `v0.9.8` (`SIOQ0001`, `P3_INT8_EXACT`) con carga zero-copy via mmap, servido por el runtime TensorFold (rama `sioq`).

El modelo resuelve el problema de ejecutar un modelo multimodal de ~30B en hardware de consumo y estaciones de trabajo con memoria unificada o VRAM limitada, manteniendo capas criticas en BF16 y comprimiendo el resto a ~5,8 bits por peso efectivos. Es relevante porque incluye variantes de ABI especificas para Apple Silicon (Metal NAX/SIMD), AMD Strix Halo (`gfx1151`) y NVIDIA Blackwell (`sm_121a`), con pesos logicos identicos entre variantes (`weights_sha256 = 4ca5764e...`), y soporta decodificacion especulativa mediante el drafter oficial `Muse-Glimmer-1.5-30B-assistant` (DFlash-2).

La licencia es Apache 2.0 y el repositorio ocupa 64,9 GB, con cada variante de ~20,1 GiB en dos shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas de texto + torre de vision de 50 capas con proyectores) |
| Parametros totales | 29,78B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | SiOQ v0.9.8 `P3_INT8_EXACT`: BF16 en `embed_tokens`, `vision_tower`, proyectores y normas (1.019 tensores); `HI6 + LUT int8 de 64B` en `q_proj`/`o_proj`/`lm_head` (105 tensores); `HSQ4_GAUSS_G16` en proyecciones MLP/atencion densas (312 tensores). Densidad efectiva ~5,8 bpw (5,10 bpw en texto puro) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ `SIOQ0001` v0.9.8 (shards binarios con `SHA256SUMS` y `pack_receipt.json`), servido por TensorFold; no safetensors ni GGUF |

Variantes disponibles:

| Subcarpeta | Hardware objetivo | Alineacion | Shards | Tamano | bpw medido |
|---|---|---:|---:|---:|---:|
| `5.8bpw-nax/` | Apple Silicon (Metal 4.1 NAX y Metal 3.2 SIMD) | 16 KiB | 2 | 20,13 GiB | 5,8074 |
| `5.8bpw-gfx115x/` | AMD Strix Halo `gfx1151` (ROCm/HIP) | 4 KiB | 2 | 20,12 GiB | 5,8050 |
| `5.8bpw-sm12x/` | NVIDIA Blackwell / DGX Spark GB10 `sm_121a` | 4 KiB | 2 | 20,12 GiB | 5,8050 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso multimodal: 52 capas de texto y una torre de vision de 50 capas con proyectores, 29,78B de parametros y ventana de 1M tokens. El repack SiOQ conserva en BF16 las partes mas sensibles a la precision (`embed_tokens` con 2,51 GiB, la torre de vision y proyectores con 3,58 GiB, y 1.019 tensores de normas), aplica `HI6` con LUT int8 de 64 bytes a `q_proj`, `o_proj` y `lm_head` (SQNR de 32,0-32,15 dB, 105 tensores) y `HSQ4_GAUSS_G16` al resto de proyecciones densas (SQNR de 22,83-22,89 dB, 312 tensores). La densidad efectiva en texto puro, excluyendo la torre de vision en BF16, es de 5,10 bpw (16,54 GiB).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplico RLHF o DPO en el modelo base. Como innovaciones tecnicas destacables del runtime, la version `sioq-v0.9.8` de TensorFold activa por defecto la fusion Metal SiOQ de `QKVG` y `gate_up` SwiGLU con cuantizacion por lotes en una sola pasada (`TF_MG_SIOQ_FUSE=1`), gestionando semillas de rotacion distintas por proyeccion, y corrige lecturas BF16 no alineadas en `mg_ops.metal` y el modo `--parallel 16`. Tambien se documenta decodificacion especulativa con el drafter oficial DFlash-2 (`--drafter-bits 4`), con paridad exacta del flujo de tokens.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Comprension de imagenes y texto combinados (vision-language) mediante torre de vision de 50 capas y proyectores.
- Contexto de hasta 1M tokens, con pruebas NIAH a 16K y 128K documentadas en algunas plataformas.
- Razonamiento en modo think (etiquetas think), evaluado en `sioq-bench lite` con `think-on`.
- Generacion de codigo y matematicas (evaluado en los benchmarks de velocidad con tareas de code, math y prose).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el contexto de 1M y el modo think lo habilitan.
- Decodificacion especulativa mediante el drafter companion `Muse-Glimmer-1.5-30B-assistant` (DFlash-2), con aceleraciones de 1,49x-2,24x segun tarea y plataforma.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo combina entrada de imagen y texto con una ventana de 1M tokens, lo que permite procesar informes, facturas o expedientes completos con figuras y tablas en una sola pasada, sin trocear el contexto.
- Asistentes de vision por computador en local: la torre de vision en BF16 y el repack de ~20 GiB permiten ejecutar un VLM de 30B en un Apple M5 Pro/Ultra o en un DGX Spark GB10 sin depender de la nube, util para entornos con requisitos de privacidad.
- Generacion de codigo asistida en estaciones de trabajo: con el drafter DFlash-2 Q4 se alcanzan 39,6 tok/s en tareas de codigo en M5 Ultra (1,49x sobre decodificacion plana), adecuado para autocompletado y refactorizacion interactiva.
- Razonamiento matematico de contexto largo: el modo think y el contexto de 1M permiten resolver problemas con derivaciones extensas; en M5 Ultra con DFlash-2 Q4 se miden 57,0 tok/s en math (2,15x).
- Servicio multiusuario en un solo nodo: con `--parallel 16` el modelo alcanza 174,9 tok/s agregados en M5 Ultra (199,4 sumando DF2), lo que permite atender peticiones concurrentes de un equipo pequeno desde una unica maquina.
- Procesamiento de imagenes de alta resolucion en pipelines industriales: en DGX Spark GB10 la torre de vision CUDA de 50 capas procesa una imagen de 256 px en 0,482 s, con 25/25 pruebas de vision superadas, apto para inspeccion visual automatizada.
- Recuperacion y verificacion sobre corpus largos (NIAH): en DGX Spark GB10 se documenta una prueba NIAH a 128K con 114,9 ms por ronda (1,92x mas rapido por ronda) y arranque de 1M en 30,2 GiB, util para busqueda semantica sobre documentacion tecnica.

## Benchmarks y rendimiento

Resultados verificados con SiOQ v0.9.8 / TensorFold `sioq-v0.9.8`:

| Plataforma / SKU | quality_suite (228) | sioq-bench lite | Vision | Rendimiento destacado |
|---|---:|---:|---:|---|
| Apple M5 Ultra (`5.8bpw-nax`, NAX) | 211/228 (92,5%) | 56/62 (90,3%, 90,4% macro) | 4/4 PASS | Plain c=1 26,5-27,7 tok/s; `--parallel 16` 174,9 tok/s (199,4 sum DF2); DFlash-2 Q4 code 39,6 (1,49x), math 57,0 (2,15x), prose 33,3; c=8 127,7 (1,40x); pp8K 1.807; pp32K 1.484; 1M en 44,1 GiB |
| Apple M5 Pro (`5.8bpw-nax`, NAX) | 211/228 (92,5%) | 46/62 (think-on) | 22/22 PASS | Fusionado: Plain c=1 13,4, c=16 86,67, pp8K 440,2; DFlash-2 Q4 c=1 math 27,6, c=4 43,57; 1M en 46,1 GiB |
| Apple M3 Ultra (`5.8bpw-nax`, SIMD) | 207-211/228 | 45/62 (97,8% comp) | 2/2 PASS (0,31 s / 1,475 s) | Prefill SIMD pp8K 275,7 tok/s (4,42x), pp2K 275,1, pico 377,3 (6,31x); c=1 17,5, c=4 37,2, c=8 51,1; 1M en 39,9 GiB |
| AMD Strix Halo `gfx1151` (`5.8bpw-gfx115x`, HIP) | 210/228 (92,1%) | 58/62 (93,5%, 93,3% macro) | 22/22 PASS | Split-KV `grid.z` dec@32K 12,5 tok/s (56,8x); c=4 31,45, c=16 58,17; pp8K 385,8, pp32K 262,9; 1M boot 2,2 s (33 GiB); 0 B scratch, 0/0 spills |
| NVIDIA DGX Spark GB10 (`5.8bpw-sm12x`, `sm_121a`) | 208-209/228 (91,2-91,7%) | 58/62 (93,5%, 93,3% macro) | 25/25 PASS (22/22 + 3/3 edge; vision CUDA 0,482 s @ 256 px) | c=1 10,1-10,7, c=4 24,2-28,5, c=8 30,1-36,9; pp32K 439,7; dec@40,1K 10,6 (+0,16 ms/1K); 1M 128K NIAH 114,9 ms/ronda (1,92x); 1M en 30,2 GiB; 0 B spills, 0 Xids (443 reqs) |
| NVIDIA Tesla V100 (`sm70` repack de `5.8bpw-sm12x`) | 209/228 (91,7%) | 59/59 (100,0%) | Solo texto (`--vision` rechazado) | Split-K FlashDecoding c=1 27,2, c=4 71,1; pp32K 461,7; dec@32K 25,1; 960K en 29,41 GiB; 16K NIAH PASS; 0 B spills, 0 Xids |

Notas adicionales de rendimiento (M5 Pro, 64 GiB, `TF_MG_SIOQ_FUSE=1`, 21/21 con paridad SHA exacta a T=0): Plain c=1 12,5 a 13,4 (+7,2%), c=4 25,65 a 26,41 (+3,0%), c=16 81,73 a 86,67 (+6,0%), pp8K 422,2 a 440,2 (+4,3%), pp32K 398,3 a 407,3 (+2,3%), 22 sondas de vision 120,02 s a 112,94 s (+6,3%). Con DFlash-2 Q4: c=1 code 16,8 a 17,8 (+6,0%), math 25,9 a 27,6 (+6,6%), prose 13,0 a 13,7 (+5,4%), c=4 41,24 a 43,57 (+5,6%), c=16 72,33 a 75,36 (+4,2%), 22 sondas de vision 70,84 s (1,59x frente a Plain).

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a suites propias del runtime (`quality_suite`, `sioq-bench lite`).

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~20,1 GiB por variante en disco; en ejecucion con contexto 1M se documentan 30,2 GiB (DGX Spark GB10), 33 GiB (Strix Halo), 39,9 GiB (M3 Ultra), 44,1 GiB (M5 Ultra) y 46,1 GiB (M5 Pro). Para contexto corto, el peso en memoria ronda los 20 GiB mas overhead.
- GPU y plataformas recomendadas: Apple Silicon M3 Ultra, M5 Pro y M5 Ultra con Metal 4.1 NAX o Metal 3.2 SIMD; AMD Strix Halo `gfx1151` con ROCm/HIP; NVIDIA DGX Spark GB10 (`sm_121a`); NVIDIA Tesla V100 (`sm70`, solo texto, repack desde `5.8bpw-sm12x` con `sioq_repack.py --abi sm70`).
- Cabe en GPU de consumo: si, en equipos con 32-64 GiB de memoria unificada (Apple Silicon de gama alta, Strix Halo) o en DGX Spark GB10; no cabe en GPUs de consumo con 16-24 GiB de VRAM dedicada.
- Opciones de despliegue: runtime TensorFold (rama `sioq`, tag `sioq-v0.9.8`) con carga zero-copy mmap; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. En hosts Linux con doble ROCm, lanzar `--vision` con HIP usando `LD_LIBRARY_PATH=/opt/rocm/lib`.
- Latencia y throughput: ver tabla de benchmarks; rangos de 10,1-27,7 tok/s en decodificacion c=1 segun plataforma, hasta 174,9 tok/s agregados con `--parallel 16` en M5 Ultra; prefill de 262,9-461,7 tok/s a 32K segun plataforma; decodificacion a 32K de 12,5-25,1 tok/s.
- Verificacion de integridad: `verify_all_rc = 0`, `nan_inf_count = 0`, `bad_align_count = 0`; cada subcarpeta incluye `SHA256SUMS`, `pack_receipt.json` y ficheros de tokenizer, processor y config.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas de la misma categoria). La unica referencia directa es el modelo base sin cuantizar `meta-models/Muse-Glimmer-1.5-30B`, del que este repack deriva con pesos logicos identicos y ~5,8 bpw efectivos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (SiOQ v0.9.8) | 29,78B | 1M | Apache 2.0 | Repack cuantizado en HF, runtime TensorFold |
| Muse-Glimmer-1.5-30B (base) | 29,78B | 1M | No disponible en la informacion | Modelo base referenciado |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | Drafter oficial DFlash-2 para decodificacion especulativa |

## Limitaciones y advertencias

- El formato SiOQ `SIOQ0001` v0.9.8 es propietario y requiere el runtime TensorFold; no es compatible con ecosistemas estandar como llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad.
- Las variantes estan atadas a ABI de hardware concretas (Apple Metal NAX/SIMD, AMD `gfx1151`, NVIDIA `sm_121a`); usar una variante en hardware distinto no esta soportado. La variante `sm70` para V100 solo funciona en modo texto (`--vision` rechazado).
- La cuantizacion introduce perdida de calidad medible: `quality_suite` alcanza 207-211 de 228 (91,2-92,5%) segun plataforma, y `sioq-bench lite` entre 45/62 y 59/59; no es una ejecucion equivalente a BF16 en calidad.
- La torre de vision y los proyectores permanecen en BF16, por lo que el ahorro de memoria es menor en cargas multimodales que en texto puro (5,8 bpw frente a 5,10 bpw).
- El contexto de 1M exige entre 30,2 y 46,1 GiB de memoria segun plataforma; en equipos con menos memoria unificada habra que reducir la ventana.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni requisitos de uso comercial mas alla de la licencia Apache 2.0.
- El modelo tiene un numero muy bajo de descargas (57) y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-20; conviene verificar la integridad con `SHA256SUMS` y `pack_receipt.json` antes de desplegar en produccion.
- En hosts Linux con doble ROCm es necesario configurar `LD_LIBRARY_PATH=/opt/rocm/lib` para el modo `--vision` con HIP.
- El rendimiento depende fuertemente de la plataforma: la decodificacion c=1 varia de 10,1 tok/s (DGX Spark) a 27,7 tok/s (M5 Ultra), una diferencia de casi 3x.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSiOQ/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter companion DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
- Etiqueta de version del runtime: `sioq-v0.9.8` en el repositorio TensorFold
