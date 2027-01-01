# unifiedenergy11/PhaseGlimmer-30B

## Resumen

PhaseGlimmer-30B es un paquete de inferencia publicado por el usuario unifiedenergy11 que combina los pesos cuantizados en GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B` (derivados de la cuantización de Unsloth) con un motor propio denominado PhaseAttn Engine v15.0. El objetivo declarado es ejecutar el modelo sin reentrenamiento con una ventana de contexto de 1.048.576 tokens (1M) manteniendo la caché KV global en 0,914 GiB, frente a los 13,000 GiB del baseline en FP16, es decir, una reducción de 14,22x.

El modelo base cuenta con 27.854.794.240 parámetros según los metadatos del Hub y 52 capas densas: 39 capas de atención de ventana deslizante de 2048 tokens con RoPE normalizado y 13 capas globales puras sin RoPE (NoPE) con compuerta sigmoide, con 2 cabezas KV de dimensión 128 y matrices `W_K` y `W_V` independientes. Sobre esa arquitectura, el autor añade una base unificada `[K|V]` de rango 256 calibrada offline (`PHMLA200`), un parche de 7.473 líneas contra `llama.cpp` y un borrador oficial `DFlash-2` para decodificación especulativa.

Su relevancia es de tipo sistémico más que de modelado: propone una vía para servir contextos de un millón de tokens en hardware de consumo (los datos publicados se midieron en una AMD Radeon 8060S con Vulkan 1.4) sin modificar los pesos. La licencia Apache-2.0 del modelo base se mantiene en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas: 39 capas SWA-2048 con NORM-RoPE y 13 capas globales NoPE con compuerta sigmoide; 2 cabezas KV de 128 dimensiones; `W_K` y `W_V` separadas; MLA (`PHMLA200`) añadida por el motor |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) declarados con el motor PhaseAttn; ventana deslizante de 2048 en 39 de las 52 capas |
| Tipos de cuantizacion | GGUF; el paquete incluye target `UD-Q4_K_XL` (14,61 GiB) y borrador `DFlash-2 Q4_K_M` (1,75 GiB); el motor usa cuantización `phase_q2` para la caché KV |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`); base MLA en fichero `.phasemla`; parche de motor en `.patch` |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` emplea una arquitectura híbrida de atención: 39 capas con ventana deslizante local de 2048 tokens y RoPE normalizado, más 13 capas globales sin RoPE (NoPE) con compuerta sigmoide y 2 cabezas KV de 128 dimensiones con proyecciones `W_K` y `W_V` separadas. Esa separación impide aplicar las técnicas estándar de Multi-head Latent Attention que asumen `K=V`, y es el problema que aborda la contribución del autor.

Sobre los pesos sin modificar, el motor v15.0 aplica tres componentes: (1) `PHMLA200`, una base unificada `[K|V]` con transformada de Hadamard equilibrada de rango 256, precalibrada con una mezcla 50/50 de prosa y código mediante el script `calibrate_v15_glimmer_mla_cpu.py`, que comprime la caché KV global a 0,914 GiB; (2) un `MMVQ` con teselado para evitar el escalón de rendimiento de `MMQ` en RDNA 3.5; y (3) un `DFlash-2` con EMA en vivo para decodificación especulativa. No se ha reentrenado ningún peso: los SHA-256 de los GGUF son idénticos a los de Unsloth según el manifiesto del repositorio. La model card no detalla el corpus de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento de contexto largo: la model card reporta 40/40 de recuperación exacta y 20/20 en pruebas de trampa entre 16K y 120K tokens, y 10/10 más 5/5 a 32K.
- Generación de código: 23/24 (95,8 %) en el conjunto ciego `CODE-EXEC-24` de Python.
- Decodificación especulativa mediante el borrador `DFlash-2` incluido en el paquete.
- Compresión de caché KV con MLA unificada para `W_K` y `W_V` separadas.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Soporte de `llama.cpp` con backend Vulkan mediante el parche incluido.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto y 0,933 GiB de caché KV total, el modelo puede ingerir un árbol de código extenso y responder preguntas sobre él sin recuperación externa, algo inviable en GPU de consumo con una caché FP16 de 13 GiB.
- Asistentes de larga duración en local: conversaciones multi-turno con historial de cientos de miles de tokens caben en una GPU integrada, gracias a la ventana de 1M y a la compresión 14,22x de la caché.
- Generación de código asistida en estaciones de trabajo sin GPU dedicada: el paquete reporta 35,82 t/s en `CODE-EXEC-24` sobre una Radeon 8060S con Vulkan, lo que permite integrar el modelo en flujos de edición de código en equipos de consumo.
- Auditoría y resumen de documentación extensa: contratos, normativas o expedientes de más de 100K tokens, aprovechando los resultados de recuperación exacta entre 16K y 120K reportados por el autor.
- Evaluación de técnicas de compresión de caché KV: el repositorio incluye el calibrador offline (`calibrate_v15_glimmer_mla_cpu.py`), el parche y los recibos SHA-256, por lo que sirve como banco de pruebas reproducible para investigadores que estudien MLA sobre arquitecturas con `W_K` y `W_V` separadas.
- Despliegue en entornos con restricciones de memoria: el binario `llama.cpp` parcheado con backend Vulkan permite servir el modelo en equipos con 16 GB de memoria unificada, donde la variante FP16 no cabe.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una AMD Radeon 8060S con Vulkan 1.4 y sin reentrenamiento de pesos:

| Configuración | KV global / total | Recuperación 16K..120K | `CODE-EXEC-24` | Velocidad |
|---|---|---|---|---|
| Baseline FP16 | 13,000 GiB / 13,095 GiB (1,00x) | 29,7K: 10/10 + 8/8 | 21/24 (87,5 %) en 838,1 s | 9,47 t/s chat / 7,33 t/s CODE-24 |
| `DFlash-2` lineal stock (N=16) | 13,000 GiB / 13,095 GiB | no disponible | no disponible | 5,80 t/s chat (0,61x) |
| `Law XXII` MMVQ teselado + `DFlash-2` con EMA en vivo | 13,000 GiB / 13,095 GiB | no disponible | no disponible | 20,25 t/s chat (2,14x base, 3,49x stock) |
| `PHMLA200 r=256 + phase_q2` | 0,914 GiB / 0,933 GiB (14,22x) | 40/40 + 20/20 | 23/24 (95,8 %) en 658,4 s | 8,74 t/s a 118,2K / 10,26 t/s CODE-24 |
| Stack completo (`PHMLA200` + Q2 + `Law XXII`) | 0,914 GiB / 0,933 GiB (14,22x) | 10/10 + 5/5 a 32K | 23/24 (95,8 %) en 186,1 s | 35,82 t/s CODE-24 (4,50x en tiempo real frente a FP16) / 22,21 t/s a 32K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor sobre hardware concreto y no comparaciones contra modelos de terceros.

## Requisitos de hardware

- VRAM estimada: los pesos `UD-Q4_K_XL` ocupan 14,61 GiB y el borrador `DFlash-2 Q4_K_M` 1,75 GiB; la caché KV global a 1M con `PHMLA200` y `phase_q2` suma 0,914 GiB (0,933 GiB en total). El baseline FP16 equivalente necesita 13,000 GiB solo de caché KV global.
- GPU recomendadas: el autor valida una AMD Radeon 8060S (GPU integrada, memoria unificada) con Vulkan 1.4. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe, según los datos del autor, en equipos con memoria unificada de 16 GB o más que soporten Vulkan; no se aportan mediciones en tarjetas NVIDIA de consumo.
- Opciones de despliegue: `llama.cpp` con el parche `phaseattn_llamacpp_vulkan_v15_1579b0254.patch` aplicado sobre el commit `1579b0254` de `ggml-org/llama.cpp`, backend Vulkan y el fichero de base `.phasemla`. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: 35,82 t/s en `CODE-EXEC-24`, 22,21 t/s a 32K de profundidad y 20,25 t/s en chat con el stack `Law XXII`; 8,74 t/s a 118,2K con `PHMLA200` activo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV a contexto máximo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhaseGlimmer-30B (paquete) | 27,85B densos | 1M (con motor PhaseAttn) | 0,914 GiB con `PHMLA200` + `phase_q2` | Apache-2.0 | Hugging Face, requiere parche de `llama.cpp` |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 27,85B densos | mismo modelo, sin MLA | 13,000 GiB en FP16 (medición del autor) | Apache-2.0 | Hugging Face |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` | 27,85B densos | sin MLA | no disponible | Apache-2.0 | Hugging Face |

La comparación se limita al modelo base y a su cuantización de referencia, ya que el paquete PhaseGlimmer no es un modelo distinto sino un envoltorio de inferencia sobre los mismos pesos. No se dispone de datos frente a otros modelos de 30B de terceros.

## Limitaciones y advertencias

- Reproducibilidad y soporte: el rendimiento depende de un parche de 7.473 líneas fijado a un commit concreto de `llama.cpp` (`1579b0254`) y del backend Vulkan; no hay soporte documentado para CUDA, vLLM u otros runtimes.
- Todas las cifras proceden de un único entorno (AMD Radeon 8060S, Vulkan 1.4) y de mediciones del propio autor; no hay validación independiente.
- Idioma: el modelo solo declara inglés (`en`); el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni tasas de alucinación; las pruebas de recuperación exacta no sustituyen a una evaluación de fidelidad.
- Sesgos: no hay información sobre sesgos del modelo base en la documentación disponible.
- La licencia Apache-2.0 es permisiva para uso comercial, pero conviene verificar la licencia y las condiciones de los GGUF de Unsloth y del borrador `DFlash-2` antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el mismo día de la consulta; no hay evidencia de uso en producción ni de revisión por terceros.
- La model card está truncada en la información proporcionada, por lo que parte de la descripción de las Leyes XXI a XXIII no está disponible para verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unifiedenergy11/PhaseGlimmer-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio del motor: https://github.com/jacksonjp0311-gif/phase-attn
- Monografía (PDF citado en la model card): `paper/physics_of_intelligence_monograph.pdf` dentro del repositorio
- Whitepaper de física de memoria: `paper/phase_memory_physics_whitepaper.pdf`
- Recibo de verificación: `receipts/phaseattn_v15_phaseglimmer_receipt.json`
- Calibrador offline: `scripts/calibrate_v15_glimmer_mla_cpu.py`
- Modelos hermanos del autor: https://huggingface.co/unifiedenergy11/PhaseLFM3-1.7B-Zorai, https://huggingface.co/unifiedenergy11/PhaseGemma4-26B-A4B, https://huggingface.co/unifiedenergy11/PhaseGemma4-31B, https://huggingface.co/unifiedenergy11/PhaseQwen4-35B-A3B
