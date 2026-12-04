# roman220220/bge-m3-GGUF

## Resumen

bge-m3-GGUF es una conversión a formato GGUF del modelo de embeddings multilingüe BAAI/bge-m3, publicada por el usuario roman220220 (vinculado al proyecto IPSupport/LLMTray). El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un codificador XLM-RoBERTa de 568 millones de parámetros que genera vectores densos de 1024 dimensiones con una ventana de contexto de 8192 tokens y cobertura de más de 100 idiomas. Esta conversión permite ejecutar el modelo en llama.cpp y en cualquier aplicación que sirva embeddings a través de `llama-server`, sin necesidad de PyTorch.

La relevancia de esta ficha radica en que ofrece builds cuantizados medidos rigurosamente contra el modelo original en fp32, con métricas de similitud coseno y solapamiento de recuperación sobre 12.039 textos. El autor documenta que Q8_0 es prácticamente indistinguible del original (coseno medio de 0,99958 en frases y 0,9983 en textos largos) con la mitad del tamaño de F16, mientras que Q4_K_M degrada notablemente los vectores de entradas largas.

El modelo está pensado exclusivamente para embeddings densos: las cabezas sparse (léxica) y multi-vector (ColBERT) del BGE-M3 original no están incluidas en estos archivos. La licencia es MIT y el repositorio ocupa 3,2 GB en total, con builds individuales que van desde 438 MB (Q4_K_M) hasta 1158 MB (F16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), pooling CLS con normalización L2 |
| Parametros totales | 566.703.104 (568 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | más de 100 idiomas (según el modelo base BAAI/bge-m3) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el original en safetensors/PyTorch |
| Dimension de embedding | 1024 |
| Revision del modelo base | 5617a9f (BAAI/bge-m3) |
| Version de llama.cpp usada | b12751 |

## Arquitectura y entrenamiento

El modelo subyacente es BAAI/bge-m3, un encoder XLM-RoBERTa de 568 millones de parámetros entrenado por BAAI para generar embeddings multilingües de propósito general. El modelo original soporta tres tipos de salida: embeddings densos, sparse (léxicos) y multi-vector (estilo ColBERT); esta conversión GGUF incluye únicamente la salida densa, correspondiente al token CLS normalizado en L2, cuyo pooling se lee directamente desde el archivo GGUF.

Esta publicación no entrena el modelo: es una conversión y cuantización realizada con llama.cpp b12751, con cada build evaluado contra el original en PyTorch (fp32). El pipeline, los scripts y las mediciones completas están en el repositorio `rromenskyi/quant-ternary`, carpeta `bge-m3-quant/`. La evaluación se hizo sirviendo cada build mediante `llama-server --embedding` (endpoint `/v1/embeddings`) sobre 12.039 textos: pares de traducción de Tatoeba para ruso, ucraniano, chino, japonés y alemán contra inglés, 1.000 funciones de la librería estándar de Python y 39 módulos completos de 5–6,5k tokens. No se dispone de información sobre el dataset de entrenamiento original en la información proporcionada.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para búsqueda semántica y similitud de frases.
- Recuperación multilingüe: cobertura de más de 100 idiomas, con evaluación específica en ruso, ucraniano, chino, japonés y alemán contra inglés.
- Recuperación de código: capacidad medida para que un docstring localice su función entre 1.000 candidatas.
- Procesamiento de textos largos: ventana de 8192 tokens, adecuada para documentos completos y módulos de código extensos.
- Compatibilidad con el endpoint OpenAI `/v1/embeddings` a través de `llama-server`.
- Sin prefijos de consulta ni de documento: BGE-M3 no los requiere.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de extracción de características.
- No incluye salidas sparse ni multi-vector (ColBERT).

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos y recuperar fragmentos relevantes mediante similitud coseno, aprovechando la ventana de 8192 tokens para indexar secciones completas sin trocear en exceso.
- Recuperación aumentada (RAG) local: servir embeddings desde `llama-server` en una máquina sin GPU dedicada, con el build Q8_0 (635 MB), manteniendo los datos en local sin llamadas a APIs externas.
- Búsqueda de código en repositorios: usar la recuperación de código medida por el autor (docstring a cuerpo de función) para construir un buscador de funciones de la librería estándar o de un codebase propio.
- Sistemas multilingües de atención al cliente: emparejar consultas de usuarios en distintos idiomas con artículos de ayuda en inglés, gracias a la recuperación de traducción evaluada (95,87 % top-1 con Q8_0).
- Deduplicación y agrupación de documentos: calcular embeddings de grandes colecciones de textos y agrupar por similitud para eliminar duplicados o clasificar contenido.
- Memoria de agentes y asistentes: indexar el historial de conversaciones o notas de proyecto y recuperar contexto relevante, como hace LLMTray con archivos de proyecto y memoria.
- Filtrado de textos largos: comparar módulos o documentos de 5–6,5k tokens mediante un único vector, siempre que se use Q8_0 o superior para preservar la fidelidad en entradas largas.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al modelo original en PyTorch (fp32) sobre 12.039 textos. La tabla siguiente resume los datos disponibles:

| Build | Tamano | Coseno medio/min (frases) | Coseno medio/min (codigo) | Coseno medio/min (textos largos) | Recuperacion traduccion | Recuperacion codigo | Solapamiento top-10 |
|---|---|---|---|---|---|---|---|
| original (fp32) | 2,27 GB | — | — | — | 95,83 % | 49,7 % | — |
| F16 | 1158 MB | 0,99999 / 0,9999 | 0,99999 / 0,9996 | 0,99994 / 0,9995 | 95,83 % | 49,7 % | 99,6 % |
| Q8_0 | 635 MB | 0,99958 / 0,998 | 0,99931 / 0,998 | 0,9983 / 0,997 | 95,87 % | 49,6 % | 97,1 % |
| Q6_K | 499 MB | 0,9966 / 0,984 | 0,9948 / 0,987 | 0,9903 / 0,987 | 95,79 % | 50,0 % | 92,7 % |
| Q5_K_M | 468 MB | 0,9939 / 0,974 | 0,9893 / 0,981 | 0,9794 / 0,974 | 95,79 % | 49,6 % | 90,0 % |
| Q4_K_M | 438 MB | 0,9828 / 0,928 | 0,9721 / 0,950 | 0,9461 / 0,934 | 95,88 % | 48,9 % | 84,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de embeddings y no de generación. El autor indica además que su Q8_0 comparte tensores con `ggml-org/bge-m3-Q8_0-GGUF` (coseno ≥ 0,9999999 entre vectores), por lo que un índice construido con cualquiera de los dos funciona con el otro.

## Requisitos de hardware

- VRAM estimada: entre 438 MB (Q4_K_M) y 1158 MB (F16) solo para los pesos; añadir memoria para el contexto de hasta 8192 tokens, que puede elevar el consumo a varios GB según el lote.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso iGPU con suficiente memoria compartida. También funciona en CPU.
- GPU recomendadas para producción con alto throughput: A100, H100 o L4 para servir lotes grandes de embeddings.
- Despliegue mediante `llama-server -m bge-m3-q8_0.gguf --embedding --port 8080 -c 8192 -b 8192 -ub 8192`, con `-ub` igual o mayor que la entrada más larga en tokens (el servidor rechaza entradas más largas en lugar de truncarlas).
- Alternativas de despliegue: llama.cpp directamente, Ollama u otras herramientas compatibles con GGUF; en macOS el autor recomienda los builds MLX (8-bit, fp16, 6-bit).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| roman220220/bge-m3-GGUF (esta ficha) | 568 M | 8192 | 1024 | MIT | GGUF | Solo embeddings densos; cuantizaciones medidas contra el original |
| BAAI/bge-m3 (original) | 568 M | 8192 | 1024 | MIT | safetensors | Incluye salidas dense, sparse y multi-vector; requiere PyTorch |
| ggml-org/bge-m3-Q8_0-GGUF | 568 M | 8192 | 1024 | MIT | GGUF | Mismos tensores que el Q8_0 de esta ficha; difiere en un flag de metadatos del tokenizer |
| roman220220/bge-m3-mlx-8bit | 568 M | 8192 | 1024 | MIT | MLX | Build para Apple Silicon, 610 MB; más cercano al original que Q8_0 según el autor |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings (por ejemplo, e5 o gte) en la información proporcionada.

## Limitaciones y advertencias

- Solo embeddings densos: las salidas sparse y multi-vector del BGE-M3 original no están incluidas; si se necesitan, hay que usar el modelo en PyTorch.
- La cuantización afecta especialmente a las entradas largas: con Q4_K_M un texto de 5–6k tokens queda en coseno 0,95 frente al original y cambia una sexta parte del top-10. El autor recomienda Q8_0 o superior para indexar documentos largos.
- Q5_K_M y Q4_K_M mantienen la precisión en los tests de recuperación pero reordenan resultados; están pensados para presupuestos de memoria muy ajustados.
- `llama-server` rechaza entradas de más de 8192 tokens en lugar de truncarlas; hay que gestionar ese caso en la aplicación.
- Hay que eliminar espacios en blanco finales antes de generar embeddings: el tokenizer de BAAI convierte un salto de línea final en un token extra antes de `</s>`, lo que produce vectores ligeramente distintos entre implementaciones.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la recuperación puede devolver resultados poco relevantes si el corpus o la cuantización son inadecuados.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base, pueden persistir sesgos de género, culturales o lingüísticos del corpus de entrenamiento original.
- Licencia MIT: permite uso comercial, pero el autor distribuye la conversión "tal cual", sin garantías, y no entrenó el modelo original.
- El repositorio no declara la lista de idiomas en sus metadatos (aparece como "no disponible"); la cobertura de más de 100 idiomas proviene del modelo base.
- Fecha de creación del repositorio: 26 de noviembre de 2026, según los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/bge-m3-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Build MLX 8-bit: https://huggingface.co/roman220220/bge-m3-mlx-8bit
- Build MLX fp16: https://huggingface.co/roman220220/bge-m3-mlx-fp16
- Build MLX 6-bit: https://huggingface.co/roman220220/bge-m3-mlx-6bit
- Build GGUF de ggml-org: https://huggingface.co/ggml-org/bge-m3-Q8_0-GGUF
- Pipeline y mediciones: https://github.com/rromenskyi/quant-ternary
- LLMTray (IPSupport): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Dataset Tatoeba usado en la evaluación: https://huggingface.co/datasets/mteb/tatoeba-bitext-mining
