# YamabukiAlice/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de 0,6 mil millones de parámetros especializado en recuperación (retrieval) y reranking de código, diseñado para búsqueda a nivel de repositorio, pipelines de Code RAG y despliegue local en dispositivos. Lo desarrolla el usuario YamabukiAlice y se distribuye como un checkpoint unificado que incluye pesos en PyTorch (safetensors) y una versión cuantizada a 8 bits para Apple Silicon mediante MLX. Deriva de `papr-ai/papr-embed-code-1-0.6b`, que a su vez se construye sobre la arquitectura Qwen3-Embedding-0.6B.

El modelo resuelve un problema concreto: encontrar fragmentos de código relevantes dentro de repositorios grandes a partir de consultas en lenguaje natural, y reordenar los resultados de una primera fase de búsqueda densa. Frente a los embeddings genéricos de texto, Canto incorpora sesgo hacia estructura de código (rutas de fichero, símbolos, tests), lo que se traduce en mejoras medibles de nDCG@10 en el benchmark Semble 0.9.0.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache 2.0 permite uso comercial sin restricciones; por otro, la inclusión de pesos MLX 8-bit con una latencia de ~18,8 ms p50 por consulta en un Apple M4 lo convierte en una opción viable para asistentes de código que corren íntegramente en local, sin depender de API externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Qwen3-Embedding-0.6B |
| Parametros totales | 633.159.169 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | 8-bit (MLX); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, ~1,30 GB) y safetensors MLX 8-bit (~708 MB) |
| Dimension de embedding | 1.024, normalizada L2 |
| Pipeline | feature-extraction |
| Libreria | mlx (con soporte PyTorch via `modeling_canto`) |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

Canto-0.6B es un modelo de embeddings basado en la arquitectura Qwen3-Embedding-0.6B, un transformer encoder con 1.024 dimensiones de salida y ventana de contexto de 8.192 tokens. El checkpoint es un fine-tune de `papr-ai/papr-embed-code-1-0.6b`, que a su vez parte de Qwen3-Embedding-0.6B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación destacable no está en la arquitectura sino en el empaquetado y el uso: un único checkpoint sirve tanto para recuperación densa (bi-encoder) como para reranking (cross-encoder con `bi_scores` como señal auxiliar), evitando cargar dos modelos distintos. Además, el repo incluye una conversión a MLX 8-bit que mantiene una similitud coseno mínima de 0,9994 frente a la referencia fp32, lo que permite ejecutar el modelo en Apple Silicon con pérdida numérica despreciable.

## Capacidades

- Generación de embeddings de código y de consultas en lenguaje natural, con espacios separados (`encode_documents` y `encode_queries`).
- Recuperación densa (dense retrieval) sobre fragmentos de repositorio, incluyendo rutas de fichero, símbolos y tests.
- Reranking de resultados mediante la misma instancia del modelo, combinando puntuaciones bi-encoder con una fase de reordenación.
- Soporte bilingüe inglés-chino y dominio específico de código (etiqueta `code`).
- Integración en pipelines de Code RAG para alimentar contextos de LLM.
- Ejecución en PyTorch (CUDA, MPS, CPU) y en Apple Silicon vía MLX 8-bit.
- No soporta tool calling ni razonamiento multi-paso: es un modelo de embeddings, no un generador.

## Casos de uso

- Búsqueda de código en repositorios grandes: indexar todos los ficheros con `encode_documents` y consultar con `encode_queries` para devolver los fragmentos más relevantes; los 8.192 tokens de contexto permiten indexar funciones y ficheros completos sin truncar.
- Code RAG para asistentes de programación: recuperar los fragmentos pertinentes antes de pasarlos como contexto a un LLM generador, reduciendo alucinaciones y coste de tokens.
- Reranking de resultados de un buscador existente: usar `rerank` sobre los top-k de un índice BM25 o denso para mejorar la precisión final sin cambiar la infraestructura de búsqueda.
- Asistentes de código locales en Apple Silicon: desplegar la versión MLX 8-bit en un Mac con M4 para tener búsqueda semántica de código con latencia de ~18,8 ms por consulta y sin conexión a internet.
- Navegación de documentación técnica: indexar manuales y guías junto con el código para responder consultas del tipo "cómo se configuran los leases" mezclando docs y fuente.
- Detección de duplicados y similitud entre fragmentos: comparar embeddings de funciones o módulos para identificar código repetido o candidatos a refactorización.
- Filtrado previo en pipelines de CI/CD: comprobar si un cambio afecta a fragmentos relacionados recuperando código similar antes de ejecutar tests.

## Benchmarks y rendimiento

Resultados en Semble 0.9.0 (63 repositorios, 19 lenguajes, 1.251 consultas):

| Modo | nDCG@10 macro por lenguaje | nDCG@10 ponderado por consulta | Arquitectura | Semantico | Simbolo |
|---|---:|---:|---:|---:|---:|
| Dense retrieval | 0,7786 | 0,7791 | 0,7045 | 0,7927 | 0,8424 |
| `semble-semantic` | 0,8536 | 0,8574 | 0,7783 | 0,8625 | 0,9567 |
| `semble-auto` | 0,8770 | 0,8800 | 0,8155 | 0,8835 | 0,9659 |

Rendimiento en dispositivo (Apple M4, MLX 8-bit):

| Metrica | Valor |
|---|---|
| Latencia de embedding p50 por consulta | ~18,8 ms |
| Similitud coseno minima frente a referencia fp32 | 0,9994 |

No se han publicado comparaciones directas con otros modelos de retrieval de código en la informacion disponible.

## Requisitos de hardware

- Pesos PyTorch: ~1,30 GB en fp32/bf16, caben holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- Pesos MLX 8-bit: ~708 MB, ejecutables en Apple Silicon con memoria unificada de 8 GB en adelante.
- GPU recomendadas: cualquier RTX 3060 o superior para PyTorch; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en RTX 3060, 4060, 4090 y equivalentes; también en CPU para cargas por lotes.
- Opciones de despliegue: PyTorch + Transformers con el módulo `modeling_canto`, MLX en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son motores de generación, no de embeddings).
- Latencia: ~18,8 ms p50 por consulta en M4 con MLX 8-bit; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| Canto-0.6B | 0,63B | 8.192 | 1.024 | Apache 2.0 | Retrieval + reranking unificado, pesos MLX |
| Qwen3-Embedding-0.6B | 0,6B | no disponible en la informacion | no disponible | Apache 2.0 | Modelo base; embeddings generalistas, sin especialización en código |
| papr-ai/papr-embed-code-1-0.6b | 0,6B | no disponible en la informacion | no disponible | Apache 2.0 | Ancestro directo de Canto; especializado en código |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo genera embeddings: no produce texto, no razona y no soporta tool calling; debe combinarse con un LLM generador en pipelines RAG.
- Idiomas limitados a inglés, chino y código; el rendimiento en consultas en castellano no está evaluado.
- Los benchmarks proceden de un único conjunto (Semble 0.9.0) publicado por el propio autor; no hay validación independiente.
- Riesgo de sesgo hacia los lenguajes y patrones de código presentes en el dataset de entrenamiento, que no se detalla.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha: es un modelo reciente y sin adopción comunitaria verificable.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la atribución a los modelos base (Qwen3-Embedding-0.6B y papr-embed-code) por si sus términos añaden condiciones.
- La versión MLX 8-bit introduce una desviación numérica mínima (similitud coseno ≥ 0,9994) que puede ser relevante en aplicaciones de altísima precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YamabukiAlice/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo ancestro: https://huggingface.co/papr-ai/papr-embed-code-1-0.6b
- Repositorio MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
