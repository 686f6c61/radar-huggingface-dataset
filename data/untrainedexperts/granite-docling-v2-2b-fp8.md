# UntrainedExperts/granite-docling-v2-2b-FP8

## Resumen

Granite Docling V2 2B FP8 es una cuantización en FP8 (W8A8 dinámico) del modelo `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario UntrainedExperts. El modelo original es un sistema de conversión de imágenes de documentos a texto estructurado (DocLang), pensado para tareas de parsing de documentos, OCR y extracción de tablas, fórmulas y orden de lectura. Esta versión cuantizada reduce el checkpoint de 5,37 GB a 3,37 GB manteniendo el decodificador de texto en FP8 y el codificador visual en BF16.

La relevancia de esta ficha radica en que demuestra que una cuantización FP8 dinámica sin datos de calibración puede mantener la calidad del modelo original dentro del margen de ruido estadístico: la puntuación global en OmniDocBench v1.6 cae solo 0,27 puntos sobre 1.651 páginas, con intervalos de confianza al 95% que incluyen el cero en todas las métricas. Esto la convierte en una opción atractiva para despliegues en producción con vLLM donde el ahorro de VRAM y el throughput importan.

El modelo tiene 2.409.500.144 parámetros totales, emplea una arquitectura híbrida con codificador visual SigLIP2 (27 capas) y decodificador de texto de 24 capas, y soporta decodificación especulativa mediante cabezas MTP. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido visión-lenguaje (SigLIP2 + decodificador de texto de 24 capas) con cabezas MTP para decodificación especulativa |
| Parametros totales | 2.409.500.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 E4M3 W8A8 dinámico (decodificador de texto); BF16 para codificador visual, conector, embeddings, lm_head y cabezas MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con formato `compressed-tensors` (`float-quantized`); dos archivos: `model_backbone.safetensors` y `model_mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo combina un codificador visual SigLIP2 de 27 capas con un decodificador de texto de 24 capas. La cuantización afecta exclusivamente a las capas `Linear` del decodificador de texto (`model.text_model.layers.*`), que usan pesos FP8 E4M3 con escala estática por canal de salida y activaciones FP8 dinámicas por token. El codificador visual, el conector, los embeddings de tokens, el `lm_head` y las cabezas MTP (capas `mtp.layers.0–2`) se mantienen en BF16. La cuantización se realizó con llm-compressor 0.15.1a20261106 mediante `QuantizationModifier(scheme="FP8_DYNAMIC")` y compressed-tensors 0.20.2a, sin datos de calibración: las escalas de pesos se derivan de los propios pesos y las de activación se calculan por token en tiempo de ejecución.

El modelo incluye cabezas MTP (Multi-Token Prediction) para decodificación especulativa, que vLLM carga como un modelo drafter separado (`model.layers.0–2`). La lista `ignore` en `config.json` contiene entradas específicas (`model.layers.{0,1,2}.eh_proj` y `re:^model\.layers\.[0-2]\..*`) para evitar que vLLM intente cargar los pesos MTP en BF16 como FP8, lo que según el autor ralentizaba la decodificación tres veces. En vLLM las capas lineales se ejecutan con `CutlassFP8ScaledMMLinearKernel` (probado en sm_120 y sm_89). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Conversión de imágenes de documentos a DocLang, un formato estructurado que puede transformarse a Markdown, HTML o JSON mediante docling-core.
- OCR y extracción de texto de documentos con orden de lectura preservado.
- Reconocimiento y reconstrucción de tablas (evaluado con Table TEDS).
- Reconocimiento de fórmulas matemáticas (evaluado con Formula CDM).
- Procesamiento de documentos de distinto tipo: diapositivas, literatura académica, libros y libros de texto con color.
- Generación conversacional en pipeline image-text-to-text.
- Decodificación especulativa mediante cabezas MTP para acelerar la inferencia en vLLM.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües específicas ni modos de razonamiento extendido.

## Casos de uso

- Digitalización de archivos documentales: el modelo convierte imágenes de páginas escaneadas a DocLang y de ahí a Markdown o JSON, adecuado para pipelines de ingestión masiva gracias a su ventana de 32.768 tokens y a la preservación del orden de lectura.
- Extracción estructurada de tablas financieras o científicas: el modelo reconstruye tablas con una puntuación TEDS de 79,25 en OmniDocBench, útil para convertir informes en datos tabulares procesables.
- Procesamiento de literatura académica: con una puntuación de texto de 95,81 en documentos académicos, es adecuado para extraer texto y fórmulas de artículos científicos y alimentar bases de conocimiento.
- Conversión de presentaciones a contenido reutilizable: obtiene 97,08 en diapositivas PPT2PDF, por lo que sirve para transformar decks en Markdown u HTML para documentación o wikis internas.
- Pipeline de accesibilidad documental: la salida DocLang permite generar versiones HTML estructuradas de documentos para lectores de pantalla, manteniendo el orden de lectura (84,77 en esa métrica).
- Despliegue en GPU de consumo para prototipado: con 3,33 GiB de pesos en VRAM y ajuste `--gpu-memory-utilization 0.75`, cabe en una RTX 4090 de 24 GB dejando una caché KV de 222k tokens, lo que permite servir documentos en local sin infraestructura dedicada.
- Integración en sistemas de gestión documental con vLLM: el servidor OpenAI-compatible permite incorporar el parsing de documentos como servicio dentro de arquitecturas existentes, con decodificación especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

Resultados en OmniDocBench v1.6 sobre las 1.651 páginas, con el scorer oficial end-to-end. La puntuación global se define como ((1 − distancia de edición de texto) + TEDS de tablas + CDM de fórmulas) / 3 × 100. Cada resultado cuantizado muestra su diferencia respecto a BF16 con intervalo de confianza al 95% entre corchetes.

| Modelo | Overall | Texto (1 − dist. edición) | Fórmula CDM | Tabla TEDS | Orden de lectura (1 − dist. edición) |
|---|---:|---:|---:|---:|---:|
| BF16 (original) | 88,66 | 94,43 | 92,21 | 79,35 | 85,12 |
| FP8 (este modelo) | 88,39 (−0,27 [−0,78, +0,22]) | 94,20 (−0,23 [−0,61, +0,12]) | 91,73 (−0,48 [−1,49, +0,57]) | 79,25 (−0,10 [−0,92, +0,81]) | 84,77 (−0,35 [−0,75, +0,03]) |
| int6 (modelo hermano) | 88,57 (−0,09 [−0,46, +0,30]) | 94,35 (−0,08 [−0,33, +0,15]) | 91,92 (−0,28 [−1,12, +0,63]) | 79,44 (+0,09 [−0,54, +0,79]) | 85,01 (−0,11 [−0,40, +0,18]) |

Se puntuaron 2.352 fórmulas en display y 665 tablas para cada modelo; ninguna página, fórmula o tabla falló ni agotó el tiempo en el scorer. Table TEDS solo estructura: BF16 83,81; FP8 83,32; int6 83,97.

Texto por tipo de documento (1 − distancia de edición, %; páginas entre paréntesis):

| Tipo de documento | BF16 | FP8 | int6 |
|---|---:|---:|---:|
| Diapositivas, PPT2PDF (253) | 97,06 | 97,08 | 97,03 |
| Literatura académica (215) | 95,69 | 95,81 | 95,72 |
| Libro (276) | 94,20 | 94,02 | 94,12 |
| Libro de texto con color (159) | 91,74 | 89,77 | 9 (dato truncado en la información disponible) |

El mayor desvío se observa en el orden de lectura (−0,35) y en los libros de texto con color (−2,0 puntos en texto sobre 159 páginas). El autor indica que el modelo int6 es más fiel a BF16 en todas las métricas.

## Requisitos de hardware

- VRAM estimada: 3,33 GiB de pesos en memoria GPU en vLLM (frente a 4,69 GiB en BF16); el checkpoint en disco ocupa 3,37 GB.
- GPU recomendadas: probado en RTX 4090 (24 GB, sm_89) y en sm_120; el kernel `CutlassFP8ScaledMMLinearKernel` está verificado en ambas arquitecturas.
- GPU de consumo: sí, cabe en una RTX 4090. En esa GPU debe añadirse `--gpu-memory-utilization 0.75`, ya que con el valor por defecto (0,9) el perfilado de memoria de vLLM subestima el pico de activaciones del codificador visual y el servidor se queda sin memoria bajo carga. Con 0,75 se procesaron todas las páginas sin errores y quedó una caché KV de 222k tokens.
- Opciones de despliegue: vLLM (versión nightly probada: 0.35.0rc1.dev208 con transformers 5.25.1, imagen `vllm/vllm-openai:nightly-x86_64`); también carga en Transformers con compressed-tensors instalado, verificado en una página.
- Configuración de servicio recomendada: `--model-impl transformers`, `--max-model-len 32768`, `--max-num-batched-tokens 16384`, `--limit-mm-per-prompt '{"image": 1}'`, `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`, `--api-server-count 8`.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput; el autor menciona que sin las entradas correctas en la lista `ignore` la decodificación era tres veces más lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall OmniDocBench v1.6 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Granite Docling V2 2B FP8 (este modelo) | 2.409.500.144 | 32.768 | 88,39 | Apache 2.0 | Hugging Face (UntrainedExperts) |
| Granite Docling V2 2B BF16 (original) | 2.409.500.144 | 32.768 | 88,66 | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite Docling V2 2B GPTQ-W6A16 (int6) | 2.409.500.144 | 32.768 | 88,57 | Apache 2.0 | Hugging Face (UntrainedExperts) |

No se dispone de información sobre otros modelos comparables de parsing de documentos en la información proporcionada.

## Limitaciones y advertencias

- La calidad en libros de texto con color cae 2,0 puntos en texto respecto a BF16 (89,77 frente a 91,74), el mayor desvío observado por tipo de documento.
- El orden de lectura es la métrica con mayor degradación (−0,35), aunque su intervalo de confianza al 95% roza el cero.
- La cuantización solo afecta al decodificador de texto; el codificador visual y otras partes permanecen en BF16, por lo que el ahorro de memoria es parcial.
- El uso con vLLM exige cuidado con la lista `ignore` de `config.json` para las cabezas MTP; una configuración incorrecta provoca decodificación tres veces más lenta.
- En GPU de 24 GB es necesario ajustar `--gpu-memory-utilization 0.75` para evitar errores de memoria bajo carga.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico, cobertura de idiomas ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- El modelo está especializado en parsing de documentos; no se ha evaluado su comportamiento en tareas generales de texto.
- La información sobre el dataset de entrenamiento del modelo base y sobre el proceso de alineación no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UntrainedExperts/granite-docling-v2-2b-FP8
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo hermano int6: https://huggingface.co/UntrainedExperts/granite-docling-v2-2b-GPTQ-W6A16
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Paper de referencia (arXiv:2611.37727): https://arxiv.org/abs/2611.37727
