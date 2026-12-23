# OpenSiOQ/Qwen4-35B-A3B

## Resumen

OpenSiOQ/Qwen4-35B-A3B es una recopilación de cuantizaciones del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario OpenSiOQ bajo el formato propietario SIOQ0001 (versiones v0.9.8 y v0.9.6). El objetivo del proyecto es ofrecer packs de pesos alineados con el hardware, con carga zero-copy mediante mmap, para cuatro plataformas de silicio: Apple Silicon (Metal 4.1 NAX y Metal 3.2 SIMD), NVIDIA Blackwell (sm_12x), NVIDIA Volta (sm_70) y AMD Strix Halo (gfx1151, RDNA 3.5).

El modelo base es un MoE de 35.000 millones de parámetros totales, del que esta ficha no dispone de datos de parámetros activos, longitud de contexto ni composición del dataset de entrenamiento. La relevancia de esta release radica en la variedad de recetas de cuantización (NVFP4, FP6_E2M3, HSQ4, HI6-LUT64, CPT-I8, MXFP8, NF4_ROW), los distintos niveles de bits por peso (de 3,3 bpw a 9,0 bpw) y la integración con el runtime TensorFold (rama sioq, tag sioq-v0.9.8) y la herramienta gilby/sioq.

El repositorio ocupa 505,0 GB y acumula 237 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags `qwen4_moe`; detalles internos no disponibles) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se mencionan pruebas con ventanas de hasta 1M en packs nax y 768K en sm_70, pero no se declara el máximo oficial del modelo base) |
| Tipos de cuantizacion | NVFP4, FP6_E2M3, HSQ4, HI6-LUT64, CPT-I8, MXFP8, NF4_ROW, BF16 (PLE/vision/MTP), formatos propietarios SIOQ0001 v0.9.8 y v0.9.6 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | SIOQ0001 (packs propietarios con mmap zero-copy); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen4-35B-A3B más allá de la etiqueta `qwen4_moe`, que indica un transformer con mezcla de expertos. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los tags mencionan componentes como GDN (probablemente un mecanismo de atención lineal o híbrido), QSA, HC, shared experts, MTP (multi-token prediction) y un módulo de visión, pero la card no los describe en detalle.

La innovación técnica de esta release está en la capa de cuantización y despliegue, no en el entrenamiento. Cada pack aplica una receta distinta según el objetivo de hardware: NVFP4 y FP6_E2M3 para Blackwell y Volta, HI6 con LUT de 64 bytes int8 para Apple NAX, MXFP8 para Strix Halo y NF4_ROW para los packs autocontenidos. Se incluyen mecanismos como DFlash-2 (decodificación especulativa), TensorFold para carga zero-copy, compartición de shards (`shared_shards=yes`) y políticas de KV en host (`--policy kv=host`) para reducir el consumo de memoria GTT en Strix Halo.

## Capacidades

- Generación de texto y razonamiento: los packs reportan puntuaciones en un `quality_suite` de 228 ítems (entre 189/228 y 202/228 según pack).
- Generación de código: se citan métricas de decodificación de código (por ejemplo, 54,2 en DFlash-2 sm_121a y 69,4 en M5 Pro con DFlash2).
- Matemáticas: se reportan valores como 82,8 en M5 Pro, 71,6–78,5 en sm_121a y gsm8k 95 en M3 Ultra SIMD.
- Visión: los packs `-full` incluyen pesos de visión en BF16 embebidos.
- Tool calling y function calling: el pack gfx115x reporta `bfcl_multiturn 3/3` con 16/16 herramientas y JSON.
- Razonamiento multi-paso y agentes: no se detalla explícitamente, aunque las pruebas de NIAH y contexto largo (hasta 1M en nax y 768K en sm_70) sugieren soporte para tareas de contexto extendido.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Multi-token prediction (MTP): incluido en varios packs.
- Decodificación especulativa DFlash-2: disponible en sm_121a y Apple Silicon.

## Casos de uso

- Inferencia local en Apple Silicon: los packs `4.6bpw-nax` (19,05 GiB) y `3.3bpw-nax` (13,61 GiB) permiten ejecutar el modelo en Macs con M5 Pro o Ultra, con contextos de hasta 1M tokens y caché de prefijo de 23,36–23,56×, adecuados para asistentes locales con documentos largos.
- Despliegue en NVIDIA DGX Spark GB10: el pack `4.9bpw-sm12x-full` (31,08 GiB) ofrece arranque en 4,5 s, DFlash-2 con 54,2 en código y 71,6–78,5 en matemáticas, útil para prototipado de agentes en hardware de borde.
- Servidores con Tesla V100-32GB: el pack `4.6bpw-sm70-full` (30,18 GiB) soporta contextos de 512K–768K con KV asimétrica, adecuado para análisis de documentos extensos en infraestructura Volta ya existente.
- Estaciones AMD Strix Halo: el pack `4.6bpw-gfx115x` (39,99 GiB) con `--policy kv=host` reduce el pico de GTT un 35,8% y pasa NIAH a 131K, útil para asistentes con RAG de gran contexto en equipos con memoria unificada.
- Calidad alta en Apple M3/M5 Ultra: el pack `6.5bpw-nax-hq` (47,72 GiB) con HI6 MoE y BF16 lm_head alcanza 205/228 en semántica y gsm8k 95, orientado a tareas de razonamiento y matemáticas donde prima la precisión sobre el tamaño.
- Evaluación comparativa de cuantizaciones: el conjunto de packs con recetas distintas (3,3 a 9,0 bpw) permite medir el impacto de la cuantización en calidad y throughput sobre el mismo modelo base, útil para investigación en compresión de modelos.
- Integración en pipelines de código: las métricas de decodificación de código y el soporte de tool calling en gfx115x lo hacen apto para asistentes de programación con llamadas a herramientas.

## Benchmarks y rendimiento

Los datos disponibles provienen del `quality_suite` de 228 ítems y de mediciones de throughput del propio autor; no son benchmarks estándar (MMLU, HumanEval, GSM8K) salvo donde se indica.

| Pack | Calidad (228 ítems) | Throughput / notas |
|---|---|---|
| 4.6bpw-nax | 195/228 (M5 Ultra); 197/228 sem 207/228 (M5 Pro + DFlash2) | pp32K 6.802; code 69,4; math 82,8; primes 139; prefijo 23,36–23,56× |
| 3.3bpw-nax | 193/228 (M5 Ultra) | pp32K 6.802; contexto 1M |
| 4.9bpw-sm12x | 196/228 (sem 207/228) | T=0 3/3 exacto; 0 Xids |
| 4.6bpw-sm70-full | 194/228; 52/59 | c=1 30,5; c=4 36,1; pp16K 263,8; prefijo 45,7–74,3× |
| 4.9bpw-sm12x-full | 196/228 (sem 207/228) | c=1 31,1; c=4 72,5; DFlash-2 code 54,2 / math 71,6–78,5 / prose 36,4; pp8K 2.562–3.060 |
| 4.6bpw-gfx115x | 194–196/228; 46/62 (74,2%, macro 71,2%, comp 91,8%) | c=4 66,7; prefijo 15,55×; pp4K 1.369,7; pp8K 1.476,3; pp131K 1.465,7 NIAH PASS |
| 6.5bpw-nax-hq | sem 205/228 (89,9%); gsm8k 95 | c=1 36,81; c=4 75,77; pp4K 128,0; pp8K 128,4 |
| 7.6bpw-NVFP4 (v0.9.6) | 202/228 (88,6%) en GB10; 196/228 (86,0%) en V100 | GB10: 57,1 c=1; 219,2 DFlash2 c=4; pp8K 3.794 tok/s; V100: 146,5 c=4 |
| 7.3bpw-gfx115x (v0.9.6) | 189–190/228 (82,9–83,3%) | c=1 95,6; c=32 301,2; pp8K 2.016 tok/s |
| 9.0bpw-gfx115x (v0.9.6) | 189/228 (dato parcial en la card) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completos) en la información disponible; los valores citados son métricas internas del autor.

## Requisitos de hardware

- VRAM/RAM según pack: desde 13,61 GiB (3.3bpw-nax) hasta 47,72 GiB (6.5bpw-nax-hq); los packs `-full` ocupan entre 30,18 y 31,08 GiB.
- Apple Silicon: M3/M5 Pro y Ultra con Metal 4.1 NAX o Metal 3.2 SIMD; el pack 4.6bpw-nax cabe en M5 Pro con 64K de contexto usando 44,1 GiB.
- NVIDIA: Blackwell sm_12x (DGX Spark GB10) y Volta sm_70 (Tesla V100-32GB); no se mencionan packs para Ampere, Ada ni Hopper.
- AMD: Strix Halo gfx1151 con ROCm/HIP; el pack 4.6bpw-gfx115x reduce el pico GTT de 38,46 a 24,70 GiB con `--policy kv=host`.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPUs consumer; los objetivos declarados son hardware profesional o de borde específico.
- Despliegue: runtime TensorFold (rama sioq, tag sioq-v0.9.8) y herramienta gilby/sioq v0.9.8; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos de arranque de 4,5 s (sm_121a-full), 6,8 s (nax-hq) y 6,9 s (sm70-full); throughputs de hasta 3.794 tok/s en pp8K (7.6bpw-NVFP4 en GB10) y 301,2 tok/s en c=32 (7.3bpw-gfx115x).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa natural sería con el modelo base Qwen/Qwen4-35B-A3B en BF16 y con cuantizaciones estándar (GGUF, AWQ, GPTQ) del mismo modelo, pero no hay cifras de esos formatos en la card. Se indica "no disponible".

## Limitaciones y advertencias

- Los formatos SIOQ0001 son propietarios y requieren el runtime TensorFold y la herramienta gilby/sioq; no son compatibles con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- No se declara la longitud de contexto oficial del modelo; las cifras de 1M o 768K corresponden a pruebas concretas de packs, no a especificaciones garantizadas.
- Los benchmarks reportados son métricas internas del autor (`quality_suite` de 228 ítems) y no benchmarks estándar revisados por terceros; deben interpretarse con cautela.
- El repositorio ocupa 505,0 GB, lo que implica requisitos de almacenamiento considerables si se descargan varios packs.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo Qwen4-35B-A3B original antes de uso comercial.
- Los packs están orientados a hardware muy específico (Apple NAX, Blackwell sm_12x, Volta sm_70, Strix Halo gfx1151); su uso en otras GPUs no está soportado según la card.
- El número de descargas (237) y likes (0) es bajo, lo que sugiere poca validación comunitaria de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Herramienta sioq v0.9.8: https://github.com/gilby/sioq/releases/tag/v0.9.8
