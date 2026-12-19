# Xylolabs/WeMM-Embedding-Omni-9B-MLX

## Resumen

WeMM-Embedding-Omni-9B-MLX es una conversión a formato MLX (Apple Silicon) del modelo de embeddings multimodal tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) de aproximadamente 9.000 millones de parámetros, cuantizado en 8 y 6 bits con cuantización afín de grupo (group_size=64), pensado para generar representaciones vectoriales de texto con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector de salida a dimensiones de 64 a 4096 sin reentrenar.

La relevancia de esta ficha radica en que es una variante específica para el stack MLX de Apple, con pesos ya cuantizados y un módulo Python propio (wemm_mlx) que gestiona la carga y la codificación. La model card advierte explícitamente de que las torres de visión y audio se han omitido en esta conversión: solo incluye los pesos de texto, por lo que para imágenes habría que usar la variante GGUF del mismo autor.

El modelo base pertenece a Tencent y está bajo licencia Apache-2.0, lo que facilita su uso comercial. El repositorio ocupa 14,9 GB y contiene dos carpetas de pesos (8bit y 6bit) con tamaños de 8,45 GB y 6,47 GB respectivamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings derivado de WeMM-Embedding-Omni-9B; detalles internos no disponibles) |
| Parámetros totales | ~9.000 millones (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit y 6-bit afín con group_size=64 (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), carpetas `8bit/` y `6bit/` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-9B en la documentación proporcionada. Por el nombre y la etiqueta `embedding`, se trata de un modelo encoder de representaciones densas con capacidad multimodal en su versión original (visión y audio), de la que esta conversión MLX conserva únicamente las torres de texto.

El aspecto técnico más destacable documentado es el uso de Matryoshka Representation Learning (MRL): el vector de embedding puede truncarse a dimensiones de 64, 256 o 4096 manteniendo alta fidelidad respecto al modelo BF16 de referencia. Según las mediciones del autor con MLX CUDA sobre NVIDIA H200, la similitud coseno frente a BF16 es de 0,99971 (8-bit) y 0,99831 (6-bit) a 4096 dimensiones, y de 0,99988 / 0,99930 a 64 dimensiones. La codificación se realiza mediante `wemm_mlx.encode`, que hace pooling del token final `` (ID 248077), recorta a la dimensión solicitada, convierte a BF16 y normaliza L2 en BF16.

## Capacidades

- Generación de embeddings de texto densos para búsqueda semántica, recuperación y clustering.
- Soporte de dimensiones variables mediante MRL (de 64 a 4096), permitiendo trade-off entre coste de almacenamiento y precisión.
- Recuperación de documentos a nivel de pasaje (evaluado con SciFact: nDCG@10 de ~0,80 y Recall@10 de 0,9277).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capacidades de visión y audio: omitidas en esta conversión MLX (solo texto).
- Tool calling / function calling: no aplica (es un modelo de embeddings, no generativo).
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Búsqueda semántica en aplicaciones Apple Silicon: desplegar el modelo con MLX en un Mac con chip M-series para indexar y consultar corpus de documentos en local, aprovechando la cuantización 6-bit (6,47 GB) para reducir el consumo de memoria unificado.
- Sistemas RAG (Retrieval-Augmented Generation): generar embeddings de chunks de documentación técnica y almacenarlos en una base vectorial; usar la dimensión 256 o 64 para reducir el espacio de almacenamiento en un 16x o 64x respecto a 4096 con pérdida mínima de calidad (coseno > 0,998).
- Recuperación científica y búsqueda de evidencia: el rendimiento medido en SciFact (nDCG@10 ≈ 0,80, Recall@10 ≈ 0,928) lo hace adecuado para motores de búsqueda de literatura biomédica o científica en pipelines de revisión asistida.
- Deduplicación y clustering de contenidos: usar los embeddings normalizados para agrupar noticias, tickets de soporte o preguntas frecuentes por similitud coseno, con umbrales ajustables según la dimensión elegida.
- Clasificación zero-shot y enrutado de consultas: calcular la similitud entre la consulta del usuario y descripciones de intenciones o categorías para dirigir peticiones a agentes o departamentos concretos.
- Filtrado y recomendación de contenidos: indexar artículos o productos y recuperar los más similares a un texto de referencia, con la ventaja de ejecutarse íntegramente en local sin enviar datos a la nube.
- Evaluación de calidad de respuestas LLM: usar el embedding como juez de similitud semántica entre respuesta generada y respuesta de referencia en pipelines de evaluación automática.

## Benchmarks y rendimiento

Resultados publicados por el autor (MLX CUDA sobre NVIDIA H200, comparados frente a BF16 en 2.170 textos y SciFact con 300 consultas):

| Carpeta | Tamaño (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| `8bit` | 8.452.801.942 | 0,99971 | 0,99980 | 0,99988 | 0,8005 | 0,9277 |
| `6bit` | 6.469.143.691 | 0,99831 | 0,99886 | 0,99930 | 0,8025 | 0,9277 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, dado que el modelo es de embeddings y no generativo. Las métricas de fidelidad frente a BF16 y la evaluación de recuperación en SciFact son las únicas disponibles.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~8,5 GB para la carpeta `8bit` y ~6,5 GB para `6bit` (tamaño de los pesos en disco, más overhead de activaciones y tokenizador).
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (chips M1/M2/M3/M4 en configuraciones con 16 GB o más de memoria unificada). El autor reporta mediciones también con MLX CUDA sobre NVIDIA H200, por lo que existe soporte CUDA en el stack MLX.
- Cabe en GPU consumer: sí, en Mac con 16 GB o más de memoria unificada usando la variante 6-bit; en GPUs NVIDIA consumer las cifras exactas no están documentadas.
- Opciones de despliegue: MLX (`mlx`, `mlx-lm`, `tokenizers`) mediante el módulo `wemm_mlx` incluido en el repositorio. Para imágenes, el autor remite a la variante GGUF (Xylolabs/WeMM-Embedding-Omni-9B-GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones MRL | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX (este) | ~9B | No disponible | 64–4096 | Apache-2.0 | MLX (8/6-bit) |
| tencent/WeMM-Embedding-Omni-9B (base) | ~9B | No disponible | 64–4096 | Apache-2.0 | Safetensors (BF16) |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | ~9B | No disponible | 64–4096 | Apache-2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base, ya que en la información proporcionada no se enumeran alternativas de otros autores. La diferencia principal entre ellas es el formato de pesos y el soporte multimodal: la versión MLX solo incluye texto, mientras que la GGUF del mismo autor está pensada para imágenes.

## Limitaciones y advertencias

- Esta conversión omite las torres de visión y audio: no puede procesar imágenes ni audio, solo texto. Para casos multimodales hay que usar la variante GGUF o el modelo base.
- La cuantización 6-bit introduce una pérdida de fidelidad ligeramente mayor frente a BF16 (coseno 0,99831 a 4096 dimensiones frente a 0,99971 del 8-bit), aunque en SciFact el rendimiento es prácticamente idéntico.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto máxima; estos datos deben verificarse en la model card del modelo base tencent/WeMM-Embedding-Omni-9B antes de usarlo en producción.
- Riesgo de alucinación no aplica en sentido estricto (es un modelo de embeddings), pero sí existe riesgo de recuperaciones irrelevantes si los umbrales de similitud no se calibran por dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- El código de uso depende de `mlx`, `mlx-lm` y `tokenizers`; no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama para esta variante MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante GGUF del mismo autor: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Detalles de benchmarks: BENCHMARKS.md (referenciado en el repositorio)
- Repositorio del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
