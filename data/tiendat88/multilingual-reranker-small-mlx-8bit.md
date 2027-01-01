# Tiendat88/multilingual-reranker-small-mlx-8bit

## Resumen

`Tiendat88/multilingual-reranker-small-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo `Horizon-Labs/multilingual-reranker-small`, un reranker multilingüe basado en arquitectura ModernBERT que reordena pasajes recuperados según su relevancia respecto a una consulta. Lo publica el usuario Tiendat88 como conversión comunitaria, sin afiliación con los autores originales, y está pensado para ejecutarse en chip Apple Silicon mediante la librería `mlx-embeddings`.

El modelo resuelve la segunda fase de un pipeline de búsqueda o RAG: dado un conjunto de candidatos devueltos por un retriever (por ejemplo, un modelo de embeddings), asigna una puntuación de relevancia a cada par consulta-documento. La cuantización reduce el tamaño del repositorio a 158 MB (frente a 563 MB de la versión original), manteniendo, según el autor de la conversión, métricas idénticas en los conjuntos de evaluación que reporta. Es relevante para desarrolladores que despliegan búsqueda semántica o RAG en portátiles y equipos Mac sin GPU dedicada.

La ficha se centra en la versión MLX 8-bit; los detalles de entrenamiento, datos y limitaciones del modelo base deben consultarse en la model card de `Horizon-Labs/multilingual-reranker-small`, referenciada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (clasificador de pares consulta-documento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación reportada) |
| Tipos de cuantizacion | 8-bit MLX (existe también una variante 6-bit del mismo autor) |
| Idiomas soportados | multilingüe: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, sk, ro, bg, hr, sr, sl, sv, da, no, fi, et, lv, lt, hu, el, tr, ar, he, fa, ur, hi, mr, bn, ta, te, zh, ja, ko, vi, th, id, ms, tl, sw, yo, ca |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con cabeza clasificadora en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, un transformer encoder con optimizaciones para secuencias largas, y se utiliza como cross-encoder de reordenación: recibe pares (consulta, pasaje) y produce una puntuación de relevancia. La versión publicada aquí es una cuantización de 8 bits del checkpoint `Horizon-Labs/multilingual-reranker-small` realizada con MLX para Apple Silicon; el repositorio ocupa 0,2 GB y el autor indica un tamaño de 158 MB para los pesos cuantizados.

La cabeza de clasificación se distribuye por separado en `classifier.safetensors` e incluye una capa densa, una normalización de capa y un clasificador lineal; el código de ejemplo aplica activación GELU y devuelve logits brutos (sin normalizar a 0-1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el autor remite a la model card del modelo base para esos detalles. La conversión es comunitaria y no está afiliada a los autores originales.

## Capacidades

- Reordenación de pasajes (reranking) para consultas en más de 40 idiomas, incluidos español, catalán, inglés, francés, alemán, árabe, chino, japonés, hindi y vietnamita.
- Puntuación de pares consulta-documento mediante cross-encoder, adecuada como segunda etapa tras un retriever.
- Ejecución nativa en Apple Silicon mediante `mlx` y `mlx-embeddings`.
- Salida de logits brutos que permiten ordenar candidatos; no incluye calibración a probabilidades.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingüe declarada por la lista de idiomas de la model card; las métricas publicadas solo cubren inglés.

## Casos de uso

- Búsqueda semántica en aplicaciones Mac: integrar el reranker como segunda fase tras un índice vectorial para mejorar la precisión de los resultados en un portátil con Apple Silicon, aprovechando el reducido tamaño de 158 MB.
- RAG en local para asistentes documentales: reordenar los 20-50 fragmentos recuperados antes de pasarlos a un LLM, reduciendo ruido en el contexto y el coste de tokens.
- Búsqueda multilingüe en catálogos o bases de conocimiento: al cubrir más de 40 idiomas, permite consultas en español contra documentos en inglés o catalán sin modelos separados por idioma.
- Filtrado de resultados en motores de búsqueda internos: puntuar candidatos y aplicar un umbral sobre los logits para descartar pasajes irrelevantes antes de mostrarlos al usuario.
- Evaluación y depuración de pipelines de recuperación: usar las puntuaciones para comparar retrievers o ajustar el número de candidatos en la etapa de reranking.
- Prototipado rápido en investigación: cargar el modelo con `mlx-embeddings` en un Mac para experimentar con configuraciones de truncado a 512 tokens y medir el impacto en nDCG sin infraestructura GPU.
- Sistemas de preguntas y respuestas sobre documentación técnica: seleccionar el pasaje más relevante entre candidatos antes de extraer o generar la respuesta.

## Benchmarks y rendimiento

Los datos publicados por el autor de la conversión corresponden a evaluaciones internas (200 consultas por conjunto, 20 candidatos recuperados por `Vietnamese_Embedding_v2`, con el pasaje correcto siempre presente, textos truncados a 512 tokens y solo en inglés). No son comparables con leaderboards públicos.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original | 563 MB | 99.4 | 88.0 | – |
| 8-bit (este modelo) | 158 MB | 99.4 | 88.0 | 1.0000 |
| 6-bit | 123 MB | 99.5 | 87.8 | 0.9990 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0,2 GB y los pesos 8-bit unos 158 MB; la inferencia cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4); no está pensado para GPU NVIDIA ni CUDA, ya que la librería es MLX.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; no es ejecutable directamente en GPU consumer NVIDIA sin reconvertir a otro formato.
- Opciones de despliegue: `mlx-embeddings` con `mlx` (flujo documentado); no se indican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no reporta mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| `Tiendat88/multilingual-reranker-small-mlx-8bit` | 158 MB | 512 tokens (evaluado) | Apache 2.0 | MLX safetensors, Apple Silicon | Conversión comunitaria 8-bit |
| `Tiendat88/multilingual-reranker-small-mlx-6bit` | 123 MB | 512 tokens (evaluado) | Apache 2.0 | MLX safetensors, Apple Silicon | Variante 6-bit, nDCG ligeramente inferior en SciFact (87.8) |
| `Horizon-Labs/multilingual-reranker-small` | 563 MB | no disponible | Apache 2.0 | safetensors (base) | Modelo original, referencia de calidad |
| Otros rerankers multilingües (p. ej. familia BGE-reranker) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo multilingüe entrenado sobre datos web, es esperable un sesgo hacia idiomas con más representación (inglés), aunque no está cuantificado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones pueden ser poco fiables fuera de la distribución de entrenamiento o con pasajes muy largos.
- Límite de contexto: los textos se truncan a 512 tokens en la evaluación; pasajes más largos pueden perder información relevante.
- Evaluación limitada: las métricas publicadas solo cubren inglés y usan un protocolo interno (200 consultas, 20 candidatos, recuperador concreto), por lo que no son comparables con leaderboards ni garantizan el rendimiento en otros idiomas.
- Salida sin calibrar: los logits son brutos; si se necesita una probabilidad o un umbral fiable, hay que calibrar sobre datos propios.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y citar según indique `Horizon-Labs/multilingual-reranker-small`.
- Conversión comunitaria: no está mantenida por los autores originales; posibles errores de cuantización o de la cabeza clasificadora no están auditados más allá de la correlación reportada.
- Plataforma: dependencia de MLX y Apple Silicon; no es portable directamente a CUDA sin reconvertir.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/multilingual-reranker-small-mlx-8bit
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-reranker-small
- Variante 6-bit: https://huggingface.co/Tiendat88/multilingual-reranker-small-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
