# xThr45hx/Tensor_G6-NPU-kernels

## Resumen

Tensor_G6-NPU-kernels no es un modelo de lenguaje, sino un conjunto de kernels y programas para la NPU del Google Tensor G6 (Pixel 11) que permiten ejecutar las multiplicaciones de matrices de cualquier modelo GGUF dentro de llama.cpp sin necesidad de compilar por modelo. El autor, xThr45hx, empaqueta en este repositorio los programas de tiles int4 e int8, los programas de atención y las tablas de layout de pesos (`.g6i4`) que consume el backend `GGML_G6NPU` de su proyecto `pixel-tensor-npu`.

La relevancia actual reside en que habilita la inferencia on-device de modelos Llama-3.2 (1B y 3B) en el NPU del Tensor G6 con un rendimiento medido de 10,18-10,22 t/s en Llama-3.2-3B con chaining y de 27,48-32,04 t/s en Llama-3.2-1B Q8_0, frente a 7,07-7,09 t/s y 21,57-22,10 t/s respectivamente sin chaining. El repositorio no contiene pesos de modelo (tamaño 0,0 GB) y su licencia es específica (`tensor-g6-npu-programs`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (kernels NPU para el Google Tensor G6, no un modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (la atención NPU opera en segmentos de 1024-16384 celdas según head dim; contextos mayores se segmentan a 4096 celdas y se fusionan en CPU) |
| Tipos de cuantizacion | int4 (tiles FMA con escalas por fila) e int8 (tiles 1024×1024 con activaciones hi/lo); atención con K int8 y V uint4 |
| Idiomas soportados | No disponible |
| Licencia | `tensor-g6-npu-programs` (other) |
| Formato de pesos | GGUF (los pesos se empaquetan a tiles `.g6i4` en tiempo de carga; los kernels se distribuyen como programas NPU y manifiesto `manifest.txt`) |

## Arquitectura y entrenamiento

El repositorio contiene programas de bajo nivel para la NPU del Tensor G6, no una red neuronal. Los tiles int4 (`t4fma_m8_loop`, `t4fma_m64_loop`, `t4k3_m8_loop`, `t4k3_m64_loop`) implementan `y = FC(x, w) + acc` con pesos int4 de 1024×2048 o 1024×3072 y escalas por fila, procesando 8 tokens en decodificación y 64 en prefill. Los programas `t4cmd_m8`/`t4cmd_m64` y `t4cmd2_m8`/`t4cmd2_m64` añaden una lista de comandos que encadena rejillas de tiles con operaciones de "glue" (RMSNorm con gamma, SwiGLU y rotación Hadamard) ejecutadas en el núcleo de control RISC-V de la NPU, con float de precisión simple y vectores de 512 bits. Los tiles int8 (`tile1024_r2_loop`, `tile1024_r16_loop`, `tile1024_r128_loop`) ofrecen mayor precisión a 2× el tamaño de pesos y se seleccionan con `G6NPU_TILE_BITS=8` o `G6NPU_T8_MATCH=<regex>`.

El bucle de 212 bytes en el código de control DIVE recorre toda la rejilla Q × P de un matmul en una sola llamada NPU y acumula las slices K. El chaining permite ejecutar por capa `o + residual → RMSNorm → gate|up → SwiGLU → down + residual → RMSNorm → q|k|v` en una única llamada NPU, con modelos de hidden 3072 (Llama-3.2-3B) y hidden 2048 (Llama-3.2-1B). Los programas de atención cubren head dim 64 y 128, con layouts de KV heads desde kv=8 hasta 4×(8/kv) query heads por KV head (probados: 8/32 en LFM2.5 y 8/24 en Llama-3.2-3B). No hay datos de entrenamiento porque no es un modelo entrenado.

## Capacidades

- Ejecución de matmuls de pesos GGUF en la NPU del Tensor G6 sin compilación por modelo: cada peso se empaqueta a tiles int4 en la carga y se cachea en disco.
- Soporte de cuantización int4 (FMA con escalas por fila) e int8 (tiles 1024×1024 con activaciones hi/lo).
- Chaining de operaciones por capa en una sola llamada NPU: RMSNorm, SwiGLU, rotación Hadamard, residual y proyecciones q|k|v.
- Atención en NPU desde 1024 tokens cacheados (`G6NPU_ATTN_MIN`), con segmentos de 1024-16384 celdas para head dim 64 y 1024-4096 para head dim 128.
- Programas "lanes" (`attn*/L1_B1024`, `attn*/L1_B2048`) para atención de un token por debajo del segmento de 4096 celdas, usados en modelos con 8 KV heads.
- Compatibilidad con cualquier GGUF que llama.cpp pueda dequantizar; Q8_0 y F16 producen el mejor int4.
- No incluye pesos de modelo ni capacidades de generación propias: depende de llama.cpp y del backend `GGML_G6NPU`.

## Casos de uso

- Inferencia on-device de Llama-3.2-3B en Pixel 11: el backend ejecuta las matmuls en la NPU con chaining y alcanza 10,18-10,22 t/s de generación con un prompt de 822 tokens, adecuado para asistentes locales sin conexión.
- Inferencia de Llama-3.2-1B Q8_0 en Pixel 11: con chaining se miden 27,48-32,04 t/s y 34.713 llamadas NPU frente a 83.817 sin chaining, útil para respuestas interactivas de baja latencia en el dispositivo.
- Codificación de texto de modelos multimodal: los tiles int8 se usan para el text encoder de Qwen3-VL-8B en Tensor_G6-ImageGen-int8, donde la recuantización int4 de Q4_0 resultaba demasiado lossy.
- Ejecución de modelos con hidden 2048 y 3072: los programas `t4cmd2_*` y `t4cmd_*` cubren respectivamente Llama-3.2-1B y Llama-3.2-3B con una llamada NPU por capa.
- Modelos con 8 KV heads (LFM2.5 con layout 8/32, Llama-3.2-3B con 8/24): los programas de atención y las variantes "lanes" soportan estos layouts de KV.
- Despliegue con llama-server en Android: el comando documentado (`llama-server -m model.gguf -t 1 -tb 4 -C 0x3c --cpu-strict 1 -fa on --no-repack`) permite servir el modelo en el dispositivo con acceso root o uid en la allowlist de EdgeTPU.
- Cacheo de tiles empaquetados: la primera carga de un modelo 3B tarda ~20 s y las posteriores ~3 s gracias a `$HOME/.cache/g6npu` (`G6NPU_PACK_CACHE`).

## Benchmarks y rendimiento

| Modelo y prueba | Configuración | Resultado |
|---|---|---|
| Llama-3.2-3B, prompt 822 tokens + 256 generados | `-t 1 -tb 4`, sin chaining | 7,07 / 7,09 t/s |
| Llama-3.2-3B, prompt 822 tokens + 256 generados | `-t 1 -tb 4`, con chaining | 10,18 / 10,22 t/s (+44 %) |
| Llama-3.2-3B, prompt | sin y con chaining | ~195-200 t/s |
| Llama-3.2-1B Q8_0, prompt 822 tokens + 1024 generados | con chaining | 27,48 / 32,04 t/s |
| Llama-3.2-1B Q8_0, prompt 822 tokens + 1024 generados | sin chaining | 21,57 / 22,10 t/s |
| Llamadas NPU, Llama-3.2-1B Q8_0 | con vs sin chaining | 34.713 vs 83.817 |
| Precisión de glue ops en núcleo de control | RMSNorm + rotación | cos 1,0000000 frente a CPU; ~0,014 ms |
| Precisión de glue ops en núcleo de control | SwiGLU + rotación de 8192 valores | ~0,064 ms |
| Llama-3.2-3B con floor de frecuencia (`uclamp.min 850`) | `-t 1` | 10,0-10,4 t/s frente a 7,7-8,4 t/s sin floor |

Las mediciones se realizaron en Pixel 11 Pro XL, con batería al ~30 % (3B) y 47 → 44 % (1B). Con los mismos tiles de 3072 en ambos caminos, el texto greedy de 256 tokens es byte-idéntico.

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G6 (Pixel 11 / Pixel 11 Pro XL); no es ejecutable en GPU de escritorio ni en otras NPU.
- Acceso al dispositivo: root, o un uid de aplicación en la allowlist de EdgeTPU.
- Memoria: no disponible (el repositorio no incluye pesos; el consumo depende del GGUF cargado).
- Despliegue: llama.cpp con el backend `GGML_G6NPU` de `xThr45hx-npu/pixel-tensor-npu`; variables `G6NPU_KERNELS`, `G6NPU_ATTN`, `G6NPU_ATTN_MIN`, `G6NPU_CHAIN`, `G6NPU_TILE_BITS`, `G6NPU_T8_MATCH`, `G6NPU_PACK_CACHE`, `G6NPU_UCLAMP_MIN` y `LD_LIBRARY_PATH=/system/lib64:/vendor/lib64:$PREFIX/lib`.
- Hilos: `-t 1` para generación (con más hilos un worker OpenMP inactivo consume ~2 W medidos y calienta el teléfono); `-tb 4` para el prompt.
- Latencia y throughput: ver tabla de benchmarks (10,18-10,22 t/s en 3B con chaining; 27,48-32,04 t/s en 1B Q8_0 con chaining; ~195-200 t/s de prompt en 3B).
- Carga inicial: ~20 s para un modelo 3B la primera vez, ~3 s en cargas posteriores con caché.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado alternativas comparables de kernels NPU para Tensor G6 en la información disponible.

## Limitaciones y advertencias

- No contiene pesos de modelo: es un conjunto de kernels y tablas de layout; sin un GGUF y el backend `GGML_G6NPU` no produce texto.
- Licencia `tensor-g6-npu-programs` (other): las condiciones de uso comercial deben consultarse en el enlace de licencia del repositorio; no se detallan en la información proporcionada.
- Dependencia de hardware específico: solo funciona en la NPU del Tensor G6 (Pixel 11); no hay soporte para otras plataformas.
- Requiere acceso root o pertenecer a la allowlist de EdgeTPU del dispositivo.
- La atención NPU solo se activa a partir de 1024 tokens cacheados; por debajo se usa otro camino.
- Para head dim 128, los contextos mayores de 4096 celdas se ejecutan como segmentos fusionados en CPU, con la sobrecarga asociada.
- El chaining está limitado a modelos con hidden 2048 y 3072 en los programas incluidos.
- Con más de un hilo en generación, un worker OpenMP inactivo consume ~2 W y provoca calentamiento; se recomienda `-t 1`.
- Sin el floor de frecuencia (`uclamp.min 850`), los núcleos medios bajan a ~0,5 GHz durante las esperas de NPU y el rendimiento cae de 10,0-10,4 a 7,7-8,4 t/s en Llama-3.2-3B.
- La recuantización int4 de pesos Q4_0 puede ser demasiado lossy (documentado para el text encoder de Qwen3-VL-8B); en ese caso debe usarse int8.
- No se han publicado datos de sesgos, alucinación ni idiomas, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
- Repositorio GitHub del backend: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Licencia: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Modelo relacionado (text encoder int8): https://huggingface.co/xThr45hx/Tensor_G6-ImageGen-int8
