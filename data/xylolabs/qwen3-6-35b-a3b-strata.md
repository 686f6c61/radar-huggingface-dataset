# Xylolabs/Qwen3.6-35B-A3B-Strata

## Resumen

Qwen3.6-35B-A3B-Strata es una recuantización del modelo multimodal Qwen/Qwen3.6-35B-A3B publicada por Xylolabs en formato propietario `.strata` v1.2. Se ofrece en tres niveles (Compact, Balanced y Ultra) con el objetivo de reducir el peso en disco y la VRAM necesaria para ejecutar el modelo base, que es un Mixture of Experts de 35.000 millones de parámetros totales y 3.000 millones activos con codificador de visión.

El modelo base, desarrollado por Qwen (Alibaba), es un transformer híbrido que combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica, e incorpora un predictor MTP (multi-token prediction) para decodificación especulativa. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000. Xylolabs cuantiza el trunk con pesos densos S8_K/S6_K, los expertos enrutados con slabs de precisión mixta y mantiene la torre de visión en BF16.

Es relevante para desarrolladores que quieran desplegar un MoE multimodal de gran tamaño en GPUs de consumo o con menos de 32 GB de VRAM, o que necesiten decodificación especulativa nativa, siempre asumiendo que el runtime requerido es un build específico de Strata con un parche propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet + Gated Attention) con MoE y codificador de visión; MTP para decodificación especulativa |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | Strata `.strata` v1.2 en tres niveles: Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB); trunk S8_K/S6_K denso con BF16/FP32 en normas, routers y `conv1d`; expertos enrutados con slabs de precisión mixta; MTP con expertos S4_K y trunk BF16; torch de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); el parche `runtime/Strata-qwen35.patch` modifica Strata, licenciado MIT |
| Formato de pesos | `.strata` (formato específico de Strata) |

Datos arquitectónicos del modelo base: dimensión oculta 2.048, embedding 248.320 (con padding), 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)). Gated DeltaNet con 32 cabezas lineales de V y 16 de QK (dim. 128); Gated Attention con 16 cabezas Q, 2 cabezas KV (dim. 256, RoPE dim. 64). MoE con 256 expertos, dimensión intermedia de experto 512.

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un modelo de lenguaje causal con codificador de visión, entrenado en dos fases (preentrenamiento y postentrenamiento). La arquitectura alterna bloques de Gated DeltaNet —atención lineal con estado recurrente— y bloques de Gated Attention clásica en patrón 3:1 dentro de cada decena de capas. El MoE sigue un esquema de 256 expertos con 8 enrutados más 1 compartido, lo que reduce el coste de inferencia a los parámetros de un modelo de ~3B activos. El multicontexto nativo es de 262.144 tokens y se extiende hasta 1.010.000 tokens.

Qwen ha entrenado el modelo con MTP (multi-token prediction) en varios pasos, lo que permite decodificación especulativa nativa: la versión Strata incluye un drafter MTP separado (`Qwen3.6-35B-A3B-MTP.strata`, 0,33 GB). Xylolabs cuantiza el trunk con pesos densos S8_K/S6_K, los expertos enrutados con asignación de bits mixta (S4_K en MTP) y conserva las normas, routers y `conv1d` en BF16/FP32, con la torre de visión en BF16. El detalle completo de asignación de bits está en `BENCHMARKS.md`. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Generación de código con foco en flujos de trabajo de desarrollo agéntico y razonamiento a nivel de repositorio, según la model card del modelo base.
- Modo "thinking" con preservación de contexto de razonamiento entre mensajes: opción que retiene el razonamiento histórico para iteraciones de desarrollo.
- Generación de texto multilingüe (idiomas concretos no disponibles en la información proporcionada).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Decodificación especulativa mediante MTP entrenado en varios pasos.
- Contexto largo de hasta 262.144 tokens nativos (hasta 1.010.000 extensible), útil para repositorios completos o documentos extensos.
- Razonamiento multi-paso con preservación de pensamiento entre turnos.

## Casos de uso

- Asistente de programación agéntico en IDE: el modelo gestiona razonamiento a nivel de repositorio y puede mantener el contexto de razonamiento entre turnos gracias a la preservación de thinking, lo que reduce el coste de reenviar contexto en ciclos iterativos largos.
- Generación de código en pipelines de CI/CD: con un despliegue `--serve` de Strata y el drafter MTP activo, se puede usar para tareas de revisión y parcheo dentro de un contexto de 262.144 tokens que cubre repositorios medianos.
- Atención al cliente multimodal: acepta imagen y texto, por lo que se puede usar para categorización de capturas de soporte (facturas, errores de pantalla, tickets adjuntos) junto con respuestas de texto.
- Análisis de documentos extensos con imágenes: informes, manuales o papers con figuras que superen los 100.000 tokens; el contexto extensible hasta 1.010.000 tokens permite procesar libros técnicos completos en una sola llamada.
- Despliegue en estaciones de trabajo con 12-16 GB de VRAM: la variante Compact permite ejecutar un MoE de 35B en RTX 4070 Ti / 4080 / 4090 y GPUs similares, a costa de una degradación notable (KL medio 0,159 frente a 0,011 en Balanced).
- Servidores de inferencia con 24-32 GB: las variantes Balanced (24 GB) y Ultra (32 GB+) ofrecen top-1 de agrupación de tokens entre 95 % y 96,6 % respecto a BF16, adecuadas para entornos con cuota de GPU medianas.
- Investigación sobre cuantización de MoE: las tablas de divergencia KL por nivel son un punto de referencia público (con Apache-2.0 en pesos) para comparar estrategias de asignación de bits en expertos enrutados.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización medidos por Xylolabs en NVIDIA H200 con `strata-q4-lite --kv fp16` frente a BF16 (KL media y top-1 de agrupación de tokens):

| Nivel | Fichero | Tamaño | VRAM | KL media | WikiText-2 (KL / top-1) | Chat (KL / top-1) | Held-out (KL / top-1) | Respuestas |
|---|---|---:|---:|---:|---|---|---|---:|
| Compact | `Qwen3.6-35B-A3B-Compact.strata` | 11,49 GB | 12-16 GB | 0,159488 | 0,197386 / 82,01 % | 0,144731 / 83,84 % | 0,136346 / 81,14 % | 39/40 |
| Balanced | `Qwen3.6-35B-A3B-Balanced.strata` | 22,63 GB | 24 GB | 0,011363 | 0,012759 / 95,06 % | 0,013395 / 95,96 % | 0,007934 / 95,06 % | 39/40 |
| Ultra | `Qwen3.6-35B-A3B-Ultra.strata` | 28,08 GB | 32 GB+ | 0,005813 | 0,006714 / 96,28 % | 0,005688 / 96,60 % | 0,005036 / 96,17 % | 39/40 |

Notas de la model card: Compact está por debajo de 4,5 bpw y está pensado para entornos con memoria limitada. La referencia BF16 obtiene 39/40 en la comprobación de 40 respuestas. La ejecución CUDA cubre visión, decodificación especulativa MTP y `--serve`; no se ha ejecutado en Apple Metal.

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. La model card del modelo base enlaza una imagen de resultados de benchmark en `qianwen-res.oss-cn-beijing.aliyuncs.com`, pero los valores numéricos no están presentes en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: 12-16 GB (Compact), 24 GB (Balanced), 32 GB o más (Ultra). Añadir espacio para KV cache en FP16 y para el drafter MTP (0,33 GB) y la torre de visión (0,89 GB).
- GPUs recomendadas: NVIDIA H200 para las mediciones publicadas; H100 (compilación con `-DQ4LITE_CUDA_ARCH=90` en Hopper) es el objetivo de compilación indicado. Para las variantes Compact y Balanced encajan GPUs de consumo como RTX 4080/4090 (Compact) y RTX 4090 (Balanced, con margen ajustado).
- Caben en GPU de consumo: Compact en 12-16 GB (RTX 4070 Ti, 4080, 4090); Balanced exige 24 GB (RTX 3090, RTX 4090, aunque con KV cache limitado). Ultra no cabe en GPU de consumo de 24 GB y requiere 32 GB o más (A6000, A100 40 GB, H100, H200).
- Opciones de despliegue: el runtime requerido es `strata-q4-lite` del repositorio `Niko1221/Strata` en el commit `f73230dbdb1834a02c9aca7eb00b7eb1f5c150a0`, parcheado con `runtime/Strata-qwen35.patch`. Se compila con CMake y se ejecuta con `build-q4lite/strata-q4-lite --model … --mtp … --vision … --serve`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para los ficheros `.strata`; el modelo base, en formato Hugging Face Transformers, sí es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la ejecución con `--serve` no se ha probado en Apple Metal según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | VRAM inferencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Strata Balanced | 35B totales / 3B activos | 262.144 (extensible a 1,01M) | `.strata` | Apache-2.0 | 24 GB |
| Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | 262.144 (extensible a 1,01M) | safetensors (Transformers) | Apache-2.0 | no disponible |
| Qwen3.5 (referenciado) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada otros modelos comparables de igual tamaño, misma tarea o mismo scheme de cuantización. El modelo base en BF16 es el punto de comparación natural para medir la pérdida de fidelidad (tabla de benchmarks). No se dispone de datos de benchmarks de tarea que permitan comparar contra otros MoE multimodales.

## Limitaciones y advertencias

- Dependencia de un runtime no estándar: los ficheros `.strata` no son safetensors ni GGUF; se requiere el build `strata-q4-lite` parcheado con un commit concreto. Esto limita la portabilidad y el uso en servicios estándar de inferencia.
- La variante Compact tiene una degradación sustancial de fidelidad (KL medio 0,159 frente a 0,011 en Balanced) y puede provocar respuestas menos precisas en tareas sensibles.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible; no se puede afirmar el rendimiento real del modelo en producción más allá de la fidelidad a BF16.
- Riesgo de alucinación no cuantificado en la información proporcionada; los modelos MoE de 3B activos suelen ser más vulnerables en contextos largos.
- Idiomas soportados no especificados; aunque el modelo base es multilingüe, no hay lista de idiomas verificada.
- El modo de preservación de razonamiento (thinking) almacena contexto adicional y puede aumentar el consumo de KV cache en sesiones largas.
- Licencia: pesos Apache-2.0, pero el parche modifica Strata (MIT) y su redistribución debe respetar el NOTICE; no se detallan restricciones adicionales para uso comercial.
- Verificación de MTP y visión solo en CUDA; no hay pruebas en Apple Metal.
- El repo ocupa 63,4 GB, lo que incluye los tres niveles de cuantización más el drafter y la torre de visión; la descarga puede ser más pesada que la variante que finalmente se use.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Strata: https://github.com/Niko1221/Strata
- Repositorio Xylolabs (assets y patch): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Detalle de benchmarks de cuantización: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencias: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
