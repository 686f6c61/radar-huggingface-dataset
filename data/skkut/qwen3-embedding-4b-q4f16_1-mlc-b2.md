# skkut/qwen3-embedding-4b-q4f16_1-MLC-b2

## Resumen

`skkut/qwen3-embedding-4b-q4f16_1-MLC-b2` es una conversión a MLC Compiler del modelo de embeddings `Qwen/Qwen3-Embedding-4B` (propiedad de Alibaba Qwen), publicada por el usuario skkut para su ejecución en navegador mediante WebGPU y la librería @mlc-ai/web-llm. El objetivo no es la generación de texto, sino la extracción de características: convertir texto en vectores de dimensión 2560 con pooling sobre el último token y normalización L2 aplicada dentro del propio modelo compilado.

La pieza diferencial de esta publicación es la cuantización y el artefacto de compilación: pesos en q4f16_1 (4 bits de peso con activaciones en fp16), un contexto limitado a 2048 tokens, lote máximo de 2 y una biblioteca `.wasm` específica para el runtime WebGPU de web-llm 0.2.89. El autor señala que la ruta fp8 de 8 bits no se puede compilar para WebGPU porque el generador de código wasm de TVM solo emite f16 y f32, por lo que q4f16_1 es la opción que efectivamente reduce VRAM en este runtime.

Es relevante ahora porque permite obtener embeddings de calidad Qwen3-Embedding-4B sin servidor backend, ejecutando la inferencia en el navegador del usuario con ~4,4 GB de VRAM estimada, lo que habilita búsqueda semántica y RAG 100 % del lado cliente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 adaptado a extracción de características (feature-extraction); compilado con MLC-LLM para WebGPU |
| Parámetros totales | 4B (según nombre del modelo y repo base Qwen3-Embedding-4B); no se desglosa en la información disponible |
| Parámetros activos | No aplica (no es MoE; no disponible confirmación en la información proporcionada) |
| Longitud de contexto | 2048 tokens (prefill chunk de 2048; lote máximo 2) |
| Tipos de cuantización | q4f16_1 (4 bits de peso, activaciones f16) |
| Idiomas soportados | No disponible en la metadata de Hugging Face (los modelos Qwen3-Embedding son multilingües, pero la model card de esta conversión no lo detalla) |
| Licencia | Apache-2.0 (pesos derivados de Qwen/Qwen3-Embedding-4B; tooling y parches del autor también Apache-2.0) |
| Formato de pesos | Shards `params_shard_0–73.bin` (~2,1 GB) + manifiestos `tensor-cache.json` y `ndarray-cache.json` + biblioteca `.wasm`; tokenizer en JSON/BPE (`tokenizer.json`, `vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen3-Embedding-4B`, un codificador de la familia Qwen3 orientado a formato de embeddings. En esta conversión se mantiene la arquitectura del codificador y se aplican dos post-procesados dentro del módulo compilado: pooling sobre el último token y normalización L2, de modo que la salida es directamente un vector de 2560 dimensiones listo para comparación por similitud coseno.

El pipeline de conversión usa mlc-llm con emsdk 3.1.56 y genera dos variantes de `.wasm` (una para web-llm 0.2.89 y otra para 0.2.84) sobre el runtime WebGPU (Dawn en NVIDIA). Los límites de grid y buffer se dimensionan para lote 2 y contexto 2048. No se documentan en la información disponible detalles de datos de entrenamiento, número de tokens, composición del dataset ni método de alineación (RLHF/DPO), que corresponden a la model card original de Qwen y no a esta conversión.

## Capacidades

- Generación de embeddings de texto con dimensión 2560 y normalización L2 integrada.
- Pooling por último token, con salida lista para búsqueda vectorial.
- Extracción de características (pipeline `feature-extraction`) para búsqueda semántica y recuperación.
- Ejecución en navegador vía WebGPU con @mlc-ai/web-llm.
- Lote máximo de 2 y contexto de 2048 tokens por el diseño de compilación WebGPU.
- Dos binarios `.wasm` para compatibilidad con web-llm 0.2.84 y 0.2.89.
- Compatibilidad con convención de instrucción de Qwen3 para consultas (`Instruct: ... Query: ...`), aplicada en la capa de aplicación, no en el modelo.
- No se documenta tool calling, agentes, visión, audio ni thinking mode en la información proporcionada.

## Casos de uso

- Búsqueda semántica en el cliente: indexar documentos y preguntas en un navegador y calcular similitud coseno local con vectores de 2560 dimensiones normalizados, sin enviar texto a un servidor.
- RAG offline o de baja latencia: combinar este modelo con almacenes vectoriales embebidos (IndexedDB, IndexedDB+WA, DuckDB-WASM) para recuperar pasajes relevantes antes de invocar un LLM en la misma página.
- Asistentes y portales corporativos que requieren privacidad: el contenido del usuario no sale del dispositivo, ya que la inferencia ocurre en WebGPU.
- Deduplicación y clustering de documentos en herramientas web: embeddings de 2048 tokens permiten agrupar artículos, tickets o registros en lotes de 2.
- Motor de recomendaciones de contenido en sitios estáticos: precomputar embeddings de catálogos en el navegador o en un worker y servir recomendaciones sin backend.
- Prototipado rápido de aplicaciones de embedding sin infraestructura: usar el `CreateMLCEngine` con `model_type: 1` (embedding) y `vram_required_MB: 4400` para entornos de desarrollo.
- Evaluación comparativa de recuperación en notebooks y demos web (por ejemplo, RAG sobre documentación técnica) con contexto corto de 2K tokens por pasaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~4,4 GB (2158 MB de parámetros + ~2 GB de temporales), según la model card.
- GPU recomendadas: tarjetas NVIDIA compatibles con WebGPU (Dawn); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. Con ~4,4 GB de VRAM encajaría teóricamente en GPUs de consumo con esa capacidad, pero la información disponible no lo confirma ni lista modelos concretos.
- Opciones de despliegue: únicamente @mlc-ai/web-llm sobre WebGPU en navegador, con dos binarios `.wasm` (web-llm 0.2.89 y 0.2.84). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| skkut/qwen3-embedding-4b-q4f16_1-MLC-b2 | 4B | 2048 | Apache-2.0 | Hugging Face (este repo) | Conversión WebGPU/MLC, q4f16_1, lote 2, dos `.wasm` |
| Qwen/Qwen3-Embedding-4B | 4B | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) | Modelo original en safetensors; ámbito multilingüe según Qwen |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Alternativa más ligera de la misma familia; no disponible en la información para benchmark |

La comparación se limita a la familia Qwen3-Embedding; no se dispone de datos de rendimiento ni de contexto de alternativas de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 2048 tokens y lote máximo 2: pasajes más largos se truncan, lo que degrada la calidad de la recuperación.
- Requiere un navegador con soporte WebGPU y, según la model card, se ha probado en NVIDIA (Dawn); la compatibilidad con otros GPU/so es no disponible.
- El binario `.wasm` debe coincidir con la versión de web-llm (0.2.84 o 0.2.89); el runtime 0.2.89 no puede cargar el wasm antiguo.
- La cuantización q4f16_1 introduce pérdida de precisión respecto al modelo original en fp16/bf16; no se han publicado métricas de degradación en la información disponible.
- Es un modelo de embeddings, no de generación: no debe usarse para producir texto.
- El prefijo de instrucción de Qwen3 para consultas debe aplicarse en la capa de aplicación; los documentos se embeben sin prefijo. Omitirlo altera la calidad de la recuperación.
- Licencia Apache-2.0 en pesos y tooling permitiría uso comercial, pero el autor no documenta garantías de producción.
- Sesgos y riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la metadata de esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/qwen3-embedding-4b-q4f16_1-MLC-b2
- Repositorio de scripts y parches del autor: https://github.com/skkut/qwen3-embedding-webllm
- @mlc-ai/web-llm: https://github.com/mlc-ai/web-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
