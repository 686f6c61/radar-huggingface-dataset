# scoltzero/Qwen4-35B-A3B-MIVFP4e

## Resumen

Qwen4-35B-A3B-MIVFP4e es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario scoltzero, específicamente empaquetado para el motor de inferencia ninfer-metal, escrito en C++20/Objective-C++ y Metal 4 y diseñado para Apple Silicon de generación M5 en adelante. El modelo base es un transformer híbrido de 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention) con arquitectura MoE de 256 expertos con 8 activos, 4-Stream Hyper-Connections, N-gram PLE/Engram y un contexto nativo de 1.048.576 tokens.

El problema que resuelve es doble: por un lado, ofrecer una cuantización de precisión mixta (MIVFP4e, con promoción selectiva a Q8 en capas sensibles y Gauss-FP4 con rotación FWHT-64 en las proyecciones MoE y densas) que reduce el peso del modelo a unos 19,36 GiB para el tronco; por otro, decouplar el artefacto en tres ficheros (model.miv, mtp.miv y engram.miv) con almacenamiento row-interleaved del Engram y soporte de SSD offload vía mmap, de modo que el modelo pueda ejecutarse en un Mac con 256 GiB de memoria unificada sin penalización de velocidad en decodificación.

Es relevante ahora porque demuestra una vía práctica de inferencia local de un MoE de gran tamaño en hardware Apple, con decodificación especulativa (DFlash2 o MTP), modo thinking y soporte de tool calling, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), MoE 256x8, 4-Stream Hyper-Connections, N-gram PLE/Engram |
| Parametros totales | No disponible (el nombre indica 35B, sin confirmar en la ficha) |
| Parametros activos | No disponible (MoE con 8 expertos activos de 256, sin cifra de parametros activos) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | MIVFP4e (Gauss-FP4 con FWHT-64, 4,7086 bpw efectivo), Q8 en capas sensibles, Q6 y Q4 para Engram |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .miv v2 (tres ficheros: model.miv, mtp.miv, engram.miv / engram_q4.miv) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (un mecanismo de atención lineal/SSM) con capas de Qwen Sparse Attention, lo que permite un contexto nativo de más de un millón de tokens con coste subcuadrático en la parte lineal. La dimensión oculta es 2048, con head_dim de 256, y el bloque MoE tiene 256 expertos con 8 activos. Además incorpora 4-Stream Hyper-Connections y tablas PLE/Engram basadas en N-gramas, almacenadas en 128 shards.

La cuantización se realizó offline desde BF16 con el script m5_mivfp4_quantize.py del repositorio ninfer-metal. Se protegen las capas sensibles (Hyper-Connections, proyecciones GDN y gates) mediante promoción a Q8 guiada por SNR (344 objetos oq_affine_q8_g64_bf16_v1), se omiten las rotaciones SpinQuant R1 incompatibles y se cuantizan las proyecciones MoE y densas con ajuste gaussiano sobre Metal (33.564.917.760 pesos ajustados, sin fallbacks), generando 444 objetos mivfp4_gauss_g64_s16_v1 (207 con rotación FWHT-64 y 41 pares de expertos MoE co-localizados) y 129 objetos oq_affine_q4. El SQNR agregado es de 22,745 dB. El Engram se exporta en Q6 (16,69 GiB, 34,971 dB SQNR) con una variante Q4 opcional de 11,92 GiB reempaquetada sin pérdida. El tronco y la cabeza MTP son bit-idénticos (0 ULP) respecto a la release de diciembre.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think), con velocidades medidas de 264,1 tok/s en la cadena de pensamiento y 278,3 tok/s en la respuesta.
- Generación de código y matemáticas (el benchmark W1 reporta 395,4 tok/s).
- Soporte de tool calling y function calling, verificado con Claude Code (11/11 Tool-JSON correctos).
- Capacidades de agente y razonamiento multi-paso, con TTFT de 90,3 ms en follow-up y 90,9% de acierto de caché L3.
- Capacidades de visión: el tronco incluye los componentes VLM (towers de visión) en model.miv.
- Decodificación especulativa mediante DFlash2 (modelo compañero Q8, 524,08 MiB, 8,5 bpw) o la cabeza MTP decoplada (mtp.miv, 467,6 MiB).
- Contexto largo de hasta 1.048.576 tokens con prefill medido de más de 10.000 tok/s incluso a 256K.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo soporta tool calling y modo thinking y se integra con agentes tipo Claude Code; con 395,4 tok/s en tareas de código y matemáticas es viable para edición interactiva de repositorios sin salir del Mac.
- Atención al cliente con contexto largo: la ventana nativa de 1.048.576 tokens permite mantener historiales extensos y documentación de producto en el mismo prompt, con prefill de ~10.000 tok/s a 256K.
- Procesamiento de documentos extensos con visión: al incluir los towers VLM en el tronco, puede analizar PDFs escaneados o capturas junto con texto largo en una sola pasada.
- Pipelines de agentes multi-paso: la cabeza MTP y el modelo DFlash2 permiten decodificación especulativa (488,3 tok/s frente a 200,7 tok/s autoregresivo en modo determinista), útil en bucles de razonamiento y llamadas a herramientas.
- Servidor de inferencia local multiusuario: con concurrencia recomendada de B=1 a 4 (458,3 tok/s agregados a B=4, 120,1 tok/s por stream) y hasta B=8, sirve equipos pequeños con pico de 72,68 GiB de UMA.
- Evaluación de modelos y experimentación en investigación: la licencia Apache 2.0 y la disponibilidad de variantes Q6/Q4 del Engram facilitan reproducir experimentos de cuantización y comparar configuraciones sin redescargar el tronco.
- Despliegue con restricciones de memoria: el modo SSD offload (--ple-residency mmap) reduce la residencia en GPU a 0 B y el footprint del proceso en 16,8 GiB (Q6) o 12,0 GiB (Q4) sin pérdida de velocidad en decodificación en caliente.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Ultra (80 GPU, 256 GiB), con MIVFP4e + DFlash2-Q8:

| Dimension | Resultado |
|---|---|
| Prefill en frío (4K / 32K / 70K / 256K) | 12.096 / 11.361 / 11.097 / 10.207 tok/s |
| Código y matemáticas (W1) | 395,4 tok/s |
| Cadena de pensamiento temp=0.6 (W2) | 264,1 tok/s thinking / 278,3 tok/s respuesta (267,1 global, gap 18,2 ms) |
| Tool calling + thinking (W3) | TTFT follow-up 180,3 ms, 90,9% hit L3, 12,3 s wall time, 11/11 Tool-JSON |
| Baseline determinista temp=0.0 (W4) | 200,7 tok/s AR / 488,3 tok/s especulativo |
| Concurrencia recomendada | B=1–4 (458,3 tok/s @ B=4, 120,1 tok/s por stream), hasta B=8 |
| Pico de UMA | 72,68 GiB |

Paridad de calidad (4K PPL, KV affine4_g128, atención exact_nax): la variante single-file residente Q4 de diciembre obtiene 4,07532 de PPL y 0,70403 de Top-1 Accuracy; los datos de las variantes de tres ficheros y SSD offload están parcialmente truncados en la información disponible.

## Requisitos de hardware

- VRAM/UMA estimada: el tronco model.miv ocupa 19,36 GiB, mtp.miv 467,6 MiB y engram.miv 16,69 GiB (Q6) o 11,92 GiB (Q4); el pico medido de UMA en inferencia es 72,68 GiB con B=1–4.
- GPU recomendadas: Apple M5 Ultra con 80 núcleos GPU y 256 GiB de memoria unificada (requiere MTLGPUFamilyApple10+ y Metal 4 con NAX).
- Cabe en GPU de consumo: no en el sentido habitual; está diseñado para Apple Silicon M5+ con memoria unificada grande, no para GPUs NVIDIA/AMD consumer ni para Mac con menos memoria.
- Opciones de despliegue: motor ninfer-metal (C++20/Objective-C++/Metal 4, sin Python ni runtime MLX) y la aplicación MIV.app; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; prefill de 10.207–12.096 tok/s según longitud, decodificación de 200,7 tok/s autoregresiva y 488,3 tok/s con especulación en modo determinista.
- SSD offload: con --ple-residency mmap el Engram se carga desde disco con MAP_PRIVATE + MADV_RANDOM, prefetch multihilo y staging UMA asíncrono con MTLSharedEvent, reduciendo la residencia en GPU a 0 B y el footprint del proceso en 16,8 GiB (Q6) o 12,0 GiB (Q4) sin pérdida de rendimiento en decodificación en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MIVFP4e | 35B (MoE 256x8, activos no disponibles) | 1.048.576 | Apache 2.0 | Hugging Face, formato .miv para ninfer-metal |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE 256x8) | 1.048.576 | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8 (compañero) | Modelo draft de 524,08 MiB | No disponible | Apache 2.0 | Hugging Face, formato .miv |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- El artefacto está atado al motor ninfer-metal y a Apple Silicon M5+ con Metal 4 y NAX; no es portable a CUDA, ROCm ni a versiones anteriores de macOS/Metal.
- El formato .miv v2 en tres ficheros requiere gestionar manualmente las variantes de Engram (q6 por defecto, q4 opcional) y la elección de backend especulativo (dflash2 o mtp); una configuración incorrecta puede cargar ficheros innecesarios o fallar al descubrir el compañero.
- La cuantización MIVFP4e tiene un SQNR agregado de 22,745 dB; aunque el tronco es bit-idéntico a la release anterior, la precisión efectiva es inferior a BF16 y puede afectar a tareas sensibles.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser una cuantización del base Qwen4-35B-A3B, hereda los sesgos y limitaciones del modelo original, que no se detallan aquí.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- El modo SSD offload depende de mmap y prefetch multihilo; en discos lentos o con carga concurrente alta el rendimiento podría degradarse, aunque el autor reporta paridad en decodificación en caliente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor ninfer-metal tienen sus propias condiciones que deben verificarse por separado.
- El modelo compañero DFlash2-Q8 tiene is_causal: true y auto-desactiva mtp.miv para ahorrar UMA; mezclar backends sin revisar la configuración puede provocar errores.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo compañero DFlash2-Q8: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8
- Repositorio del modelo draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor de inferencia ninfer-metal: https://github.com/scoltzero/ninfer-metal
- Script de cuantización: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
