# rabitrabi/rabitrabi-Bilge-embedding-1B-GGUF

## Resumen

rabitrabi-Bilge-embedding-1B-GGUF es una conversión no oficial al formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Se trata de un modelo de representación de frases (sentence-similarity) orientado principalmente al turco, con atención bidireccional, mean pooling y una dimensión de embedding de 2048. El autor de esta conversión, rabitrabi, no está afiliado a TÜBİTAK ni a BİLGEM, y el modelo no ha recibido entrenamiento adicional: es una cuantización directa del original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings turco de 1.268 millones de parámetros en herramientas de inferencia local como llama.cpp u Ollama, algo imposible con los pesos originales en safetensors si no se dispone de un stack completo de transformers. El repositorio incluye variantes "uyumlu" (compatibles con Ollama y llama.cpp estándar mediante un pre-tokenizador llama-bpe) y variantes que conservan la tokenización original y requieren un parche específico de llama.cpp.

El modelo cubre turco e inglés, tiene una licencia propia (Bilge Community License 1.0) y su uso previsto es la recuperación semántica, la búsqueda y la similitud entre frases. No es un modelo generativo: no produce texto, solo vectores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional, mean pooling (modelo de embeddings) |
| Parámetros totales | 1.268.058.144 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0 (en variantes uyumlu y no uyumlu) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Bilge Community License 1.0 (license: other) |
| Formato de pesos | GGUF (repo de 7,8 GB); base original en safetensors |
| Dimensión de embedding | 2048 |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer con atención bidireccional y agregación por mean pooling, diseñado para producir embeddings de frases de 2048 dimensiones. Está orientado a turco como idioma principal, con soporte de inglés. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO; esos datos corresponden al modelo original BILGEM-AI/Bilge-embedding-1B y no se incluyen en la información disponible.

La innovación técnica de este repositorio no está en el entrenamiento, sino en la conversión: se ofrecen dos rutas de tokenización. Las variantes "uyumlu" usan un pre-tokenizador `llama-bpe` que funciona en Ollama y llama.cpp estándar; las variantes sin ese sufijo conservan la tokenización original y requieren compilar llama.cpp en el commit `7bc9394` con el parche `bilge-llama.cpp.patch` incluido, apuntando al target `llama-embedding`. Existe además un PR abierto en llama.cpp (número 34397) para soportar esta regla de tokenización de forma nativa.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (feature-extraction).
- Búsqueda semántica y ranking de pasajes mediante similitud coseno.
- Soporte bilingüe turco-inglés en el mismo espacio vectorial.
- Uso con prefijos específicos: las consultas llevan `Yönerge: …\nSorgu: ` y los documentos un único espacio inicial, según el `config_sentence_transformers.json` del modelo original.
- Compatibilidad con la API de embeddings de Ollama (`/api/embed`) y con llama.cpp.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en turco: indexar un corpus de documentos turcos y recuperar pasajes relevantes ante una consulta, usando los prefijos de consulta y documento indicados. El modelo está entrenado primero para turco, lo que mejora la calidad frente a embeddings multilingües genéricos en ese idioma.
- Sistemas RAG sobre documentación interna: generar embeddings de fragmentos y almacenarlos en una base vectorial; en tiempo de consulta, embeber la pregunta con el prefijo `Yönerge: …\nSorgu: ` y recuperar los k vecinos más cercanos.
- Deduplicación y clustering de textos: calcular similitud coseno entre pares de frases para agrupar documentos casi idénticos o detectar duplicados en pipelines de datos.
- Moderación y filtrado por similitud: comparar mensajes entrantes contra un conjunto de referencia de ejemplos etiquetados para clasificación por proximidad semántica.
- Motor de recomendación de contenido: embeber artículos o productos y recomendar ítems cercanos al historial del usuario en el espacio de 2048 dimensiones.
- Evaluación de traducción o paráfrasis: medir la similitud entre una frase original en turco y su traducción al inglés o una reformulación, como métrica auxiliar de calidad.
- Despliegue local en entornos con recursos limitados: la variante Q8_0 (1,4 GB) cabe en una GPU de consumo y permite ejecutar el modelo sin conexión mediante Ollama.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, MTEB, etc.). Solo aporta una comparación de fidelidad de la cuantización frente al modelo original, medida como similitud coseno en 7 textos cortos en turco:

| Archivo | Similitud mínima | Similitud media |
|---|---|---|
| F16 (llama.cpp) | 0,988 | 0,997 |
| Q8_0 (llama.cpp) | 0,988 | 0,996 |
| uyumlu Q8_0 (llama.cpp / Ollama) | 0,964 | 0,991 |

En una prueba pequeña de 2 consultas por 4 documentos, todas las variantes seleccionaron el mismo documento mejor clasificado que el original. El valor mínimo de la variante uyumlu se observó en una frase con apóstrofo. El propio autor advierte que esto no constituye un benchmark. Además, señala que los vectores de referencia deben generarse con transformers 4.57.1, no con la versión 5, por pequeñas diferencias observadas.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5 GB para Q8_0 (1,4 GB de pesos más overhead) y unos 2,7-3 GB para F16 (2,5 GB de pesos).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para un modelo de este tamaño las consumer son suficientes.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama y llama.cpp estándar para las variantes uyumlu; llama.cpp con el parche incluido (commit `7bc9394`, target `llama-embedding`) para las variantes con tokenización original. No se documenta soporte para vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rabitrabi-Bilge-embedding-1B-GGUF | 1.268 M | no disponible | tr, en | Bilge Community 1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1.268 M | no disponible | tr, en | Bilge Community 1.0 | safetensors |
| Alternativas multilingües de embeddings de tamaño similar | no disponible | no disponible | multilingüe | variable | safetensors, GGUF |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de embeddings, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Conversión no oficial: no está aprobada, probada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- No se ha realizado entrenamiento adicional; los posibles sesgos del modelo original se mantienen íntegros.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones irrelevantes si se omiten los prefijos de consulta y documento.
- El mínimo de similitud de la variante uyumlu Q8_0 (0,964) es inferior al de las variantes con tokenización original; en textos con apóstrofos u ortografía atípica la degradación puede ser mayor.
- La tokenización original requiere un parche de llama.cpp; sin él, las variantes no uyumlu no funcionan correctamente.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia Bilge Community 1.0 con términos propios y un archivo `TRADEMARK.md`; es imprescindible revisar las restricciones de uso comercial antes de desplegar en producción.
- La longitud de contexto no está publicada, lo que impide planificar el troceado de documentos con precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp para la tokenización: https://github.com/ggml-org/llama.cpp/pull/34397
