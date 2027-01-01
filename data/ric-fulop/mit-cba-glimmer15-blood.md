# ric-fulop/MIT-CBA-Glimmer15-Blood

## Resumen

Glimmer15-Blood es un paquete GGUF y un motor de inferencia nativo para Apple Silicon pensado para ejecutar el modelo multimodal Muse-Glimmer-1.5-30B (familia de 27.854.794.240 parametros de pesos completos, segun metadatos del Hub). Lo publica el usuario ric-fulop en Hugging Face el 25 de diciembre de 2026 y esta etiquetado como pipeline image-text-to-text, con licencia Apache 2.0 y soporte declarado unicamente de ingles.

El problema que aborda no es la creacion de un modelo nuevo, sino la eficiencia del despliegue: sustituye la pila Python + PyTorch + ExecuTorch por un binario nativo de 1,6 MB para macOS arm64, con cuantizacion GGUF, decodificacion especulativa de arbol (DFlash-2 con 16 nodos DDTree, Zero-Entropy y AdaSpark) y aceleracion Metal 4 en Apple Silicon M5 y posteriores. Segun la model card, esto reduce la memoria en reposo y acelera la decodificacion frente a la pila oficial `muse-inference`.

Su relevancia para desarrolladores es la combinacion de contexto largo (256K con KV paginado en INT4), vision ViT-G/14, batching continuo de 8 clientes y un agente RLM nativo dentro de una sola binary, lo que permite servir capacidades multimodales y agenticas en equipos Mac sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Muse-Glimmer-1.5-30B; vision ViT-G/14 de 50 capas; no se detalla el bloque del LLM |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 256K (KV paginado perezosamente en Global INT4) |
| Tipos de cuantizacion | GGUF: UD-Q2_K_XL, UD-IQ2_XXS (edicion 16 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Motor de inferencia | Blood + Apple Metal 4, binario nativo de 1,6 MB (`blood_cpp`), sin Python/PyTorch/ExecuTorch |
| Hardware objetivo | Apple Silicon M1-M6 (Metal 4 Neural Accelerators en M5 y posteriores; fallback Metal 3.2 en M1-M4) |
| Funciones de inferencia | Decodificacion especulativa 16 nodos DDTree, Zero-Entropy, AdaSpark, Grammar-as-a-Drafter, D-Cut, SAW-INT4 FWHT, continuous batching de 8 clientes, paged KV, agente RLM nativo |
| Base models | meta-models/Muse-Glimmer-1.5-30B, unsloth/Muse-Glimmer-1.5-30B-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, del que no se aportan datos de entrenamiento (tokens, composicion del dataset ni proceso de RLHF/DPO) en la informacion disponible. La ficha describe principalmente la capa de inferencia y los pesos cuantizados, no el entrenamiento del modelo base.

La innovacion tecnica destacada reside en el motor Blood sobre Metal 4. Segun la model card, combina arboles de borrador de 16 nodos con verificacion Zero-Entropy (`--spec-mode ze`/`mze`), injerto de n-gramas del prompt y del historial con anchura adaptativa EMA, borrador guiado por gramatica RFC 8259 estricta con omision de `lm_head` para llamadas a herramientas, decodificacion especulativa por lotes `D-Cut` para varios clientes y rotacion FWHT de 32 dimensiones en el KV global INT4. Tambien incorpora optimizaciones de kernels Metal KDA: `dflash_topk16` paralelo en dos etapas, `dflash_attn_swa` con Flash-SplitK, GEMMs del drafter DFlash-2 con FP16-MMA y un `post_norm_add_rms_norm` fusionado que elimina 104 dispatches por pasada. En M5 se activa un camino Metal 4 con dequantizacion una sola vez y `mpp::tensor_ops::matmul2d`.

## Capacidades

- Generacion de texto de forma autoregresiva con decodificacion especulativa sin perdida, segun la card con paridad bit-exacta en las pruebas 128/128 y 130/130.
- Descripcion e interpretacion de imagenes mediante el encoder ViT-G/14 de 50 capas, con `VisionCache` SHA-256 para turnos repetidos.
- Contexto de hasta 256K tokens con KV paginado en INT4, lo que permite conversaciones largas y documentos extensos.
- Llamada a funciones y salida de herramientas mediante `<atem:function_calls>` y decodificacion restringida a JSON RFC 8259 valido.
- Modo de razonamiento por especulacion (Zero-Entropy y variante MZE) integrado en la decodificacion.
- Inferencia multimodal servicio con continuous batching de 8 clientes y prefijo en disco con LRU de 8 entradas.
- Agente RLM nativo incluido en el motor.
- Capacidades multilingues limitadas al ingles declarado en la model card.

## Casos de uso

- Atencion al cliente multimodal: el motor puede atender 8 conversaciones simultaneas con batching continuo y un contexto de 256K tokens para mantener historiales largos e incluir capturas de pantalla o documentos escaneados mediante ViT-G/14.
- Automatizacion de agentes en local: el agente RLM nativo y la llamada a funciones con JSON estricto permiten ejecutar bucles multi-paso en Mac sin infraestructura de nube, con salida JSON validada por gramatica en la mayoria de los tool calls.
- Asistente de edicion de codigo en portatiles Mac: la decodificacion especulativa con injerto de n-gramas y anchura adaptativa reduce el numero de pasos de GPU en ediciones de codigo, lo que resulta util para autocompletado interactivo y refactors locales.
- Transcripcion de documentos e imagenes de negocio: la entrada image-text-to-text permite extraer informacion estructurada de capturas o folletos, devolviendo JSON conforme a esquema gracias a la gramatica de decodificacion.
- Evaluacion de modelos y pruebas de regresion: el binario de 1,6 MB arranca en 0,34 s y factura 0 dependencias de Python, lo que simplifica los pipelines de CI en macOS arm64 para ejecutar suites de verificación con paridad bit-exacta.
- Despliegue en Macs de 16 GB: la edicion de 16 GB con UD-IQ2_XXS y `--prefill-chunk 128` mantiene el estado estatico en unos 10,24 GiB, suficiente para que desarrolladores individuales sirvan un asistente multimodal local con contexto largo sin swap.
- Procesamiento por lotes de vision en M5: el camino Metal 4 acelera la prefill y el encoder de vision, lo que lo hace adecuado para clasificar o resumir lotes de imagenes en estaciones Mac M5.

## Benchmarks y rendimiento

La model card publica mediciones en Apple M5 Max con 128 GB de memoria unificada frente a la pila oficial `muse-inference` (`model.pte` 8da4w).

| Metrica | `muse-inference` oficial | Glimmer15-Blood | Mejora |
|---|---:|---:|---|
| Huella del binario | Python + PyTorch + ExecuTorch + Helion | 1,6 MB (`blood_cpp`) | Sin dependencias |
| Arranque en frio del servidor | 21,1 s | 0,34 s (0,94 s con cache fria de FS) | 62x |
| Memoria estatica (LLM + DFlash-2 + KV + 8 lotes) | 19,94 GB RSS | 14,13 GiB (10,24 GiB edicion 16 GB) | -4,8 GB (-24%) |
| KV en reposo con tope 256K | Asignacion estatica inicial | 114,5 MiB KV (12,17 GB GPU total) | >1,1 GB ahorrados |
| Decodificacion pura en streaming (1.024 tokens) | 30,9 tok/s | 50,6 tok/s (`mean_acc = 6,77/8`) | +63,8% (1,64x) |
| Streaming extremo a extremo (1.024 tokens) | 27,7-29,4 tok/s | 48,1 tok/s (TTFT 1,07 s) | +64% a +74% |
| Paridad especulativa greedy de 128 tokens | — | 46,39 tok/s frente a 25,43 tok/s (128/128 exactos) | 1,82x sin perdida |
| Llamada a herramienta (`ipython` JSON) | 6,11 s | 6,15 s (`mean_acc = 4,29`, JSON exacto) | ~1,0x |
| Prefill de 1K en M5 (Metal 4) | 67,6 tok/s | 169,4 tok/s | 2,50x |
| GEMMs de prefill M=512 en M5 | — | 10,92-12,86 TFLOP/s | 3,59x-3,71x |
| Encoder ViT-G/14 | 2.813 ms | 2.215 ms | 1,27x |

Ademas se citan mejoras en el drafter: `2,66x` frente a `r1`, `+32,3%` de tokens por ciclo (8,06 frente a 6,09) con 130/130 exactos en ediciones de codigo, `+10,1%` de aceptacion en llamadas a herramienta (6,36 a 7,00 tokens por ciclo) y `1,38x-1,75x` menos pasos de GPU con `D-Cut`. Se reportan 48/48 tests unitarios y `>4x` menor MSE de valores atipicos L2 en el KV global INT4. No constan resultados de benchmarks academicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 10,24 GiB en estado estatico con la edicion de 16 GB (UD-IQ2_XXS); 14,13 GiB con el servidor completo de 8 clientes; 12,17 GB de asignacion GPU total con tope de KV de 256K.
- GPU recomendadas: Apple M5 Max y cualquier chip Apple Silicon compatible con Metal 4 Neural Accelerators (M5 y posteriores); en M1-M4 funciona con fallback Metal 3.2 sin las aceleraciones de prefill y vision.
- Cabe en equipos consumer: si, en Macs con 16 GB de memoria unificada usando la edicion dedicada; en 24, 32, 64 o 128 GB se recomienda la configuracion completa de servidor.
- Opciones de despliegue: el motor propio `blood_cpp` (binario nativo macOS arm64); los pesos base en GGUF tambien pueden usarse con otros runners GGUF genericos, aunque las funciones especulativas y Metal 4 descritas pertenecen a este motor.
- Latencia y throughput: arranque de 0,34 s, TTFT de 1,07 s en streaming de 1.024 tokens, 50,6 tok/s en decodificacion pura y 48,1 tok/s extremo a extremo en M5 Max; en M5 el prefill de 1K alcanza 169,4 tok/s.

## Comparativa con modelos similares

| Aspecto | Glimmer15-Blood (GGUF de Muse-Glimmer-1.5-30B) | Muse-Glimmer-1.5-30B original (pila `muse-inference`) | Muse-Glimmer-1.5-30B-GGUF de unsloth |
|---|---|---|---|
| Parametros | 27.854.794.240 | Mismo modelo base | Mismo modelo base |
| Contexto | 256K con KV paginado INT4 | No disponible en la informacion | No disponible en la informacion |
| Cuantizacion | UD-Q2_K_XL, UD-IQ2_XXS | 8da4w (`model.pte`) | GGUF generico |
| Motor | Blood + Metal 4 nativo (1,6 MB) | Python + PyTorch + ExecuTorch + Helion | Runner GGUF generico |
| Rendimiento decodificacion | 50,6 tok/s en M5 Max | 30,9 tok/s | No disponible |
| Arranque | 0,34 s | 21,1 s | No disponible |
| Memoria | 14,13 GiB (10,24 GiB en 16 GB) | 19,94 GB RSS | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: solo se declara ingles; no hay evidencia de calidad multilingue en castellano y su uso en produccion en otros idiomas requeriria evaluacion propia.
- Plataforma: el binario es exclusivamente macOS arm64 para Apple Silicon; no hay soporte declarado para CUDA, Linux ni x86.
- Cuantizacion agresiva: las configuraciones UD-Q2_K_XL y UD-IQ2_XXS son de 2 bits, lo que puede degradar capacidades de razonamiento y fidelidad factual frente a pesos de mayor precision; no se publican evaluaciones de calidad por cuantizacion.
- Riesgo de alucinacion: no hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) ni evaluaciones de factualidad que permitan dimensionar el riesgo.
- Ficha del autor: gran parte de la model card describe el motor y sus metricas internas en lugar del modelo base, lo que dificulta verificar la calidad del propio modelo subyacente; algunas cifras proceden de suites propias (`verify_live.py`) no auditadas externamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Muse-Glimmer-1.5-30B y de los pesos GGUF de unsloth, que no se detallan.
- Memoria: en Macs de 16 GB la edicion reducida se acerca al limite de working set de Metal de macOS (10,67 GiB), por lo que un uso intensivo con contexto muy largo puede provocar presion de memoria.
- Prefill y vision: las mejoras de 2,50x en prefill y 1,27x en vision solo se aplican en M5 o posteriores; en M1-M4 el rendimiento sera inferior al reportado.

## Enlaces

- Hugging Face: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer15-Blood
- Binario nativo citeado en la card: `bin/blood_cpp` dentro del repositorio
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- GGUF base: unsloth/Muse-Glimmer-1.5-30B-GGUF
- Papers citados en la model card: arXiv:2607.19438, arXiv:2604.12989, arXiv:2612.38337, arXiv:2610.05774, arXiv:2607.14647, arXiv:2611.28349, arXiv:2604.19157, arXiv:2607.22634, arXiv:2612.25280
