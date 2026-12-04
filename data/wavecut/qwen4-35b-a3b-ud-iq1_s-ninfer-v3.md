# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 es un artefacto de cuantización extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el usuario WaveCut para el motor de inferencia NInfer (rama NInfer-all). No es un modelo entrenado desde cero, sino una conversión del GGUF UD-IQ1_S publicado por Unsloth, reempaquetado en un único fichero propietario `.ninfer` de 9,96 GiB que conserva los bloques de cuantización ggml tensor a tensor y añade la torre de visión y el bloque MTP.

El modelo subyacente es un mixture of experts de 35 mil millones de parámetros totales con unos 3B activos por token: 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados más un experto compartido, embedding n-gram con hashing, torre de visión y bloque de predicción multi-token. La cuantización IQ1_S lo lleva a un tamaño que cabe en una GPU de consumo alto o profesional de 48 GB, a costa de una pérdida de calidad considerable.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware de una sola GPU con el motor NInfer-all, pero no para producción general: requiere ese motor concreto (las builds estándar de NInfer rechazan el fichero), una tabla n-gram externa y un commit específico del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados + 1 compartido, embedding n-gram con hashing, torre de visión, bloque MTP |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B por token (8 expertos enrutados + compartido) |
| Longitud de contexto | Configurable en el servidor; ejemplo documentado con `--max-context 32768` |
| Tipos de cuantizacion | Mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 según tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto propietario de NInfer v3); origen GGUF UD-IQ1_S |
| Tamano del fichero | 10.698.630.912 bytes (9,96 GiB) |
| Repositorio | 10,7 GB |
| Vision | mmproj-BF16.gguf en BF16 (0,9 GB) |
| Tabla n-gram | Externa, en WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con mezcla de expertos. De las 40 capas, 30 son Gated DeltaNet (atención lineal con estado recurrente) y 10 son de atención dispersa QSA con proyector Q5_K e indexador en BF16. Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token más un experto compartido, lo que da unos 3B parámetros activos sobre 35B totales. Incorpora además un embedding n-gram con hashing (tabla IQ4_NL publicada aparte, con SHA-256 `cd720cc0…`), una torre de visión y un bloque MTP (multi-token prediction) usado para decodificación especulativa.

No se dispone de información sobre el entrenamiento original del modelo base Qwen4-35B-A3B (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. El artefacto en sí es una conversión: conserva byte a byte los bloques ggml de cada tensor del GGUF de Unsloth, salvo las matrices de hiperconexión que el GGUF almacena como Q4_K y que aquí se recuantizan a Q8_0 con el redondeo de referencia de ggml. Los routers se mantienen en BF16 (valores F32 exactamente representables), y los controles GDN, normas, convoluciones, `A_log` y `dt_bias` en BF16/FP32 según las convenciones del exportador de llama.cpp. La conversión se realizó con la receta `qwen3_8_flash_next_gguf` sobre la revisión `85a51187` de `unsloth/Qwen4-35B-A3B-GGUF` y la revisión `849378c8` de `Qwen/Qwen4-35B-A3B`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 32.768 tokens en la configuración documentada.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (pipeline image-text-to-text).
- Decodificación especulativa con el bloque MTP (`--spec mtp --draft-tokens 3`), que acelera la generación.
- Embedding n-gram con hashing para mejorar la predicción de secuencias frecuentes.
- Soporte de plantilla de chat (`tokenizer-compat/chat_template.jinja`) para conversación estructurada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Modo thinking con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Inferencia local de un MoE multimodal de 35B en una sola GPU de 48 GB: el artefacto cabe en una RTX A6000 con todos los expertos en GPU, permitiendo experimentación con un modelo grande sin clúster.
- Investigación sobre cuantización extrema: sirve para estudiar el impacto de IQ1_S/IQ1_M en la perplejidad y la calidad de un MoE, comparando con cuantizaciones mayores del mismo modelo base.
- Evaluación del motor NInfer-all: útil como banco de pruebas para validar la rama `master` de NInfer-all, sus recetas de conversión y el soporte de visión y MTP.
- Prototipado de asistentes multimodales: con la torre de visión y 32K de contexto se pueden construir demos de descripción de imágenes, VQA o resumen de documentos con figuras.
- Despliegue con expertos en memoria de host: la opción `--expert-residency host` permite ejecutar el modelo con parte de los expertos en RAM paginada, útil en máquinas con menos VRAM.
- Generación asistida por MTP en pipelines de baja latencia: el borrador multi-token reduce el número de pasos de decodificación en cargas interactivas.
- Reproducción de experimentos de perplejidad: el artefacto documenta una medición concreta (6,711792 sobre WikiText) que sirve como referencia para validar instalaciones del motor.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (WikiText, primeros 40 KB) | 6,711792 | 9.450 objetivos, contexto 4.096, stride 2.048, KV en BF16, tabla IQ4_NL |
| Perplejidad (subconjunto comparable) | comparación con NInfer en 2.048 objetivos a las mismas posiciones (valor truncado en la información) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única medición objetiva es la perplejidad citada, obtenida el 4 de diciembre de 2026 en una RTX A6000 (48 GB, 300 W), CUDA 13.4.3, código `sm_86` de una build para `75;80;86;89;120a`, una ejecución por fila.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 9,96 GiB; con todos los expertos en GPU y contexto 32.768, una GPU de 48 GB (RTX A6000) es suficiente según la documentación.
- GPU recomendadas: RTX A6000 (48 GB) es la plataforma validada; por tamaño, cabría en A100 40/80 GB, H100 y RTX 6000 Ada. En GPUs de 24 GB solo con `--expert-residency host` (expertos en RAM de host paginada).
- GPU de consumo: posible en RTX 4090 (24 GB) solo con residencia de expertos en host; no se documenta rendimiento en esa configuración.
- Opciones de despliegue: exclusivamente `ninfer-serve` de NInfer-all (commit `cd09a9043d` o posterior) o su imagen Docker. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.ninfer` es propietario y las builds estándar de NInfer rechazan el fichero.
- Latencia y throughput: no disponibles de forma numérica; solo se indica que la colocación con todos los expertos en GPU se ejecutó para medir velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 | 35B totales / ~3B activos | configurable (32K en ejemplo) | IQ1_S mixta | Apache 2.0 | solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 35B totales / ~3B activos | según motor GGUF | IQ1_S | Apache 2.0 | llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | BF16/FP16 | Apache 2.0 | transformers, vLLM, etc. |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia documentada es el formato y el motor compatible. No se han identificado en la información otros modelos de la misma categoría (MoE multimodal de ~35B) para comparar.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo lo ejecuta NInfer-all desde el commit `cd09a9043d`; las builds estándar de NInfer lo rechazan. No funciona con llama.cpp, vLLM, Ollama ni TGI.
- Dependencia externa: requiere descargar aparte la tabla n-gram (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el modelo no arranca correctamente.
- Cuantización muy agresiva (IQ1_S/IQ1_M en la mayoría de expertos): degradación esperable de calidad frente al modelo original; la perplejidad de 6,71 debe interpretarse en ese contexto.
- Solo se validó la colocación con todos los expertos en GPU para medir velocidad; el modo `--expert-residency host` está documentado pero no se reportan cifras de rendimiento.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a un modelo cuantizado a 1-2 bits por peso en los expertos.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Tool calling y modo thinking no documentados; no asumir su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia de un motor concreto limitan la portabilidad en producción.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/cd09a9043d639a0eeadd315f60e6db1c4c4542f1
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Documentación Qwen4-35B-A3B en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Documentación Qwen3.8-Flash-Next (colocaciones): https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen3-8-flash-next.md
- Docker: https://github.com/iamwavecut/ninfer-all#docker
