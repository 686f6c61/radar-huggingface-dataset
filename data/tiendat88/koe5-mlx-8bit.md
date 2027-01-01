# Tiendat88/KoE5-mlx-8bit

## Resumen

KoE5-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings nlpai-lab/KoE5, realizada por el usuario Tiendat88 dentro de la comunidad de Hugging Face. Se trata de un modelo de similitud semantica de frases (pipeline sentence-similarity) basado en arquitectura xlm-roberta, orientado a busqueda semantica de texto en coreano e ingles sobre hardware Apple Silicon (chips M de Apple). El repositorio ocupa 595 MB (0,6 GB), frente a los 2,24 GB del modelo original.

El modelo original KoE5 esta especializado en tareas de recuperacion y similitud semantica para coreano, y esta version cuantizada mantiene prestaciones practicamente identicas al original en los benchmarks publicados por el autor de la conversion, con una similitud coseno media de 0,9995 respecto a los embeddings del modelo sin cuantizar. La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings competitivo en coreano en portatiles y equipos de escritorio con chip Apple, sin GPU dedicada y con una huella de memoria reducida.

Es importante senalar que esta conversion es obra de la comunidad, no del autor original, y que el recuento de parametros del repositorio no ha sido verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los ejemplos y evaluaciones usan truncado a 512 tokens |
| Tipos de cuantizacion | 8 bits en formato MLX (existen variantes comunitarias de 6 bits del mismo autor) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 8 bits, mediante la libreria MLX de Apple, del modelo nlpai-lab/KoE5, que a su vez se basa en XLM-RoBERTa (un transformer encoder multilingue de tipo masked language model adaptado a generacion de embeddings de frases). El pipeline es sentence-similarity: el modelo produce vectores de representacion de frases que se comparan mediante similitud coseno. La pool de tokens utilizada en esta conversion es mean pooling (promedio de los estados ocultos ponderados por la mascara de atencion), seguida de normalizacion L2.

No se dispone de informacion detallada sobre el entrenamiento del modelo original en la informacion proporcionada. El autor original documenta los detalles de entrenamiento, limitaciones y citacion en la ficha de nlpai-lab/KoE5. La cuantizacion a 8 bits reduce el tamano del repositorio de 2,24 GB a 595 MB, manteniendo una similitud coseno de 0,9995 respecto a los embeddings del modelo original. El autor de la conversion tambien publica una variante de 6 bits (455 MB, similitud coseno 0,9930).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion (sentence-similarity).
- Busqueda semantica de documentos en coreano e ingles (evaluado especificamente en coreano segun la model card).
- Comparacion de consultas y documentos mediante producto escalar de embeddings normalizados.
- Uso de prefijos de instruccion tipo "query:" y "passage:" en los textos de entrada, segun los ejemplos de la model card.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX y el paquete mlx-embeddings.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio).

## Casos de uso

- Busqueda semantica en aplicaciones en coreano: el modelo permite indexar documentos y recuperar pasajes relevantes mediante similitud coseno de embeddings, con resultados cercanos al modelo original (86,5 nDCG@10 en Ko-StrategyQA) y un 75 % menos de almacenamiento.
- Busqueda semantica en ingles: el modelo soporta ingles segun sus etiquetas e idiomas declarados, por lo que puede usarse para recuperacion bilingue ko-en.
- Aplicaciones de escritorio en Mac: al ejecutarse con mlx-embeddings sobre Apple Silicon, puede integrarse en aplicaciones nativas de macOS para busqueda en notas, correos o documentos locales sin depender de la nube.
- Sistemas RAG (retrieval-augmented generation) con corpus coreano: los embeddings pueden alimentar una base vectorial para recuperar contexto relevante antes de pasar la consulta a un LLM generativo.
- Deteccion de duplicados y agrupacion de documentos: los embeddings normalizados permiten calcular similitud entre textos y agrupar contenido semanticamente cercano.
- Clasificacion y enrutamiento de consultas: el modelo puede servir para comparar una consulta con ejemplos prototipo de distintas categorias y asignar la categoria mas cercana por similitud coseno.
- Sistemas de recomendacion de contenido textual: ranking de articulos o respuestas mediante similitud entre la consulta o el perfil del usuario y los documentos candidatos.

## Benchmarks y rendimiento

La model card del autor de la conversion publica una comparativa contra el modelo original. Los datos son del autor de la conversion y no han sido verificados de forma independiente.

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| KoE5 original | 2,24 GB | 86,5 | 35,0 | - |
| KoE5-mlx-8bit (este modelo) | 595 MB | 86,5 | 35,4 | 0,9995 |
| KoE5-mlx-6bit | 455 MB | 86,2 | 34,4 | 0,9930 |

Notas del autor sobre la evaluacion: Ko-StrategyQA usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 9.251; XPQA ko usa 400 consultas sobre 889 documentos. Los corpus estan muestreados, por lo que las puntuaciones son superiores a las que se obtendrian sobre el corpus completo y no son comparables con tablas de ranking publicas. Los textos se truncaron a 512 tokens y solo se evaluo coreano. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El peso del repositorio es de 595 MB en 8 bits.
- GPU recomendadas: hardware Apple Silicon (chips M de Apple), ya que el formato es MLX y la libreria requerida es mlx-embeddings. No se especifican modelos concretos.
- Compatibilidad con GPU consumer: si, en equipos Mac con chip Apple; no se indica soporte para GPU NVIDIA/AMD.
- Opciones de despliegue: MLX con el paquete mlx-embeddings (pip install mlx-embeddings). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Benchmarks (ko) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KoE5 original (nlpai-lab/KoE5) | Embeddings, xlm-roberta | 2,24 GB | no disponible | Ko-StrategyQA 86,5 nDCG@10; XPQA ko 35,0 | MIT | Hugging Face |
| KoE5-mlx-8bit (este modelo) | Embeddings, xlm-roberta cuantizado 8 bits | 595 MB (repo) | no disponible (evaluado a 512 tokens) | Ko-StrategyQA 86,5; XPQA ko 35,4 | MIT | Hugging Face |
| KoE5-mlx-6bit | Embeddings, cuantizado 6 bits | 455 MB | no disponible | Ko-StrategyQA 86,2; XPQA ko 34,4 | MIT | Hugging Face |

No se dispone de datos de otros modelos de embeddings en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Conversion comunitaria: no esta afiliada a los autores originales de KoE5; la calidad de la cuantizacion es responsabilidad del autor de la conversion.
- La evaluacion publicada solo cubre coreano; el rendimiento en ingles no esta medido en la model card.
- Los resultados de los benchmarks usan corpus muestreados, por lo que son superiores a los de las tablas de ranking publicas y no son comparables con ellas.
- Textos truncados a 512 tokens en la evaluacion: no se especifica si el modelo soporta contextos mas largos.
- Riesgo de alucinacion y sesgos: no se dispone de informacion especifica en la informacion proporcionada; la model card remite a la ficha del modelo original para limitaciones.
- La licencia MIT permite uso comercial y modificacion, con la obligacion de obtener una copia de la licencia y los avisos de copyright.
- El recuento de parametros del repositorio no ha sido verificado; no se deben inferir tamano de pesos ni requisitos de VRAM a partir de el.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es desplegable en otras plataformas sin reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/KoE5-mlx-8bit
- Modelo base: https://huggingface.co/nlpai-lab/KoE5
- Variante de 6 bits: https://huggingface.co/Tiendat88/KoE5-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
