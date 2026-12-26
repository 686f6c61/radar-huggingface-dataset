# ryugyosoft/onwx-src

## Resumen

`ryugyosoft/onwx-src` no es un modelo de pesos, sino el repositorio de código fuente de los programas de NPU (AMD Ryzen AI, arquitectura XDNA2) que el proyecto onwx distribuye en forma de binarios `*.xclbin` e `insts*.bin` / `*.insts`. Lo mantiene el autor `ryugyosoft` y abarca los kernels en C++ con AIE API, los scripts de diseño IRON / mlir-aie y los scripts de generación y compilación empleados para construir dichos artefactos.

El repositorio documenta el soporte de una lista concreta de modelos ejecutados en NPU: Qwen3.5, Qwen3.6 y Qwen4, llm-jp-4.1 8B y llm-jp-4.2 8B, Bonsai 2 y 2.5 27B, LFM2.5 (`lfx`), Nemotron-Labs Cascade-3 30B-A3B (`nemotron_h`) y Loyal 6GB, además de los componentes de visión (ViT GEMM), audio/música (DiT y VAE de onwx-music) y el módulo Inkling. Incluye piezas de decodificación especulativa propias: MTP y DFlash 2 para el modelo de 9B con verificación de 8 tokens.

Su relevancia es de nicho pero alta para quien trabaje en inferencia local sobre NPUs de AMD: es una de las pocas fuentes públicas que muestra el flujo completo (convertir pesos GGUF o safetensors a int4/trit, aplicar GPTQ, empaquetar para el formato que lee la NPU y compilar kernels de atención, DeltaNet, MoE y GEMM con mlir-aie 1.3.4 e IRON). Todo el código se publica bajo Apache 2.0, con la salvedad de que los scripts conservan rutas del entorno del autor y algunos directorios son reconstrucciones desde registros de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de código fuente de kernels y scripts de compilación para NPU AMD XDNA2 (AIE API, IRON / mlir-aie) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No aplica (no es MoE; el repositorio contiene kernels para modelos MoE externos) |
| Longitud de contexto | No disponible (determinada por los modelos soportados, no por este repo) |
| Tipos de cuantizacion | int4 y trit/tri-valor en los scripts de conversión (GPTQ, "dew quant" `dqg_at` / `dqg_dn`), int8 KV en versiones recuperadas (`prefill_q8`, `mtp_verify_q8`), Q2_K en la ruta de Loyal 6GB |
| Idiomas soportados | No disponible (no aplica al repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | No contiene pesos; genera/procesa `*.xclbin`, `insts*.bin` y `*.insts`. Los scripts de conversión leen GGUF y pesos empaquetados para NPU |

## Arquitectura y entrenamiento

Los programas de NPU se escriben en C++ sobre AIE API y se especifican con scripts de diseño IRON / mlir-aie, compilados con mlir-aie 1.3.4, llvm-aie (Peano) y XRT dentro de un contenedor Linux (Ubuntu). El autor referencia un entorno de ejemplo en `pfa_attention/nas_pfa7/wenv.sh`. Las carpetas del repositorio cubren el decodificador principal del LLM (`xd_main`, con `plans/final.xclbin`), la atención de prompt (`pfa_attention`, incluyendo una versión de 64 bloques de 2026-12-07), el encolado de prompt (`pfx_glue`), GEMM de expertos MoE (`pfx_moe_mx`), GEMM de prompt (`pfx_gemm`), prompt de DeltaNet (`pfx_deltanet`), dequantización de pesos (`pfx_dq`), verificación MTP (`mtp_verify_moe`, `mtp_verify_q8`), GEMM de visión (`vision_mghl`), GEMM de onwx-dash (`halo_gemm`), DiT/VAE de onwx-music (`music_xd`), Inkling (`inkling_npu`) y un prototipo de prefill íntegramente en NPU (`poc_allnpu`).

No hay datos de entrenamiento porque no es un modelo de IA. La parte "de entrenamiento" del flujo es la calibración y cuantización: los scripts de `onwx241/llmjp42` incluyen calibración con segundos momentos (`calib.py`), GPTQ con rotación más int4 y empaquetado al orden de lectura de la NPU (`gptq_pack.py`, `q9_model.py`, `npu_host.py`), construcción y verificación del paquete (`mkpkg.py`, `chk.py`) y pruebas de divergencia KL (`x_kl.py`), velocidad (`x_spd.py`) y equivalencia bit a bit entre verificación de 2-4 tokens y decodificación token a token (`x_ver.py`). En `onwx230` aparecen además un GEMM int8/int4 en CPU con AVX-512 VNNI (`tools/nh_cpu`) y la partición de trabajo entre CPU y NPU para Mamba y atención.

Las versiones documentadas son 1.9.0 (2026-12-09), 2.0.0 (2026-12-10), 2.1.0 (2026-12-10), 2.1.1 (2026-12-11), 2.2.0 (2026-12-14), 2.3.0 (2026-12-21), 2.4.0 (2026-12-25) y 2.4.1 (2026-12-26). Varias carpetas están marcadas como "reconstruidas" tras la pérdida de un directorio de trabajo el 2026-12-07 (detalle en `RECOVERED_1207.md`); las marcadas como "confirmadas" reproducen las instrucciones distribuidas byte a byte, y las "compilación no verificada" (por ejemplo `mtp_verify_moe`, `mtp_verify_q8`, `prefill_q8`, `bonsai2_pkg`) todavía no se han recompilado ni comparado.

## Capacidades

- Compilación de kernels de atención, GEMM, GEMV y MoE para NPU AMD XDNA2 (Ryzen AI).
- Especificación de diseños de datos y rutas con IRON / mlir-aie y llvm-aie.
- Decodificación especulativa: verificación MTP (`ver.xclbin`) y DFlash 2 para el modelo de 9B con verificación de 8 tokens y lógica de selección frente a MTP.
- Prefill en NPU: atención de prompt (`pfa3`, `pfa5r1`, `pfa5r2`, versión de 64 bloques), GEMM de prompt, DeltaNet y fusión de capas (`pfx_glue`).
- Cuantización y empaquetado: GPTQ con rotación a int4, versión en trit, dequantización (`dq2`) y preparación de paquetes (`mkpkg.py`).
- Kernels especializados por dominio: ViT para imagen, DiT y VAE (con fusión) para generación musical, GEMM de onwx-dash.
- Flujos híbridos CPU/NPU: en Inkling se solapa el trabajo de CPU y NPU por mitades de bloque con dos hilos; en Nemotron se separa el experto en NPU y el resto en CPU (`nh_host.py`, `tools/nh_cpu`).
- Pruebas de validación de equivalencia: comparación byte a byte de `insts`, divergencia KL, velocidad y correspondencia bit a bit de la decodificación especulativa.

## Casos de uso

- Desarrollo y recompilación de runners de inferencia sobre Ryzen AI: un ingeniero que necesite modificar o recompilar `final.xclbin`, `vt.xclbin` o `ver.xclbin` dispone aquí del C++, los scripts IRON y los scripts de build necesarios.
- Puesta a punto de la ruta de decodificación especulativa en local: los scripts de `onwx240/dflash9b` (`conv_draft.sh`, `ref9.py`, `sim.py`, `host/`) permiten reproducir la verificación de 8 tokens y simular la elección entre DFlash y MTP antes de integrarla en el runtime.
- Cuantización de nuevos modelos de 8B al formato de la NPU: la secuencia documentada en `onwx241/llmjp42` (calibración, GPTQ rotado int4, empaquetado, comprobación KL) sirve de plantilla para llevar otro checkpoint de la misma familia.
- Integración de modelos MoE densos en NPU + CPU: `onwx230` muestra cómo repartir expertos (en NPU) y capas densas/Mamba/atención (en CPU) con AVX-512 VNNI, útil para portar un MoE tipo 30B-A3B con presupuesto de recursos ajustado.
- Reducción del consumo de memoria en modelos de 27B: `bonsai25_dec_vt` aporta el decodificador y la verificación MTP para Bonsai 2.5 27B ejecutados sobre NPU, un escenario típico de portátiles con memoria unificada y NPU dedicada.
- Generación de audio y música en local: `music_xd` contiene los kernels de DiT, VAE y su fusión usados por onwx-music, aplicables a pipelines de síntesis de audio sobre NPU sin GPU dedicada.
- Visión en NPU: `vision_mghl` implementa el GEMM del codificador ViT, reutilizable para tareas de visión en modelos multimodales locales.
- Homologación de resultados: las pruebas de `chk.py`, `x_kl.py` y `x_ver.py` permiten verificar que una recompilación del kernel no altera las salidas y que la decodificación especulativa coincide bit a bit con la decodificación token a token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo menciona mediciones cualitativas internas de velocidad y divergencia KL mediante scripts propios, sin cifras publicadas.

## Requisitos de hardware

- Obligatorio: NPU AMD Ryzen AI de arquitectura XDNA2. El repositorio está etiquetado con `amd`, `ryzen-ai`, `xdna2`, `npu`.
- Habilitación de CPU: se documenta el uso de instrucciones AVX-512 y AVX-512 VNNI en el código de host (`tools/nh_cpu`, `tools/ink_cpu`); no se especifica compatibilidad con CPU sin esas extensiones.
- Software: mlir-aie 1.3.4 (IRON), llvm-aie (Peano), XRT y Ubuntu en contenedor. No se indica versión de driver ni de runtime XDNA.
- VRAM: no aplica al repositorio; el código está pensado para ejecutar modelos que van de 6 GB (Loyal 6GB) a 30B-A3B y 27B, con parte de las capas en CPU.
- Opciones de despliegue: no es un modelo servible por vLLM, llama.cpp, Ollama ni TGI; sólo se documenta el runtime onwx junto con sus scripts en Python y el uso de `pyxrt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay en la información proporcionada repositorios comparables de kernels con los que establecer una tabla; los únicos elementos citados son los propios proyectos del autor (onwx, onwx-music, onwx-dash, los repos `*-onwx`) y la referencia a cabeceras de AMD bajo licencia MIT (`g2_seq.hpp`).

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, tokenizador ni benchmarks; buscar rendimiento de un LLM aquí no tiene sentido.
- Las rutas de los scripts conservan directorios del entorno del autor (`/work`, `%USERPROFILE%\...`); hay que adaptarlas antes de ejecutar nada.
- Los scripts de prueba (`q_*.ps1`, `t_*.py`) se incluyen en estado de trabajo, sin limpieza ni parametrización.
- Parte del código está reconstruido desde registros tras la pérdida de la carpeta de trabajo del 2026-12-07; los directorios marcados como "compilación no verificada" no han demostrado reproducir los binarios distribuidos.
- La reproducción byte a byte de los `insts` se afirma solo para los directorios marcados como "confirmados"; los `.xclbin` difieren en metadatos (fecha, etc.) incluso en los casos confirmados.
- Dependencia estricta de versiones concretas (mlir-aie 1.3.4, Peano, XRT) y de hardware XDNA2; no hay garantía de funcionamiento en otras revisiones de la NPU.
- No se documentan idiomas, sesgos, fiabilidad ni riesgos de alucinación propios, porque el comportamiento lo determinan los modelos externos que el runtime carga.
- La licencia Apache 2.0 permite uso comercial del código, pero el software de compilación subyacente (mlir-aie, llvm-aie, XRT) y las cabeceras de terceros tienen sus propias condiciones que hay que revisar por separado.
- El repositorio mezcla código con datos y artefactos propios de la NPU; no hay documentación independiente de instalación para usuarios externos más allá de las notas de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onwx-src
- Runtime onwx: https://huggingface.co/ryugyosoft/onwx
- Documento de reconstrucción: `RECOVERED_1207.md` (dentro del propio repositorio)
- README en inglés: `README_en.md` (dentro del propio repositorio)
- Captura del creador: 2026-12-07; última actualización: 2026-12-25.
