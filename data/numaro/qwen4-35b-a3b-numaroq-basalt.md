# Numaro/Qwen4-35B-A3B-NumaroQ-Basalt

## Resumen
Numaro/Qwen4-35B-A3B-NumaroQ-Basalt es un paquete de cuantizaciones de alta precision en archivos individuales `.basalt` (v2) creado por Numaro para Basalt, el runtime de inferencia de código abierto de jesdga95. Se basa en el checkpoint multilingüe Qwen4-35B-A3B de Qwen, que es un modelo vision-language de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token.

El problema que resuelve es servir un modelo MoE de 35B con torre de visión, drafters de decodificación especulativa (RadixArk DFlash 2 y el MTP de Qwen4) y una tabla n-gram por capa `IQ4_NL` dentro de un único fichero autocontenido, compatible directamente con Basalt `v0.11.0+` sobre GPUs NVIDIA Blackwell (`sm_120`). Frente al release de referencia `jesdga/Qwen4-35B-A3B-Basalt`, la variante Q4_K_M reduce la divergencia respecto a BF16 (KLD) en un 29,6 % y mantiene un 94,56 % de top-1, mientras que NVFP4 ofrece el mayor rendimiento de prefill (38.248 t/s a 16K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con torre de vision y drafters especulativos DFlash 2 / MTP |
| Parametros totales | 35B (segun el nombre del checkpoint base) |
| Parametros activos | 3B (segun el sufijo A3B del checkpoint base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (38,15 GB), IQ4_XS (34,90 GB), NVFP4 (34,25 GB); tags de 1-bit, 2-bit, 3-bit y 4-bit |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (single-file), biblioteca basalt |

## Arquitectura y entrenamiento
Se trata de una cuantizacion derivada del modelo base Qwen/Qwen4-35B-A3B, no de un entrenamiento desde cero. El autor solo documenta los grafos de cuantizacion y los drafters incluidos: pesos ruteados y densos, tokenizer y chat template dentro del propio archivo, torre de visión, un drafter de bloques RadixArk DFlash 2, un drafter MTP nativo de Qwen4 y una tabla n-gram `IQ4_NL` por capa que se puede leer en streaming desde SSD (por defecto) o mantener en RAM del sistema mediante `--ple-io ram`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO del modelo base en la información disponible.

Las innovaciones relevantes son de formato e inferencia: cada `.basalt` es autocontenido, por lo que no hay que resolver dependencias externas de tokenizer o plantillas; la decodificación especulativa está integrada (DFlash 2 y MTP), con aceleraciones medidas de hasta 425,7 t/s en conversación y 872,2 t/s en estructura usando Q4_K_M, frente a 288,7 t/s en modo plano (`--spec 0`).

## Capacidades
- Generación de texto e instrucciones conversacionalizadas en el checkpoint base.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`) gracias a la torre de visión incluida en el archivo.
- Razonamiento de codificación y matemáticas según el modelo Qwen4-35B-A3B subyacente (no verificable con benchmark propio en esta ficha).
- Soporte de inferencia con decodificación especulativa integrada (DFlash 2 + MTP).
- Cuantizacion NVFP4 nativa para GPU Blackwell (`sm_120`) con prefill de 38.248 t/s a 16K.
- Compatible con Basalt `v0.11.0+` sin modificar código.
- Idiomas específicos y tool calling: no disponibles en la ficha.

## Casos de uso
- Servicio de visión-lenguaje en GPU Blackwell: usar NVFP4 con `--kv int8` para explotar el prefill de 38.248 t/s a 16K y atender lotes grandes de imágenes + preguntas.
- Asistencia conversacional multirrulo con baja latencia: Q4_K_M rinde 425,7 t/s con DFlash 2 en conversación frente a 288,7 t/s en modo plano, lo que reduce la espera por token al integrar un agente o chatbot.
- Generación de código en pipelines CI/CD: el paquete incluye drafter DFlash 2 con rendimiento de 872,2 t/s en salida estructurada, útil para completar diffs y tests generados continuamente.
- Despliegue en un solo archivo: llevar un `.basalt` autocontenido (tokenizer, template y torre de visión dentro) en un contenedor —Basalt suncarga todos los componentes sin resolver dependencias externas—.
- Investigación de cuantizaciones: usar tres tiers (Q4_K_M, IQ4_XS, NVFP4) sobre el conjunto `jesdga/basalt-quality-v2` para medir trade-offs KLD vs. tamaño VRAM.
- Democratización con VRAM limitada: IQ4_XS ocupa 16,16 GiB en expertos frente a 19,27 GiB de Q4_K_M, lo que desbloquea GPUs de 24–32 GiB con cuantizacion de 4 bits.
- Evaluación de drafters especulativos: comparar salida de DFlash 2 frente a MTP en el mismo archivo mediante las opciones de Basalt para calibrar aceptación especulativa.

## Benchmarks y rendimiento

Evaluación sobre NVIDIA RTX PRO 6000 Blackwell, `basalt-bench v0.11.0`, `--kv int8 --ple-io ram`, 417 conversaciones (205.459 tokens de asistente), frente a BF16 de referencia:

| Release | Tamano | Expertos VRAM | KLD vs BF16 | Top-1 | PPL ratio | Prefill 16K | DFlash 2 (conv / struct / prose) | Plain (`--spec 0`) |
|---|---|---|---|---|---|---|---|---|
| NumaroQ-Q4_K_M | 38,15 GB | 19,27 GiB | 0,05021 (-29,6 %) | 94,56 % | 1,0309 | 20.140 t/s | 425,7 / 872,2 / 357,6 t/s | 288,7 t/s |
| NumaroQ-IQ4_XS | 34,90 GB | 16,16 GiB | 0,06457 (-9,5 %) | 93,74 % | 1,0503 | 24.596 t/s | 484,2 / 931,3 / 394,8 t/s | 251,1 t/s |
| NumaroQ-NVFP4 | 34,25 GB | 16,88 GiB | 0,07127 (-0,1 %) | 93,66 % | 1,0454 | 38.248 t/s | 625,9 / 1.293 (truncado) | No disponible |

## Requisitos de hardware
- VRAM de expertos declarada: 16,16 GiB (IQ4_XS), 16,88 GiB (NVFP4), 19,27 GiB (Q4_K_M). El resto de pesos (atención, torre de visión, drafters) y la KV cache (con `--kv int8`) se suman a esa cifra.
- GPU de evaluación: NVIDIA RTX PRO 6000 Blackwell (`sm_120`). Es la única GPU sobre la que se publican benchmarks.
- Compatibilidad declarada: NVIDIA Blackwell (`sm_120`); las cuantizaciones NVFP4 requieren explícitamente esta arquitectura.
- En GPU de consumo: no hay datos publicados en la información disponible sobre RTX 4090, 5090 ni similares. El total del repositorio (221,3 GB) supera el de cualquiera de ese tipo de GPU, por lo que el despliegue would requerir seleccionar un único `.basalt` y asumir el streaming de la tabla `IQ4_NL` desde SSD.
- Opciones de despliegue: Basalt `v0.11.0+` únicamente (librería declarada `basalt`); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: prefill a 16K entre 20.140 t/s (Q4_K_M) y 38.248 t/s (NVFP4); decodificación con DFlash 2 entre 357,6 t/s en prosa y 1.293 t/s (valor truncado en la model card) en estructura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento frente a este |
|---|---|---|---|---|---|
| Numaro/Qwen4-35B-A3B-NumaroQ-Basalt (Q4_K_M) | 35B totales / 3B activos | No disponible | Q4_K_M, IQ4_XS, NVFP4 | Apache-2.0 | Base de esta ficha (KLD 0,05021; Top-1 94,56 %) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | No disponible en la info | No disponible en la info | Referencia de comparacion; NumaroQ Q4_K_M rebaja KLD un 29,6 % |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | BF16 | No disponible en la info | Referencia de calidad; los tiers cuantizados van de 93,66 % a 94,56 % de top-1 |

## Limitaciones y advertencias
- Solo verificado en GPUs NVIDIA Blackwell (`sm_120`) con Basalt `v0.11.0+`; NVFP4 requiere esa arquitectura, y no hay confirmación de que funcione en Ampere o Ada.
- El repositorio completo ocupa 221,3 GB; hay que descargar únicamente el `.basalt` deseado para evitar llenar el disco.
- La tabla n-gram por capa `IQ4_NL` se lee en streaming desde SSD si no se usa `--ple-io ram`, lo que introduce dependencia de I/O y menor rendimiento en discos lentos.
- KLD y PPL ratio se miden frente a BF16; no se reportan benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la calidad de razonamiento se debe evaluar aparte.
- La cuantizacion a 1, 2 y 3 bits solo está anunciada en tags; los benchmarks solo cubren Q4_K_M, IQ4_XS y NVFP4, por lo que no hay garantía de calidad en las cuantizaciones más agresivas.
- Idiomas soportados, longitud de contexto y soporte de tool calling no están documentados en la ficha.
- Licencia Apache-2.0 declarada por el autor de la cuantizacion, pero no encontró la licencia del modelo base Qwen4-35B-A3B en la información proporcionada; conviene verificar los términos del checkpoint original antes de uso comercial.
- Riesgos de sesgo y alucinación del modelo base no están documentados en la información disponible.

## Enlaces
- https://huggingface.co/Numaro/Qwen4-35B-A3B-NumaroQ-Basalt
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- https://huggingface.co/datasets/jesdga/basalt-quality-v2
- https://github.com/jesdga95/basalt
- https://numaro.tech
