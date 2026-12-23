# OpenSiOQ/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview (SiOQ v0.9.8) es un repack cuantizado del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por OpenSiOQ bajo el formato propietario SiOQ (`SIOQ0001`, `P3_INT8_EXACT`) y servido en modo zero-copy con mmap mediante el runtime TensorFold (rama `sioq`, etiqueta `sioq-v0.9.8`). El modelo subyacente es un transformer hibrido de 72 capas con GDP (gated delta product), atencion DSA (DeepSeek Sparse Attention), una capa MoE de 512 expertos, decodificacion especulativa MTP-3 y un encoder de vision Pixtral de 30 capas, con 100.16B parametros totales, aproximadamente 7B activos y una ventana de contexto maxima de 1M tokens.

El repack reduce el peso de los 174.6 GB del repositorio a unos 54.18-54.19 GiB por variante mediante una receta de cuantizacion mixta que preserva los expertos enrutados en MXFP4 sin perdida y comprime atencion, indexer y salida a HI6 con LUT int8. Se distribuyen tres variantes de ABI de hardware con pesos logicos identicos bit a bit (`weights_sha256 = 5b18d8ce...`): Apple Silicon (Metal 4.1 NAX), NVIDIA Blackwell / DGX Spark GB10 (`sm_121a`) y AMD Strix Halo (`gfx1151`, con soporte HIP previsto para una version posterior).

La relevancia actual reside en que permite ejecutar un modelo MoE multimodal de 100B con contexto de 1M tokens en hardware de consumo o estaciones compactas (M5 Ultra, DGX Spark GB10), con decodificacion especulativa verificada en produccion y benchmarks de calidad publicados (88.2-88.6% en `quality_suite` de 228 pruebas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 72 capas con GDP (gated delta product), atencion DSA (DeepSeek Sparse Attention), MoE de 512 expertos, MTP-3 y ViT Pixtral de 30 capas |
| Parametros totales | 100.16B (modelo base) |
| Parametros activos | ~7B (A7B, segun nomenclatura; dato exacto no disponible) |
| Longitud de contexto | 1M tokens maximos |
| Tipos de cuantizacion | SiOQ v0.9.8 (`P3_INT8_EXACT`): MXFP4 sin perdida en expertos enrutados y MTP, HI6 + LUT int8 de 64B en atencion/indexer/salida, HI6 uniforme en expertos compartidos y FFN denso, BF16/FP32 sin perdida en embeddings, ViT Pixtral, routers y normas. ~4.6 bpw medidos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | SiOQ `SIOQ0001` v0.9.8 en shards (4 por variante), servido por TensorFold; incluye `SHA256SUMS`, `pack_receipt.json`, `params.json`, `tekken.json` y `LICENSE.md` |

## Arquitectura y entrenamiento

El modelo base combina 72 capas con GDP (gated delta product) y atencion DSA para manejar contextos de hasta 1M tokens, una capa MoE de 512 expertos que activa solo una fraccion de los 100.16B parametros totales, decodificacion especulativa MTP-3 (multi-token prediction con 3 cabezas) y un encoder de vision Pixtral de 30 capas para entrada image-text-to-text. El repack SiOQ v0.9.8 cubre 1,415 tensores: 58 tensores de expertos enrutados y MTP (93.3% de los parametros) en MXFP4 (`E2M1` + `UE8M0`, paso directo con 0 escalas `0xFF`), 177 tensores de atencion/indexer/salida (2.8%) en HI6 + LUT int8 de 64B con rotacion `ROT_H128` (SQNR 32.13-32.19 dB), 96 tensores de expertos compartidos/FFN denso/`wo_gate` (1.2%) en HI6 uniforme (SQNR 31.73-31.74 dB) y 1,084 tensores en BF16/FP32 sin perdida.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable del repack es el formato zero-copy mmap con ABI de hardware especifico (alineacion de 16 KiB en Apple NAX y 4 KiB en NVIDIA sm_121a y AMD gfx1151), lo que permite cargar 54 GiB de pesos sin copias en memoria, junto con soporte de decodificacion especulativa Tree-MTP y DFlash-2.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text con encoder de vision Pixtral de 30 capas (verificado en CUDA con 18/18 sondas PASS).
- Razonamiento extendido con contexto de hasta 1M tokens mediante atencion DSA (verificado con pruebas NIAH a 128K y 256K, 2/2 PASS).
- Decodificacion especulativa: MTP-3 lineal por defecto, Tree-MTP opcional (`TF_NEMOCHONK_SIOQ_TREE_MTP=1`) y DFlash-2 en vivo con paridad SHA a `T=0`.
- Capacidad MoE de 512 expertos con ~7B parametros activos, orientada a throughput alto en inferencia.
- Soporte multilingue: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo acepta entradas image-text-to-text con contexto de 1M tokens, lo que permite procesar informes extensos con figuras, tablas o capturas en una sola pasada sin troceado.
- Asistente multimodal en estacion de trabajo local: con la variante `4.6bpw-nax` en Apple M5 Ultra (54.19 GiB, prefill pp16K a 6,174 tok/s), se puede desplegar un asistente que combine vision y texto en un equipo de sobremesa sin GPU dedicada.
- Procesamiento de imagenes en servidor Blackwell: la variante `4.6bpw-sm12x` con CUDA Pixtral 30L ViT (18/18 sondas PASS, 401 ms a 224x224 y 587 ms a 560x280) es adecuada para pipelines de extraccion de informacion de imagenes en DGX Spark GB10.
- Generacion de codigo y matematicas de baja latencia: la decodificacion especulativa MTP-3 y Tree-MTP eleva el throughput a 236.6 tok/s en deterministas y 251.5 tok/s en JSON en M5 Ultra, util para autocompletado y generacion de scripts en entornos interactivos.
- Recuperacion aumentada sobre corpus masivos: la ventana de 1M tokens con DSA verificada en NIAH permite pasar documentos completos (manuales tecnicos, expedientes) sin fragmentacion, reduciendo errores de recuperacion.
- Evaluacion de calidad en pipelines de CI: el repack incluye `quality_suite` de 228 pruebas (201/228 en M5 Ultra, 202/228 en DGX Spark GB10) y `sioq-bench lite` (46/62, 74.6% macro), lo que permite integrar comprobaciones de regresion de calidad en el despliegue.
- Inferencia en hardware AMD Strix Halo: la variante `gfx1151` esta verificada a nivel de ABI y de integridad de pesos, aunque el soporte de runtime HIP esta previsto para una version posterior.

## Benchmarks y rendimiento

| Plataforma / SKU | quality_suite (228) | sioq-bench lite | Decodificacion especulativa | Prefill | Vision y DSA 1M |
|---|---:|---:|---|---|---|
| Apple M5 Ultra (`4.6bpw-nax`, NAX) | 201/228 (88.2%) | no disponible | MTP-3 lineal: c=1 codigo 156.7 / matematicas 159.8 (media 152.6); Tree-MTP: det 236.6 (+22.8%), json 251.5 (+12.7%), arith 156.3 (+7.1%); DFlash-2: math 155.5, c=4 217.3, det 229.0-237.7, json 239.6-248.4 (100% paridad SHA a T=0) | pp16K: 6,174 tok/s | Pixtral 30L 2/2 PASS; 1M DSA boot 5.6-5.8 s (79.2-79.7 GiB wired, 0 swapouts) |
| NVIDIA DGX Spark GB10 (`4.6bpw-sm12x`, `sm_121a`) | 202/228 (88.6%) | 46/62 (74.6% macro, 90.2% comp) | MTP-3: c=1 42.0-46.7 tok/s, c=4 72.4 tok/s (65.1% acc); -2.05 GiB VRAM con correccion de scratch `max_n` (2.15 GiB a 96 MiB) | pp32K: 1,840 tok/s | CUDA Pixtral 30L ViT (18/18 sondas PASS; 224x224 401 ms, 560x280 587 ms, multi-imagen, 12/12 edge sweep, 0 B spills, +3.11 GiB VRAM solo al activar, paridad texto OFF==ON); 1M DSA 128K/256K NIAH 2/2 PASS |
| AMD Strix Halo (`4.6bpw-gfx115x`, `gfx1151`) | no disponible | no disponible | no disponible (runtime HIP previsto para version posterior) | no disponible | no disponible |

Nota: los benchmarks corresponden a la cuantizacion SiOQ v0.9.8, no al modelo base en BF16; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 54.18-54.19 GiB por variante (4 shards, ~4.6 bpw medidos); el repositorio completo ocupa 174.6 GB.
- Apple Silicon: variante `4.6bpw-nax` para Metal 4.1 NAX en M5 Ultra; 1M DSA ocupa 79.2-79.7 GiB wired con 0 swapouts.
- NVIDIA: variante `4.6bpw-sm12x` para Blackwell / DGX Spark GB10 (`sm_121a`); con vision activada suma +3.11 GiB de VRAM; la correccion de scratch `max_n` reduce el uso en 2.05 GiB (de 2.15 GiB a 96 MiB).
- AMD: variante `4.6bpw-gfx115x` para Strix Halo `gfx1151`; ABI verificada, runtime HIP pendiente.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni otras GPU consumer; el modelo requiere ~54 GiB de pesos, por lo que no cabe en GPU de 24 GB.
- Opciones de despliegue: runtime TensorFold (rama `sioq`, etiqueta `sioq-v0.9.8`) con carga zero-copy mmap; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: DGX Spark GB10 con MTP-3 alcanza 42.0-46.7 tok/s a c=1 y 72.4 tok/s a c=4; prefill pp32K a 1,840 tok/s. Apple M5 Ultra con Tree-MTP alcanza 236.6 tok/s en deterministas y 251.5 tok/s en JSON; prefill pp16K a 6,174 tok/s. Vision CUDA: 401 ms a 224x224 y 587 ms a 560x280.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (SiOQ, este repack) | 100.16B totales, ~7B activos | 1M | apache-2.0 | Hugging Face, 55 descargas, formato SiOQ/TensorFold | Repack cuantizado ~4.6 bpw, 54.18 GiB por variante |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100.16B totales, ~7B activos | 1M | apache-2.0 (segun el repack) | Hugging Face (referenciado como modelo base) | Pesos sin cuantizar; requisitos de hardware no disponibles |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion SiOQ v0.9.8 introduce perdida controlada en atencion/indexer/salida y FFN denso (HI6, SQNR 31.73-32.19 dB); los expertos enrutados mantienen MXFP4 sin perdida, pero el rendimiento puede diferir del modelo base en BF16.
- La variante AMD `4.6bpw-gfx115x` solo esta verificada a nivel de ABI e integridad de pesos; no hay runtime HIP operativo en esta version, por lo que no es desplegable en produccion sobre Strix Halo.
- No se especifican idiomas soportados; el comportamiento multilingue no esta documentado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia apache-2.0 declarada en el repack, pero la model card del modelo base no se incluye en la informacion proporcionada; conviene verificar las condiciones del modelo base antes de uso comercial.
- El formato SiOQ `SIOQ0001` es propietario y requiere el runtime TensorFold (rama `sioq`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- La variante Apple requiere Metal 4.1 NAX (M5 Ultra) y la variante NVIDIA requiere `sm_121a` (Blackwell / DGX Spark GB10); otras GPU no estan soportadas segun la informacion disponible.
- Con 55 descargas y 0 likes, el modelo tiene adopcion muy baja; no hay evidencia de uso en produccion fuera de las pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/NemoChonk-Nano-95B-A7B-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime TensorFold (rama `sioq`, etiqueta `sioq-v0.9.8`): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio DFlash-2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
