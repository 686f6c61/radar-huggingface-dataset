# Tiendat88/S-PubMedBert-MedQuAD-mlx-6bit

## Resumen
S-PubMedBert-MedQuAD-mlx-6bit es una conversión comunitaria a 6 bits en formato MLX del modelo de embeddings TimKond/S-PubMedBert-MedQuAD, derivado de PubMedBERT y ajustado para búsqueda semántica sobre el corpus MedQuAD de preguntas y respuestas médicas. Lo publica el usuario Tiendat88 y su propósito es ejecutar búsqueda semántica en Apple Silicon mediante la librería mlx-embeddings, con un peso en disco de 89 MB (frente a 438 MB del original).

El modelo es un encoder BERT de tipo sentence-similarity que produce embeddings de 512 tokens de contexto, orientado únicamente a inglés y con licencia MIT. No es un generador de texto: se usa para recuperación densa, similitud entre frases y reranking sobre dominios médicos.

Su relevancia práctica es la reducción de huella (cerca de 5 veces menos que el original) con una fidelidad muy alta medida por similitud coseno (0,9963) frente al original. No obstante, tal como advierte la propia model card, el modelo base obtiene puntuaciones moderadas en los conjuntos de evaluación del autor (en torno a 41–42/100 en nDCG@10), por lo que su uso recomendado es acotado al dominio MedQuAD y no a búsqueda biomédica general.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT (PubMedBERT), sentence-similarity; cuantizado a 6 bits en formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado por el tokenizador en los ejemplos de la model card) |
| Tipos de cuantizacion | 6-bit (MLX quantization) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors); librería `mlx` / `mlx-embeddings` |

## Arquitectura y entrenamiento
La arquitectura subyacente es PubMedBERT, un encoder Transformer entrenado desde cero sobre texto biomédico de PubMed, posteriormente adaptado por el autor original (TimKond) para tareas de similitud semántica específicamente sobre el corpus MedQuAD de preguntas y respuestas médicas. La conversión aquí presente no modifica la arquitectura: aplica cuantización a 6 bits usando el framework MLX de Apple para reducir el tamaño del modelo de 438 MB a 89 MB y permitir su ejecución en Apple Silicon con `mlx-embeddings`.

Los detalles completos de entrenamiento (datos de entrenamiento, composición de dataset, uso de RLHF/DPO o fine-tuning específico) no están disponibles en la información proporcionada y remiten a la model card del modelo base TimKond/S-PubMedBert-MedQuAD. La model card indica que el pooling empleado es *mean pooling* sobre composiciones de tokens (con máscara de atención), normalizado L2.

## Capacidades
- Generación de embeddings de frases para búsqueda semántica (sentence-similarity) y similitud coseno.
- Recuperación densa en colecciones de texto cortas (documentos de hasta 512 tokens).
- Soporte para reordenación (reranking) de candidatos recuperados por otros sistemas.
- Uso multilingüe: no; el modelo está entrenado y evaluado en inglés.
- Tool calling / function calling: no disponible.
- Agentic reasoning / multi-step: no disponible.
- Modos especiales (thinking, visión, audio): no aplica; es un encoder de embeddings.
- Adecuado específicamente para el dominio MedQuAD (preguntas y respuestas médicas).

## Casos de uso
- Búsqueda semántica en una base de preguntas frecuentes médicas: dado que el modelo fue ajustado sobre MedQuAD, sirve para indexar preguntas y respuestas de un chatbot médico y recuperar la entrada más similar a la consulta del usuario, con coste de cómputo muy reducido (89 MB en Apple Silicon).
- Reordenación (reranking) en pipelines de RAG biomédicos: tras una recuperación inicial con BM25 o modelo denso grande, este modelo reordena los candidatos por similitud coseno; aunque sus métricas absolutas son modestas (en torno a 41–42 nDCG@10 en los conjuntos del autor), puede complementar buscadores más potentes.
- Clasificación o agrupación de preguntas médicas por similitud: generar embeddings de consultas de usuarios y agruparlas por clusters temáticos (p. ej., dedicación a especialidades) para enrutar al equipo adecuado.
- Deduplicación de preguntas/respuestas dentro de un corpus MedQuAD: comparar embeddings de entradas de la base y detectar duplicados o variantes semánticamente cercanas.
- Ejecución local en Mac para prototipado rápido: ideal para desarrolladores que quieren experimentar con búsqueda semántica médica offline en Apple Silicon sin GPU ni servicios externos.
- Extracción de similitud texto-texto en aplicaciones de escritorio con `mlx-embeddings`: integrar en editores de notas o asistentes de documentación médica que necesiten autocompletado o recuperación de fragmentos relacionados sin salir del dispositivo.
- Evaluación comparativa de técnicas de cuantización: por su reducción a 6 bits y la tabla que aporta la model card comparando 8-bit vs 6-bit vs original, puede usarse como modelo de referencia para estudiar el impacto de la cuantización en tareas de recuperación.

## Benchmarks y rendimiento
Los datos disponibles provienen de la propia model card y solo cubren dos conjuntos de evaluación en inglés; no son comparables con leaderboards según el propio autor.

| Modelo | Tamaño | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Coseno vs. original ↑ |
|---|---|---|---|---|
| Original (TimKond/S-PubMedBert-MedQuAD) | 438 MB | 42,0 | 40,6 | – |
| Conversión 8-bit (Tiendat88/S-PubMedBert-MedQuAD-mlx-8bit) | 116 MB | 41,8 | 40,7 | 0,9997 |
| **Conversión 6-bit (este modelo)** | **89 MB** | **42,1** | **40,4** | **0,9963** |

Notas de los conjuntos de evaluación (según la model card):
- XQuAD en: 600 consultas sobre 240 documentos.
- SciFact: 300 consultas sobre 2 000 documentos muestreados de un corpus de 5 183; al ser un muestreo, las puntuaciones son más altas que sobre el corpus completo y no comparables con leaderboards.
- Textos truncados a 512 tokens. Solo se midió inglés.

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el almacenamiento en disco del repositorio es de 0,1 GB (≈89 MB de pesos en la model card), por lo que la memoria residente en ejecución será del orden de pocos cientos de MB, aunque el valor exacto no se especifica.
- GPU recomendadas: no se detallan GPU discretas; el modelo está pensado para Apple Silicon (chips serie M de Apple) mediante `mlx-embeddings`.
- Compatibilidad con GPU de consumo: no disponible explícitamente; requiere el framework MLX de Apple, por lo que su uso natural es en Mac con chip Apple, no en GPU NVIDIA/AMD (no es un modelo GGUF para `llama.cpp`).
- Opciones de despliegue: librería `mlx` y el paquete `mlx-embeddings` (pip install mlx-embeddings). No se menciona compatibilidad con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/S-PubMedBert-MedQuAD-mlx-6bit (este) | no disponible | 512 tokens | XQuAD 42,1; SciFact 40,4 | MIT | Hugging Face (MLX, 89 MB) |
| TimKond/S-PubMedBert-MedQuAD (base) | no disponible | 512 tokens | XQuAD 42,0; SciFact 40,6 | MIT | Hugging Face (438 MB) |
| Tiendat88/S-PubMedBert-MedQuAD-mlx-8bit | no disponible | 512 tokens | XQuAD 41,8; SciFact 40,7 | MIT | Hugging Face (MLX, 116 MB) |
| pubmedbert-base-embeddings (sugerido en la card para búsqueda biomédica general) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card sugiere explícitamente que, para búsqueda biomédica general, se considere `pubmedbert-base-embeddings` (enlace en la sección de enlaces).

## Limitaciones y advertencias
- Rendimiento absoluto moderado: el propio autor advierte que el modelo base puntúa bajo (≈41–42/100 nDCG@10) en los conjuntos evaluados; puede no ser adecuado para búsqueda biomédica de propósito general.
- Sesgo de dominio: está ajustado al corpus MedQuAD de preguntas y respuestas médicas; su comportamiento fuera de ese dominio no está garantizado.
- Solo inglés: no soporta otros idiomas (la evaluación incluso del propio repositorio en inglés es escasa).
- No es comparable con leaderboards: SciFact se mide sobre un corpus muestreado, lo que infla las métricas y no permite comparaciones rigurosas.
- Limitación de contexto: el tokenizador trunca a 512 tokens; documentos más largos requieren fragmentación previa.
- Restricción de plataforma: la cuantización MLX solo funciona en Apple Silicon; no hay soporte (según la información disponible) para GPU NVIDIA/AMD ni para `llama.cpp`/vLLM.
- Es una conversión comunitaria, no oficial de los autores originales; la model card lo indica expresamente.
- Licencia MIT, compatible con uso comercial, pero se recomienda leer las limitaciones y condiciones del modelo base en `TimKond/S-PubMedBert-MedQuAD`.
- Riesgo de alucinación: no aplica como generador de texto; sin embargo, como recuperador puede devolver coincidencias irrelevantes si la colección contiene documentos fuera de dominio.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/S-PubMedBert-MedQuAD-mlx-6bit
- Modelo base: https://huggingface.co/TimKond/S-PubMedBert-MedQuAD
- Modelo original (referencia para similares): https://huggingface.co/Tiendat88/pubmedbert-base-embeddings
- Conversión 8-bit equivalente: https://huggingface.co/Tiendat88/S-PubMedBert-MedQuAD-mlx-8bit
- Librería mlx-embeddings (GitHub): https://github.com/Blaizzy/mlx-embeddings
