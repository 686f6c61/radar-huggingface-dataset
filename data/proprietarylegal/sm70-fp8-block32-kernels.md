# ProprietaryLegal/sm70-fp8-block32-kernels

## Resumen

`sm70-fp8-block32-kernels` es un conjunto de kernels de cuantización FP8 *weight-only* publicados por PLI Labs (el brazo de investigación abierta de Proprietary Legal Intelligence) para NVIDIA Volta (V100, SM70). No es un modelo de lenguaje en sí: es un paquete de parches, código Python/Triton y resultados de benchmark que permite ejecutar en tarjetas V100 checkpoints cuyos pesos están almacenados en FP8 E4M3 con una escala de potencia de dos (UE8M0) por cada bloque de 32 × 32, el formato denso de DeepSeek-V4.1-Flash (`weight_block_size: [32, 32]`, `scale_fmt: ue8m0`).

El problema que resuelve es concreto: Volta carece de tensor cores FP8, de modo que hasta ahora los checkpoints FP8 debían descomprimirse a FP16 en memoria (2 bytes por parámetro). Estos kernels mantienen los pesos en FP8 y los expanden a FP16 dentro del propio kernel, reduciendo el consumo a 1,0625 bytes por parámetro. Según las mediciones del autor con DeepSeek-V4.1-Flash en TP4, las proyecciones densas por capa y por GPU pasan de 63,5 MiB en FP16 a 33,7 MiB en FP8 block-32, con reducciones de tiempo de entre el 9 % y el 36 % en productos de tamaño decode (1 a 16 filas).

La relevancia es de nicho pero alta para quien tenga granjas de V100: el trabajo se fusionó en 1Cat-vLLM el 16 de noviembre de 2026 (PR #1021), proyecto renombrado a 1CatRT, y sirve de base a los despliegues Volta 12X y 8X AmPLIfy de DeepSeek-V4.1-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: kernels de cuantizacion FP8 weight-only para NVIDIA Volta (SM70) sobre vLLM / TurboMind / Triton |
| Parametros totales | No aplica (paquete de kernels) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 con escala UE8M0 (potencia de dos) por bloque de 32 × 32; expansion interna a FP16 con acumulacion FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica al paquete (los checkpoints objetivo usan `weight_block_size: [32, 32]`, `scale_fmt: ue8m0`); los pesos se almacenan en el layout B-operand de TurboMind SM70 |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal asociada: el repositorio distribuye código de inferencia. Contiene tres parches (`0001`, `0002`, `0003`) que añaden una familia de tiles TurboMind SM70 W8A16 `Config_E4M3` con `GroupSizeV=32` (M de 8 a 128), la función `fp8_sm70_prepare`, `fp8_gemm_sm70_out`, `fp8_sm70_dequantize_out` con soporte de `group_size=32`, el módulo `vllm/model_executor/layers/quantization/utils/sm70_fp8_block32.py` (empaquetado, GEMV en Triton, rutas TurboMind y de dequant, dispatch medido y custom op) y la integración en `fp8.py` para que los lineales con bloques `[32, 32]` en SM70 usen estos kernels.

Cada peso se almacena una sola vez en el layout de operando B de TurboMind para SM70: paneles de 32 filas `[N/32][K/8][32][8]`, con orden de bytes 0,2,1,3 dentro de cada bloque de 8 bytes, más una escala FP16 por cada 32 valores de K de cada fila. Tres kernels leen esa única copia, seleccionados por llamada dentro de la custom op opaca `torch.ops.vllm.sm70_fp8_block32_linear`: para M ≤ 2 (M ≤ 4 cuando N ≤ 1152) un GEMV en Triton que decodifica E4M3 con operaciones enteras (`(b & 0x7F) << 7 | (b & 0x80) << 8` produce el valor × 2^-8 en FP16) y acumula en FP32; hasta 16, 32, 64 o 128 filas según N y K, un kernel HMMA group-32 de TurboMind con acumulacion FP32; por encima de ese umbral, reconstrucción FP16 del peso más cuBLAS.

El punto técnico destacable es la exactitud: los valores E4M3 son múltiplos de 2^-9 con hasta 4 bits significativos y |v| ≤ 448, y para escalas 2^e con e ∈ [-14, 7] todo producto v × 2^e es representable exactamente en FP16. Por tanto los tres kernels multiplican exactamente los mismos pesos que la descompletización a FP16 en carga, y solo difieren en el orden de acumulación en FP32. El empaquetador rechaza explícitamente escalas fuera de esa ventana (448 × 2^8 desbordaría FP16), escalas que no sean potencias de dos y códigos NaN de E4M3; en vLLM, una capa cuyas escalas no pasen la comprobación se descomprime a FP16 en carga.

## Capacidades

- Ejecución de checkpoints FP8 E4M3 block-32 en GPUs Volta (V100, SM70) sin tensor cores FP8.
- Reducción de la huella de pesos de 2 bytes a 1,0625 bytes por parámetro (escala FP16 compartida por cada 32 valores de K de cada fila).
- Dispatch automático entre tres rutas según el número de filas M y el tamaño de N y K: GEMV Triton, HMMA group-32 de TurboMind y reconstrucción FP16 con cuBLAS.
- Salida opcional en FP32 en la ruta Triton GEMV hasta M = 8.
- Integración con vLLM mediante la custom op `torch.ops.vllm.sm70_fp8_block32_linear`.
- Parches para TurboMind (familia de tiles `Config_E4M3` `GroupSizeV=32`, M de 8 a 128).
- Validación de escalas con rechazo explícito y degradación a FP16 en carga cuando la ventana no se cumple.
- Suite de tests y benchmark incluidos (`src/`, `results/`).

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash en granjas V100: los repositorios Volta 12X y 8X AmPLIfy permiten servir el modelo en 12 tarjetas (PP3 × TP4) u 8 tarjetas (PP2 × TP4) manteniendo los pesos densos en FP8 en lugar de FP16, con el consiguiente ahorro de memoria por GPU (33,7 MiB frente a 63,5 MiB por capa y tarjeta en TP4).
- Inferencia decode con lotes pequeños (M de 1 a 16): es el régimen donde la reducción medida es mayor (entre el 9 % y el 36 % menos tiempo que pesos FP16 con cuBLAS), lo que cubre el patrón típico de un chat o un asistente jurídico atendiendo una o pocas peticiones concurrentes.
- Servir modelos cuantizados en entornos con V100 y memoria limitada: al pasar de 16 GB (V100-PCIE-16GB) o 32 GB (V100-SXM2-32GB), el ahorro de 1,0625 bytes por parámetro permite aumentar el tamaño de modelo que cabe en la placa.
- Integración en motores de inferencia propios: el módulo `sm70_fp8_block32.py` se puede adoptar como standalone además de como parche de vLLM, útil para quien mantenga un fork de vLLM o de 1CatRT en la rama `release/v1.6`.
- Validación de precisión de kernels de cuantización: los tests incluidos (decodificación one-hot bit a bit sobre todos los códigos finitos y ambos extremos de la ventana, comparación frente a referencia FP64 en 11 formas × 16 valores de M) sirven como plantilla de verificación para otros formatos de bloque.
- Diagnóstico de rendimiento de cuantizaciones: los datos de `results/bench_tables.md`, `results/bench_all_paths.txt` y `results/gpu_clock_power_trace.txt` permiten decidir, por forma de tensor, si conviene retener solo la copia FP8 o mantener pesos FP16 cuando prima la velocidad en lotes medios.

## Benchmarks y rendimiento

Mediciones del 7 de octubre de 2026 en V100-SXM2-32GB, reloj SM limitado a 1477 MHz, límite de placa de 180 W, driver 580.159.03, CUDA 12.8.93 y torch 2.10.0+cu128. Tiempos con replay de CUDA graphs y rotación de pesos para que la L2 de 6 MB no sirva lecturas repetidas. Set evaluado: proyecciones densas con salida FP16 de DeepSeek-V4.1-Flash por capa y por GPU en TP4 (wq_a+wkv, wq_b, indexer wq_b, 2 × wo_a), 63,5 MiB en FP16 frente a 33,7 MiB en FP8 block-32.

| M | FP16 + cuBLAS (µs) | FP8 block-32 (µs) | Variación |
| ---: | ---: | ---: | ---: |
| 1 | 115,2 | 74,2 | −36 % |
| 2 | 129,3 | 93,8 | −27 % |
| 4 | 132,1 | 103,4 | −22 % |
| 8 | 135,4 | 112,4 | −17 % |
| 16 | 137,7 | 125,3 | −9 % |
| 32 | 185,2 | 209,7 | +13 % |
| 64 | 233,7 | 287,1 | +23 % |
| 128 | 430,5 | 414,8 | −4 % |
| 512 | 687,4 | 782,6 | +14 % |
| 4096 | 4994,4 | 4335,4 | −13 % |

Tests: 38/38 correctos en `results/new_tests_pytest.txt`. Las 22 suites SM70 FP8 preexistentes de 1Cat dan 435 superadas y 4 fallidas, idéntico resultado con y sin los parches.

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la información disponible, dado que el paquete no es un modelo de lenguaje.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Volta (V100, SM70). No aplica a Ampere, Hopper ni Ada, que sí tienen tensor cores FP8.
- VRAM: el paquete no requiere VRAM propia; la ventaja es el ahorro en el checkpoint servido, de 2 bytes a 1,0625 bytes por parámetro en los lineales densos con bloques `[32, 32]`.
- Modelos de GPU probados: V100-SXM2-32GB. No hay datos para V100-PCIE-16GB, aunque el código no depende de la capacidad de memoria.
- Configuración de referencia: 12 × V100-SXM2 con PP3 × TP4 (Volta 12X AmPLIfy) y 8 × V100-SXM2 con PP2 × TP4 (Volta 8X AmPLIfy) para DeepSeek-V4.1-Flash.
- Despliegue: 1Cat-vLLM (rama `release/v1.6` de 1CatRT, desde el 16 de noviembre de 2026 en el PR #1021) o la rama de octubre `feat/sm70-fp8-block32-weight-only`. TurboMind es el backend de los tiles HMMA. Triton se usa para el GEMV.
- Límite de potencia: con el límite de 180 W de la placa, el reloj SM baja a unos 950–1100 MHz en las filas limitadas por cómputo (`results/gpu_clock_power_trace.txt`), lo que afecta a los tiempos de las filas M altas.
- Latencia y throughput: ver la tabla de benchmarks; no hay medidas de throughput agregado (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Alternativa | Enfoque | Ventaja / desventaja frente a sm70-fp8-block32-kernels |
|---|---|---|
| Pesos FP16 con cuBLAS en SM70 | Descompletización a FP16 en carga (2 bytes/parámetro) | Más rápido en M de 32 a 64 (hasta +75 % en el grupo estrecho wo_a) y en M = 512 (+14 %); consume casi el doble de memoria (63,5 frente a 33,7 MiB en el set medido) |
| Cuantización FP8 nativa en GPUs con tensor cores FP8 (Ampere en adelante, Hopper) | Tensor cores FP8 | Rendimiento muy superior, pero no disponible en hardware Volta |
| Grupo 128 (`group_size=128`) en 1Cat SM70 FP8 | Ops preexistentes | Siguen funcionando sin cambios según los tests; no cubren checkpoints con bloques `[32, 32]` |

No hay comparativas adicionales disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ventana obligatoria de escalas: solo se aceptan potencias de dos 2^e con e ∈ [-14, 7]; fuera de ese rango el empaquetador falla (448 × 2^8 desbordaría FP16) y en vLLM la capa se descomprime a FP16 en carga, perdiendo el beneficio.
- No se admiten escalas que no sean potencia de dos ni códigos NaN de E4M3.
- Regresión en lotes medianos: a partir de M ≈ 32 mantener solo la copia FP8 cuesta tiempo frente a pesos FP16 en varias formas, con hasta +75 % en el grupo estrecho wo_a en M de 32 a 64. Si la velocidad en lotes medios importa más que la memoria, hay que usar pesos FP16.
- Solo Volta (SM70): los kernels se seleccionan por arquitectura y no se aplican a GPUs con tensor cores FP8.
- El proyecto upstream cambió: desde el 15 de diciembre de 2026 la rama `main` de 1CatRT es un motor nuevo sin estos ficheros; el código que los contiene está en la rama `release/v1.6`. Los parches originales están en la rama de octubre.
- Los resultados de tests de las suites preexistentes muestran 4 fallos (435 superados, 4 fallidos), idénticos con y sin los parches; conviene revisarlos antes de integrar en producción.
- Las mediciones se hicieron con el reloj SM limitado a 1477 MHz y 180 W de placa; con otros límites de potencia los tiempos cambiarán, especialmente en las filas limitadas por cómputo.
- Licencia Apache-2.0 (la de 1Cat-vLLM y vLLM): permite uso comercial, pero el uso de los checkpoints de modelos subyacentes (por ejemplo DeepSeek-V4.1-Flash) depende de sus propias licencias, no de esta.
- No es un modelo: no genera texto, no razona y no tiene capacidades lingüísticas propias. Cualquier ficha de capacidades semánticas aplicaría al checkpoint servido, no a este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/sm70-fp8-block32-kernels
- Sitio del autor: https://proprietarylegal.ai
- Investigación abierta de PLI Labs: https://proprietarylegal.ai/labs.html
- PR fusionado en 1Cat-vLLM / 1CatRT: https://github.com/1CatAI/1CatRT/pull/1021
- Rama con estos ficheros: https://github.com/1CatAI/1CatRT/tree/release/v1.6
- Rama original de octubre: https://github.com/ProprietaryLegal/1Cat-vLLM/tree/feat/sm70-fp8-block32-weight-only
- Volta 12X AmPLIfy (12 × V100-SXM2, PP3 × TP4): https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Volta 8X AmPLIfy (8 × V100-SXM2, PP2 × TP4): https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
