# OpenSiOQ/Qwen4-35B-A3B

## Resumen

OpenSiOQ/Qwen4-35B-A3B es una redistribucion cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por OpenSiOQ bajo el formato propietario SIOQ0001 v0.9.6. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos cuantizados directamente desde BF16 de referencia y organizados en packs alineados con el hardware, con carga zero-copy mediante mmap. El repositorio ocupa 256,2 GB e incluye siete subcarpetas con recetas de cuantizacion distintas dirigidas a Apple Silicon (Metal 4.1 NAX), NVIDIA Blackwell (sm_12x) y Volta (sm_70), y AMD Strix Halo (gfx1151 RDNA 3.5).

La relevancia de esta publicacion radica en que ofrece una unica release con multiples recetas de cuantizacion (CPT-I8, ROW_U4_G128, HSQ4, NVFP4, FP6_E2M3, entre otras) y un drafter especulativo DFlash2 opcional, todo ello con manifiestos SHA256SUMS para verificacion offline y un runner asociado (gilby/TensorFold). El modelo base es un MoE de 35B parametros con 3B activos, segun se deduce del sufijo A3B del identificador, aunque los detalles de arquitectura del modelo original no se detallan en la informacion disponible.

La licencia declarada es Apache 2.0 y el pipeline no esta disponible en la ficha de Hugging Face. El repositorio registra 112 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen/Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SIOQ0001 v0.9.6 con recetas CPT-I8, ROW_U4_G128, ROT_H128, SHARED_MOE_SEED, HSQ4-Unif-G8, NVFP4 (4/6 SoScale), FP6_E2M3, MXFP8, g64 affine 4/6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Packs SIOQ0001 v0.9.6 zero-copy mmap (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Los detalles concretos de la arquitectura del modelo original (numero de capas, dimensiones, atencion, datos de entrenamiento, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La contribucion de OpenSiOQ es exclusivamente de cuantizacion y empaquetado. La release SIOQ0001 v0.9.6 cuantiza los pesos desde BF16 de referencia a packs alineados con hardware y con carga zero-copy mediante mmap. Cada pack emplea una receta distinta segun el destino: por ejemplo, `3.3bpw-nax` usa MCKP por tipo de capa con CPT-I8, ROW_U4_G128, ROT_H128 y SHARED_MOE_SEED, con un reparto de bits por proyeccion (`down 3.51b > gate 3.30b > up 3.09b`) y un drafter MTP W4 criptograficamente vinculado; `4.6bpw-nax` combina HSQ4-Unif-G8 en los expertos enrutados con BF16 literal en dense, HC, atencion y lm_head; `7.6bpw-NVFP4` usa NVFP4 con SoScale 4/6 y FP6_E2M3 optimizado en L2; `7.3bpw-gfx115x` y `9.0bpw-gfx115x` emplean recetas g64 affine de 4/6/8 bits con layout_abi=4; `9.1bpw-FP6` usa FP6_E2M3 en MoE, MXFP8 en dense y BF16 sin perdida en lm_head. Ademas se incluye `DFlash2-L0`, un drafter especulativo lossless de 754 MiB para sm_12x y sm_70.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un LLM de proposito general; las capacidades especificas no se detallan en la informacion disponible.
- Codigo y matematicas: los resultados del quality_suite incluyen GSM8K (92-99/100 segun pack) y una categoria LC (8/8), lo que indica competencia en razonamiento matematico y tareas de codigo o logica.
- Instrucciones: todos los packs reportan 20/20 en la categoria Instr del quality_suite de 228 items.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: si, mediante drafter MTP W4 vinculado (packs nax) y DFlash2-L0 (packs sm_12x/sm_70), con paridad greedy de 0 bytes.
- Capacidades especiales: ningun modo thinking, vision o audio documentado en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: los packs `3.3bpw-nax` (31 GiB) y `4.6bpw-nax` (32 GiB) permiten ejecutar un MoE de 35B en equipos M5 Pro, Max y Ultra con carga zero-copy de 5,0 s y throughput de 28,7 tok/s a concurrencia 1 en M5 Pro, escalando a 908,2 tok/s en prefill de 4K.
- Servicio de alta concurrencia en Apple Silicon: el pack `4.6bpw-nax` en M5 Ultra alcanza 744,7 tok/s a concurrencia 64 y 7.223 tok/s en prefill de 8K, adecuado para servir multiples sesiones simultaneas en un unico equipo.
- Despliegue en NVIDIA Blackwell (DGX Spark GB10): el pack `7.6bpw-NVFP4` con `DFlash2-L0` ofrece 158,7 tok/s a concurrencia 1 (pico 174,1) y 219,2 tok/s a concurrencia 4, con quality_suite de 202/228 (88,6%), el mejor resultado de la release.
- Despliegue en NVIDIA Volta (V100): el mismo pack `7.6bpw-NVFP4` reporta 196/228 (86,0%) y 146,5 tok/s a concurrencia 4, util para reutilizar hardware Volta en produccion.
- Inferencia en AMD Strix Halo (Radeon 8060S): los packs `7.3bpw-gfx115x` y `9.0bpw-gfx115x` permiten ejecutar el modelo en APUs con 301,2 tok/s a concurrencia 32 y prefill de 8K a 2.016 tok/s, con paridad greedy del 100% entre concurrencias 1 y 32.
- Evaluacion comparativa de recetas de cuantizacion: el quality_suite de 228 items y los manifiestos SHA256SUMS permiten reproducir y comparar recetas (CPT-I8, HSQ4, NVFP4, FP6_E2M3) sobre el mismo modelo base, util para investigacion en cuantizacion.
- Verificacion offline en entornos aislados: cada subcarpeta incluye SHA256SUMS para comprobar integridad sin conexion, adecuado para despliegues en redes restringidas.

## Benchmarks y rendimiento

Resultados del quality_suite de 228 items reportados por el autor:

| Pack | quality_suite | GSM8K | MMLU | Instr | LC | Hardware y throughput |
|---|---|---|---|---|---|---|
| 3.3bpw-nax | 188/228 (82,5%) | 96/100 | 64/100 | 20/20 | 8/8 | M5 Pro (20 nucleos): 28,70 tok/s c=1, 87,23 tok/s c=16, pp4K 908,2 tok/s |
| 4.6bpw-nax | 191/228 (83,8%) | 95/100 | 68/100 | 20/20 | 8/8 | M5 Ultra (80 nucleos): 164,5 tok/s MTP c=1, 744,7 tok/s c=64, pp8K 7.223 tok/s |
| 7.6bpw-NVFP4 | 202/228 (88,6%) | no disponible | no disponible | no disponible | no disponible | DGX Spark GB10: 158,7 tok/s DFlash2 c=1, 219,2 tok/s c=4, pp8K 3.794 tok/s |
| 7.6bpw-NVFP4 (V100) | 196/228 (86,0%) | no disponible | no disponible | no disponible | no disponible | V100: 146,5 tok/s c=4 |
| 7.3bpw-gfx115x | 189-190/228 (82,9-83,3%) | 92/100 | 69-70/100 | 20/20 | 8/8 | Radeon 8060S: 95,6 tok/s MTP c=1, 301,2 tok/s c=32, pp8K 2.016 tok/s |
| 9.0bpw-gfx115x | 189/228 (82,9%) | 97/100 | 64/100 | 20/20 | 8/8 | Radeon 8060S: 68,5 tok/s MTP c=1, 245,0 tok/s c=16, pp8K 1.966 tok/s |
| 9.1bpw-FP6 | 194/228 (85,1%) | 99/100 | no disponible | no disponible | no disponible | DGX Spark GB10: 106,7 tok/s math MTP, 161,8 tok/s c=4 |

El autor afirma que el pack `3.3bpw-nax` iguala a TFQ-4.60 y supera a FITQ-5.00, EXL3-5.13 y NVFP4 vLLM en el quality_suite, aunque no se aportan los valores numericos de esos comparadores en la informacion disponible. El drafter `DFlash2-L0` reporta una aceleracion de 2,78x a concurrencia 1 en GB10 (158,7 frente a 57,1 tok/s) con paridad greedy de 0 bytes.

## Requisitos de hardware

- VRAM/almacenamiento por pack: 31 GiB (`3.3bpw-nax`), 32 GiB (`4.6bpw-nax`), 32 GiB (`7.6bpw-NVFP4`), 31 GiB (`7.3bpw-gfx115x`), 40 GiB (`9.0bpw-gfx115x`), 39 GiB (`9.1bpw-FP6`) y 754 MiB adicionales para `DFlash2-L0`.
- Apple Silicon: M5 Pro, M5 Max y M5 Ultra con Metal 4.1 NAX; el pack `4.6bpw-nax` requiere M5 Pro o M5 Ultra.
- NVIDIA: Blackwell sm_12x (DGX Spark GB10, sm_121a) y Volta sm_70 (V100) para los packs NVFP4 y FP6.
- AMD: Strix Halo gfx1151 (Radeon 8060S) con ROCm/HIP para los packs gfx115x.
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU consumer en la informacion disponible; los packs estan dirigidos a los aceleradores citados.
- Opciones de despliegue: servido zero-copy por gilby/TensorFold (rama sioq); no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos packs.
- Latencia y throughput: ver tabla de benchmarks; la carga zero-copy en M5 Pro es de 5,0 s para el pack `3.3bpw-nax`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSiOQ/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | quality_suite 82,5-88,6% segun pack | Apache 2.0 | Hugging Face, 112 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (referenciado como base_model) |
| TFQ-4.60 | no disponible | no disponible | igualado por 3.3bpw-nax segun el autor | no disponible | no disponible |
| FITQ-5.00 | no disponible | no disponible | superado por 3.3bpw-nax segun el autor | no disponible | no disponible |
| EXL3-5.13 | no disponible | no disponible | superado por 3.3bpw-nax segun el autor | no disponible | no disponible |
| NVFP4 vLLM | no disponible | no disponible | superado por 3.3bpw-nax segun el autor | no disponible | no disponible |

Los comparadores citados (TFQ-4.60, FITQ-5.00, EXL3-5.13, NVFP4 vLLM) aparecen solo como referencias cualitativas en la model card; no se dispone de sus especificaciones ni de sus valores numericos.

## Limitaciones y advertencias

- El modelo base Qwen/Qwen4-35B-A3B no esta documentado en la informacion disponible: se desconocen contexto, idiomas, datos de entrenamiento y sesgos.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el quality_suite mide GSM8K, MMLU, instrucciones y LC, no fidelidad factual.
- La cuantizacion introduce perdida de calidad medible: el quality_suite oscila entre 82,5% y 88,6% segun pack, frente al modelo BF16 de referencia cuyo resultado no se reporta.
- Los packs estan atados a hardware concreto (Metal 4.1 NAX, sm_12x, sm_70, gfx1151); no hay soporte documentado para GPU consumer ni para CPU.
- El formato SIOQ0001 v0.9.6 no es estandar: requiere el runner gilby/TensorFold y no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La licencia Apache 2.0 se declara en la ficha, pero la licencia del modelo base Qwen/Qwen4-35B-A3B no se detalla en la informacion proporcionada; conviene verificar compatibilidad antes de uso comercial.
- El repositorio tiene 0 likes y 112 descargas, con fecha de creacion en diciembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.
- Los resultados de rendimiento y calidad son autoinformados por el autor; no se aportan evaluaciones independientes.
- El drafter DFlash2-L0 solo aplica a sm_12x y sm_70; en otros aceleradores no hay aceleracion especulativa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runner TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
