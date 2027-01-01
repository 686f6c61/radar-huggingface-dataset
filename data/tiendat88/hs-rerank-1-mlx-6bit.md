# Tiendat88/hs-rerank-1-mlx-6bit

## Resumen

hs-rerank-1-mlx-6bit es una cuantizacion en 6 bits del modelo de reranking hindsight-ai/hs-rerank-1, realizada por la comunidad (usuario Tiendat88) para su ejecucion en Apple Silicon mediante la libreria MLX. Su funcion es reordenar documentos candidatos recuperados por un motor de busqueda segun su relevancia respecto a una consulta, una pieza critica en los pipelines de generation-augmented retrieval (RAG) y busqueda semantica en dos etapas.

El modelo base emplea una arquitectura ModernBERT orientada a text-ranking, con una cabeza de clasificacion separada en `classifier.safetensors` que gestiona la puntuacion. La cuantizacion a 6 bits reduce el repositorio a aproximadamente 100 MB frente a los 228 MB de la version original, manteniendo una correlacion de puntuaciones de 0,9998 con el modelo de referencia.

Su relevancia actual radica en que permite ejecutar un reranker moderno en hardware consumer de Apple sin dependencias de CUDA, con una perdida de calidad practicamente nula. La licencia MIT del modelo base se mantiene. No esta afiliado a los autores originales; se trata de una conversion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con cabeza de clasificacion |
| Parametros totales | No disponible (recuento del modelo base sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun la model card; truncacion a `max_length=512`) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

Tamano del repositorio: 0,1 GB (aproximadamente 100 MB). Libreria: mlx. Pipeline: text-ranking.

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia ModernBERT configurado como reranker de texto, con una cabeza de puntuacion compuesta por una capa densa con activacion GELU aproximada, normalizacion de capa y un clasificador lineal que produce un logit por par (consulta, documento). La model card indica que la libreria `mlx-embeddings` ya ha fusionado la cabeza densa en el grafo del encoder, pero conserva la cabeza de puntuacion separada en `classifier.safetensors` para aplicar la activacion original y devolver los logits brutos.

La conversion a 6 bits ha sido realizada por la comunidad y no proporciona detalles sobre el dataset de calibracion de la cuantizacion. Los datos de entrenamiento del modelo original (numero de tokens, composicion, si se uso RLHF o DPO, etc.) no se detallan en la informacion disponible y la model card remite a la del modelo base hindsight-ai/hs-rerank-1. No se reporta ninguna innovacion tecnica adicional especifica del proceso de cuantizacion mas alla de la propia reduccion de precision a 6 bits en MLX.

## Capacidades

- Reranking de pares (consulta, documento): devuelve una puntuacion float32 por par, donde mayor valor indica mayor relevancia.
- Truncacion controlada a 512 tokens con padding a la derecha.
- Soporte de lotes (`batch scoring`) de pares consulta-documento.
- Capacidades multilingues declaradas para 8 idiomas: en, es, fr, de, pt, ja, ko y zh.
- Integracion nativa con MLX y `mlx-embeddings` para ejecucion en Apple Silicon.
- No incluye generacion de texto, tool calling ni capacidades de agente: es exclusivamente un clasificador de relevancia para ranking.

## Casos de uso

- **Reordenacion en pipelines RAG**: tras una primera recuperacion con un modelo de embeddings (por ejemplo, un bi-encoder), este reranker reordena los 20-100 candidatos con un cross-encoder evaluando cada par consulta-documento. Apropiado porque el cuantizado en 6 bits mantiene la correlacion de 0,9998 con el original, por lo que la calidad del ranking no se degrada de forma apreciable.
- **Busqueda semantica en aplicaciones macOS/iOS**: permite integrar un reranker en una app nativa de Apple mediante MLX, sin depender de CUDA. El tamano de 100 MB facilita su empaquetado en aplicaciones de escritorio.
- **Recuperacion documental multilingue en ingles y otros idiomas**: dado el soporte declarado para 8 idiomas, puede usarse en indices de documentacion tecnica o corporativa cruzada entre ingles, espanol, frances, aleman, portugues, japones, coreano y chino.
- **Protected de asistencia al cliente**: reordenar articulos de base de conocimiento antes de pasarlos a un LLM generador, reduciendo alucinaciones por contexto irrelevante y ahorrando tokens en la ventana del generador.
- **Evaluacion comparativa de cuantizaciones**: servir como referencia en estudios de degradacion por cuantizacion (comparando 8-bit, 6-bit y el original), ya que la model card publica nDCG@10 y correlacion de puntuaciones medidos en las mismas condiciones.
- **Recuperacion en corpus de ciencia y preguntas**: la model card reporta evaluaciones en XQuAD y SciFact con ranking top-20, lo que lo hace adecuado para tareas de QA extractivo y verificacion de hechos en articulos cientificos.
- **Prototipado en portatiles Apple Silicon**: permite experimentar con reranking en MacBook Air/Pro sin GPU NVIDIA, usando `snapshot_download` y `mlx_embeddings.load` directamente desde el repositorio.

## Benchmarks y rendimiento

La model card proporciona datos medidos sobre dos conjuntos de evaluacion (200 consultas cada uno, reordenando 20 fragmentos recuperados por `Vietnamese_Embedding_v2` con la respuesta correcta siempre incluida). No son comparables con leaderboards publicos.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones |
|---|---|---|---|---|
| Original | 228 MB | 99,8 | 89,3 | referencia |
| 8-bit | 128 MB | 99,8 | 89,4 | 1,0000 |
| 6-bit (este) | 100 MB | 99,8 | 89,1 | 0,9998 |

Caveats reportados: solo se midio ingles, el texto se corta a 512 tokens y los scores devueltos son logits brutos sin mapear a 0-1. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **Almacenamiento**: aproximadamente 100 MB para los pesos (repositorio de 0,1 GB).
- **VRAM/RAM unificada**: el modelo cabe con holgura en cualquier Mac con Apple Silicon; incluso 8 GB de memoria unificada son suficientes para inferencia por lotes pequenos.
- **GPU recomendadas**: se ejecuta sobre Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) a traves de MLX. No esta soportado oficialmente en GPUs CUDA (requiere MLX, que es especifico de Apple).
- **GPU consumer**: funciona en cualquier Mac moderno con chip Apple; no se ha verificado en GPUs NVIDIA consumer porque MLX no las soporta.
- **Opciones de despliegue**: MLX con `mlx-embeddings`; la model card ofrece un script de ejemplo con `snapshot_download`, `mlx_embeddings.load` y `mx.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (este es un encoder, no un modelo generativo, por lo que no aplica).
- **Latencia y throughput**: no disponible. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hs-rerank-1-mlx-6bit | 100 MB | 512 tokens | MIT | Hugging Face (este repo) | Cuantizacion comunitaria MLX |
| hs-rerank-1-mlx-8bit | 128 MB | 512 tokens | MIT | Hugging Face | Variante 8-bit, correlacion 1,0000 |
| hindsight-ai/hs-rerank-1 | 228 MB | 512 tokens | MIT | Hugging Face | Modelo original, formato safetensors |
| Rerankers ModernBERT de terceros | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa directa con alternativas fuera de la familia hs-rerank-1 no esta disponible en la informacion proporcionada. Dentro de la propia familia, la 6-bit es la version mas compacta con perdida minima frente al original.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: al ser un modelo de ranking y no generativo, no produce texto; su riesgo se limita a ordenar de forma erronea documentos relevantes. No obstante, las puntuaciones son logits brutos sin calibrar a 0-1, por lo que no deben interpretarse como probabilidades.
- **Idioma**: la evaluacion solo se midio en ingles. Aunque se declaran 8 idiomas soportados, no hay datos de rendimiento para es, fr, de, pt, ja, ko y zh.
- **Contexto limitado**: el truncado a 512 tokens implica que fragmentos largos pierden informacion al final.
- **Licencia**: MIT, identica al modelo original; permite uso comercial. Aun asi, la conversion es comunitaria y no esta respaldada por los autores originales, lo que puede afectar a soporte o mantenimiento.
- **Dependencia de plataforma**: requiere MLX, exclusivo de Apple Silicon. No se puede desplegar directamente en servidores con GPU NVIDIA sin reconvertir los pesos.
- **Datos de entrenamiento no verificados**: no se detalla el dataset de calibracion de la cuantizacion, ni el entrenamiento del modelo base en este repositorio. Cualquier uso en produccion deberia validar en el dominio objetivo.
- **Puntuaciones no comparables**: los nDCG@10 reportados (99,8 y 89,1) provienen de configuraciones de evaluacion propias y no son comparables con leaderboards publicos.
- **Repositorio reciente sin traccion**: 0 descargas y 0 likes; no hay senales de uso ni validacion por la comunidad.
- **Caveat adicional**: el codigo de ejemplo de la model card usa `nn.gelu_approx` y `layer_norm`; cambios de version de `mlx-embeddings` o de los tensores del repo pueden romper la integracion si la libreria deja de fusionar la cabeza densa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/hs-rerank-1-mlx-6bit
- Modelo base original: https://huggingface.co/hindsight-ai/hs-rerank-1
- Variante 8-bit: https://huggingface.co/Tiendat88/hs-rerank-1-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
