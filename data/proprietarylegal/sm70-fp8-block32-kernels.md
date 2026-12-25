# ProprietaryLegal/sm70-fp8-block32-kernels

## Resumen

SM70 FP8 block-32 kernels es una serie de parches de código (no un modelo de pesos) publicada por PLI Labs, el brazo de investigación abierta de Proprietary Legal Intelligence, para habilitar inferencia con pesos FP8 en GPUs NVIDIA Volta (V100, arquitectura SM70). El problema que resuelve es concreto: Volta carece de tensor cores FP8, de modo que los checkpoints en formato E4M3 con una escala de potencia de dos (UE8M0) por bloque de 32 × 32 —el formato denso de DeepSeek-V4.1-Flash, con `weight_block_size: [32, 32]` y `scale_fmt: ue8m0`— no podían ejecutarse de forma eficiente en estas tarjetas sin dequantizar todo a FP16.

La aportación técnica es un conjunto de kernels weight-only que mantienen los pesos en FP8 en memoria (1,0625 bytes por parámetro frente a 2 bytes en FP16) y los expanden a FP16 dentro del propio kernel. En el conjunto denso por capa por GPU de DeepSeek-V4.1-Flash a TP4, las mediciones con M entre 1 y 16 filas muestran entre un 9 % y un 36 % menos de tiempo que FP16 con cuBLAS. Los parches se integraron en 1Cat-vLLM (hoy 1CatRT) el 16 de noviembre de 2026 mediante el PR #1021, aunque desde el 15 de diciembre de 2026 la rama principal de 1CatRT es un motor nuevo sin estos ficheros y el motor que los contiene vive en la rama `release/v1.6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de kernels de cuantizacion (Triton GEMV, TurboMind HMMA W8A16, ruta de rebuild FP16 + cuBLAS) para 1Cat-vLLM/1CatRT |
| Parametros totales | No disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only FP8 E4M3 con una escala UE8M0 (potencia de dos) por bloque de 32 × 32; dequantizacion a FP16 dentro del kernel; acumulacion en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos en FP8 E4M3 almacenados en el layout B-operand de TurboMind SM70: paneles de 32 filas `[N/32][K/8][32][8]` con orden de bytes 0,2,1,3 en cada bloque de 8 bytes, mas una escala FP16 por cada 32 valores de K de cada fila |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino una distribución de una serie de parches de tres commits para el fork de vLLM orientado a Volta (1Cat-vLLM, actualmente 1CatRT). El parche 0001 añade a TurboMind SM70 W8A16 una familia de tiles `Config_E4M3` con `GroupSizeV=32` para M de 8 a 128, y extiende `fp8_sm70_prepare`, `fp8_gemm_sm70_out` y `fp8_sm70_dequantize_out` para aceptar `group_size=32`. El parche 0002 introduce `vllm/model_executor/layers/quantization/utils/sm70_fp8_block32.py`, con empaquetado, GEMV en Triton, rutas TurboMind y de dequantizacion, despacho medido, un custom op y su batería de tests y benchmark. El parche 0003 engancha los lineales block-FP8 `[32, 32]` en SM70 con estos kernels.

Cada peso se almacena una sola vez y tres kernels lo leen, elegidos por llamada dentro del opaco `torch.ops.vllm.sm70_fp8_block32_linear`: Triton GEMV para M ≤ 2 (≤ 4 cuando N ≤ 1152), que decodifica E4M3 con operaciones enteras (`(b & 0x7F) << 7 | (b & 0x80) << 8` produce el valor × 2^-8 como FP16) y acumula en FP32 —también puede escribir salida FP32 hasta M = 8—; TurboMind group-32 HMMA con acumulacion FP32 hasta M de 16, 32, 64 o 128 segun N y K; y, por encima, reconstruccion del peso a FP16 mas cuBLAS. La exactitud esta garantizada: los valores E4M3 son multiplos de 2^-9 con 4 bits significativos como maximo y |v| ≤ 448, y para escalas 2^e con e en [-14, 7] todo producto v × 2^e es representable de forma exacta en FP16, por lo que los tres kernels multiplican exactamente los mismos pesos que la dequantizacion FP16 en carga y solo difieren en el orden de acumulacion FP32. El empaquetador rechaza explicitamente escalas fuera de esa ventana (448 × 2^8 desbordaria FP16), escalas que no sean potencias de dos y codigos NaN de E4M3; en vLLM, si una capa falla la comprobacion de ventana, se dequantiza a FP16 en carga.

## Capacidades

- Ejecutar lineales con pesos FP8 E4M3 block-32 (`weight_block_size: [32, 32]`, `scale_fmt: ue8m0`) sobre NVIDIA Volta V100 (SM70) sin tensor cores FP8.
- Reducir la huella de memoria de pesos de 2 bytes por parametro (FP16) a 1,0625 bytes por parametro.
- Servir checkpoints en el formato denso de DeepSeek-V4.1-Flash dentro de 1Cat-vLLM/1CatRT.
- Tres rutas de kernel con despacho por forma: GEMV en Triton para pocas filas, HMMA group-32 de TurboMind para rangos medios y rebuild FP16 + cuBLAS para M alto.
- Salida FP16 (por defecto) o FP32 en las rutas de M pequeña.
- Comprobaciones de seguridad en carga (ventana de escalas, potencias de dos, NaN) con rechazo explicito.
- Bateria de tests propia: 38/38 en verde, incluyendo decodificacion bit a bit sobre todos los codigos finitos, productos frente a referencia FP64 en 11 formas × 16 valores de M, rechazos, no regresion de ops group-128 y la ruta de vLLM; las 22 suites FP8 SM70 preexistentes de 1Cat dan 435 aprobados y 4 fallos identicos con y sin parches.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling ni tiene capacidades multilingues.

## Casos de uso

- Inferencia de DeepSeek-V4.1-Flash en flotas de V100 de 8 o 12 tarjetas: el repositorio enlaza configuraciones concretas (Volta 12X AmPLIfy con NVFP4 y PP3×TP4; Volta 8X AmPLIfy con EXL3 y PP2×TP4) para servir el modelo con 1CatRT.
- Despliegue de decodificacion batch pequeño en tarjetas antiguas: con M de 1 a 16 el kernel reduce el tiempo entre un 9 % y un 36 % frente a FP16 + cuBLAS, que es el regimen tipico de un chatbot o de un servicio de baja concurrencia.
- Ahorro de memoria en nodos V100: pasar de 2 a 1,0625 bytes por parametro libera memoria de GPU para KV cache o para parallelism adicional sin cambiar el checkpoint.
- Integracion en 1CatRT/1Cat-vLLM: el custom op `torch.ops.vllm.sm70_fp8_block32_linear` se aplica de forma transparente a las capas cuyos ficheros de cuantizacion declaran `[32, 32]`, sin reescribir el grafo del modelo.
- Reutilizacion de los kernels Triton fuera de vLLM: el directorio `src/` contiene el modulo Python/Triton, sus tests y su benchmark como ficheros independientes, aptos para integrarse en otros planos de ejecucion sobre Volta.
- Auditoria de exactitud numerica: los tests bit a bit y las comparaciones contra FP64 sirven para validar la reproducibilidad numerica de un pipeline de cuantizacion FP8 en SM70, por ejemplo en entornos con requisitos de trazabilidad legal.
- Investigacion de cuantizacion weight-only: la tabla de resultados por M documenta con datos donde la ruta FP8 gana y donde pierde frente a pesos FP16, util para decidir politica de cuantizacion.

## Benchmarks y rendimiento

Mediciones sobre V100-SXM2-32GB con SM a 1477 MHz, limite de placa de 180 W, driver 580.159.03, CUDA 12.8.93 y torch 2.10.0+cu128. Los tiempos son repeticiones de CUDA graphs con rotacion de pesos para que los 6 MB de L2 no sirvan datos repetidos. Conjunto medido: las proyecciones densas con salida FP16 de DeepSeek-V4.1-Flash por capa por GPU a TP4 (wq_a+wkv, wq_b, wq_b del indexer, 2 × wo_a), 63,5 MiB en FP16 frente a 33,7 MiB en FP8 block-32.

| M | FP16 + cuBLAS (µs) | FP8 block-32 (µs) | Cambio |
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

A partir de M ≈ 32 mantener solo la copia FP8 penaliza en varias formas, con hasta un +75 % en el grupo estrecho wo_a con M entre 32 y 64. El limite de 180 W de la placa reduce el reloj SM a unos 950–1100 MHz en las filas limitadas por computo. No se publican MMLU, HumanEval ni GSM8K porque el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- GPU objetivo: exclusivamente NVIDIA Volta SM70, en concreto V100 (medido sobre V100-SXM2-32GB). No funciona en Ampere, Hopper ni anteriores a Volta sin adaptacion.
- Memoria: el beneficio es sobre pesos; 1,0625 bytes por parametro frente a 2 bytes en FP16. En el conjunto medido, 63,5 MiB (FP16) pasan a 33,7 MiB (FP8). La VRAM total depende del checkpoint y del resto de la pila (KV cache, activaciones), no de estos kernels.
- No cabe en GPUs consumer modernas por la restriccion de arquitectura; dentro del ecosistema Volta encaja en V100 de 16 y 32 GB.
- Despliegue: 1Cat-vLLM/1CatRT (rama `release/v1.6`), con TurboMind SM70 y Triton como dependencias; los benchmarks requieren CUDA 12.8+, torch 2.10.0+cu128 y driver 580.159.03.
- Configuraciones de referencia publicadas: 12 × V100-SXM2 con PP3×TP4 y 8 × V100-SXM2 con PP2×TP4 para DeepSeek-V4.1-Flash.
- Latencia: entre 74,2 µs (M=1) y 125,3 µs (M=16) por capa por GPU a TP4 en el conjunto medido con CUDA graphs.
- Throughput y latencia fuera de ese conjunto: no disponibles.

## Comparativa con modelos similares

| Alternativa | Que aporta | Relacion con esta solucion |
|---|---|---|
| FP16 + cuBLAS (linea base) | Sin kernels nuevos, dequantizacion completa en carga | Consume 2 bytes por parametro; mas rapido en M ≈ 32–64 y M=512 (hasta +23 % en M=64), mas lento en M ≤ 16 (hasta −36 % en M=1) |
| Soporte FP8 de vLLM en Ampere/Hopper | Tensor cores FP8 nativos, formatos block-128 y per-tensor | Requiere SM89/SM90; no aplica a Volta, que carece de tensor cores FP8 |
| Ops group-128 SM70 de 1Cat | Kernels FP8 SM70 preexistentes del fork | Se mantienen sin cambios; el bloque 32 es una familia adicional con su propia ruta |
| DeepSeek-V4.1-Flash en otro hardware | Mismo modelo, otro backend | No disponible: no hay comparativa publicada con NVIDIA modernas en la informacion proporcionada |

## Limitaciones y advertencias

- Es un repositorio de codigo, no un modelo: no contiene pesos ni puede usarse directamente como modelo en el Hub.
- Solo funciona en SM70 (V100); en cualquier otra generacion carece de sentido y no hay soporte.
- Ventana estricta de escalas: solo exponentes e en [-14, 7]. Fuera de ella el empaquetador rechaza y las capas se dequantizan a FP16 en carga, perdiendo el ahorro.
- Rendimiento dependiente de la forma: con M ≈ 32–64 y en M=512 la ruta FP8 es mas lenta que FP16 + cuBLAS (hasta +23 % en M=64, +75 % en wo_a con M 32–64). Para batches medianos conviene mantener pesos FP16.
- Estado del proyecto: integrado en el PR #1021 de 1CatRT el 16-11-2026; desde el 15-12-2026 la rama `main` de 1CatRT es un motor distinto que ya no incluye estos ficheros, y hay que usar la rama `release/v1.6`. Riesgo de obsolescencia elevado.
- Exactitud relativa: los kernels coinciden bit a bit en los productos con la dequantizacion FP16, pero el orden de acumulacion FP32 difiere, por lo que no hay igualdad bit a bit en la salida global.
- Regresiones conocidas: las 22 suites FP8 SM70 de 1Cat dan 4 fallos, identicos con y sin los parches; no los introduce esta serie, pero conviene verificarlos en despliegue.
- Licencia Apache-2.0, compatible con uso comercial y modificacion, con obligacion de conservar avisos y atribucion.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/sm70-fp8-block32-kernels
- Pull request de integracion en 1CatRT: https://github.com/1CatAI/1CatRT/pull/1021
- Rama con el motor que conserva estos ficheros: https://github.com/1CatAI/1CatRT/tree/release/v1.6
- Configuracion para 12 V100: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Configuracion para 8 V100: https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
