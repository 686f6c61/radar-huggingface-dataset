# Ray00000/EmbeddingGemma-2-CoreML-ANE

## Resumen

EmbeddingGemma-2-CoreML-ANE es una conversión comunitaria a Core ML del modelo de embeddings multimodales google/embeddinggemma-2, publicada por el usuario Ray00000. Genera embeddings vectoriales de texto, imagen, vídeo y audio ejecutándose nativamente en Apple Neural Engine (ANE) en dispositivos con iOS 18 o superior y macOS 15 o superior. La conversión emplea pesos upstream de la revisión 914f7f89 del modelo original de Google.

El paquete es multifunción (varias funciones compiladas en un mismo Core ML model) y aplica palettization (LUT6 y LUT4), cuantización entrenada (QAT) y SmoothQuant para reducir el tamaño sin perder calidad. Incluye funciones de texto con distintas dimensiones (s64, s80, s256, s384 y s1024) mediante truncado Matryoshka, además de encoders opcionales de vídeo y audio. La release actual es la v6.0.2, con el grafo de visión INT8 y atención por cabeceras separada en las 16 capas.

Es relevante porque permite obtener embeddings multimodales localmente, sin nube, con los 356,3 MB del core híbrido móvil recomendado y sin necesidad de GPU dedicada, algo útil para apps de iOS y macOS que necesitan búsqueda semántica o recuperación sobre contenido propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, vídeo y audio) convertido a Core ML; 16 capas en el grafo de visión, 12 cabeceras de atención con RoPE 2D, 630 posiciones de parches |
| Parametros totales | no disponible (peso del repositorio: 4,9 GB; core híbrido móvil recomendado: 356,3 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (s384 definido para contexto de vídeo en v5.0) |
| Tipos de cuantizacion | INT8 (visión), palettization LUT6 y LUT4, QAT y SmoothQuant |
| Idiomas soportados | multilingüe, inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (con política de uso prohibido de Gemma aplicable) |
| Formato de pesos | Core ML (paquetes multifunción con manifiesto JSON y checksums SHA-256) |
| Librería | coreml |
| Pipeline | feature-extraction |
| Base | google/embeddinggemma-2 (revisión 914f7f89, relación: quantized) |
| Versión publicada | v6.0.2 (20-12-2026) |
| Descargas | 494 |
| Likes | 1 |

## Arquitectura y entrenamiento

La conversión parte del modelo base google/embeddinggemma-2 y lo reempaqueta en Core ML para Apple Neural Engine. En la versión v6.0.2 el grafo de visión INT8 (`vision::tok70`) calcula la atención de forma separada para las 12 cabeceras tras aplicar RoPE 2D en cada una de las 16 capas, conservando las 630 posiciones de parches, las máscaras de atención, el escalado, el softmax sobre claves y la interfaz de salida. Este cambio añadió 156.322 bytes respecto a v6.0.1.

El modelo se ofrece como paquete multifunción con varias entradas de texto de dimensiones distintas (s64, s80, s256, s384 y s1024) mediante truncado Matryoshka, además de encoders opcionales de vídeo y audio. La cuantización combina palettization LUT6/LUT4, QAT y SmoothQuant. La model card no detalla la composición del dataset de entrenamiento original ni el uso de RLHF/DPO, por lo que esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto multilingües (con soporte destacado de inglés y chino).
- Generación de embeddings de imagen, vídeo y audio (encoders específicos en el paquete).
- Embeddings de distintas dimensiones (64, 80, 256, 384 y 1024) mediante truncado Matryoshka.
- Ejecución en Apple Neural Engine en iOS 18+ y macOS 15+.
- Funciones compiladas multifunción en un mismo paquete Core ML.
- Verificación de integridad mediante manifiestos con tamaños y SHA-256.
- No se indica soporte de tool calling, agentes ni modo de razonamiento explícito (es un modelo de feature-extraction, no generativo).

## Casos de uso

- Búsqueda semántica en apps de iOS: indexar notas, correos o documentos locales y recuperar los más relevantes según la consulta, usando los embeddings de texto con la dimensión que mejor equilibre precisión y memoria (por ejemplo s256 o s1024).
- Búsqueda de fotos y vídeos en el dispositivo: aprovechar el encoder de visión INT8 y el de vídeo para encontrar contenido por descripción textual sin enviar media a la nube.
- Clasificación y agrupación de contenido en macOS: generar embeddings de expedientes, tickets o registros y agruparlos por similitud para organizar grandes colecciones locales.
- Recomendación de contenido multimedia: usar embeddings conjuntos de audio, vídeo y texto para sugerir elementos similares a partir de una mezcla de modalidades.
- Filtrado y deduplicación offline: comparar embeddings entre documentos o medios para detectar duplicados y near-duplicates en el dispositivo, útil en apps de gestión documental.
- RAG local en iOS/macOS: construir un índice vectorial persistente (con el manifiesto y SHA-256 de versión para control de cambios) y reutilizarlo entre upgrades compatibles, alimentando búsquedas sobre datos privados del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (como MTEB o recuperación) en la información proporcionada. La model card sí incluye mediciones de latencia en Mac mini M4 (16 GB, macOS 27.0.1, `CPU_AND_NE`), pero la tabla aparece truncada en el extracto y no se pueden reproducir los valores completos.

## Requisitos de hardware

- Ejecución en Apple Neural Engine (ANE), iOS 18+ y macOS 15+.
- Tamaño reducido: el core híbrido móvil recomendado ocupa 356,3 MB; el repositorio completo ocupa 4,9 GB.
- Compatible con Mac mini M4 con 16 GB de memoria (mediciones de la model card); también Samsung/M5 no confirmado, no disponible.
- No requiere GPU NVIDIA ni CUDA: no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- La ejecución es mediante Core ML (compilación del paquete y predicciones síncronas en ANE/CPU).
- Latencia y throughput: no disponibles en el extracto (solo se indica que la medición se hizo en Mac mini M4 con `CPU_AND_NE`).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Multimodal | Formato | Licencia |
|---|---|---|---|---|---|
| EmbeddingGemma-2-CoreML-ANE (v6.0.2) | Conversión Core ML de google/embeddinggemma-2 | Core híbrido 356,3 MB; repo 4,9 GB | Texto, imagen, vídeo, audio | Core ML (ANE) | Apache 2.0 + política Gemma |
| google/embeddinggemma-2 (original) | Modelo de embeddings | no disponible | no disponible en la información | safetensors (previsiblemente) | Apache 2.0 + política Gemma |
| Otros modelos de embeddings Apple Core ML | no disponible | no disponible | no disponible | Core ML | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparativa se limita a características verificadas.

## Limitaciones y advertencias

- Conversión comunitaria no afiliada a Google ni a Apple; no está oficialmente soportada por los fabricantes.
- Sujeta a la política de uso prohibido de Gemma además de la licencia Apache 2.0; conviene revisar ambas antes de uso comercial.
- El paquete v6.0.2 usa el grafo de visión INT8 con atención separada por cabeceras; se recomienda recompilar el paquete visual y usar una clave de caché nueva al actualizar desde v6.0.1.
- La versión `v6.0` incluía `text::s80_b4`, que producía resultados incorrectos en ANE; se debe usar la v6.0.1 o posterior y funciones batch-one.
- El índice vectorial generado con v6.0.1 es reutilizable con v6.0.2 si la dimensión de salida y la configuración coinciden; aun así, verifíquese el manifiesto.
- El repositorio contiene funciones y encoders opcionales que pueden no descargarse si se usa solo el core híbrido móvil; revisar el manifiesto para no omitir archivos necesarios.
- Idiomas documentados: multilingüe, inglés y chino; el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica directamente (no es generativo), pero sí el riesgo de similitudes mal calibradas en embeddings cuando se usan dimensiones truncadas pequeñas (s64).
- El repositorio incluye pesos de audio opcionales; los requisitos de memoria para audio/vídeo no están especificados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE
- Modelo base google/embeddinggemma-2: https://huggingface.co/google/embeddinggemma-2
- Revisión de pesos upstream: https://huggingface.co/google/embeddinggemma-2/tree/914f7f89142e33e77833254d9c9b90c3cef7303b
- Licencia del repositorio: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE/blob/v6.0.2/LICENSE
- Atribución: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE/blob/v6.0.2/NOTICE
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Release v6.0.2: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE/tree/v6.0.2
- Manifiesto v6.0.2: https://huggingface.co/Ray00000/EmbeddingGemma-2-CoreML-ANE/blob/v6.0.2/manifest.json
- Guía de descarga con Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/download
