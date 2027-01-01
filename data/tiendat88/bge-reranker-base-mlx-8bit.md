# Tiendat88/bge-reranker-base-mlx-8bit

## Resumen

`Tiendat88/bge-reranker-base-mlx-8bit` es una conversión cuantizada a 8 bits en formato MLX del modelo de reranking `BAAI/bge-reranker-base`, desarrollada por el usuario Tiendat88 como contribución de la comunidad y no afiliada a los autores originales. Su función es reordenar los resultados devueltos por un sistema de recuperación (por ejemplo, un buscador semántico o un pipeline RAG) para priorizar los pasajes más relevantes respecto a una consulta dada. Se distribuye específicamente para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`.

El modelo ocupa 296 MB en disco, frente a los 1,11 GB de la versión original de precisión completa, lo que permite ejecutar el reranker en portátiles Mac sin sacrificar prácticamente calidad: la correlación de puntuaciones con el modelo original es de 0,9999 según la model card. Está construido sobre una arquitectura `xlm-roberta` y admite consultas y documentos en inglés y chino. Su relevancia actual radica en que habilita un componente crítico de los pipelines RAG (el reranking) en hardware de consumo Apple, un nicho donde las alternativas cuantizadas tradicionales (GGUF) suelen tener soporte irregular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder, base) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante de 6 bits del mismo autor |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); cabecera de clasificación en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits del reranker `BAAI/bge-reranker-base`, que emplea un encoder `xlm-roberta` de tipo transformer con una cabeza de clasificación ligera (dos capas densas con activación `tanh`: `dense` y `out_proj`). La entrada es un par (consulta, documento) tokenizado conjuntamente y truncado a 512 tokens; la salida es una puntuación escalar por par, donde valores más altos indican mayor relevancia. En esta conversión, la cabeza de clasificación se almacena por separado en `classifier.safetensors` porque `mlx-embeddings` no incluye una clase de scoring nativa para esta arquitectura, y el código de la model card la aplica manualmente.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del modelo base, el número de tokens empleados ni si hubo etapas de ajuste como RLHF o DPO. La model card remite a la ficha original de `BAAI/bge-reranker-base` para esa información. La innovación técnica destacable de esta conversión es la cuantización a 8 bits en MLX con una pérdida de calidad mínima (correlación de 0,9999 con el original) y una reducción de tamaño de 1,11 GB a 296 MB.

## Capacidades

- Reranking de pasajes: puntúa pares (consulta, documento) para reordenar resultados de búsqueda o recuperación.
- Clasificación de relevancia binaria o por puntuación continua (el score se obtiene tras una cabeza de dos capas densas).
- Soporte multilingüe limitado a inglés y chino.
- Integración nativa con Apple Silicon mediante `mlx` y `mlx-embeddings`.
- No dispone de tool calling, generación de texto libre, capacidades de visión, audio ni modo de razonamiento explícito (es un encoder de ranking, no un modelo generativo).
- Funciona como componente de pipelines RAG y sistemas de búsqueda en dos fases (recuperación + reranking).

## Casos de uso

- Reranking en pipelines RAG sobre Mac: tras recuperar, por ejemplo, 20 candidatos con un modelo de embeddings, se puntúan con este reranker y se seleccionan los 3-5 más relevantes para el LLM generador. Encaja en portátiles Apple por sus 296 MB y su ejecución con MLX.
- Búsqueda semántica en aplicaciones locales: un buscador de documentos personales o de una base interna reordena los resultados por relevancia real a la consulta, mejorando el nDCG frente a ordenar solo por similitud de embeddings.
- Asistentes de soporte con base de conocimiento en inglés o chino: se usa como segunda fase de recuperación para descartar pasajes recuperados que no responden a la pregunta del usuario.
- Evaluación offline de sistemas de recuperación: el reranker actúa como referencia para medir nDCG@10 sobre conjuntos en inglés (la model card reporta 88,1 en XQuAD en y 85,7 en SciFact).
- Prototipado rápido en investigación: al no requerir GPU NVIDIA ni despliegue pesado, facilita experimentar con técnicas de reranking en entornos de desarrollo macOS.
- Filtrado de candidatos en sistemas de búsqueda de documentación técnica bilingüe inglés-chino, donde el modelo base xlm-roberta cubre ambos idiomas de forma nativa.

## Benchmarks y rendimiento

La model card reporta métricas de nDCG@10 en dos conjuntos de 200 consultas en inglés, cada una con 20 candidatos recuperados por `Vietnamese_Embedding_v2` (siempre con el pasaje correcto incluido; los textos se truncan a 512 tokens). Son métricas internas no comparables con tablas de ranking públicas.

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlación de puntuaciones con el original |
|---|---|---|---|---|
| BAAI/bge-reranker-base (original) | 1,11 GB | 87,9 | 85,8 | – |
| Tiendat88/bge-reranker-base-mlx-8bit | 296 MB | 88,1 | 85,7 | 0,9999 |
| Tiendat88/bge-reranker-base-mlx-6bit | 227 MB | 88,1 | 85,8 | 0,9981 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. La medición se realizó únicamente en inglés.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: unos 296 MB de pesos más el overhead de activaciones; el modelo cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon reciente.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) funciona mediante MLX. No hay soporte oficial para GPUs NVIDIA o AMD en esta conversión.
- ¿Cabe en GPU consumer? Sí, de forma sobrada, en cualquier Mac con Apple Silicon, dado su tamaño inferior a 300 MB.
- Opciones de despliegue: `mlx-embeddings` (vía `pip install mlx-embeddings`) es la única ruta documentada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no reporta mediciones de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Contexto/entrada | Idoneidad en Apple Silicon | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| BAAI/bge-reranker-base (original) | 1,11 GB | safetensors (PyTorch) | 512 tokens | Requiere PyTorch; no nativo MLX | en, zh | MIT |
| Tiendat88/bge-reranker-base-mlx-8bit | 296 MB | safetensors (MLX) | 512 tokens | Sí, nativo MLX | en, zh | MIT |
| Tiendat88/bge-reranker-base-mlx-6bit | 227 MB | safetensors (MLX) | 512 tokens | Sí, nativo MLX | en, zh | MIT |

La comparación directa con otros rerankers de la misma categoría (por ejemplo, `bge-reranker-large` o cross-encoders tipo MiniLM) no está disponible en la información proporcionada; la model card solo ofrece las tres variantes anteriormente listadas.

## Limitaciones y advertencias

- Es una conversión de comunidad no afiliada a BAAI; el soporte y las actualizaciones dependen del autor de la conversión.
- Solo se ha medido calidad en inglés según la model card; el rendimiento en chino no está verificado con métricas publicadas.
- Entrada truncada a 512 tokens: documentos más largos pierden información y pueden puntuarse incorrectamente.
- Al ser un reranker y no un modelo generativo, no produce texto, no admite instrucciones complejas, no tiene tool calling ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en sentido generativo, pero puede asignar puntuaciones altas a pasajes que contienen la palabra clave sin responder realmente a la consulta.
- Restricciones de licencia: MIT, uso comercial permitido según la licencia del modelo base, sin restricciones adicionales conocidas en la información disponible.
- La dependencia de `mlx-embeddings` no incluye una clase de scoring para esta arquitectura; el cálculo de la cabeza clasificadora deben aplicar los usuarios manualmente, lo que añade carga de integración y posibles errores.
- En las métricas reportadas los candidatos provienen siempre con el pasaje correcto incluido, por lo que sus cifras no son comparables con tablas de ranking externas.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-base-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Variante de 6 bits: https://huggingface.co/Tiendat88/bge-reranker-base-mlx-6bit
- Librería MLX Embeddings: https://github.com/Blaizzy/mlx-embeddings
