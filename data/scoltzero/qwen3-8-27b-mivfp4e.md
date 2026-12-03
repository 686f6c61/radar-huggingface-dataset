# scoltzero/Qwen3.8-27B-MIVFP4e

## Resumen

Qwen3.8-27B-MIVFP4e es un checkpoint cuantizado del modelo Qwen/Qwen3.8-27B, publicado por el usuario scoltzero y orientado exclusivamente a inferencia nativa en Apple Silicon (M5 y posteriores). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión pre-cuantizada y pre-tileada para el runtime ninfer-metal, una suite de inferencia escrita en C++20, Objective-C++ y Metal 4, sin dependencia de Python ni del runtime de MLX. El modelo base cuenta con 64 capas (48 Gated DeltaNet y 16 de atención completa), hidden size de 5120, head_dim de 256 y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha reside en que ejemplifica una tendencia concreta: checkpoints empaquetados para hardware específico (en este caso, la familia Apple10 con soporte NAX) y con un pipeline de cuantización hardware-co-diseñado que incluye rotaciones ortogonales SpinQuant, suavizado de canales AWQ/DuQuant, transformada FWHT-64 y GPTQ/LDLQ en dominio rotado. El resultado es un archivo model.miv de 15,24 GiB (16,36 GB) con un promedio de aproximadamente 4,52 bits por peso, que preserva sin pérdidas la torre de visión del modelo VLM original.

El checkpoint incluye además decodificación especulativa integrada (MTP nativo embebido) y modelos borrador DFlash2 complementarios publicados por el mismo autor, con verificación bit-exacta declarada. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet + 16 capas de atención completa (64 capas totales) |
| Parametros totales | 27B (según denominación del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; ampliable a 512K (2,0x) y 1M (4,0x) mediante Dynamic YaRN |
| Tipos de cuantizacion | MIVFP4e: 4-bit `mivfp4_gauss_g64_s16_v1` / `mivfp4_nax_lane_g64_v2`, con promoción selectiva de `gdn_a`, `gdn_b` y `attention_v` a `q8_lane_v2`; promedio ~4,52 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2.1 (formato propietario de ninfer-metal); torre de visión en objetos `direct_bf16_v1` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas que combina 48 capas Gated DeltaNet con 16 capas de atención completa, con hidden_size de 5120, head_dim de 256 y rotary_dim de 64. Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3.8-27B.

La innovación técnica de este checkpoint es el pipeline de cuantización en cinco etapas: rotaciones ortogonales SpinQuant R1/R2 absorbidas en los caminos residuales y de valor/salida para suprimir valores atípicos de activación (con la base R1 persistida en `miv_rotation_basis.safetensors` a coste cero en inferencia); suavizado de canales AWQ/DuQuant entre pares SwiGLU y GDN; transformada de incoherencia FWHT-64 alineada a los tiles NAX de Apple10; GPTQ/LDLQ en dominio rotado con MACaQ de INT8 simulado; y pre-tileado tri-estado NAX con copia única de pesos que sirve tanto para decodificación QMV coalescida (M=1..2), verificación especulativa W4A16 (M=4..16) como prefill W4A8 INT8xINT8 (M>=32). El checkpoint incluye MTP nativo embebido (15 objetos .miv, 227,9 MiB) y la torre de visión y cabeza merger preservadas sin pérdidas (333 objetos, 0,858 GiB), sin coste de UMA en modo texto.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y decodificación especulativa mediante MTP nativo embebido y modelos borrador DFlash2 opcionales.
- Capacidades de visión (VLM): la torre de visión y la cabeza merger se preservan sin pérdidas en el checkpoint.
- Contexto ultralargo con Dynamic YaRN por niveles: hasta 1M tokens con escalado 4,0x, manteniendo bit-exactitud hasta 256K.
- Gestión avanzada de KV cache: ActKV-Lite y KVMem con puntuación de páginas LSE, política LRFU y offload a NVMe.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base podría soportarlo, pero no se documenta aquí.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: el checkpoint está diseñado para ejecutarse en M5 Ultra con 256 GiB de memoria unificada mediante ninfer-metal, lo que permite desplegar un modelo de 27B con contexto largo sin GPU dedicada.
- Asistentes de código con contexto de repositorio completo: con 262K tokens nativos (y hasta 1M con YaRN), el modelo puede ingerir múltiples archivos y mantener coherencia en tareas de refactorización o revisión.
- Procesamiento de documentos extensos con visión: al preservar la torre de visión, puede combinarse con entradas multimodales para analizar PDFs escaneados o capturas junto a texto largo.
- Servicio de chat de baja latencia en hardware de consumo: la decodificación especulativa con DFlash2-MIVFP4 alcanza 119,71 tok/s de media y 127,62 tok/s en pico en M5 Ultra, adecuado para interfaces conversacionales interactivas.
- Investigación en cuantización y hardware co-diseño: el pipeline documentado (SpinQuant, AWQ, FWHT-64, GPTQ) y los artefactos publicados sirven como referencia reproducible para estudiar cuantización 4-bit en Metal.
- Prototipado de agentes con memoria de sesión larga: la combinación de KVMem con offload NVMe y la exención de evicción de las 48 capas GDN permite mantener sesiones multi-turno prolongadas sin agotar la memoria unificada.
- Evaluación de decodificación especulativa: los tres borradores DFlash2 publicados (BF16, Q8 y MIVFP4) permiten comparar precisión, tamaño y velocidad con verificación bit-exacta declarada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son benchmarks de decodificación especulativa medidos en Apple M5 Ultra (80 GPU, 256 GiB, `affine4_g128`):

| Especulador | Tamano en disco | Decode medio | Pico decode (coding / reasoning / structured) | Aciertos / ronda | Pico UMA | Paridad de verificacion |
|---|---:|---:|---:|---:|---:|---|
| AR (sin especulacion) | — | 59,54 tok/s | 59,59 (59,6 / 59,5 / 59,5) | — | 15,88 GiB | base T=1 QMV |
| MTP nativo (embebido) | 0 B | 107,78 tok/s | 113,22 (113,2 / 110,2 / 99,9) | 1,75 (48,9%) | 16,27 GiB | 100% |
| DFlash2 BF16 (R1) | 3,585 GiB | 110,94 tok/s | 121,03 (121,0 / 116,4 / 95,4) | 2,12 (30,9%) | 20,47 GiB | 100% (3/3 bit-exact) |
| DFlash2-Q8 (8,5 bpw, R1) | 2,074 GiB | 116,38 tok/s (+4,9%) | 125,17 (125,2 / 123,7 / 100,3) | 2,08 (30,3%) | 18,77 GiB | 100% (3/3 bit-exact) |
| DFlash2-MIVFP4 (4,5 bpw, R1) | 1,268 GiB | 119,71 tok/s (+7,9%) | 127,62 (127,6 / 127,6 / 103,9) | 2,00 | no disponible | no disponible en el extracto |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La SQNR agregada del checkpoint principal se declara en 19,92 dB; el borrador DFlash2-Q8 reporta 45,43 dB.

## Requisitos de hardware

- VRAM/UMA estimada: el checkpoint principal requiere 15,88 GiB en modo texto (pico UMA medido con AR); con MTP nativo sube a 16,27 GiB; con DFlash2-MIVFP4, a aproximadamente 17,15 GiB (15,88 + 1,268). El borrador BF16 eleva el pico a 20,47 GiB.
- GPU recomendadas: Apple M5 Ultra (familia Apple10, Metal 4, NAX) con 256 GiB de memoria unificada, configuración sobre la que se validaron los benchmarks. El runtime exige `MTLGPUFamilyApple10+`.
- Compatibilidad con GPU de consumo: no está diseñado para GPUs NVIDIA o AMD; el formato `.miv` y el runtime ninfer-metal son específicos de Apple Silicon M5+. No se documenta compatibilidad con M4 o anteriores.
- Opciones de despliegue: exclusivamente ninfer-metal (C++20 / Objective-C++ / Metal 4). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 59,54 tok/s en decodificación autorregresiva y hasta 127,62 tok/s en pico con DFlash2-MIVFP4 sobre M5 Ultra. Para prefill se usa la ruta W4A8 INT8xINT8 NAX, sin cifras publicadas en la información disponible.
- Todos los kernels NAX están auditados con un máximo de 16 KiB de SRAM estática por threadgroup (15.872 B) y cero derrame de registros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MIVFP4e (este) | 27B | 262K nativo, 1M con YaRN | `.miv` v2.1 / ninfer-metal | Apache 2.0 | Hugging Face, 435 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | 262K nativo | safetensors / transformers, MLX | Apache 2.0 | Hugging Face |
| DFlash2-MIVFP4 (borrador complementario) | no disponible | no aplica (borrador) | `.miv` / ninfer-metal | Apache 2.0 | Hugging Face, mismo autor |

No se dispone en la información proporcionada de datos de benchmarks de calidad que permitan comparar el rendimiento de este checkpoint frente a otras cuantizaciones del mismo modelo base (por ejemplo, GGUF Q4 o MLX 4-bit), por lo que la comparativa se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- Dependencia total del runtime ninfer-metal y del hardware Apple M5+: el checkpoint no es utilizable con transformers, llama.cpp, vLLM ni MLX, lo que limita su portabilidad y su uso en infraestructura cloud convencional.
- El formato `.miv` v2.1 es propietario y su especificación no se detalla en la información disponible; la interoperabilidad con otras herramientas es nula.
- La cuantización a ~4,52 bpw con SQNR agregada de 19,92 dB implica una pérdida de precisión respecto al BF16 original; no se publican evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto.
- Los benchmarks de velocidad proceden de un único entorno (M5 Ultra, 256 GiB, `affine4_g128`) y no son extrapolables a otras configuraciones de memoria o de chip.
- La paridad bit-exacta de la verificación especulativa se declara para los borradores DFlash2, pero el extracto disponible no incluye la cifra de paridad para DFlash2-MIVFP4.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de Qwen/Qwen3.8-27B.
- El contexto extendido a 512K y 1M mediante Dynamic YaRN no es bit-exacto (2,0x y 4,0x respectivamente); solo hasta 256K se mantiene la pérdida nula.
- El modelo tiene 0 likes y 435 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime: https://github.com/scoltzero/ninfer-metal
- Script de cuantización: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
- Borrador DFlash2-MIVFP4: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4
- Borrador DFlash2-Q8: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8
- Borrador DFlash2 BF16: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2
