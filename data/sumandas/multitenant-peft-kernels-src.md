# sumandas/multitenant-peft-kernels-src

## Resumen

`sumandas/multitenant-peft-kernels-src` no es un modelo de lenguaje, sino un paquete de codigo fuente de kernels Triton publicados en el Hugging Face Kernel Hub (`repo_type="kernel"`). Lo desarrolla el usuario `sumandas` y agrupa dos librerias bajo licencia Apache 2.0: `chunked-topk-kl-ce`, centrada en una funcion de perdida de destilacion por chunks con Top-K KL y entropia cruzada sin asignar el tensor completo de logits `[N, V]`, y `multitenant-peft-kernels`, una suite de operadores PEFT y de steering para MoE dispersos con soporte multi-tenant.

La relevancia practica esta en que ambos paquetes son agnosticos al modelo y estan preparados para el Kernel Hub de Hugging Face (`kernel-builder` edicion 6, `[torch-noarch]`), con variantes compiladas verificadas para CUDA, ROCm, XPU, Metal y CPU. Incluyen pruebas de `compute-sanitizer` (memcheck y racecheck) y fuzzing en FP64, ademas de benchmarks medidos en A100 80GB (SM80) y RTX PRO 6000 Blackwell (SM120).

No se trata, por tanto, de pesos entrenados ni de un checkpoint: la ficha describe el paquete de kernels, sus capacidades tecnicas y su integracion en pipelines de entrenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de kernels Triton para PyTorch; no es un modelo neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | FP8 E4M3FN (LUT de 1 KB en L1 para inferencia en `apply_core_scale_delta_fp8`); BF16 en `apply_slot_mora`; soporte de FP32/FP64 en tests |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; distribucion como paquetes `kernel-builder` edicion 6 con `build.toml`, `torch-ext/` y variantes `build/torch-{cuda,rocm,xpu,metal,cpu}/` con `metadata.json` (SHA-256) y `symbols.json` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo. Se compone de dos subpaquetes de kernels Triton escritos para PyTorch y empaquetados con `kernel-builder` edicion 6 (`[torch-noarch]`), compatibles con `kernels==0.19.3`. El primero, `chunked-topk-kl-ce`, implementa una perdida de destilacion en tres pasadas por chunks sobre la LM-head: calcula KL dispersa Top-K y entropia cruzada con `logit_softcap`, un bucket residual de masa de probabilidad de cola y ponderacion por confianza por token, evitando la asignacion completa del tensor `[N, V]` de logits y eliminando condiciones de carrera.

El segundo, `multitenant-peft-kernels`, agrupa varios operadores: `apply_core_scale_delta` y su variante FP8 para escalado de canales agrupado indexado por experto en MoE dispersos (con atomicos de backward reducidos por warp y LUT FP8 E4M3FN de 1 KB en L1); `mora_compress`, `mora_decompress` y `apply_slot_mora` para compresion/descompresion MoRA con RoPE y SGMV autotunado; `fp8_slot_sgmv` y `slot_sgmv` para SGMV multi-tenant seguro con CUDA Graphs en SM75-SM120; y `slab_adamw_step` / `MultiTenantSlabOptimizer` para AdamW fusionado con mascara de slots. La validacion incluye `compute-sanitizer` (memcheck y racecheck) con cero errores y cero hazards en SM80 y SM120, fuzzing aleatorizado en FP64 con `N` en `{0..4097}`, dimensiones ocultas impares, strides no contiguos, 100 slots e IDs centinela/OOB (`-1`, `999`), y una prueba de estres de 1.000 repeticiones con CUDA Graph y 100 slots FP8 residentes con `max_abs_diff = 0.00e+00`.

## Capacidades

- Calculo de perdida de destilacion LM-head en chunks con Top-K KL dispersa y entropia cruzada, sin asignar el tensor `[N, V]` completo.
- Soporte de `logit_softcap`, bucket residual de masa de cola y ponderacion por confianza por token.
- Escalado de canales agrupado indexado por experto para MoE dispersos, en version estandar y FP8 E4M3FN.
- Compresion y descompresion MoRA con RoPE fusionada y SGMV autotunado.
- SGMV multi-tenant seguro con CUDA Graphs, con variantes BF16 y FP8.
- Optimizador AdamW fusionado multi-tenant con mascara de slots (`MultiTenantSlabOptimizer`).
- Compatibilidad con multiples backends: CUDA, ROCm, XPU, Metal y CPU.
- Agnostico al modelo: los kernels no dependen de una arquitectura concreta de red.
- Soporte de rango de arquitecturas GPU SM75-SM120.

## Casos de uso

- Destilacion de modelos de lenguaje a gran escala: `chunked-topk-kl-ce` permite calcular la perdida KL Top-K y CE sobre la LM-head por chunks, reduciendo el pico de memoria frente a materializar `[N, V]` completo, lo que facilita destilar modelos con vocabularios grandes en GPUs con VRAM limitada.
- Entrenamiento PEFT multi-tenant: `MultiTenantSlabOptimizer` y `slot_sgmv` permiten mantener multiples adaptadores LoRA/MoRA residentes en la misma GPU con actualizaciones enmascaradas por slot, util en plataformas que sirven varios clientes o tareas sobre un mismo modelo base.
- Serving de LoRA/MoRA con CUDA Graphs: `slot_sgmv` y `fp8_slot_sgmv` son seguros con CUDA Graphs en SM75-SM120, lo que permite capturar grafos de inferencia estables con adaptadores dinamicos por peticion.
- Steering de MoE dispersos: `apply_core_scale_delta` y `apply_core_scale_delta_fp8` aplican escalado de canales indexado por experto, util para ajustar el comportamiento de modelos MoE sin reentrenar los pesos base.
- Compresion de adaptadores MoRA: `mora_compress` y `mora_decompress` reducen el coste de almacenar y aplicar adaptadores de alto rango (`r_hat=768`) mediante RoPE fusionada y SGMV autotunado.
- Integracion en el Hugging Face Kernel Hub: los paquetes incluyen `build.toml`, `torch-ext/` y variantes compiladas verificadas, lo que permite distribuirlos y consumirlos via `kernels.get_local_kernel(...)` en pipelines de entrenamiento o inferencia.
- Aceleracion de operaciones de atencion a adaptadores en produccion: los benchmarks muestran hasta 17,86x en `apply_core_scale_delta` y 10,21x en `slot_sgmv` frente a PyTorch en RTX PRO 6000 SM120, lo que justifica su uso en rutas criticas de latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RTX PRO 6000 Blackwell (SM120):

| Kernel (RTX PRO 6000 SM120) | Latencia | Speedup vs. PyTorch |
|---|---:|---:|
| `apply_core_scale_delta` | 0,025 ms | 17,86x |
| `slot_sgmv` (LoRA `r=32`, Triton) | 0,128 ms | 10,21x |
| `apply_slot_mora` (`r_hat=768`, BF16) | 0,288 ms | 5,01x |
| `fp8_slot_sgmv` + MoRA (`r_hat=768`, FP8) | 0,273 ms | 4,67x (2,63 % de error relativo frente a BF16) |

Resultados de validacion:

| Prueba | Resultado |
|---|---|
| `compute-sanitizer --tool memcheck` (SM80 y SM120) | 0 errores |
| `compute-sanitizer --tool racecheck` (SM80 y SM120) | 0 hazards, 0 errores, 0 warnings |
| Fuzzing FP64 (`tests/test_kernels_prod.py`) | Superado con `N` en `{0..4097}`, dimensiones impares, strides no contiguos, 100 slots, IDs OOB y magnitudes extremas |
| Estres CUDA Graph (1.000 repeticiones, 100 slots FP8, `logit_softcap=30.0`) | `max_abs_diff = 0.00e+00` |

## Requisitos de hardware

- No aplica VRAM de modelo: el paquete son kernels, no pesos. El consumo de memoria depende del tensor de entrada y del numero de slots residentes (los tests usan 100 slots FP8).
- GPU validadas: A100 80GB (SM80) y RTX PRO 6000 Blackwell (SM120).
- Rango de arquitecturas soportadas: SM75-SM120 para `slot_sgmv` y `fp8_slot_sgmv`; el resto de kernels se validan en SM80 y SM120.
- Backends compilados disponibles: CUDA, ROCm, XPU, Metal y CPU.
- Despliegue: paquetes `kernel-builder` edicion 6 con `build.toml`, `torch-ext/` y variantes `build/torch-{cuda,rocm,xpu,metal,cpu}/`; consumo via `kernels==0.19.3` (`kernels.get_local_kernel(...)`, `kernels info`, `kernels describe-api`).
- Latencia y throughput medidos: ver tabla de benchmarks (0,025 ms a 0,288 ms por kernel en RTX PRO 6000 SM120).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de paquetes de kernels comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier uso como modelo seria incorrecto.
- Los benchmarks publicados corresponden a RTX PRO 6000 SM120; el rendimiento en otras GPU (incluida A100 SM80) no se cuantifica en la model card.
- La precision FP8 introduce un error relativo del 2,63 % frente a BF16 en `fp8_slot_sgmv` + MoRA, segun la propia model card.
- El paquete se presenta como "staged for publishing" en el Kernel Hub; el estado de publicacion final no se detalla.
- Depende de `kernels==0.19.3` y de `kernel-builder` edicion 6; versiones distintas de la libreria `kernels` pueden no ser compatibles.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- No se proporcionan datos de idiomas, contexto ni cuantizacion porque no aplican a un paquete de kernels.

## Enlaces

- Hugging Face: https://huggingface.co/sumandas/multitenant-peft-kernels-src
- Subpaquete `chunked-topk-kl-ce`: https://huggingface.co/sumandas/multitenant-peft-kernels-src/tree/main/chunked-topk-kl-ce
- Subpaquete `multitenant-peft-kernels`: https://huggingface.co/sumandas/multitenant-peft-kernels-src/tree/main/multitenant-peft-kernels
