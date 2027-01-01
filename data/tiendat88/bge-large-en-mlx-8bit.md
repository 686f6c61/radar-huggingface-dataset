# Tiendat88/bge-large-en-mlx-8bit

## Resumen

`Tiendat88/bge-large-en-mlx-8bit` es una cuantización de 8 bits del modelo de embeddings `BAAI/bge-large-en`, convertida al formato MLX para su ejecución en Apple Silicon (chips M de Apple). Se trata de una conversión comunitaria (no oficial de los autores originales) que reduce el tamaño de los pesos de 1,34 GB a 356 MB manteniendo, según la model card, las mismas métricas de recuperación que la versión original.

El modelo resuelve el problema de búsqueda semántica y generación aumentada por recuperación (RAG) en entornos macOS sin necesidad de GPU dedicada, aprovechando el framework MLX de Apple. La relevancia actual radica en que permite desplegar un encoder BERT de 335 millones de parámetros en memoria unificada de portátiles y equipos de escritorio con Apple Silicon, con una huella de disco de 356 MB.

Es un modelo solo de embeddings: no genera texto ni razona de forma generativa. Está orientado exclusivamente a inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 335 millones (heredados de BAAI/bge-large-en; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de truncado indicado en la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante de 6 bits del mismo autor |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura es la de `BAAI/bge-large-en`: un encoder BERT de 335 millones de parámetros. La conversión realizada por el autor comunitario aplica cuantización de 8 bits mediante MLX, reduciendo el tamaño del repositorio a 356 MB (frente a 1,34 GB de la versión original). No se han publicado detalles sobre el proceso de cuantización más allá del resultado (8 bits, librería MLX) ni sobre datos de entrenamiento adicionales; la model card remite a la documentación de `BAAI/bge-large-en` para los detalles de entrenamiento, limitaciones y citación.

Detalle técnico relevante: el modelo debe utilizar el vector del token CLS (primer token) como embedding, y no la salida `text_embeds` de la librería `mlx-embeddings`, que aplica mean-pooling y no es adecuada para esta arquitectura. El script de ejemplo de la model card normaliza el vector CLS con norma L2 y aplica el prefijo de consulta `"Represent this sentence for searching relevant passages: "`, convención habitual de la familia BGE para tareas de recuperación.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda por significado.
- Recuperación de pasajes relevantes (retrieval) mediante similitud coseno entre consulta y documentos.
- Soporte de consultas con prefijo instruccional propio de la familia BGE.
- Procesamiento en lotes con padding y truncado a 512 tokens.
- Ejecución nativa en Apple Silicon mediante MLX.
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio.
- Sin soporte multilingüe: solo inglés.

## Casos de uso

- Búsqueda semántica local en macOS: indexar documentación interna o notas y recuperar pasajes relevantes mediante similitud coseno, ejecutando el modelo en memoria unificada de un Mac sin GPU dedicada.
- RAG en aplicaciones de escritorio: generar embeddings de chunks de documentos para alimentar un pipeline de recuperación previo a un LLM generativo, con 356 MB de huella en disco.
- Duplicados y clustering de documentos: calcular embeddings de un corpus y agrupar textos por similitud para deduplicación o clasificación no supervisada.
- Motor de búsqueda para bases de conocimiento pequeñas o medianas: el ejemplo de la model card muestra recuperación sobre corpus de cientos o miles de documentos con truncado a 512 tokens.
- Filtrado de FAQs o soporte técnico en inglés: emparejar preguntas de usuarios con respuestas candidatas precalculadas mediante similitud vectorial.
- Prototipado de sistemas de recomendación de contenido textual: representar artículos o publicaciones como vectores y ordenar por afinidad semántica.
- Evaluación offline de pipelines de retrieval: al conservar las métricas del original (nDCG@10 idéntico en XQuAD en y SciFact según la model card), sirve para validar prototipos en local antes de desplegar la versión completa.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BAAI/bge-large-en (original) | 1,34 GB | 96,9 | 80,3 | – |
| Tiendat88/bge-large-en-mlx-8bit | 356 MB | 96,9 | 80,3 | 1,0000 |
| Tiendat88/bge-large-en-mlx-6bit | 273 MB | 96,9 | 80,5 | 0,9994 |

Notas de la model card sobre la metodología: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpus muestreados producen puntuaciones más altas que el corpus completo, por lo que estos resultados no son comparables con los leaderboards. Textos truncados a 512 tokens y evaluación únicamente en inglés.

## Requisitos de hardware

- VRAM/memoria: 356 MB de pesos en disco; la memoria en ejecución depende del lote y de la longitud de las secuencias, pero el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (con o sin variantes Pro, Max o Ultra). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; requiere la librería MLX, por lo que no se ejecuta en Windows o Linux salvo mediante la implementación de MLX para esas plataformas, si estuviera disponible.
- Opciones de despliegue: `mlx-embeddings` (librería indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamaño en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Tiendat88/bge-large-en-mlx-8bit | 335 M | 512 tokens | 356 MB | MIT | safetensors MLX 8 bits |
| BAAI/bge-large-en | 335 M | 512 tokens | 1,34 GB | MIT | safetensors |
| Tiendat88/bge-large-en-mlx-6bit | 335 M | 512 tokens | 273 MB | MIT | safetensors MLX 6 bits |

La comparativa directa es con el modelo original y con la variante de 6 bits del mismo autor. En las dos mediciones publicadas (XQuAD en y SciFact) las tres versiones obtienen resultados equivalentes; la variante de 8 bits conserva una similitud coseno de 1,0000 con el original. No hay datos comparativos publicados frente a otros modelos de embeddings como sentence-transformers, E5 o GTE en la información disponible.

## Limitaciones y advertencias

- Conversión comunitaria: no está afiliada ni validada por los autores originales de BAAI; la model card lo indica explícitamente.
- Solo inglés: la evaluación y el entrenamiento están orientados a inglés; no hay resultados en otros idiomas.
- Límite de 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación de pasajes extensos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir recuperaciones incorrectas o falsos positivos en corpus grandes o ambiguos.
- Sesgos: no se documentan sesgos específicos en la información disponible; deben consultarse en la ficha de BAAI/bge-large-en, ya que la model card remite allí.
- Evaluación limitada: las cifras de benchmark proceden de corpus muestreados y no son comparables con leaderboards.
- Uso comercial: la licencia MIT permite uso comercial, pero la responsabilidad sobre el modelo base y sus condiciones originales recae en la ficha de BAAI/bge-large-en.
- Integración: no usar `text_embeds` de la librería; debe extraerse el vector CLS, algo que puede causar errores si se integra sin revisar la documentación de la model card.
- Dependencia de ecosistema: requiere MLX y Apple Silicon, lo que limita su portabilidad a entornos Linux o Windows con CUDA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/bge-large-en-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-large-en
- Variante de 6 bits: https://huggingface.co/Tiendat88/bge-large-en-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
