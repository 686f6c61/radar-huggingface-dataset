# void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt es un checkpoint cuantizado en formato `.basalt` del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario void-mckenzie como empaquetado para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell, y deriva de la cuantizacion EXL3 de turboderp (rama `6.08bpw_h6_ng8`) combinada con el pack oficial NVFP4 de jesdga.

El checkpoint emplea cuantizacion EXL3 de 6,08 bits por peso en los expertos, mientras que las capas densas, el experto compartido, las hyper-connections, la cabeza de salida y los embeddings se re-guardan en bloques Q6_K y Q8_0. La tabla PLE (n-gram embedding) se conserva en Q8_0 (20,3 GiB) procedente del pack base. El resultado es un fichero de 48,6 GiB que reduce aproximadamente a la mitad el error de cuantizacion respecto al pack NVFP4 oficial, a cambio de alrededor de un 20% menos de velocidad de decodificacion.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en GPUs consumer de 16 GB (con expertos en RAM del sistema) manteniendo una fidelidad numerica alta y aprovechando decodificacion especulativa DFlash 2 y una ventana de contexto configurable de hasta 256.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con hyper-connections y PLE (n-gram embedding) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | Hasta 256.000 tokens (configurable via `--max-context 256000`) |
| Tipos de cuantizacion | EXL3 6,08 bpw en expertos (tipo 172, trellis mul1 con `suh`/`svh` fp16); Q6_K en tensores densos, shared-expert, hyper-connections y cabeza; Q8_0 en token embedding y tabla PLE; hyper-connections como `hc8` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (48,6 GiB, 52.149.286.734 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye expertos compartidos, hyper-connections y una tabla PLE (n-gram embedding) que actua como memoria de n-gramas para mejorar la prediccion de tokens frecuentes. El pack tambien incorpora un tower de vision y un drafter DFlash 2 para decodificacion especulativa, aunque no incluye el drafter MTP (multi-token prediction) porque el pack base NVFP4 es `--one-copy` y sus hyper-connections solo existen como copia FP8 que no se copia.

El proceso de cuantizacion parte de la rama `6.08bpw_h6_ng8` de turboderp/Qwen4-35B-A3B-exl3 (ExLlamaV3 1.7.0, codebook mul1, self-calibrated). Los expertos se mueven byte a byte desde el checkpoint EXL3 (tipo `172` = `160 + 2·6`, gate = up = down a 6 bits). Las secciones BASE se toman del pack oficial NVFP4, parcheado localmente para sustituir la tabla PLE por la Q8_0 (`convert.py --ple-q q8_0`). La tabla PLE del checkpoint original (`ng8`) no se usa porque tiene filas de 128 valores donde el motor espera 160. Las 15 secciones se verificaron con SHA-256 contra la cabecera del fichero tras la conversion. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa (3B activos de 35B totales).
- Razonamiento multi-paso y soporte de agentes, con ventana de contexto de hasta 256.000 tokens.
- Capacidades de vision a traves del vision tower incluido en el pack base.
- Decodificacion especulativa mediante drafter DFlash 2 (por defecto en Basalt), con tasas de aceptacion medidas del 63,4% en conversacion, 93,8% en estructurado y 61,8% en prosa.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no detallado explicitamente en la ficha).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Memoria de n-gramas via tabla PLE Q8_0 para mejorar la coherencia en tokens frecuentes.
- Protocolo de chat y tokenizer heredados del pack oficial NVFP4.

## Casos de uso

- Inferencia local en GPU consumer de 16 GB: con `--kv int8` y `--max-context 256000`, el modelo carga en 25,5 GiB (parte en VRAM, expertos en RAM del sistema) y alcanza estado READY en 16 s. Adecuado para desarrolladores que quieren un MoE de 35B en una RTX 5060 Ti o similar.
- Asistentes conversacionales de contexto largo: la ventana de 256.000 tokens permite mantener historiales extensos o procesar documentos completos sin truncar, con decodificacion a 125 t/s en conversacion (63,4% de aceptacion especulativa).
- Generacion de codigo y salidas estructuradas: la tasa de aceptacion especulativa del 93,8% en modo estructurado indica buen comportamiento en JSON, codigo y formatos reglados, util para pipelines que requieren salida parseable.
- Procesamiento de documentos con vision: el vision tower del pack base permite tareas de OCR, extraccion de informacion de imagenes o analisis de capturas dentro del mismo modelo.
- Evaluacion de fidelidad de cuantizacion: con KLD 0,0321 ± 0,0021 frente a Q8_0 (top-1 ~92,5% en wikitext), es un checkpoint de referencia para comparar rutas de cuantizacion EXL3 vs NVFP4 en el motor Basalt.
- Despliegue en servidor con concurrencia: `basalt serve --model ... --kv int8 --max-context 256000 --max-running N` permite atender multiples peticiones simultaneas, con throughput de prefill de 4.490 t/s a 16.384 tokens en una RTX 5060 Ti a 180 W.
- Investigacion en arquitecturas MoE con memoria n-gram: la tabla PLE Q8_0 y las hyper-connections `hc8` hacen del checkpoint un caso de estudio para tecnicas de compresion selectiva por tipo de tensor.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KLD wikitext (100 chunks) | 0,0321 ± 0,0021 | Base = Unsloth Q8_0 GGUF; ruta Q8_0-table |
| Top-1 agreement | ~92,5% | Misma evaluacion |
| Prefill pp16384 | 4.490 t/s | RTX 5060 Ti 16 GB a 180 W, basalt `5ba399386b` |
| Decode conversacion | 125 t/s (63,4% accept) | Mismo rig |
| Decode estructurado | 286 t/s (93,8% accept) | Mismo rig |
| Decode prosa | 121 t/s (61,8% accept) | Mismo rig |
| Carga | 25,5 GiB, READY en 16 s | Mismo rig |
| Comparativa NVFP4 oficial | 5.815 / 159 / 368 / 135 t/s | Mismo rig; EXL3 ~20% mas lento, ~mitad de error de cuantizacion |

Nota: las cifras de wikitext-gate no son comparables con las de quality-suite KLD (por ejemplo, el pack NVFP4 reporta 0,072 frente a referencia BF16). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,5 GiB cargados en el rig de prueba (RTX 5060 Ti 16 GB), con parte de los expertos en RAM del sistema. El fichero completo ocupa 48,6 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell (el motor Basalt esta orientado a esta generacion). En una RTX 5060 Ti 16 GB funciona con expertos en RAM; para carga completa en VRAM se necesitarian GPUs de 48 GB o mas (A6000, A100 80GB, H100).
- Cabe en consumer GPU: si, en GPUs de 16 GB como la RTX 5060 Ti, con expertos en RAM del sistema y tabla PLE en streaming o en RAM (`--ple-io ram`, ~20,3 GiB adicionales).
- Opciones de despliegue: Basalt 0.7.2+ (`basalt serve --model Qwen4-35B-A3B-EXL3-6.08.basalt --kv int8 --max-context 256000`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato `.basalt` es especifico del motor Basalt.
- Latencia y throughput: prefill 4.490 t/s a 16.384 tokens; decodificacion 121-286 t/s segun modo (prosa, conversacion, estructurado) con DFlash 2; carga en 16 s.
- Flags utiles: `--kv int8`, `--max-running N` para concurrencia, `--ple-io ram` para acelerar lookups de la tabla PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt (este) | 35B totales / 3B activos | 256.000 | `.basalt` | Apache-2.0 | EXL3 6,08 bpw, KLD 0,0321, ~20% mas lento que NVFP4 |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4 oficial) | 35B / 3B | 256.000 | `.basalt` | Apache-2.0 | NVFP4, prefill 5.815 t/s, decode 159/368/135 t/s, KLD 0,072 vs BF16 |
| void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt | 35B / 3B | 256.000 | `.basalt` | Apache-2.0 | EXL3 5,13 bpw, 48,1 GB; menor precision, menor tamano |
| turboderp/Qwen4-35B-A3B-exl3 | 35B / 3B | No disponible | EXL3 (ExLlamaV3) | Apache-2.0 | Checkpoint fuente, rama `6.08bpw_h6_ng8`, sin empaquetar para Basalt |

## Limitaciones y advertencias

- El formato `.basalt` solo funciona con el motor Basalt 0.7.2+ en NVIDIA Blackwell; no hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- No incluye drafter MTP: la decodificacion especulativa depende exclusivamente de DFlash 2 (`--drafter mtp` no aplica).
- La tabla PLE `ng8` del checkpoint original no se usa (filas de 128 valores donde el motor espera 160); si se descarga `ngram_embedding.safetensors` del checkpoint fuente es innecesario.
- En GPUs de 16 GB los expertos residen en RAM del sistema, lo que limita el throughput respecto a una carga completa en VRAM.
- La cuantizacion EXL3 6,08 bpw introduce error numerico (KLD 0,0321 en wikitext-gate), no comparable con evaluaciones de quality-suite frente a BF16.
- Riesgo de alucinacion y sesgos del modelo base Qwen4-35B-A3B: no se documentan en la informacion disponible.
- Idiomas soportados no disponibles en la ficha; verificar en la model card del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones exactas deben verificarse en el repositorio del modelo base Qwen/Qwen4-35B-A3B.
- El proceso de conversion es reproducible solo con el commit `5ba399386b` de basalt main (2026-12-10) y ExLlamaV3 1.7.0; cambios en el motor pueden romper la compatibilidad del fichero.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt
- Variante EXL3-5.13: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Pack NVFP4 oficial de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentacion de precision (pagina de KLD del pack): https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md#exl3-packs
