# Ray00000/EmbeddingGemma-2-CoreML-ANE

## Resumen

EmbeddingGemma-2-CoreML-ANE es una conversión no oficial a Core ML de `google/embeddinggemma-2`, publicada por el usuario Ray00000, orientada a ejecución íntegra en la Apple Neural Engine (ANE) de dispositivos con iOS 18+ y macOS 15+. El resultado es un modelo de extracción de características (embeddings multimodales) que procesa texto, imagen e incluso audio directamente en hardware Apple, sin operaciones en CPU, lo que lo hace adecuado para aplicaciones on-device con requisitos estrictos de latencia y privacidad.

El autor parte de los pesos BF16/FP32 originales de Google y ofrece tres niveles de cuantización: `int8` (referencia casi sin pérdida), `lut6` (palettization k-means de 6 bits, el punto dulce para ANE) y `lut4-compact` (4 bits, orientado a mínimo consumo de memoria). La arquitectura expone funciones múltiples estáticas (`s64`, `s256`, `s1024` para texto; `tok70`, `tok140` para visión) que comparten pesos deduplicados, más un codificador de audio Conformer opcional de 300M parámetros aislado en un paquete separado.

La relevancia actual radica en que demuestra que es posible llevar un modelo de embeddings multimodal de última generación a ANE con latencias de milisegundos en un iPhone 18 Pro (2,85 ms para consultas de texto cortas, ~45 ms para una foto completa) manteniendo una licencia Apache 2.0 y un tamaño de descarga que oscila entre 420,9 MB y 771,8 MB según el nivel de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio Conformer opcional), convertido a Core ML MLProgram |
| Parametros totales | No disponible (el codificador de audio Conformer tiene ~300M parámetros; el resto no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1024 tokens en la función `text::s1024` (con máscara bidireccional `sliding_window=512`); funciones `s64` y `s256` para contextos cortos y estándar |
| Tipos de cuantizacion | INT8 per-channel, LUT6 (k-means 6 bits, `group_size=8`), LUT4 (k-means 4 bits, `group_size=4`); vocabulario externo en INT8/INT6/INT4 block-32 con mmap |
| Idiomas soportados | Multilingüe (etiquetas: multilingual, en, zh) |
| Licencia | Apache 2.0 (sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | Core ML `.mlpackage` (MLProgram) con `weight.bin` deduplicado y vocabulario externo mmap |

## Arquitectura y entrenamiento

El modelo base es `google/embeddinggemma-2` (commit `914f7f89142e33e77833254d9c9b90c3cef7303b`), un modelo de embeddings multimodal. La conversión a Core ML se ha diseñado para que todos los grafos sean completamente estáticos y se compilen al 100% en ANE (`0` operaciones en CPU). Para ello se emplean funciones múltiples de Core ML en lugar de `EnumeratedShapes`, que según el autor provoca fallback total a CPU en Apple Silicon.

Las innovaciones técnicas destacables incluyen: palettization k-means agrupada (`lut4`/`lut6`) en lugar de `per_block int4`, que el autor verificó mediante `MLComputePlan` que cae al 100% en CPU; normalización `SafeRMSNorm` con reescalado max-abs y `SafeClippableLinear` con límites clampados para evitar desbordamientos FP16 en secuencias de 1024 tokens, silencios de audio y relaciones de aspecto extremas; codificación posicional por base triangular con `matmul` sin operaciones en CPU; y un codificador de audio Conformer de rango ≤4 con 300M parámetros aislado en un paquete opcional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El autor no publica detalles del proceso de entrenamiento del modelo original.

## Capacidades

- Extracción de embeddings multimodales: texto, imagen y audio (este último mediante el paquete opcional `audio.mlpackage`).
- Procesamiento de texto con tres ventanas de contexto seleccionables: `s64` (consultas cortas), `s256` (documentos estándar) y `s1024` (documentos largos o hasta 8–14 fotogramas de vídeo).
- Codificación de imagen con dos resoluciones: `tok70` (630 parches) y `tok140` (1260 parches).
- Codificación de audio mediante Conformer (paquete opcional, 300M parámetros).
- Soporte multilingüe (etiquetas: multilingual, en, zh).
- Embeddings Matryoshka (según etiqueta `matryoshka`), lo que permite truncar la dimensionalidad del vector resultante.
- Ejecución 100% en Apple Neural Engine en iOS 18+ y macOS 15+, sin operaciones en CPU.
- No se mencionan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características, no un modelo generativo.

## Casos de uso

- Búsqueda semántica on-device en apps iOS/macOS: el modelo genera embeddings de consultas y documentos localmente con latencias de ~3 ms para consultas cortas (`s64`) y ~10 ms para documentos estándar (`s256`), lo que permite indexar y buscar sin enviar datos a la nube.
- Clasificación y filtrado de fotos en la galería: con `vision::tok70` (~34–45 ms por imagen) se pueden generar embeddings visuales para agrupar, etiquetar o buscar fotos por similitud semántica directamente en el dispositivo.
- Recuperación aumentada (RAG) local en asistentes personales: la ventana `s1024` permite embeber fragmentos de documentos largos o hasta 8–14 fotogramas de vídeo (~337–489 ms end-to-end) para construir un índice vectorial privado en el dispositivo.
- Moderación de contenido y detección de duplicados: los embeddings multimodales permiten comparar texto, imagen y audio en un mismo espacio vectorial para detectar contenido similar o duplicado sin salir del dispositivo.
- Transcripción y búsqueda de audio: con el paquete opcional `audio.mlpackage` se pueden embeber segmentos de 10 segundos en ~15–36 ms (según cuantización) para indexar notas de voz o reuniones.
- Aplicaciones de accesibilidad: descripción y búsqueda de imágenes mediante embeddings visuales de alta resolución (`tok140`, ~100–156 ms) integrados en apps de lectura de pantalla o asistentes de navegación.
- Sistemas de recomendación on-device: comparación de preferencias de usuario (texto) con catálogo de ítems (texto/imagen) usando similitud coseno sobre embeddings Matryoshka truncados para reducir memoria.

## Benchmarks y rendimiento

El autor publica benchmarks de latencia y throughput medidos en un iPhone 18 Pro (`iPhone19,2`, versión 27.3, build 24C69) con `MLComputeUnits.cpuAndNeuralEngine` y vocabulario externo mmap. No se publican resultados de benchmarks de calidad de recuperación (como MTEB) en la información disponible.

| Operación | int8 (p50/p95 ms) | lut6 (p50/p95 ms) | lut4-compact (p50/p95 ms) |
|---|---:|---:|---:|
| Consulta de texto (`text::s64`) | 2,99 / 3,27 | 2,85 / 3,39 | 3,29 / 3,50 |
| Texto / merge (`text::s256`) | 10,54 / 10,66 | 10,40 / 10,45 | 12,44 / 12,74 |
| Contexto largo (`text::s1024`) | 64,14 / 64,38 | 69,70 / 71,02 | 82,27 / 82,52 |
| Codificador de visión (`vision::tok70`) | 34,13 / 34,28 | 35,58 / 36,00 | 45,23 / 45,79 |
| Visión alta resolución (`vision::tok140`) | 99,81 / 100,04 | 110,96 / 112,26 | 156,22 / 157,00 |
| Foto end-to-end (70 tok) | 44,86 / 45,57 | 46,18 / 46,39 | 58,51 / 58,89 |
| Foto end-to-end (140 tok) | 110,47 / 111,26 | 125,91 / 127,08 | 182,45 / 192,17 |
| Vídeo 8 fotogramas end-to-end (`s1024`) | 336,89 / 337,80 | 374,35 / 377,85 | 489,02 / 507,24 |
| Codificador de audio 10 s | 15,08 / 15,16 | 18,78 / 19,35 | 36,47 / 37,57 |
| Audio end-to-end 10 s | 25,79 / 25,94 | 30,72 / 31,96 | no disponible (truncado en la fuente) |

Tamaños de paquete por nivel de cuantización:

| Nivel | Texto (`s64/256/1024`) | Visión (`tok70/140`) | Núcleo total (con `processor/`) | Audio opcional | Bundle completo |
|---|---:|---:|---:|---:|---:|
| `int8` | 145,3 MB | 154,8 MB | 474,9 MB | 296,9 MB | 771,8 MB |
| `lut6` | 117,4 MB | 119,1 MB | 377,7 MB | 227,4 MB | 605,1 MB |
| `lut4-compact` | 83,3 MB | 79,7 MB | 270,7 MB | 150,2 MB | 420,9 MB |

## Requisitos de hardware

- Ejecución exclusiva en Apple Neural Engine: requiere dispositivos con iOS 18+ o macOS 15+ y chip Apple Silicon (verificado en iPhone 18 Pro, `iPhone19,2`).
- No se ejecuta en GPU NVIDIA ni en CPU x86; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante Core ML (`MLModel`/`MLModelConfiguration` con `MLComputeUnits.cpuAndNeuralEngine`) y el runtime de Core ML en iOS/macOS.
- Tamaño en disco: entre 420,9 MB (`lut4-compact`, bundle completo) y 771,8 MB (`int8`, bundle completo); el núcleo sin audio oscila entre 270,7 MB y 474,9 MB.
- VRAM/unified memory: no se especifica el pico de memoria en ejecución; el autor indica que `lut4-compact` reduce el peso en ANE y la descarga "casi a la mitad" respecto a `int8`.
- Latencia: 2,85–3,50 ms para consultas de texto cortas; 10,40–12,74 ms para texto estándar; 34,13–45,79 ms para imagen estándar; 336,89–507,24 ms para vídeo de 8 fotogramas (según cuantización, en iPhone 18 Pro).
- Throughput: no se publica una cifra agregada de throughput; las latencias p50/p95 anteriores permiten estimar el rendimiento por operación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-CoreML-ANE (este) | No disponible (audio Conformer ~300M) | Hasta 1024 tokens | Texto, imagen, audio | Apache 2.0 | Hugging Face (Core ML) |
| google/embeddinggemma-2 | No disponible | No disponible | No disponible | Apache 2.0 (Gemma Prohibited Use Policy) | Hugging Face (pesos originales BF16/FP32) |
| Alternativas Core ML de embeddings | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (embeddings multimodales convertidos a Core ML para ANE) en la información proporcionada. La comparación principal es con el modelo base `google/embeddinggemma-2`, del que esta ficha es una conversión cuantizada y optimizada para hardware Apple.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad: no está afiliada ni respaldada por Google LLC ni por Apple Inc.
- Sujeto a Apache 2.0 y a la Gemma Prohibited Use Policy; el uso comercial debe verificar el cumplimiento de ambas.
- Dependencia estricta de hardware Apple: solo funciona en dispositivos con ANE (iOS 18+, macOS 15+); no hay soporte para CUDA, ROCm ni CPU genérica.
- El autor advierte que `EnumeratedShapes` en Core ML `MLProgram` provoca fallback total a CPU; los usuarios que modifiquen los grafos pueden perder la aceleración ANE.
- El autor advierte que `per_block int4` cae al 100% en CPU en Apple Silicon; solo la palettization agrupada (`lut4`/`lut6`) se ejecuta en ANE.
- No se publican métricas de calidad de recuperación (MTEB u otras) para verificar la pérdida de precisión de las cuantizaciones `lut6` y `lut4-compact`; el autor afirma "prácticamente cero caída en recuperación" para `lut6`, pero sin datos reproducibles en la información disponible.
- El modelo es de extracción de características, no generativo: no soporta generación de texto, tool calling ni razonamiento multi-paso.
- El paquete de audio es opcional y debe descargarse por separado; las apps que no lo necesiten pueden omitirlo para reducir el tamaño.
- La información sobre idiomas se limita a las etiquetas `multilingual`, `en` y `zh`; no se detalla la cobertura real por idioma.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a un modelo de embeddings) ni límites de contexto más allá de los 1024 tokens de `s1024`.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
