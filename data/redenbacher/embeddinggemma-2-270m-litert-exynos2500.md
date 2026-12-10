# redenbacher/embeddinggemma-2-270m-litert-exynos2500

## Resumen

EmbeddingGemma 2 (270M, text) para la NPU Exynos 2500 es una conversión y compilación del modelo de embeddings de texto EmbeddingGemma 2 de Google, adaptada por el usuario redenbacher para ejecutarse de forma nativa sobre la unidad de procesamiento neuronal (NPU) del SoC Samsung Exynos 2500 (E9955). El modelo original es un encoder de 270 millones de parámetros que produce vectores de 768 dimensiones, pensado para tareas de búsqueda semántica, recuperación de información y similitud entre textos.

La relevancia de esta ficha no reside en el modelo base, sino en el proceso de conversión: el autor modificó el grafo del encoder para que la NPU de Samsung lo ejecutara correctamente, sustituyendo operaciones problemáticas (máscaras de padding calculadas con operadores lógicos, máscaras de atención construidas por concatenación, rotaciones posicionales con multiplicaciones duplicadas) por equivalentes numéricamente estables. El resultado es un artefacto `.litertlm` de 386 MB que corre con LiteRT-LM 0.20.1 en un Galaxy Z Flip7.

El modelo acepta entradas de hasta 512 tokens (las más largas se rechazan) y está pensado exclusivamente para extracción de características, no para generación de texto. Es un ejemplo práctico de despliegue de embeddings en el dispositivo (on-device) sobre aceleradores móviles especializados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (EmbeddingGemma 2), compilado para NPU Exynos 2500 vía LiteRT-LM |
| Parámetros totales | 270M (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entradas mayores se rechazan) |
| Tipos de cuantización | no disponible (artefacto compilado, no cuantización estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, compilado ahead-of-time para NPU) |
| Dimensión de embedding | 768 |
| Tamaño del repositorio | 0.8 GB (archivo compilado de 386 MB; encoder compilado 311 MB) |
| Pipeline | feature-extraction |
| Hardware objetivo | Samsung Exynos 2500 (E9955), NPU |

## Arquitectura y entrenamiento

El modelo base, EmbeddingGemma 2 de Google, es un encoder transformer de 270M de parámetros que genera embeddings de 768 dimensiones. Esta revisión no reentrena el modelo: parte de la conversión a LiteRT-LM publicada por litert-community (revisión `9be6e8b9...`) y aplica cinco cambios estructurales para que el compilador de Samsung (LiteRT 2.4.1 con plugin de Samsung y Exynos AI LiteCore 1.3.0) genere código NPU correcto.

Los cambios documentados son: (1) conservar solo el encoder de 512 tokens con los pesos en la misma sección del archivo; (2) calcular la máscara de padding con multiplicación y suma en lugar de `NOT_EQUAL` y `LOGICAL_NOT`, y su producto exterior con `BATCH_MATMUL`; (3) construir la máscara de atención a tamaño completo con un único `BATCH_MATMUL` en lugar de concatenaciones que arrastraban valores residuales de ejecuciones previas; (4) usar tablas constantes para las posiciones rotatorias; y (5) sustituir `UNPACK` por `SLICE` y `RESHAPE`, almacenando la escala de cada capa a tamaño completo. La revisión inicial (`0060fb8c...`) tenía un fallo que producía vectores `NaN` tras ejecutar otro modelo en la misma NPU; esta revisión lo corrige.

La validación numérica en PC reporta una similitud coseno mínima de 0.9994 frente a los vectores del original para tres textos reales. No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica y recuperación.
- Búsqueda semántica sobre corpus de pasajes (evaluada con 3.273 pasajes y 183 preguntas).
- Extracción de características (pipeline `feature-extraction`).
- Ejecución en la NPU del Exynos 2500 mediante `EmbeddingEngine` de LiteRT-LM con `Backend.NPU`.
- Convivencia con otros modelos en la misma NPU (probado junto a Gemma 4 E2B con escritura simultánea).
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un encoder.

## Casos de uso

- Búsqueda semántica on-device: indexar pasajes de documentos (transcripciones, notas, correos) y recuperar los más relevantes para una consulta sin enviar datos a la nube, aprovechando los 512 tokens de entrada y la NPU del teléfono.
- Recuperación aumentada en el dispositivo (RAG móvil): generar embeddings de fragmentos de documentos locales para alimentar un modelo generativo que también corra en el mismo SoC, como Gemma 4 E2B, tal como se documenta en las pruebas de convivencia.
- Clasificación y deduplicación de textos: calcular similitud coseno entre pares de textos para agrupar mensajes, detectar duplicados o etiquetar contenido en aplicaciones de mensajería.
- Asistentes de notas y actas: indexar pasajes de transcripciones de reuniones (el caso evaluado) para responder preguntas sobre lo tratado, con latencia de ~0.21 s por texto.
- Filtrado y moderación local: comparar entradas de usuario contra un conjunto de referencia de textos problemáticos sin salir del dispositivo.
- Búsqueda en aplicaciones de lectura o bases de conocimiento personales: embeber capítulos, artículos o fichas y ofrecer búsqueda por significado en lugar de por palabra clave.
- Prototipado de pipelines de embeddings en móvil: banco de pruebas para medir latencia y calidad en NPU antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en un Galaxy Z Flip7 (Exynos 2500), no benchmarks estándar de la literatura.

| Métrica | Esta revisión | Revisión inicial | Original en PC |
|---|---|---|---|
| Coseno mediano vs. original (3.456 textos) | 0.9996 | 0.9987 | — |
| Peor coseno | 0.9973 | 0.9937 | — |
| Textos con coseno < 0.998 | 3 | 349 | — |
| Aciertos top-5, vectores, una grabación (183 preguntas) | 151 | 152 | 150 |
| Aciertos top-5, vectores, todas las grabaciones | 106 | 105 | 106 |
| Aciertos top-5, con búsqueda por palabra, una grabación | 151 | 153 | 153 |
| Aciertos top-5, con búsqueda por palabra, todas | 117 | 117 | 118 |

Rendimiento medido: aproximadamente 0.21 s por texto durante 12 minutos continuos, con el teléfono calentando (estado térmico 3 al final). Estabilidad: 1.617 vectores en 80 ejecuciones de cinco respuestas cada una, con coseno mínimo de 0.999998 respecto al vector sin el asistente cargado.

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del Samsung Exynos 2500 (E9955); no está pensado para GPU ni CPU de escritorio.
- Memoria: el archivo compilado ocupa 386 MB; el encoder compilado, 311 MB. Se requiere espacio y memoria NPU suficiente para cargarlo junto a otros modelos.
- Compatibilidad: requiere LiteRT-LM 0.20.1 con `EmbeddingEngine`, `Backend.NPU` y `maxInputLength = 512`, la librería de despacho de Samsung y el runtime NPU del teléfono (`libenn_public_api_cpp.so`).
- No cabe en GPU de consumo convencionales porque el artefacto está compilado para una NPU concreta; no es un modelo portable a CUDA.
- Despliegue: exclusivamente LiteRT-LM en dispositivos con Exynos 2500; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~0.21 s por texto en el dispositivo de prueba; el throughput sostenido depende del estado térmico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (EmbeddingGemma 2 270M, NPU Exynos 2500) | 270M | 512 tokens | 768 | Apache 2.0 | Hugging Face, solo Exynos 2500 |
| google/embeddinggemma-2 (base) | 270M | no disponible | 768 | Apache 2.0 | Hugging Face |
| litert-community/embeddinggemma-2-text-270m-litert-lm | 270M | 512 tokens | 768 | Apache 2.0 | Hugging Face, LiteRT-LM genérico |

La comparativa con otros modelos de embeddings de tamaño similar (por ejemplo, familias de encoders de 100-300M) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Específico de hardware: solo funciona en la NPU del Exynos 2500; no es portable a otros SoC, GPU o CPU sin recompilar.
- Límite estricto de 512 tokens: las entradas más largas se rechazan, no se truncan automáticamente.
- Solo embeddings: no genera texto ni admite tool calling, agentes o razonamiento multi-paso.
- El autor advierte de que la revisión inicial tenía un fallo que producía vectores `NaN` tras ejecutar otro modelo en la misma NPU; debe usarse esta revisión.
- Puede fallar la carga si otro modelo (Gemma 4 E2B, revisión inicial) deja poca memoria NPU libre; se recomienda la revisión empaquetada del otro modelo.
- No se documentan sesgos, cobertura idiomática ni tasas de alucinación del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto compilado depende de librerías de Samsung cuyo uso puede estar sujeto a sus propios términos.
- El rendimiento decae con el calentamiento térmico del dispositivo (estado térmico 3 en pruebas prolongadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/embeddinggemma-2-270m-litert-exynos2500
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conversión LiteRT-LM de referencia: https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- Gemma 4 E2B del mismo autor: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2500
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
