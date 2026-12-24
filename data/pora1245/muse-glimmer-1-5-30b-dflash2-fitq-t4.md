# pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4 es una cuantizacion en formato FITQ 1.0 del drafter DFlash-2 del modelo Muse-Glimmer-1.5-30B-assistant, publicado por el usuario pora1245. No es un modelo generativo autonomo: es el componente de decodificacion especulativa que propone tokens candidatos para acelerar la inferencia del modelo base de 30B en configuraciones greedy sin perdida (verificacion por coincidencia exacta de token ID).

El artefacto ocupa 1.496.082.624 bytes (1,393 GiB) en disco y contiene 81 tensores fuente en un unico fichero `drafter.fitq`, con escalas FP16 finitas y sin multiplicaciones matriciales 2D en BF16 (ruta libre de cuBLASLt). Se distribuye con licencia Apache-2.0 e incluye sumas de verificacion SHA-256.

Su relevancia radica en la eficiencia: junto con el runtime HDLab Lightning (instalacion de 19,0 MiB en Windows sm_120 y 54,8 MiB en Linux sm_80/sm_86), permite co-ubicar el modelo verificado `t3` (9,424 GiB) y el drafter (1,393 GiB) en una GPU de 12 GB, algo inviable con stacks PyTorch/vLLM convencionales. El autor recomienda la variante `t2` para GPUs de 12 y 16 GB y reserva esta `t4` para entornos con VRAM abundante (24 GB o mas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (transformador ligero con proyecciones convolucionales y proyeccion oculta); arquitectura completa del modelo base no disponible |
| Parametros totales | No disponible (el artefacto pesa 1,393 GiB en cuantizacion FITQ t4; el modelo base asociado tiene 30B) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible como valor fijo; el drafter opera con profundidad de borrador 15 tokens sobre la ventana KV del modelo base (107.776 tokens KV en la variante t2) |
| Tipos de cuantizacion | FITQ 1.0 con almacenamiento `exact:32`, `packed:36 (t4)`, `plain8:13` y `signs:36`; 724.608 escalas FP16 finitas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (`drafter.fitq`, TP=1), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El fichero contiene los pesos de un drafter DFlash-2 destinado a decodificacion especulativa: propone secuencias de tokens que el modelo base verifica de forma exacta en modo greedy. Segun la model card, los pesos activos en GPU suman 1.426,8 MiB (1,393 GiB): 1.219,3 MiB en `packed:t4` (5 capas mas `fc`, 36 tensores), 206,7 MiB en `plain8` (13 tensores, `rot=(1,1)`) y 0,7 MiB en `exact:BF16` (32 normas y sesgos). El modelo base declarado es meta-models/Muse-Glimmer-1.5-30B-assistant, con un pairing generico `muse_glimmer` (`config_sha256=31b40c168a3f00c9`).

La cuantizacion FITQ introduce codebooks auxiliares (`predecessor_codebook` de forma [202048, 256] y `successor_codebook` de la misma forma) y kernels de convolucion cuantizados. La calidad de los grupos auxiliares `plain8` frente a la referencia BF16 se documenta con SQNR: 41,73 dB (coseno 0,999966) para el codebook predecesor, 38,53 dB (coseno 0,999930) para el sucesor, 38,24–39,56 dB para los 10 tensores `conv.kernel_projection.weight` y 36,62 dB para `hidden_projection.weight`. No se proporcionan datos sobre el corpus de entrenamiento del drafter ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo Muse-Glimmer-1.5-30B-assistant, con verificacion greedy sin perdida (lossless).
- Borrador de profundidad configurable (se reportan mediciones con profundidad 15) y verificacion exacta por token ID.
- Soporte de decodificacion multi-slot por lotes (`C=1` a `C=12`) en el servidor HTTP de HDLab Lightning.
- Compatibilidad con cuantizacion de KV `RhtInt8Kv` y con embebidos en host (`HDLAB_GLIMMER_HOST_EMBED=1`).
- Rail de ejecucion sin `cuBLASLt` (cero matmuls 2D en BF16), pensado para minimizar el uso de librerias externas de NVIDIA.
- Tasas de aceptacion greedy documentadas: 6.875 / 6.412 / 6.269 / 6.000 para `C=1, 2, 3, 4` respectivamente, identicas a la variante `t2`.
- No se documentan capacidades de razonamiento, vision, audio, tool calling ni agentes; al ser un drafter, dependen del modelo base.

## Casos de uso

- Aceleracion de inferencia greedy en produccion: emparejar este drafter con el `t3` (9,424 GiB) reduce el coste monetario por consulta, con 159,89 tok/s en RTX 3060 12 GB y 288,93 tok/s en RTX 5080 16 GB en `C=1`, frente a 5,47 veces de speedup en `C=1` en Linux.
- Servidores HTTP multi-usuario: con `C=2` se obtienen 423,32 tok/s agregados (211,66 tok/s por usuario) en RTX 5080 16 GB y 193,03 tok/s (96,52 tokenes por usuario) en RTX 3060 12 GB, con verificacion exacta.
- Despliegue en estaciones con GPU Ampere de 80 GB: el servidor HTTP en vivo sobre prosa coreana (temperatura 0,75, sin cache de prefijo) alcanza 137,0 tok/s con `C=1`, 82,6 tok/s/usuario con `C=2`, 47,8 tok/s/usuario con `C=4` y 34,2 tok/s/usuario con `C=8` (274 tok/s de decodificacion pura, 9,40M tokens KV con `n_active=8`).
- Entornos con restricciones de instalacion: al depender solo de `libcudart` en Linux y de ninguna DLL externa de NVIDIA en Windows, se puede desplegar en imagenes contenedor reducidas (19,0 MiB de instalacion) sin pilas PyTorch, Triton ni cuDNN.
- Evaluacion de calidad de cuantizacion: las metricas SQNR y coseno de los grupos auxiliares sirven para validar que la degradacion frente a BF16 es despreciable antes de migrar produccion al formato FITQ.
- Integracion en pipelines de generacion masiva por lotes (batch offline): el modo `C=8` y `C=12` (348,21 tok/s con 29,02 por usuario, 768/768 en RTX 5080) permite procesar grandes volumenes de texto en una sola GPU.
- Entornos de pruebas en 24 GB o mas: el autor indica que esta variante `t4` es la adecuada cuando la VRAM es abundante, reservando `t2` (0,798 GiB, 43% mas pequena) para 12 y 16 GB.

## Benchmarks y rendimiento

Tasa de aceptacion y rendimiento del drafter comparado con la variante recomendada `t2-ldlq` (RTX 3060 12 GB, `t3`, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, profundidad 15, 64 tokens de salida por usuario, greedy, `post_seal_alloc_calls = 0`, `chunk=128`):

| Drafter + modo | GPU W total | C=1 (tok/s / acc / KV) | C=2 | C=3 | C=4 |
|---|---:|---|---|---|---|
| t2-ldlq (`cb1`, recomendado) | 10.369 MiB | 166,70 / 6,875 / 107.776 | 222,68 / 6,412 / 107.776 | 228,90 / 6,269 / 107.776 | 267,63 / 6,000 / 107.776 |
| t2 sin LDLQ (`cb1`) | 10.369 MiB | 122,30 / 5,300 / - | 158,17 / 5,000 / - | 170,32 / 4,906 / 112.640 | 199,82 / 4,727 / 100.416 |
| t4 (`cb1`, codebook en RAM) | 10.980 MiB | 159,13 / 6,875 / 43.264 | 211,44 / 6,412 / 32.000 | 217,56 / 6,269 / 20.672 | 252,94 / 6,000 / 8.448 |
| t4 (`cb0`, codebook en VRAM) | 11.080 MiB | 159,55 / 6,875 / 16.704 | 211,75 / 6,412 / 16.704 | 217,96 / 6,269 / 5.376 | OOM |

Rendimiento medido del drafter `t4` emparejado con `t3` (greedy, verificacion exacta):

| GPU / SO | C=1 | C=2 | C=3 | C=4 | C=8 | C=12 |
|---|---|---|---|---|---|---|
| RTX 3060 12 GB (Linux, sm_86) | 159,89 (5,47x, mean_acc 6,875) | 193,03 (96,52/u) | 195,67 (65,22/u, 192/192, maximo en 12 GB) | - | - | - |
| RTX 5080 16 GB (WSL2, sm_120) | 288,93 (mean_acc 6,875) | 423,32 (211,66/u) | - | 466,05 (116,51/u) | 382,49 (47,81/u) | 348,21 (29,02/u, 768/768) |

## Requisitos de hardware

- VRAM del drafter: 1.426,8 MiB de pesos activos en GPU (1,393 GiB) en formato FITQ `t4`; el total de GPU con `t3` medido es de 10.980 MiB con codebook en RAM y 11.080 MiB con codebook en VRAM.
- Acoplamiento completo: la co-ubicacion de `t3` (9,424 GiB) mas el drafter (1,393 GiB) cabe en 12 GB gracias a una sobrecarga de runtime de 78–240 MiB (frente a ~1,0–4,0 GiB en PyTorch/vLLM).
- GPUs probadas: RTX 3060 12 GB (Linux, sm_86), RTX 5080 16 GB (WSL2, sm_120) y Ampere de 80 GB (servidor HTTP).
- El autor recomienda `t2` (0,798 GiB, 1,496 GB en disco, un 43% menor) para GPU de 12 y 16 GB, y esta `t4` para 24 GB o mas.
- Opciones de despliegue: runtime HDLab Lightning (Apache-2.0), que no depende de PyTorch, Triton, cuBLAS/cuBLASLt, cuDNN ni NCCL; en Linux solo requiere `libcudart`.
- Latencia y rendimiento: 159,89 tok/s (RTX 3060, C=1, 5,47x), 288,93 tok/s (RTX 5080, C=1) y 466,05 tok/s (RTX 5080, C=4, 116,51 tok/s/usuario); en servidor HTTP Ampere 80 GB, 137,0 tok/s (C=1) y 82,6 tok/s/usuario (C=2, +72% frente a batch puro).
- Huella en disco del runtime: 19,0 MiB (Windows sm_120) y 54,8 MiB (Linux sm_80; sm_86), un 99% menor que `pip install vllm` mas PyTorch/CUDA (~6–8 GB).

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. La unica comparacion documentada es interna entre variantes del mismo drafter:

| Variante | Tamano | Tasa de aceptacion greedy | VRAM recomendada | Notas |
|---|---|---|---|---|
| FITQ `t4` (este) | 1,393 GiB | 6,875 / 6,412 / 6,269 / 6,000 | 24 GB o mas | Codebook en RAM o VRAM; `C=4` con `cb0` produce OOM en RTX 3060 12 GB |
| FITQ `t2-ldlq` | 0,798 GiB (-43%) | Identica (6,875 / 6,412 / 6,269 / 6,000) | 12 y 16 GB | Recomendada por el autor; 107.776 tokens KV en `C=4` |
| FITQ `t2` sin LDLQ | 0,798 GiB | 5,300 / 5,000 / 4,906 / 4,727 | 12 y 16 GB | Menor aceptacion y mas tokens KV en `C=4` |

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo autonomo: sin el modelo base `muse_glimmer` y el runtime HDLab Lightning no produce texto util.
- La tasa de aceptacion se degrada con temperatura mayor que 0: en prosa coreana estocastica (temperatura 0,75) se aceptan entre el 58% y el 73% de los tokens, por debajo de los benchmarks greedy sinteticos, porque la verificacion exige coincidencia exacta de token ID.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de alucinacion; al tratarse de un componente de inferencia, esos riesgos dependen del modelo base.
- La licencia Apache-2.0 del drafter se acompania de un `USAGE_POLICY.md` adicional que debe revisarse antes de uso comercial en produccion.
- Riesgo de OOM documentado: con el codebook en VRAM (`cb0`), `C=4` agota la memoria de una RTX 3060 12 GB.
- El repositorio no declara el pipeline de Hugging Face (`Pipeline: no disponible`), por lo que no es susceptible de carga directa con `transformers` o `vLLM` sin adaptar el formato FITQ.
- Sin descargas ni interacciones registradas en el momento de la consulta (0 descargas, 0 likes); la validacion de integridad debe hacerse con `sha256sum -c drafter.fitq.sha256` (SHA-256 `67df2b7552c681ba6f85c99d345ed8c1f03b63ed6f3f4f3a0a3babc5d9f7ff7c`).

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Variante recomendada para 12/16 GB: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime de inferencia: https://github.com/pora1245/hdlab-Lightning
