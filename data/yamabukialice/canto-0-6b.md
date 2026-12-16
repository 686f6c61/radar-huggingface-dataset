# YamabukiAlice/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de recuperación de código y reranking listwise, desarrollado por YamabukiAlice y publicado en Hugging Face bajo licencia Apache 2.0. Está afinado a partir de Qwen/Qwen3-Embedding-0.6B y cuenta con aproximadamente 640,8 millones de parámetros de pesos completos, con una dimensión de embedding de 1.024 y una ventana de contexto de 8.192 tokens. Su pipeline es de extracción de características (feature-extraction) y está orientado a búsqueda semántica de código a escala de repositorio, Code RAG y despliegue local en dispositivos.

El modelo se distribuye en dos formatos de pesos: un único `model.safetensors` en BF16 para PyTorch (unos 1,33 GB) y un checkpoint cuantizado a 8 bits en MLX para Apple Silicon (unos 810 MB), con una paridad coseno declarada de 0,9997+ frente a fp32. Su propuesta técnica combina un encoder bidireccional de 0,6B con Late Chunking a nivel de fichero, expansión de consultas mediante difusión enmascarada en dos pasos paralelos para consultas en chino, refinamiento geodésico de la consulta condicionado por el corpus y un reranker listwise 2D con atención axial consciente del grafo de llamadas.

Es relevante ahora porque cubre un hueco concreto en pipelines de Code RAG: un modelo pequeño que unifica recuperación densa, refinamiento de consulta y reranking calibrado en un solo checkpoint, con servidor HTTP compatible con OpenAI y Voyage/Cohere incluido y ejecución nativa en Apple Silicon sin dependencia de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (base Qwen3-Embedding-0.6B) con mean pooling y Late Chunking |
| Parametros totales | ~640,8 millones (metadatos del Hub: 640.800.087) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (PyTorch) y 8-bit MLX (Apple Silicon); no se documentan otras cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (en), chino (zh) y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch BF16 y MLX 8-bit) |
| Dimension de embedding | 1.024 (normalizada L2) |
| Libreria | mlx (con soporte nativo de transformers y SentenceTransformer) |
| Tamano del repositorio | 6,3 GB |

## Arquitectura y entrenamiento

El backbone es un encoder Transformer bidireccional completo de 0,6B derivado de Qwen/Qwen3-Embedding-0.6B, con pooling por media y Late Chunking a nivel de fichero completo para representar documentos largos. Sobre esa base se añaden tres componentes diferenciados. Primero, una expansión de consultas mediante difusión enmascarada en dos pasos paralelos, sin parámetros adicionales, que sintetiza anclas de identificadores en inglés desde la cabeza de vocabulario compartida; el autor reporta +13 puntos en Top-1 y +10,6 puntos en MRR sobre búsqueda de código en chino en un conjunto de evaluación retenido. Segundo, un refinador de flujo esférico (spherical flow-matching) que opera en el espacio tangente de la hiperesfera unitaria mediante un solver ODE de Heun en dos pasos, condicionado por la geometría de los candidatos recuperados y las relaciones del grafo del repositorio, con una latencia declarada de 2,8 ms en Apple M4 y menos de 2,5 ms en GPU. Tercero, un reranker listwise 2D con atención axial que organiza los candidatos en una rejilla [K, L] en lugar de una secuencia concatenada plana, combinando atención bidireccional intra-candidato (hasta 768 tokens de consulta y 512-1.024 tokens por candidato) con atención axial cruzada sesgada por relaciones de fichero, directorio y grafo de llamadas.

El reranker separa dos cabezas: una de ranking, invariante a escala, y otra de calibración que produce probabilidades de relevancia absolutas en [0, 1], con un AUROC reportado de 0,9952 para detección de consultas sin respuesta. También incluye un modo opcional de reranking adaptativo en dos etapas con salida temprana en la primera etapa (74% de salida temprana en consultas sin respuesta). El modelo está entrenado específicamente para desambiguar implementaciones frente a documentación y tests: prioriza código fuente ejecutable sobre `README.md`, `docs/*.md` y `tests/` en consultas de implementación (100% de precisión Top-1 en fuente en consultas retenidas en inglés y chino, con 0% de errores de ranking hacia tests o documentación), manteniendo la recuperación de documentación (2/2 Top-1) cuando se solicita explícitamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Recuperación densa de código a escala de repositorio con embeddings de 1.024 dimensiones normalizados L2.
- Reranking listwise calibrado con puntuaciones relativas de ranking y probabilidades de confianza en [0, 1].
- Expansión automática de consultas en chino mediante difusión enmascarada en dos pasos paralelos, con anclas de identificadores en inglés.
- Refinamiento de consultas condicionado por el corpus recuperado y por el grafo del repositorio, sin reindexado ni pasadas adicionales del backbone.
- Detección de consultas sin respuesta (answerability) con AUROC de 0,9952 y salida temprana adaptativa en dos etapas.
- Late Chunking a nivel de fichero para documentos de código largos.
- Alineación de representaciones entre inglés y chino para consultas técnicas.
- Desambiguación implementación frente a documentación y tests.
- Servidor HTTP integrado compatible con OpenAI (`/v1/embeddings`) y Voyage/Cohere (`/v1/rerank`, `/v1/late-chunks`), con selección automática de CUDA PyTorch o MLX 8-bit en Apple Silicon.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Búsqueda semántica de código en repositorios grandes: indexar ficheros completos con Late Chunking y recuperar implementaciones relevantes para consultas en inglés o chino, con reranking listwise posterior para ordenar los candidatos.
- Code RAG para asistentes de programación: usar el endpoint `/v1/embeddings` como recuperador en un pipeline RAG que alimente a un LLM generador, aprovechando la desambiguación que prioriza código fuente sobre documentación y tests.
- Atención al cliente técnica sobre bases de código: el modelo puede filtrar consultas sin respuesta con su cabeza de calibración (AUROC 0,9952) antes de escalar a un humano o a un LLM, reduciendo respuestas alucinadas del sistema completo.
- Despliegue local en Apple Silicon: ejecutar el checkpoint MLX 8-bit (810 MB) en un Mac con M4 para búsqueda de código offline, con latencia de refinamiento de 2,8 ms y sin dependencia de PyTorch.
- Búsqueda cross-lingual inglés-chino en documentación técnica: la expansión automática de anclas en inglés permite que consultas en chino recuperen código y documentación escritos en inglés.
- Reranking de resultados de un buscador léxico o denso existente: integrar el endpoint `/v1/rerank` como segunda etapa sobre los top-K candidatos de BM25 o de otro modelo de embeddings, con salida temprana adaptativa para reducir coste.
- Detección de consultas fuera de dominio en un buscador corporativo: usar las probabilidades calibradas de la cabeza de confianza para decidir si una consulta debe responderse o derivarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta métricas internas en la model card (mejoras de +13 puntos en Top-1 y +10,6 puntos en MRR en búsqueda de código en chino, AUROC de 0,9952 en detección de consultas sin respuesta, 100% de precisión Top-1 en fuente y 74% de salida temprana en la primera etapa), pero no se proporcionan tablas comparativas con MMLU, HumanEval, GSM8K ni conjuntos públicos de recuperación de código como CoIR o CodeSearchNet.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,33 GB en BF16 para los pesos PyTorch, más overhead de activaciones y del contexto de 8.192 tokens; el checkpoint MLX 8-bit ocupa unos 810 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en modo encoder; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100 y H100, aunque su tamano hace que estas últimas estén sobredimensionadas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060 12 GB o superior, e incluso GPUs de 4-6 GB con margen para el contexto).
- Apple Silicon: soporte nativo MLX 8-bit con paridad coseno de 0,9997+ frente a fp32; el autor reporta 2,8 ms para el refinador de consulta en un Apple M4.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`, `SentenceTransformer`, el servidor HTTP integrado `serve_canto.py` (endpoints `/v1/embeddings`, `/v1/rerank`, `/v1/late-chunks`), y MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el refinamiento de consulta se declara en menos de 2,5 ms en GPU y 2,8 ms en Apple M4; no se proporcionan cifras de throughput de indexado ni de reranking completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canto-0.6B | ~0,6B | 8.192 | Recuperacion + reranking de codigo | Apache 2.0 | Hugging Face (PyTorch y MLX) |
| Qwen3-Embedding-0.6B | ~0,6B | no disponible en la informacion | Embeddings generales | Apache 2.0 | Hugging Face |
| Alternativas de recuperacion de codigo de ~0,5-1B | no disponible | no disponible | Embeddings de codigo | no disponible | no disponible |

La comparación más directa es con su modelo base, Qwen/Qwen3-Embedding-0.6B, del que hereda arquitectura y tamano pero al que añade Late Chunking, expansión de consultas en chino, refinamiento geodésico y reranking listwise calibrado. No se dispone de datos de benchmarks públicos que permitan comparar el rendimiento frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en inglés, chino y código, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo de recuperación y no generativo, no produce texto; el riesgo se traslada a la etapa generativa del pipeline RAG. La cabeza de calibración mitiga parcialmente las consultas sin respuesta.
- Limitaciones de contexto: la ventana máxima es de 8.192 tokens; documentos de código más largos requieren chunking, y el reranker admite hasta 768 tokens de consulta y 512-1.024 tokens por candidato.
- Idiomas: solo inglés, chino y código; no se declara soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se identifican cláusulas adicionales.
- Caveats para producción: el modelo requiere `trust_remote_code=True` por usar código personalizado, lo que implica revisar el código del repositorio antes de desplegarlo. El soporte de cuantizaciones se limita a BF16 y MLX 8-bit; no hay GGUF ni formatos para llama.cpp u Ollama. Los números de rendimiento reportados por el autor no están validados por benchmarks públicos independientes. El número de descargas (81) y likes (4) indica una adopción muy baja, por lo que la madurez y el mantenimiento del proyecto son inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/YamabukiAlice/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper de referencia (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
