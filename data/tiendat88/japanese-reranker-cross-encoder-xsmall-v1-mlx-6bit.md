# Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-6bit

## Resumen

Este repositorio contiene una cuantización de 6 bits en formato MLX del modelo `hotchpotch/japanese-reranker-cross-encoder-xsmall-v1`, un reranker cross-encoder entrenado para reordenar resultados de búsqueda en japonés según la relevancia respecto a la consulta. La conversión la ha realizado el usuario de la comunidad Tiendat88 y no está afiliada a los autores originales. El modelo está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`.

La arquitectura es XLM-RoBERTa, un transformer encoder con una cabeza de clasificación de dos capas (dense + tanh + out_proj) que produce una puntuación de relevancia para cada par (consulta, documento). El original pesa 428 MB y esta versión cuantizada a 6 bits ocupa 87 MB en disco, lo que la hace apta para dispositivos con memoria unificada limitada.

Su relevancia actual radica en que permite desplegar un reranker para japonés en hardware de consumo y portátil con chip Apple, sin necesidad de GPU dedicada, manteniendo una correlación de puntuaciones con la versión original de 0.9995 y un rendimiento prácticamente idéntico en los conjuntos evaluados por el autor de la conversión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con cabeza de clasificación (dense + tanh + out_proj) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación indicada en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits (formato MLX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); archivo `classifier.safetensors` separado para la cabeza de puntuación |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa, un encoder transformer multilingüe de la familia RoBERTa, empleado aquí como cross-encoder: recibe la concodenação de consulta y documento en una sola secuencia y produce una representación del token de clasificación que pasa por una cabeza de puntuación de dos capas, con activación tanh intermedia, implementada en `classifier.safetensors`. El modelo base pertenece a `hotchpotch` y se ha cuantizado a 6 bits con MLX; el repositorio incluye explícitamente el aviso de que la cuantización es obra de la comunidad y no de los autores originales.

No se proporcionan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el texto se trunca a 512 tokens y que las puntuaciones devueltas son logits en bruto, sin normalizar al intervalo 0–1. La única innovación técnica destacada en esta versión es la cuantización a 6 bits para ejecución en Apple Silicon con `mlx-embeddings`, junto con el almacenamiento separado de la cabeza de puntuación porque la librería no incluye una clase de scoring para esta arquitectura.

## Capacidades

- Reordenación de resultados de búsqueda en japonés: puntúa pares (consulta, documento) con un escalar donde mayor valor indica mayor relevancia.
- Búsqueda semántica en dos fases (recuperación + reranking): diseñado para reordenar candidatos devueltos por un buscador o modelo de embeddings.
- Ejecución en Apple Silicon mediante `mlx-embeddings`, sin GPU dedicada.
- Procesamiento de texto japonés con ventana de 512 tokens; documentos más largos requieren truncado o fragmentación previa.
- Puntuación con logits en bruto (no calibrados a 0–1) que deben postprocesarse según el caso de uso.
- No dispone de soporte de tool calling, agentes, multi-turno ni capacidades multimodales: es exclusivamente un modelo de ranking textual.
- No se documentan capacidades multilingües fuera del japonés.

## Casos de uso

- Búsqueda interna en japonés: reordenar los 20–50 candidatos devueltos por un modelo de embeddings o un índice BM25 antes de mostrar resultados al usuario; el modelo está optimizado precisamente para esta tarea de reranking sobre japonés.
- Atención al cliente en japonés: clasificar y ordenar fragmentos de base de conocimiento para consultas de usuarios en conversaciones multi-turno, eligiendo la respuesta más relevante entre múltiples pasajes candidatos.
- Búsqueda documental en macOS o apps de escritorio: integrar el modelo en aplicaciones nativas de Apple que ejecuten inferencia local con MLX, aprovechando los 87 MB de tamaño para distribución embebida.
- Sistemas RAG en japonés: enriquecer la fase de recuperación de un pipeline RAG ordenando los pasajes recuperados antes de pasarlos al modelo generador, reduciendo ruido en el contexto.
- Filtrado de resultados en catálogos o bibliotecas de contenido japonés: puntuar documentos frente a una consulta y descartar por debajo de un umbral de logit ajustado por el desarrollador.
- Búsqueda en dispositivos sin conexión: despliegue en portátiles Apple Silicon con memoria unificada para escenarios de privacidad donde los datos no pueden salir del dispositivo.
- Evaluación offline de motores de búsqueda: usar el reranker como referencia para comparar recall o precisión de distintos índices sobre conjuntos de consultas japonesas.

## Benchmarks y rendimiento

El autor de la conversión publica una tabla propia medida sobre dos conjuntos de 200 consultas, cada una con 20 pasajes recuperados por el modelo `Vietnamese_Embedding_v2` (siempre con el pasaje correcto incluido); los resultados no son comparables con leaderboards oficiales.

| Modelo | Tamano | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlación de puntuaciones con el original |
|---|---|---|---|---|
| Original (hotchpotch) | 428 MB | 71.0 | 83.9 | – |
| MLX 8-bit | 114 MB | 71.2 | 83.9 | 1.0000 |
| MLX 6-bit (este modelo) | 87 MB | 71.2 | 84.2 | 0.9995 |

Notas: textos truncados a 512 tokens; solo se mide japonés; las puntuaciones son logits en bruto no normalizados a 0–1.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 87 MB en disco; al cargarse en memoria, la inferencia cabe holgadamente en cualquier Apple Silicon (M1 o superior) con memoria unificada de 8 GB o más.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4, incluida la familia Pro/Max/Ultra); no está diseñado para NVIDIA. El uso de MLX implica backend Metal.
- Consumer GPU: no aplica GPU discreta; apto para Mac y, previsiblemente, para dispositivos Apple con Metal.
- Opciones de despliegue: MLX con `mlx-embeddings` (flujo documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni de pares por segundo.
- Instalación: `pip install mlx-embeddings`, más `huggingface_hub` y `transformers` para el tokenizador.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | nDCG@10 (JaQuAD / JaGovFaqs) | Licencia | Formato |
|---|---|---|---|---|---|
| Original `hotchpotch/japanese-reranker-cross-encoder-xsmall-v1` | 428 MB | 512 tokens | 71.0 / 83.9 | MIT | safetensors (PyTorch) |
| MLX 8-bit (Tiendat88) | 114 MB | 512 tokens | 71.2 / 83.9 | MIT | MLX safetensors |
| **Este modelo (MLX 6-bit)** | 87 MB | 512 tokens | 71.2 / 84.2 | MIT | MLX safetensors |

Comparativa limitada a las variantes publicadas por el mismo autor; no se dispone de datos de otros rerankers japoneses en la información proporcionada.

## Limitaciones y advertencias

- Solo japonés: no está evaluado ni documentado para otros idiomas; usar en castellano o inglés puede producir puntuaciones poco fiables.
- Ventana de 512 tokens: documentos largos se truncan, lo que puede descartar información relevante si el contenido está al final.
- Puntuaciones sin calibrar: los logits en bruto no tienen un umbral estándar ni interpretación probabilística; el desarrollador debe ajustar umbrales en sus propios datos.
- Conversión comunitaria: no está afiliada a los autores originales ni validada por ellos; para producción conviene verificar coherencia de puntuaciones con la versión original.
- Cabeza de puntuación fuera de la librería: `mlx-embeddings` no incluye una clase de scoring para esta arquitectura, por lo que el código de la model card aplica manualmente `classifier.safetensors`; el flujo de integración no es estándar y requiere mantenimiento.
- Sin soporte de cuantizaciones alternativas documentadas (no hay versión GGUF ni ONNX publicada en la información disponible).
- Riesgo de alucinación: como reranker no genera texto, pero un ranking erróneo puede amplificar respuestas incorrectas downstream en pipelines RAG.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones y la citación del modelo original enlazado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-6bit)
- [Modelo original hotchpotch/japanese-reranker-cross-encoder-xsmall-v1](https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-xsmall-v1)
- [Variante MLX 8-bit (Tiendat88)](https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-8bit)
- [Repositorio mlx-embeddings](https://github.com/Blaizzy/mlx-embeddings)
