# ryugyosoft/onwx-src

## Resumen

`ryugyosoft/onwx-src` no es un modelo de lenguaje con pesos entrenados, sino el repositorio de código fuente de los programas NPU (kernels y scripts de compilación) que utiliza la familia de aplicaciones y modelos `onwx` de ryugyosoft sobre la NPU XDNA2 de los procesadores AMD Ryzen AI. Incluye kernels en C++ con la AIE API, scripts de diseño en IRON / mlir-aie y scripts de generación y compilación que producen los artefactos `*.xclbin` e `insts*.bin` / `*.insts` distribuidos en los repositorios `onwx`, `onwx-music`, `onwx-dash` y los modelos `*-onwx`.

El repositorio cubre el stack completo de inferencia en NPU: decodificación de LLM (`plans/final.xclbin` para Qwen3.5/3.6/4, llm-jp, Bonsai 2 y LFM2.5), atención de prefill (`pfa_attention`), GEMM de expertos MoE, capas DeltaNet, verificación MTP (multi-token prediction), visión (ViT), DiT y VAE para `onwx-music`, y GEMM para `onwx-dash`. También documenta el estado de cada carpeta (disponible, parcial, recuperada o con build no verificado) y el historial de versiones de la aplicación desde 1.9.0 hasta 2.2.0.

Su relevancia radica en que expone cómo se ejecuta inferencia de LLM y modelos generativos directamente sobre la NPU integrada de AMD Ryzen AI sin depender de GPUs dedicadas, un nicho poco documentado en el ecosistema open source. La licencia es Apache 2.0, igual que el resto de la familia `onwx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de kernels NPU (AIE API en C++, IRON / mlir-aie) para AMD XDNA2 |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que ejecuta: Qwen3.5/3.6/4, Bonsai 2.5 27B, LFM2.5, llm-jp) |
| Tipos de cuantizacion | No especificado como cuantizacion de pesos; el código menciona expansión de pesos int4 (`dqg_at`, `dqg_dn`), versión ternaria y KV cache int8 en algunas rutas |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No aplica (el repo contiene fuentes C++/Python, scripts de build y, en los repos hermanos, `*.xclbin` e `insts*.bin`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino el código que compila los programas que se ejecutan en la NPU XDNA2 (AI Engines) de AMD Ryzen AI. Los kernels están escritos en C++ usando la AIE API y se integran mediante scripts de diseño IRON / mlir-aie; el entorno de compilación documentado es mlir-aie 1.3.4 (IRON), llvm-aie (Peano) y XRT sobre Linux (contenedor Ubuntu). El resultado son ficheros `*.xclbin` e `insts*.bin` / `*.insts` que se cargan desde la aplicación `onwx`.

Las carpetas cubren distintas etapas del pipeline de inferencia: decodificación (`xd_main`), atención de prefill (`pfa_attention`, con versiones `pfa3`, `pfa5r1`, `pfa5r2` y una versión de 64 bloques de 2026-12-07), pegamento de prefill (`pfx_glue`), GEMM de expertos MoE (`pfx_moe_mx`), DeltaNet (`pfx_deltanet`), expansión de pesos int4 y ternaria (`pfx_dq`), verificación MTP (`mtp_verify_moe`, `mtp_verify_q8`), visión ViT (`vision_mghl`), GEMM para `onwx-dash` (`halo_gemm`) y DiT/VAE para `onwx-music` (`music_xd`). Además, las carpetas `onwx190`, `onwx200`, `onwx210`, `onwx211` y `onwx220` recogen los cambios de la aplicación en cada versión, incluyendo el host Python (`ink_host.py`, `ink_npu.py`, `inkling.py`, `qsa.py`, `xdna.py`) y utilidades como el shim de XRT para Windows (`xdna_shim`).

El documento `RECOVERED_1207.md` describe la recuperación de código perdido a partir de registros de trabajo; el README distingue entre código disponible, parcial, recuperado, verificado (instrucciones idénticas byte a byte a las distribuidas) y con build no verificado.

## Capacidades

- Compilación de kernels NPU para AMD XDNA2 (Ryzen AI) mediante AIE API, IRON y mlir-aie.
- Generación de programas de decodificación de LLM para Qwen3.5/3.6/4, llm-jp, Bonsai 2 y LFM2.5.
- Programas de atención de prefill con varias versiones (`pfa3`, `pfa5r1`, `pfa5r2`, versión de 64 bloques).
- GEMM de expertos MoE (`mx_up`, `mx_dn`) y expansión de pesos int4 y ternaria.
- Atención DeltaNet para prefill (`dnp`, `dnr`).
- Verificación MTP (multi-token prediction) para Qwen3.6/4 y para un modelo de 9B con KV int8.
- Kernels de visión (ViT) y de generación de imagen/audio (DiT y VAE para `onwx-music`).
- GEMM para `onwx-dash` (`halo_gemm`).
- Código host en Python para orquestar NPU y CPU: solapamiento de chunks (`_layer_halves`, `_step_wave`), gestión de buffers (`_release`), QSA (`QsaDec`), hyper-connections en CPU con AVX-512, y shim de XRT para Windows.
- No es un modelo con tool calling, agentes ni capacidades multilingües propias; esas capacidades residen en los modelos que ejecuta.

## Casos de uso

- Desarrollo de kernels NPU para Ryzen AI: usar el repositorio como referencia para compilar kernels propios con AIE API e IRON, tomando como plantilla `pfx_gemm`, `pfa_attention` o `pfx_moe_mx`.
- Ejecución local de LLM en portátiles Ryzen AI: desplegar modelos Qwen3.5/3.6/4 o Bonsai 2 sobre la NPU integrada usando los `*.xclbin` generados a partir de `xd_main` y `pfa_attention`.
- Aceleración de MoE en NPU: reutilizar los kernels `mx_up`/`mx_dn` para modelos con mezcla de expertos y cuantización int4 o ternaria.
- Generación de imagen y audio en NPU: emplear `music_xd` (DiT, VAE y fusiones) para pipelines de `onwx-music` sin GPU dedicada.
- Verificación MTP y decodificación especulativa: usar `mtp_verify_moe` y `mtp_verify_q8` para validar tokens candidatos en la NPU y reducir latencia de generación.
- Integración de visión en pipelines NPU: reutilizar `vision_mghl` para ViT GEMM en tareas de imagen dentro de `onwx`.
- Investigación de rendimiento NPU/CPU: los scripts de test (`t_qd.py`, `t_qp.py`, `t_mv.py`, `t_sy.py`, `sim.py`) sirven para medir tiempos, sincronización y aciertos de MTP en Ryzen AI.
- Auditoría de kernels: el análisis de `aie::exp2` en `onwx200/q4f/step4/audit` documenta la aproximación usada por la librería de AMD, útil para evaluar precisión numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI (requisito principal; no es un repositorio ejecutable en GPU NVIDIA o CPU genérica).
- Entorno de compilación: Linux (contenedor Ubuntu) con mlir-aie 1.3.4 (IRON), llvm-aie (Peano) y XRT.
- En Windows se menciona un shim de XRT (`xdna_shim`) y pruebas en `a9/` para coexistencia con otros procesos NPU.
- VRAM: no aplica; el modelo no se ejecuta en GPU. La memoria utilizada es la del sistema y la memoria de la NPU.
- GPU recomendadas: no aplica (el objetivo es la NPU Ryzen AI).
- Opciones de despliegue: aplicación `onwx` (Python + interfaz web + `onwx/bin`), `onwx-music` y `onwx-dash`; los binarios NPU se distribuyen en los repositorios hermanos.
- Latencia y throughput: no disponibles en la información proporcionada; existen scripts de test para medirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ryugyosoft/onwx-src` | Fuentes de kernels NPU (AIE API, IRON, mlir-aie) | AMD XDNA2 (Ryzen AI) | Apache 2.0 | Hugging Face |
| `ryugyosoft/onwx` | Aplicación y binarios NPU | AMD XDNA2 (Ryzen AI) | Apache 2.0 | Hugging Face |
| `ryugyosoft/onwx-music` | Aplicación de audio/imagen en NPU | AMD XDNA2 (Ryzen AI) | Apache 2.0 | Hugging Face |
| `ryugyosoft/onwx-dash` | Aplicación con GEMM NPU (`halo_gemm`) | AMD XDNA2 (Ryzen AI) | Apache 2.0 | Hugging Face |

No se dispone de información sobre proyectos comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de LLM ni usarse directamente para inferencia sin compilar los kernels y disponer de la aplicación `onwx`.
- Requiere hardware AMD Ryzen AI con NPU XDNA2; no funciona en GPU NVIDIA, Apple Silicon ni CPU convencional.
- El entorno de compilación está fijado a versiones concretas (mlir-aie 1.3.4, llvm-aie/Peano, XRT) y a Linux (contenedor Ubuntu); los scripts contienen rutas del entorno del autor (`/work`, `%USERPROFILE%\...`) que deben corregirse.
- Varias carpetas están marcadas como "parcial", "recuperada" o "build no verificado" (por ejemplo `mtp_verify_moe`, `mtp_verify_q8`, `prefill_q8`, `bonsai2_pkg`); no se garantiza que compilen sin ajustes.
- El código se ha recuperado tras un incidente en la carpeta de trabajo (`RECOVERED_1207.md`); aunque parte está verificada byte a byte, otras rutas no lo están.
- Los scripts de test (`q_*.ps1`, `t_*.py`) se incluyen tal cual estaban en el entorno de trabajo, sin limpieza ni parametrización.
- La licencia Apache 2.0 permite uso comercial, pero el código de terceros incluido (por ejemplo `lut_based_ops.h` de AMD) mantiene su propia licencia Apache-2.0 WITH LLVM-exception.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque el repositorio no contiene un modelo entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/onwx-src
- Aplicación `onwx`: https://huggingface.co/ryugyosoft/onwx
- README en inglés: README_en.md (referenciado en el repositorio)
- Documento de recuperación: RECOVERED_1207.md (referenciado en el repositorio)
- Repositorios hermanos mencionados: `ryugyosoft/onwx-music`, `ryugyosoft/onwx-dash` y los modelos `*-onwx`
