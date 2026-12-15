# scoltzero/Qwen4-35B-A3B-MIVFP4e

## Resumen

Qwen4-35B-A3B-MIVFP4e es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario scoltzero, preparado específicamente para el motor de inferencia ninfer-metal: un runtime en C++20, Objective-C++ y Metal 4, sin dependencias de Python ni MLX, diseñado para Apple Silicon de gama alta (M5 Ultra en adelante). El modelo conserva la arquitectura MoE del original con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con 40 capas que combinan 30 capas Gated DeltaNet y 10 capas de Qwen Sparse Attention, además de 4-Stream Hyper-Connections y N-gram PLE.

La relevancia de este checkpoint radica en que aplica una cuantización mixta offline (MIVFP4e) con protección SNR de capas sensibles, rotación FWHT-64 y tiling NAX específico para Metal 4, empaquetando los pesos en un único fichero `model.miv` de 31,74 GiB con un peso medio efectivo de 4,7086 bpw y una SQNR agregada de 22,745 dB. El modelo soporta decodificación especulativa mediante un draft model DFlash2 o el MTP embebido, y mantiene el contexto nativo de 1.048.576 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos con 8 activos, 4-Stream Hyper-Connections, N-gram PLE, hidden_size 2048, head_dim 256 |
| Parametros totales | ~35B (denominación A3B del modelo base) |
| Parametros activos | ~3B (denominación A3B del modelo base; no se detalla cifra exacta en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (nativo del modelo base) |
| Tipos de cuantizacion | MIVFP4e: Gauss-FP4 con FWHT-64 (444 objetos `mivfp4_gauss_g64_s16_v1`), Q8 promocionado por SNR (344 objetos `oq_affine_q8_g64_bf16_v1`), Q4 affine (129 objetos `oq_affine_q4`), BF16 directo (588 objetos `direct_bf16_v1`); 4,7086 bpw efectivos |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2 (formato propietario de ninfer-metal), más `miv_rotation_basis.safetensors`; tokenizer en `tokenizer.json`, `vocab.json`, `merges.txt`, `tiktoken.model` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, con 256 expertos y 8 activos por token. Incorpora 4-Stream Hyper-Connections, N-gram PLE (Positional Language Embeddings) y un hidden_size de 2048 con head_dim de 256. El checkpoint hereda estas características del modelo base y no modifica la arquitectura, solo los pesos.

La cuantización se realizó offline desde BF16 con el script `encoder/m5_mivfp4_quantize.py` del repositorio ninfer-metal. El proceso protege las Hyper-Connections de 4 flujos, las proyecciones GDN y las puertas sensibles mediante promoción Q8 guiada por SNR (344 objetos), cuantiza las proyecciones MoE y densas con ajuste gaussiano de Metal M5 Ultra (33.564.917.760 pesos ajustados, sin fallbacks de referencia) y conserva sin pérdida normas, embeddings, tablas N-gram PLE y componentes VLM/MTP en BF16 directo (588 objetos `direct_bf16_v1` y 3 `direct_i64_v1`). El resultado es un `model.miv` de 34.078.528.256 bytes con 22,745 dB de SQNR agregada.

## Capacidades

- Generación de texto conversacional y de razonamiento (pipeline `text-generation`, tags `conversational`).
- Capacidades de visión (tags `vision` y `vlm`; el paquete incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`).
- Razonamiento en modo thinking: la model card reporta métricas separadas para cadena de pensamiento y respuesta final con `temp=0.6`.
- Tool calling / function calling: la model card reporta pruebas con Claude Code Tool-Call, con 11/11 Tool-JSON válidos y 90,9% de hit en caché L3.
- Decodificación especulativa: soporta backend `dflash2` (draft model externo DFlash2-Q8) o MTP embebido de 1 capa (`--spec-backend mtp`).
- Contexto largo nativo de hasta 1.048.576 tokens, con prefill medido hasta 256K.
- Capacidades multilingües: no disponible (no se detalla en la información proporcionada).

## Casos de uso

- Asistente de programación agéntico en local: el modelo soporta tool calling y thinking mode, con métricas medidas de 180,3 ms de TTFT en follow-ups y 90,9% de hit en caché L3 en un flujo tipo Claude Code; adecuado para integrarse en entornos de desarrollo sobre Apple Silicon sin depender de la nube.
- Análisis de repositorios y documentos extensos: con 1.048.576 tokens de contexto nativo y prefill medido de 10.207 tok/s a 256K, permite cargar bases de código o documentación completa en una sola ventana sin troceado agresivo.
- Generación de código y matemáticas en producción: la model card reporta 395,4 tok/s en la dimensión de coding y math (W1), lo que lo hace viable para autocompletado y generación de código de baja latencia en estaciones M5 Ultra.
- Razonamiento multi-paso con cadena de pensamiento: el modo thinking con `temp=0.6` reporta 264,1 tok/s en cadena y 278,3 tok/s en respuesta, con un hueco de 18,2 ms entre ambas fases; útil para tareas de planificación y resolución de problemas complejos.
- Procesamiento de vídeo e imagen en local: los tags `vision` y `vlm` y los ficheros de preprocesado de vídeo indican soporte multimodal, aplicable a descripción de contenido audiovisual sin salida a servicios externos.
- Servicio de inferencia multiusuario en un solo equipo: con concurrencia recomendada B=1–4 (458,3 tok/s agregados a B=4, 120,1 tok/s por stream) y pico de UMA de 72,68 GiB, puede atender un pequeño equipo de desarrollo desde una única máquina M5 Ultra de 256 GiB.
- Despliegue con decodificación especulativa: el uso conjunto con el draft DFlash2-Q8 (524,08 MiB, 8,5 bpw) eleva el rendimiento de 200,7 tok/s autoregresivo a 488,3 tok/s en modo especulativo con `temp=0.0`, útil para aplicaciones interactivas sensibles a la latencia.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Ultra (80 GPU, 256 GiB) con MIVFP4e + DFlash2-Q8:

| Dimension | Resultado medido |
|---|---|
| Cold prefill 4K / 32K / 70K / 256K | 12.096 / 11.361 / 11.097 / 10.207 tok/s |
| Coding & Math (W1) | 395,4 tok/s |
| Thinking chain temp=0.6 (W2) | 264,1 tok/s cadena / 278,3 tok/s respuesta (267,1 global, hueco de 18,2 ms) |
| Claude Code Tool-Call + Thinking (W3) | 180,3 ms TTFT follow-up, 90,9% hit L3, 12,3 s wall time, 11/11 Tool-JSON |
| Baseline determinista temp=0.0 (W4) | 200,7 tok/s AR / 488,3 tok/s especulativo |
| Concurrencia y pico UMA | B=1–4 recomendado (458,3 tok/s a B=4, 120,1 tok/s por stream, hasta B=8), 72,68 GiB pico UMA |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/UMA estimada: el `model.miv` ocupa 31,74 GiB (34,08 GB); el pico de memoria unificada medido es de 72,68 GiB incluyendo KV cache y estado de ejecución.
- GPU recomendadas: Apple M5 Ultra con 256 GiB de memoria unificada (plataforma de referencia y verificada). El modelo está compilado para `MTLGPUFamilyApple10+` con NAX, Compute ICB y Dual-ANE.
- Cabida en GPU consumer: no aplica a GPUs NVIDIA/AMD; el formato `.miv` es específico de ninfer-metal y Metal 4, y no se distribuyen pesos GGUF ni safetensors estándar del modelo completo.
- Opciones de despliegue: ninfer-metal (`ninfer-metal-serve` y la aplicación MIV.app), runtime propio en C++20/Objective-C++ sin Python ni MLX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 10.207–12.096 tok/s según longitud; generación de 200,7 tok/s autoregresiva y 488,3 tok/s especulativa en baseline determinista; 395,4 tok/s en coding y math.
- Offload: en SKUs con menos memoria, la model card indica soporte de `mmap` desde SSD para las tablas PLE; en 256 GiB se mantienen residentes automáticamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MIVFP4e (este) | ~35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato `.miv` para ninfer-metal | Cuantización MIVFP4e, 4,7086 bpw, solo Apple Silicon M5+ |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, pesos BF16 | Modelo original sin cuantizar; requiere más memoria |
| scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8 | draft model (524,08 MiB, 8,5 bpw) | no disponible | no disponible en la información | Hugging Face | Modelo borrador para decodificación especulativa; complemento, no alternativa |

No se dispone de datos de benchmarks comparativos frente a otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato `.miv` v2 y el runtime ninfer-metal son propietarios y exclusivos de Apple Silicon M5+; no es posible cargar estos pesos en GPUs NVIDIA, AMD ni en Apple Silicon de generaciones anteriores.
- La cuantización a 4,7086 bpw con SQNR agregada de 22,745 dB implica pérdida de precisión frente al modelo base en BF16; no se han publicado evaluaciones de degradación por tarea.
- El modelo base tiene un tamaño de ~35B con ~3B activos; el pico de UMA de 72,68 GiB exige una máquina M5 Ultra de 256 GiB para la configuración recomendada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no se detalla la cobertura multilingüe; no se garantiza un rendimiento fuera del inglés o del chino sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base y del draft DFlash2-Q8 debe verificarse por separado antes de producción.
- El uso del backend `dflash2` omite la carga del MTP embebido de 1 capa y del KV compartido del MTP para ahorrar UMA; si se necesita el MTP, debe usarse `--spec-backend mtp`.
- La información de la model card procede del autor del checkpoint; las cifras de rendimiento no han sido replicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime ninfer-metal: https://github.com/scoltzero/ninfer-metal
- Script de cuantización: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
- Draft model DFlash2-Q8: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8
- Modelo DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
