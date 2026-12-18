# SanookAi/drama-3-thai-8gb-toolkit

## Resumen

Drama-3 Thai 8 GB VRAM Toolkit es un conjunto de herramientas de código abierto publicado por SanookAi que permite adaptar el modelo de texto a voz `fishaudio/drama-3` (una arquitectura MoE de 35,9B parámetros con soporte para 83 idiomas) al idioma tailandés y comprimirlo para que quepa íntegramente en una GPU de consumo de 8 GB de VRAM. El repositorio no distribuye pesos precompilados, sino los scripts reproducibles de poda de expertos, calibración, cuantización con `imatrix` tailandés y despliegue mediante `audio.cpp`.

El objetivo técnico es reducir un GGUF `Q4_K` de 22,97 GiB a aproximadamente 6,9-7,0 GiB manteniendo las 40 capas de expertos enrutados residentes en GPU, sin offloading a RAM del host y sin coste de entrenamiento o destilación en la nube. La propuesta resulta relevante para desarrolladores que quieran ejecutar TTS de alta calidad con clonación de voz y etiquetas de emoción en hardware local asequible (verificado en una RTX 3070 Ti de 8 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos y torre de audio MTP) |
| Parametros totales | 35,9B (modelo base `fishaudio/drama-3` V2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el toolkit recomienda `ctx=1536` para el presupuesto de VRAM) |
| Tipos de cuantizacion | Q2_LF, Q4_K, Q4_0, Q6_K, Q8_0, BF16, F16, F32 (codec en CPU) |
| Idiomas soportados | tailandés (th); modelo base con 83 idiomas |
| Licencia | MIT |
| Formato de pesos | GGUF (no se incluyen pesos en el repositorio; solo scripts) |

## Arquitectura y entrenamiento

El modelo subyacente `fishaudio/drama-3` es un transformer con mezcla de expertos (MoE) de 35,9B parámetros y 83 idiomas, con una torre de audio de 13 capas MTP y un codec DAC de Fish Audio. El toolkit aplica poda de expertos por capa mediante programación dinámica con asignación coseno-óptima: las capas superiores (L20-L39) son mucho más dispersas para tailandés que las capas fonéticas iniciales (L01-L11), mientras que la capa L00 se mantiene sin podar (256/256 en Q4_K). El presupuesto de precisión asigna Q8_0 al `shared_expert` (127,8 MiB) para proteger la estabilidad residual de SwiGLU, Q4_0 a `embed_tokens`, Q4_K con `imatrix` tailandés a la atención densa y Q6_K a las 78 proyecciones de la torre de audio.

El proceso de calibración usa un perfilador GPU por capas con dequantizador CUDA vectorizado (diferencia máxima verificada de 0,00e+00 frente a `gguf.dequantize`) que recoge saliencia híbrida output-norm (70% audio, 30% texto) y Hessiano diagonal `imatrix`. El refit de `shared_expert` se resuelve de forma cerrada con ridge regression `(H_s^T H_s + λ I) ΔW^T = H_s^T (Y_full - Y_pruned)` sin retropropagación, aplicándose solo cuando el MSE de validación baja más de un 0,5%. No se especifican datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Texto a voz (TTS) en tailandés con salida de audio a 44,1 kHz.
- Clonación de voz multi-hablante: soporta 1-2 voces en un mismo clip mediante etiquetas `<|speaker:0|>` y `<|speaker:1|>`.
- Etiquetas de emoción en línea: `[grimly, tense suspense]`, `[softly, warm and confiding]`, `[excited, fast and thrilling]`, entre otras.
- Inferencia en GPU de 8 GB con las 40 capas de expertos residentes (sin offloading a RAM del host).
- Ejecución sin compilación de C++/CUDA mediante binarios precompilados de `audio.cpp` v0.9.7 para Windows CUDA 13.3 (sm_75-sm_120).
- Cuantización paralela con `ggml_quantize_chunk` en 8 hilos con `imatrix` tailandés.
- Codec DAC de Fish ejecutado en CPU (0 MiB de VRAM).
- Modelo base multilingüe (83 idiomas), aunque el toolkit está optimizado para tailandés.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede generar respuestas de voz naturales con etiquetas de emoción para guiones de soporte, aprovechando la clonación de voz para mantener una voz de marca consistente.
- Audiolibros y narración: con `ctx=1536` y etiquetas de emoción, se pueden narrar capítulos con cambios de tono (suspense, ternura, excitación) y dos voces para diálogos.
- Doblaje y localización de contenido: la clonación de voz permite replicar voces de actores para doblar vídeos al tailandés manteniendo el timbre original.
- Asistentes de voz embebidos: al caber en una RTX 3070 Ti de 8 GB con latencia de ~1,9-2,0x RTF, es viable integrarlo en estaciones de trabajo locales sin depender de la nube.
- Generación de audios para accesibilidad: convertir texto tailandés en audio para lectores de pantalla o contenidos educativos en entornos con GPU de consumo.
- Prototipado de agentes conversacionales con voz: combinado con un LLM local, el toolkit permite construir pipelines de voz a voz completamente locales con coste cero de GPU en la nube.
- Investigación en compresión de MoE: los scripts de poda por capa, calibración `imatrix` y refit ridge sirven como receta reproducible para comprimir otros modelos MoE multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta métricas de despliegue verificadas en una RTX 3070 Ti (8.192 MiB, sm_86, Windows 11) con `audio.cpp` v0.9.7:

| Metrica | Valor |
|---|---|
| Tamano del GGUF tras poda | ~6,94-6,97 GiB (desde 22,97 GiB, -70%) |
| VRAM dedicada en inferencia | ~6,00 GiB (`zero_spill` en `ctx=1536`) |
| Tiempo de carga | ~15 s |
| RAM del host | ~8 GB |
| Velocidad | ~1,9-2,0x RTF |
| Ediciones publicadas | Pro (6,10 GiB, Q2_LF), Turbo (5,92 GiB, 4,50x RT), Max (11,87 GiB, 100% tailandés activo) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,00 GiB dedicados con `ctx=1536`, `prefill_cache_mb=0` y codec DAC en CPU (0 MiB de VRAM).
- GPU recomendada: NVIDIA RTX 3070 Ti de 8 GiB (verificada, sm_86). Compatible con sm_75-sm_120 según el binario precompilado de `audio.cpp` v0.9.7 (CUDA 13.3).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con arquitectura sm_75 o posterior.
- Opciones de despliegue: `audio.cpp` v0.9.7 (binario Windows precompilado, sin compilación), con `text_chunk_size=2000` y `top_k=4097` como ajustes recomendados para tailandés.
- Latencia y throughput: ~1,9-2,0x RTF en RTX 3070 Ti; la edición Turbo reporta 4,50x RT; carga de ~15 s y ~8 GB de RAM del host.
- RAM del sistema: ~8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drama-3 Thai 8 GB Toolkit (SanookAi) | 35,9B MoE (base) | no disponible | MIT | Solo scripts y receta; pesos no incluidos |
| fishaudio/drama-3 (base) | 35,9B MoE, 83 idiomas | no disponible | no disponible | Pesos GGUF Q4_K de 22,97 GiB |
| Ediciones Pro/Turbo/Max (SanookAi/drama-3-thai) | 35,9B MoE podado | no disponible | MIT | Pesos publicados (6,10 / 5,92 / 11,87 GiB) |

No se dispone de datos de benchmarks comparativos con otros modelos TTS (por ejemplo, XTTS, Bark o VALL-E) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio distribuye únicamente el toolkit Python, documentación y plantillas de licencia; no incluye pesos `.gguf`, cachés de calibración ni archivos de audio.
- Para redistribuir un GGUF podado en tailandés es necesario ejecutar el pipeline sobre un dataset de voz con licencia abierta (por ejemplo, Mozilla Common Voice Thai, CC0).
- El modelo está optimizado para tailandés; el rendimiento en otros idiomas del modelo base no está verificado tras la poda.
- Riesgo de alucinación y artefactos de audio: el autor menciona textura metálica sutil en los codebooks residuales c1..c9 si no se aplica la actualización Q4_K a Q6_K en la torre de audio.
- Dos trampas de Unicode tailandés documentadas: usar `text_chunk_size=2000` (el tailandés carece de espacios entre palabras y de puntos) y ajustar empíricamente `frames/char` en el corpus de calibración.
- La configuración de muestreo por defecto debe ser `top_k=4097` para evitar pausas largas de silencio.
- El binario precompilado de `audio.cpp` está orientado a Windows 11 con CUDA 13.3; el despliegue en Linux requiere compilación propia no cubierta por el toolkit.
- Licencia MIT: permite uso comercial, pero el modelo base `fishaudio/drama-3` puede tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Repositorio del toolkit: https://huggingface.co/SanookAi/drama-3-thai-8gb-toolkit
- Ediciones con pesos publicados: https://huggingface.co/SanookAi/drama-3-thai
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Motor de inferencia `audio.cpp`: https://github.com/0xShug0/audio.cpp
