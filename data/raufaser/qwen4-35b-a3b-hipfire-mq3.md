# Raufaser/Qwen4-35B-A3B-hipfire-MQ3

## Resumen

Raufaser/Qwen4-35B-A3B-hipfire-MQ3 es una cuantización de tipo MQ3-I4 (slab de expertos en 3 bits) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Raufaser y pensada exclusivamente para el motor de inferencia hipfire sobre GPUs AMD RDNA. El formato emplea códigos planares de 3 bits con escalas f16 por cada 128 pesos bajo rotación FWHT R256/R128, con un total de 12,1 GiB en expertos enrutados y 3,2 GiB en pesos no expertos. La versión publicada el 2026-12-09 sustituye el slab RTN original por uno calibrado con GPTQ3 (regla de escalas `mqi4-gptq3-v1`), lo que reduce el KLD frente a la referencia MQ4 de aproximadamente 0,23 a 0,13.

El interés de esta ficha es doble: por un lado, documenta una cuantización de muy baja precisión (3 bits) sobre un modelo MoE de 35B parámetros totales y 3B activos; por otro, ilustra un ecosistema de inferencia alternativo a llama.cpp, orientado específicamente a hardware AMD. El modelo no es utilizable fuera de hipfire: llama.cpp no puede leer estos ficheros y se requiere una rama concreta del repositorio (commit `9ecd74400` o posterior) que admita el formato y la regla de calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B); cuantización MQ3-I4 con rotación FWHT R256/R128 |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | Hasta 524.288 tokens en hipfire (256k con KV Q4 en GPUs de 24 GiB; 512k con KV Q4 y posible spill) |
| Tipos de cuantizacion | MQ3-I4 (3 bits planares en expertos enrutados, escalas f16 por 128 pesos); KV cache Q4 o Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hfq` (formato propietario de hipfire); no compatible con GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, del que esta publicación no aporta detalles de entrenamiento propios: no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO. La contribución de esta ficha es la cuantización: un slab de expertos enrutados a 3 bits (W3) más pesos no expertos en precisión superior (3,2 GiB), con códigos planares y escalas f16 cada 128 pesos bajo rotación FWHT R256/R128. La versión actual usa calibración GPTQ3 en lugar de round-to-nearest (RTN), con la regla de escalas `mqi4-gptq3-v1`.

Según las mediciones del autor (WT2, 24 chunks de 2048 tokens, KLD contra una auto-referencia MQ4 en estado Q8 sobre gfx1100), el slab calibrado obtiene 0,1456 KLD / 0,848 top-1 en prefill y 0,1326 / 0,854 en decode con KV Q8; con KV Q4 el prefill sube a 0,3273 / 0,765 (0,1604 / 0,836 con `HIPFIRE_QSA_KV_FWHT_K=1`) y el decode a 0,1459 / 0,843. La referencia MQ4-Q8 auto-puntuada marca 0,0168 / 0,946 en prefill y 0,0327 / 0,925 en decode. El slab RTN anterior puntuaba 0,2447 / 0,2308 en Q8. El autor advierte de que no se reclama una comparación contra el profesor BF16: los números son relativos a MQ4, no a BF16.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (las capacidades específicas del base no se detallan en la información disponible).
- Modo de "thinking effort" configurable en el runtime hipfire (las pruebas se hicieron con esfuerzo bajo).
- Recuperación de código plantado (planted-code retrieval) validada hasta 256.084 tokens con el fichero calibrado, y hasta 205k y 411.532 tokens con el slab anterior.
- Procesamiento de contexto largo: 256k tokens de contexto operativo en GPUs de 24 GiB con KV Q4, y hasta 512k con KV Q4.
- Sesiones paralelas mediante `--continuous-batch-size` (2 o 3), con admisión y finalización de lotes 2x512k y 1x512k + 2x256k; los prefills largos se ejecutan de uno en uno a velocidad individual.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD RDNA de 24 GiB: el slab de 12,1 GiB de expertos más 3,2 GiB no expertos permite ejecutar un MoE de 35B/3B activos en una RX 7900 XTX con ROCm 10.2, algo inviable en BF16 en esa VRAM.
- Procesamiento de documentos largos con contexto de 256k: el modelo pasa recuperación de código plantado a 256.084 tokens con 1617 tok/s de prefill, adecuado para análisis de repositorios, contratos o expedientes que no caben en ventanas de 32k.
- Sesiones concurrentes de chat de larga duración: con `--continuous-batch-size 2` o 3 se admiten lotes de 2x512k o 1x512k + 2x256k, útil para servir varios usuarios con historiales extensos en una sola GPU.
- Evaluación de cuantizaciones de baja precisión: los receipts y la tabla KLD permiten a investigadores comparar MQ3-I4 calibrado frente a RTN y frente a MQ4 en el mismo binario, con una línea base medible (0,017 KLD de suelo de configuración).
- Experimentación con formatos de pesos alternativos a GGUF: el repositorio hipfire y su PR #1309 documentan el cuantizador y el runtime, útil para quienes estudian rotaciones FWHT y escalas por bloque en MoE.
- Despliegue en entornos con restricciones de memoria donde el modelo base en BF16 no cabe: el slab de 3 bits reduce el peso de los expertos enrutados a 12,1 GiB, manteniendo los no expertos en 3,2 GiB.
- Investigación sobre calibración GPTQ en MoE: la sustitución de RTN por GPTQ3 con la regla `mqi4-gptq3-v1` sirve como caso de estudio de cómo la calibración reduce el KLD a 3 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que las puntuaciones de tarea no se movieron respecto al slab anterior y que están dentro del ruido de MQ4, pero no incluye la tabla en esta ficha.

Métricas de calidad (KLD / top-1 contra auto-referencia MQ4 en Q8, WT2, 24 chunks de 2048 tokens, gfx1100):

| Celda | Prefill KLD / top-1 | Decode KLD / top-1 |
|---|---|---|
| W3-Q8, calibrado | 0,1456 / 0,848 | 0,1326 / 0,854 |
| W3-Q4, calibrado | 0,3273 / 0,765 (0,1604 / 0,836 con `HIPFIRE_QSA_KV_FWHT_K=1`) | 0,1459 / 0,843 |
| MQ4-Q8 auto-puntuado | 0,0168 / 0,946 | 0,0327 / 0,925 |
| W3-Q8, RTN anterior | 0,2447 / 0,2308 | no disponible |

Rendimiento (RX 7900 XTX, ROCm 10.2, especulación desactivada, thinking effort bajo; medido sobre el slab anterior, misma geometría y tamaño):

| Celda | Decode (tok/s) | Prefill (tok/s) |
|---|---|---|
| W3-Q4, contexto 32k | 87-88 | ~3,5k |
| W3-Q4, contexto 512k | 87,9 | ~3,0-3,5k |
| W3-Q8, contexto 32k | 83 | ~3,2-3,7k |
| W3-Q8, contexto 512k | 69 | ~1,4k (spill; requiere Q4 por encima de 256k en 24 GiB) |
| exl3 3,65 bpw con caché Q4, 32k | 67 | ~3,0-3,2k |

## Requisitos de hardware

- VRAM estimada: 12,1 GiB de expertos enrutados más 3,2 GiB de pesos no expertos (15,3 GiB de pesos), más la caché KV. Con KV Q8 en contexto de 32k cabe en 24 GiB; con KV Q8 a 512k se produce spill en tarjetas de 24 GiB, por lo que se recomienda KV Q4 por encima de 256k.
- GPU recomendadas: AMD RDNA con ROCm 10.2; las mediciones se hicieron en gfx1100 (RX 7900 XTX, 24 GiB). No hay datos para otras GPU AMD ni para NVIDIA.
- Cabe en GPU de consumo: sí, en RX 7900 XTX (24 GiB) con KV Q4 hasta 256k de contexto operativo. No hay datos de GPUs de 16 GiB o menos.
- Opciones de despliegue: exclusivamente hipfire, rama `feat/qwen4-35b-a3b-capacity-tiers` (PR #1309) en el commit `9ecd74400` o posterior; llama.cpp no puede leer estos ficheros. Parámetros de servicio recomendados: `--kv-mode q4 --max-seq 262144` (256k) o `--max-seq 524288` (512k), y `--continuous-batch-size 2` o 3 para sesiones paralelas.
- Latencia y throughput: decode de 87-88 tok/s con KV Q4 (32k y 512k) y 83 tok/s con KV Q8 a 32k; prefill de ~3,0-3,7k tok/s con KV Q4 y ~3,2-3,7k con KV Q8 a 32k. En recuperación de código plantado a 256.084 tokens se midieron 1617 tok/s de prefill con el fichero calibrado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Raufaser/Qwen4-35B-A3B-hipfire-MQ3 | 35B totales / 3B activos | Hasta 512k (256k en 24 GiB con KV Q4) | `.hfq` / hipfire | Apache-2.0 | 3 bits MQ3-I4 calibrado GPTQ3; solo AMD RDNA |
| Slab MQ3 RTN anterior (mismo repo, reemplazado) | 35B / 3B | Igual | `.hfq` / hipfire | Apache-2.0 | KLD 0,2447 / 0,2308 en Q8, peor que el calibrado |
| Slab MQ4 de referencia (hipfire) | 35B / 3B | Igual | `.hfq` / hipfire | Apache-2.0 | Auto-puntuado 0,0168 / 0,946 en prefill; usado como referencia |
| exl3 3,65 bpw con caché Q4 | 35B / 3B | 32k en la medición | exl3 | No disponible | 67 tok/s decode y ~3,0-3,2k prefill en la misma GPU |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | safetensors (previsible) | Apache-2.0 | Profesor de referencia; el autor no reclama comparación BF16 |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan en hipfire, rama `feat/qwen4-35b-a3b-capacity-tiers` en el commit `9ecd74400` o posterior. Las builds anteriores rechazan el fichero calibrado y llama.cpp no lo lee.
- Hardware restringido: validado únicamente en gfx1100 (RX 7900 XTX) con ROCm 10.2; no hay datos de otras GPU AMD ni de NVIDIA.
- Calidad relativa, no absoluta: las métricas KLD son contra una auto-referencia MQ4, no contra el profesor BF16. El autor advierte de que una evaluación contra BF16 daría números peores, no mejores.
- KV Q8 a 512k provoca spill en tarjetas de 24 GiB; es obligatorio KV Q4 por encima de 256k en ese hardware.
- Los prefills largos se ejecutan de uno en uno a velocidad individual, aunque se admitan lotes paralelos; el throughput agregado en contextos largos concurrentes será menor que la suma de tasas individuales.
- El repositorio ocupa 76,4 GB aunque el fichero de pesos publicado mide 38.206.976.024 bytes (unos 35,6 GiB); verificar el SHA-256 `2a6bdbb04eeb2b25c9b6662fff6b21f01ef5f7925a8260782f09d99a518d2e61` antes de usar.
- Riesgo de alucinación y sesgos: no hay información específica para esta cuantización; al tratarse de 3 bits, cabe esperar degradación adicional en tareas sensibles a precisión numérica, aunque el autor reporta que las puntuaciones de tarea están dentro del ruido de MQ4.
- Licencia Apache-2.0 heredada del modelo base; el autor no reclama derechos sobre los pesos. MagnumQuant y los formatos MQ con rotación FWHT son trabajo original de hipfire, catalogado en PRIOR-ART.md.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- El modelo base Qwen/Qwen4-35B-A3B no aparece documentado en detalle en esta información; las capacidades de tool calling, visión o agentes no están confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/Raufaser/Qwen4-35B-A3B-hipfire-MQ3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de hipfire con cuantizador, runtime y receipts: https://github.com/warpfront/hipfire/pull/1309
- PRIOR-ART.md de hipfire: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
