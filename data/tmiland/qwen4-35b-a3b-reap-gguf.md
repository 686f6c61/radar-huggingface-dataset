# tmiland/Qwen4-35B-A3B-REAP-GGUF

## Resumen

Qwen4-35B-A3B-REAP-GGUF es una versión podada y cuantizada del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario tmiland. Se trata de un modelo de arquitectura Mixture of Experts (MoE) al que se le ha aplicado una poda de expertos del 50 % mediante la técnica REAP (layerwise, 128 de 256 expertos retenidos en las 40 capas MoE), manteniendo el enrutado top-8 original. El resultado conserva el codificador de visión del modelo base (exportado como `mmproj-BF16.gguf`) y el cabezal MTP (Multi-Token Prediction) para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~40 000 millones de parámetros totales (con ~3 000 millones activos por token, según la nomenclatura A3B) en GPUs de consumo mediante cuantización GGUF, con variantes desde 17,46 GB (UD-IQ1_S) hasta 79,75 GB (BF16). El repositorio incluye una tabla "engram" por capa (n-gram) que se empaqueta como segundo shard en cada cuantización, y sigue las convenciones de empaquetado de Unsloth.

El modelo está pensado para inferencia local con llama.cpp / llama-server, con soporte de visión (image-text-to-text), decodificación especulativa MTP y tool calling heredado del modelo base. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas MoE, enrutado top-8, con codificador de visión y cabezal MTP |
| Parametros totales | 39 857 162 112 (~39,86 B) segun metadatos del Hub; tras poda REAP al 50 % de expertos |
| Parametros activos | ~3 B (denominacion A3B del modelo base; no se detalla el computo exacto tras la poda) |
| Longitud de contexto | 128k tokens (mencionado en las mediciones de referencia) |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q6_K, UD-Q5_K_XL, UD-Q5_K_M, UD-Q5_K_S, UD-Q4_K_XL, UD-Q4_K_M, UD-Q4_K_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-IQ3_S, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS, UD-IQ2_XXS, UD-IQ1_M, UD-IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (dos shards por variante: pesos + MTP, y tabla engram); proyector de visión `mmproj-BF16.gguf`; cabezal MTP separado opcional `MTP/mtp-Qwen4-35B-A3B-REAP-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas MoE y 256 expertos por capa, enrutado top-8. La variante REAP aplica poda layerwise del 50 % de expertos (128 de 256 retenidos en las 40 capas) usando la herramienta CerebrasResearch/reap, con renormalización del router activada y enrutado top-8 sin cambios. La calibración se realizó con una mezcla compuesta de 256 muestras de `theblackcat102/evol-codealpaca-v1`, 256 de `open-r1/Mixture-of-Thoughts` (código, matemáticas, ciencia) y 256 de `SWE-bench/SWE-smith-trajectories` (herramientas), totalizando 1280 muestras con longitud máxima de 2048 tokens y semilla 42.

El bloque MTP original de 31 tensores se conserva; su propio MoE de 256 expertos se recortó a 128 mediante el subconjunto top-128 por norma de fila del router, habilitando `--spec-type draft-mtp`. El codificador de visión del modelo base (333 tensores `model.visual.*`) se reincorpora y se exporta como `mmproj-BF16.gguf` con `clip.has_vision_encoder`, coincidiendo con la configuración multimodal del base. La tabla engram (n-gram por capa) no se ve afectada por la poda y se incluye como segundo shard en cada cuantización, con versiones alternativas en `engram/`.

Las variantes `UD-*` son mezclas dinámicas por tensor construidas con la imatrix incluida y una receta de mayor precisión para atención, router, expertos compartidos, bloque MTP, embeddings y salida; siguen la nomenclatura y el layout de buckets de Unsloth, pero no son idénticas byte a byte a las mezclas UD de Unsloth.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto (visión) gracias al codificador de visión restaurado y exportado como `mmproj-BF16.gguf`.
- Decodificación especulativa mediante cabezal MTP integrado (`--spec-type draft-mtp`), con aceptación de draft de 0,90 en prompts cortos y 0,40 en texto novel según mediciones del autor.
- Soporte de tool calling / function calling heredado del modelo base (se menciona calibración con trayectorias de herramientas de SWE-smith).
- Razonamiento multi-paso y agentes (el modelo base se calibra con Mixture-of-Thoughts y trayectorias SWE-bench).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tabla engram por capa (n-gram) para memoria asociativa, con precisión intercambiable (BF16, Q8_0, Q5_1, IQ4_NL según variante).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o CLI mediante llama-server con tool calling, aprovechando la ventana de 128k tokens para mantener contexto de repositorio y la decodificación especulativa MTP para reducir latencia en generación de parches.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas o documentos escaneados, con contexto largo para historial de tickets.
- Agentes de automatización de tareas (SWE-bench-like): la calibración con trayectorias de herramientas y el soporte de function calling lo hacen apto para pipelines que ejecutan comandos, editan ficheros y consultan APIs en varios pasos.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o tablas mediante el proyector de visión `mmproj-BF16.gguf`, útil en back-office y revisión de facturas.
- Inferencia en estación de trabajo con GPU de consumo: las variantes UD-Q4_K_XL (24,07 GB) o UD-Q5_K_M (29,63 GB) permiten desplegar el modelo en GPUs de 16-32 GB, con la tabla engram en RAM del sistema (`-ot per_layer_token_embd=CPU`) para tarjetas de 16 GiB.
- Generación aumentada por recuperación (RAG) local: con 128k de contexto y cuantizaciones de 20-24 GB, se puede servir como motor de resumen y QA sobre corpus extensos sin salir a la nube.
- Evaluación de razonamiento matemático y científico: la calibración incluye Mixture-of-Thoughts, lo que lo hace adecuado para prototipos de resolución de problemas con trazas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta mediciones de rendimiento de inferencia en una caja de referencia (2× RX 9070 XT, 32 GiB VRAM, Ryzen 9 9950X3D, variante Q8_0, MTP n=3, contexto 128k):

| Metrica | Valor |
|---|---|
| Decode (texto largo nuevo) | ~114 t/s |
| Decode (prompts cortos en caliente) | ~190 t/s |
| Aceptacion de draft (corto / novel) | 0,90 / 0,40 |
| Prefill a 16k tokens | ~3 000 t/s |
| Decode en RX 6900 XT (16 GiB, UD-Q5_K_M) | ~84 t/s |
| Prefill en RX 6900 XT (16 GiB, UD-Q5_K_M) | ~1 900 t/s |

## Requisitos de hardware

- VRAM estimada según variante: desde 17,46 GB (UD-IQ1_S) hasta 79,75 GB (BF16); las variantes intermedias van de 18,44 GB (UD-IQ2_XXS) a 42,29 GB (Q8_0 / UD-Q8_K_XL). La variante recomendada para 16 GiB es UD-Q5_K_M (29,63 GB) con la tabla engram en CPU, o variantes IQ4/IQ3/IQ2 de 18-24 GB.
- GPU recomendadas: RX 9070 XT (16 GB) en pareja para Q8_0; RX 6900 XT (16 GB) para UD-Q5_K_M; GPUs de 24 GB o más para UD-Q4_K_XL/M y superiores; BF16 requiere ~80 GB (A100 80 GB, H100 80 GB o multi-GPU).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con cuantizaciones IQ4/IQ3/IQ2 y la tabla engram en RAM del sistema (`-ot per_layer_token_embd=CPU`); en 24 GB caben UD-Q4_K_XL/M (24,07 GB) y UD-Q3_K_XL (21,95 GB).
- Opciones de despliegue: llama.cpp / llama-server (soporte nativo de `-hf`, `--mmproj`, `--spec-type draft-mtp`, `-md` para cabezal MTP separado), llama.cpp Studio; el repo está etiquetado `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ~114-190 t/s de decode y ~3 000 t/s de prefill a 16k en 2× RX 9070 XT con Q8_0 y MTP n=3; ~84 t/s decode y ~1 900 t/s prefill en RX 6900 XT con UD-Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-REAP-GGUF (este) | ~39,86 B (MoE, 128/256 expertos tras poda) | 128k | Apache-2.0 | GGUF en HF, 23 variantes cuantizadas |
| Qwen/Qwen4-35B-A3B (base) | ~39,86 B (MoE, 256/256 expertos) | no disponible en la informacion | Apache-2.0 | Pesos originales en HF |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Apache-2.0 (heredada) | GGUF con convenciones Unsloth |

La ventaja de la variante REAP frente al base es el menor tamaño de pesos (al retener 128 de 256 expertos) manteniendo el enrutado top-8 y el codificador de visión; frente a los GGUF de Unsloth, comparte layout y nomenclatura pero usa una receta UD propia y añade la tabla engram como shard separado. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- La poda del 50 % de expertos puede degradar capacidades en dominios poco representados en la mezcla de calibración (código, matemáticas, ciencia y trayectorias de herramientas); no hay benchmarks publicados que cuantifiquen la pérdida.
- Las variantes UD-* no son idénticas a las de Unsloth pese a compartir nomenclatura; no deben tratarse como equivalentes.
- Las cuantizaciones IQ2/IQ1 (17-20 GB) implican pérdida de precisión significativa y no son recomendables para tareas sensibles a la exactitud.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de fiabilidad ni de sesgos.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe más allá de lo que herede el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la herramienta REAP tienen sus propias condiciones que conviene revisar.
- El repositorio ocupa 516,8 GB por incluir todas las variantes; la descarga selectiva de una sola variante es necesaria en la práctica.
- La tabla engram en el segundo shard debe mantenerse accesible; en tarjetas de 16 GiB se recomienda moverla a RAM del sistema para evitar OOM.
- El soporte de visión depende de pasar `--mmproj mmproj-BF16.gguf` en uso con ficheros locales; `llama-server -hf` lo descarga automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/tmiland/Qwen4-35B-A3B-REAP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio REAP (CerebrasResearch): https://github.com/CerebrasResearch/reap
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla engram (README interno): `engram/README.md` dentro del repositorio
