# Ray00000/EmbeddingGemma-2-CoreML-ANE

## Resumen

EmbeddingGemma 2 Core ML Multi-Function v6 es una conversión no oficial a Core ML del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario Ray00000. El objetivo es ejecutar el modelo íntegramente en la Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+, con cero operaciones en CPU y cero en GPU en las 24 funciones estáticas exportadas.

El paquete es multimodal: cubre texto, visión (parches de imagen) y audio (Conformer), y está pensado para búsqueda y recuperación en el dispositivo. Incluye cuantización agresiva (INT8, LUT6, LUT4 con palettización k-means y SmoothQuant), vocabulario externo con codebook Lloyd-Max de 16 niveles, y técnicas de fusión de grafos (fusión de permutación 2D RoPE en visión, fusión QKV en audio) para reducir latencia en ANE.

El modelo base es `google/embeddinggemma-2`, y esta conversión se distribuye bajo licencia Apache 2.0 con sujeción a la Gemma Prohibited Use Policy. El repositorio ocupa 4.9 GB e incluye múltiples tiers de precisión y paquetes modulares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión con 2D RoPE, audio Conformer), exportado a Core ML con multifunción |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencias de texto exportadas hasta `s256`; `s160` para fusión de audio de 5 s) |
| Tipos de cuantización | INT8 per-channel, LUT6 (grp=8), LUT4 (grp=4, SmoothQuant + AW-LUT4), vocabulario Lloyd-Max LUT4 / INT6 / INT8 |
| Idiomas soportados | multilingüe, inglés (`en`), chino (`zh`) |
| Licencia | Apache 2.0 (sujeta a Gemma Prohibited Use Policy) |
| Formato de pesos | Core ML (`.mlpackage`), vocabulario externo mmap (`.lut4`, `.scales.f16`), tokenizer BPE binario |
| Librería | coreml |
| Pipeline | feature-extraction |
| Tamaño del repo | 4.9 GB |
| Funciones exportadas | 24 funciones estáticas, `batch_size = 1` |

## Arquitectura y entrenamiento

El modelo base `google/embeddinggemma-2` es un modelo de embeddings multimodal. Esta conversión mantiene tres ramas: texto (transformer con 80 bloques según la descripción de SmoothQuant), visión (16 capas con RoPE 2D pre-permutado en `q_proj`/`k_proj`/`q_norm`/`k_norm`) y audio (Conformer con proyecciones QKV fusionadas y `fast_rms_norm` selectivo). La exportación a Core ML usa multifunción para compartir pesos entre tareas y evitar recargas.

Las innovaciones técnicas destacadas son: fusión de la permutación 2D RoPE en visión (elimina 16 cadenas `split + 4× apply_rope + cat`), fusión QKV en el Conformer de audio, una función de texto dedicada `text::s160` para secuencias de audio de 5 segundos (125 tokens suaves + 4 especiales = 129 ≤ 160), y un vocabulario externo LUT4 con codebook Lloyd-Max de 16 niveles no uniforme (75,50 MB) que mejora la reconstrucción coseno de 0,99377 a 0,99622. La palettización k-means ponderada por activación con pesos acotados normalizados por mediana (`clip(sqrt(E[x²])/med, 0.25, 4.0)`) y SmoothQuant (`α = 0.35`) se aplicaron sobre 80 bloques transformer. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto multilingüe (inglés, chino y multilingüe).
- Embeddings multimodales: texto, imagen (visión con parches `tok70`) y audio (Conformer, ventanas `w5s` y `main`).
- Recuperación texto-a-imagen (evaluado en XM3600).
- Embeddings de audio de 5 segundos (evaluado en ESC-50).
- Soporte Matryoshka: dimensiones de embedding reducibles (768d, 512d, 256d).
- Ejecución 100% en Apple Neural Engine (0 ops CPU, 0 ops GPU en las 24 funciones).
- Tokenizer BPE binario con carga `mmap` zero-copy (~0,48 ms en frío, +0,27 MiB de RAM dirty).
- No se menciona soporte de tool calling, agentes ni thinking mode en la información disponible.

## Casos de uso

- Búsqueda semántica en el dispositivo en apps iOS/macOS: el modelo genera embeddings de texto y consulta localmente sin salir del dispositivo, aprovechando la ANE para latencias bajas y privacidad de datos.
- Recuperación texto-a-imagen en galerías fotográficas: la rama de visión indexa imágenes (latencia de 45,67 ms en M4 para `vision::tok70` en INT8) y la rama de texto permite consultas en lenguaje natural, con el tier `hybrid` recomendado para la app PhotoHub.
- Clasificación y búsqueda de audio en el dispositivo: el Conformer de audio procesa clips de 5 segundos (ESC-50 con throughput de 18,61 ms/clip en `lut6`), adecuado para etiquetado de sonidos o búsqueda por contenido acústico.
- Búsqueda multimodal en apps de notas o documentos: combinación de embeddings de texto (hasta 768d, reducible a 256d con Matryoshka) para indexar y recuperar contenido con menor huella de almacenamiento.
- Despliegue en dispositivos con restricciones de memoria: el tier `lut4-compact` (246,8 MB de core) permite integrar el modelo en apps móviles con presupuesto de RAM ajustado, manteniendo 79,37% R@1 en XM3600.
- Indexación offline en macOS: el paquete `int8` (450,4 MB de core) ofrece la mayor fidelidad numérica para pipelines de indexación por lotes en equipos de escritorio Apple Silicon.
- Filtrado y deduplicación de contenido multimodal: los embeddings permiten agrupar imágenes, texto y audio por similitud coseno en flujos locales de curación de datos.

## Benchmarks y rendimiento

Datos de la model card (v6, M4 `CPU_AND_NE`):

### XM3600 (recuperación texto-a-imagen en chino; 1.000 imágenes, 1.987 consultas)

| Configuración (`tok70`, `s80`) | Tamaño core (BPE binario) | 768d R@1 / R@5 / R@10 | 512d R@1 / R@5 | 256d R@1 | Held-out `[0..499]` 768d R@1 |
|---|---:|---|---|---|---|
| `hybrid` (vision INT8 + text LUT6) | 356,1 MB | 82,39% / 96,68% / 98,44% | 82,59% / no disponible | no disponible | no disponible |
| `lut6 + lut4 vocab` (QAT) | 320,3 MB | 82,08% / 96,38% / no disponible | no disponible | no disponible | 86,56% |
| `lut6` | 353,9 MB | 82,13% / 96,58% / no disponible | no disponible | no disponible | 86,96% |
| `lut4-compact` | 246,8 MB | 79,37% / 95,57% / no disponible | no disponible | no disponible | 84,65% |
| `int8` | 450,4 MB | no disponible | no disponible | no disponible | no disponible |

### Latencia (M4, ANE)

| Función | `int8` | `lut6` | `lut4-compact` |
|---|---:|---:|---:|
| `vision::tok70` | 45,67 ms | 47,94 ms | 57,46 ms |
| `audio::w5s` | no disponible | 10,12 ms | no disponible |
| `audio::main` | no disponible | 24,05 ms | no disponible |
| `text::s160` (merge) | no disponible | 8,58 ms | no disponible |

### Audio ESC-50 (end-to-end)

| Tier | Throughput |
|---|---:|
| `lut6` | 18,61 ms/clip (desde 30,61 ms/clip, +39,2%) |
| `int8` | 18,71 ms/clip (desde 28,63 ms/clip) |

## Requisitos de hardware

- Ejecución exclusiva en Apple Neural Engine: dispositivos con iOS 18+ o macOS 15+ (Apple Silicon).
- Tamaño de paquete según tier: `lut4-compact` 246,8 MB de core; `lut6 + lut4 vocab` 320,3 MB; `hybrid` 356,1 MB; `int8` 450,4 MB. Añadir 8,39 MB de BPE binario o 40,57 MB de `processor/` completo.
- Vocabulario externo mmap: LUT4 75,5 MB; INT6 109,1 MB; INT8 142,6 MB.
- `audio.mlpackage` opcional: 227,2 MB (QAT LUT6) o 150,7 MB (`lut4-compact`).
- No cabe en GPU consumer NVIDIA: el formato es Core ML y requiere ANE; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en Apple M4: visión 45,67 ms (`int8`), audio `w5s` 10,12 ms (`lut6`), audio `main` 24,05 ms (`lut6`), texto `s160` 8,58 ms.
- `batch_size = 1` en todas las funciones exportadas (óptimo para SRAM de ANE y evita el bug de compilador de atención 4D con `B > 2`).
- Carga en frío del tokenizer BPE binario: ~0,48 ms, +0,27 MiB de RAM dirty.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Core ML ANE (este) | no disponible | no disponible | 82,39% R@1 / 96,68% R@5 en XM3600 (`hybrid`) | Apache 2.0 + Gemma Prohibited Use Policy | Hugging Face (Core ML) |
| `google/embeddinggemma-2` (base) | no disponible | no disponible | referencia FP32 (cosine 1,00000000 vs conversión) | Apache 2.0 + Gemma Prohibited Use Policy | Hugging Face |
| Alternativas de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google LLC ni por Apple Inc.
- Licencia Apache 2.0 sujeta a la Gemma Prohibited Use Policy; revisar restricciones de uso comercial y usos prohibidos antes de producción.
- Solo ejecutable en Apple Neural Engine (iOS 18+ / macOS 15+); no hay soporte para GPU NVIDIA ni para frameworks de servidor (vLLM, TGI, llama.cpp, Ollama).
- `batch_size = 1` fijo: no apta para procesamiento por lotes en servidor; el throughput depende de ejecuciones secuenciales.
- Idiomas declarados: multilingüe, inglés y chino; el rendimiento en otros idiomas no está documentado.
- El tier `lut4-compact` pierde ~3 puntos de R@1 respecto a `hybrid` (79,37% vs 82,39%) a cambio de menor tamaño.
- Los benchmarks se midieron en Apple M4; el rendimiento en dispositivos iPhone o Macs con ANE de generaciones anteriores no está documentado.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- La fusión de audio usa secuencias de 5 segundos (`s160`); clips más largos requieren segmentación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
