# niko0xdev/rlx-jina-v2-small-sdlc

## Resumen

rlx-jina-v2-small-sdlc es un modelo de embeddings de texto especializado en recuperación de código y memoria de contexto para el ciclo de vida del desarrollo de software (SDLC). Lo desarrolla el usuario independiente niko0xdev y deriva del modelo base jinaai/jina-embeddings-v2-small-en mediante fine-tuning sobre un corpus auditado de aproximadamente 495.000 grupos de consultas SDLC. El resultado se empaqueta como un artefacto ONNX de cuantización dinámica INT8 de solo 39,18 MB, pensado para ejecución totalmente offline en Rust mediante FastEmbed 7.8 dentro de la herramienta rlx.

El modelo resuelve un problema concreto: la recuperación semántica de fragmentos de código, documentación y memoria de proyecto en entornos de desarrollo sin conectividad, con latencia de milisegundos en CPU. Mantiene la arquitectura BERT del backbone original (unos 33 millones de parámetros, 512 dimensiones, mean pooling y normalización L2) y emplea ALiBi con una longitud máxima de contexto de 512 tokens. El fine-tuning se realizó sobre siete conjuntos de datos permisivos de SDLC que cubren 127.088 familias de repositorios únicas.

Su relevancia actual radica en la combinación de tamaño reducido (39 MB frente a los 131,84 MB del FP32), verificación de integridad SHA-256 al arranque y ausencia total de llamadas de red en tiempo de ejecución, lo que lo hace adecuado para asistentes de código locales, indexación de repositorios y sistemas de memoria en agentes de desarrollo que operan en máquinas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (backbone jina-embeddings-v2-small-en) con ALiBi |
| Parametros totales | ~33 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (ALiBi, extrapolado desde entrenamiento a 128) |
| Tipos de cuantizacion | INT8 dinámica (QUInt8) sobre ONNX; FP32 disponible en el modelo base |
| Idiomas soportados | inglés (en), vietnamita (vi); mezcla EN/VI |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, 39,18 MB INT8); pesos originales en safetensors en el modelo base |
| Dimension de embedding | 512 (mean pooling, normalización L2) |
| Tamano del repositorio | 1,3 GB |
| Pipeline | feature-extraction |
| Libreria | sentence-transformers, FastEmbed 7.8 (Rust) |
| Dataset de entrenamiento | niko0xdev/rlx-sdlc-memory-500k (494.849 grupos de consultas) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del backbone jina-embeddings-v2-small-en: un transformer de tipo BERT de aproximadamente 33 millones de parámetros que produce embeddings de 512 dimensiones mediante mean pooling y normalización L2. La innovación clave del backbone original es el uso de ALiBi (Attention with Linear Biases) en lugar de embeddings posicionales absolutos, lo que permite extrapolar la longitud de contexto. En este caso, el entrenamiento se realizó con max_seq_length=128 y la ventana se extrapola a 512 tokens en evaluación y exportación.

El fine-tuning se llevó a cabo sobre 494.849 grupos de consultas SDLC auditados, procedentes de siete conjuntos de datos permisivos de código y SDLC que abarcan 127.088 familias de repositorios únicas. El proceso pasó por varias etapas: un piloto inicial (v2) con 19.483 muestras centrado exclusivamente en ingeniería de software, y una etapa final (v3) multi-dominio con el corpus completo de 500K. La exportación final aplica cuantización dinámica QUInt8 sobre el grafo ONNX en FP32 (131,84 MB), recortando los buffers ALiBi a max_length=512 para obtener un artefacto de 39,18 MB. El paquete incluye un manifest.json con verificación SHA-256 al arranque y no depende de hf-hub en tiempo de ejecución.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction), no genera texto.
- Recuperación de código (code-retrieval): localiza fragmentos de código relevantes a partir de consultas en lenguaje natural.
- Memoria de contexto SDLC: indexa y recupera memoria de proyecto, decisiones de diseño e historial de desarrollo.
- Soporte multilingüe limitado a inglés y vietnamita, con buen rendimiento en consultas mixtas EN/VI.
- Ejecución offline completa: sin llamadas de red ni dependencia de hf-hub en tiempo de ejecución.
- Verificación de integridad SHA-256 al inicio mediante manifest.json.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo de embeddings, no generativo).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Asistente de código local sin conexión: el modelo indexa el repositorio y recupera fragmentos relevantes para consultas en lenguaje natural, ejecutándose en CPU con latencias P50 de 5,86 ms en Apple M1 Pro, lo que permite integrarlo en editores sin GPU.
- Memoria de agentes de desarrollo: almacena y recupera decisiones de diseño, historial de commits y contexto de proyecto en sistemas de memoria de agentes SDLC, aprovechando el fine-tuning sobre 495.000 grupos de consultas del ciclo de vida del software.
- Búsqueda semántica en documentación técnica: indexa documentación y guías de API para responder consultas de desarrolladores con Recall@5 medido de 0,8509 en INT8 sobre el conjunto de test privado.
- Sistemas de recomendación de código en pipelines CI/CD: sugiere parches o fragmentos similares a partir de descripciones de errores, con verificación de integridad SHA-256 que garantiza artefactos no manipulados en producción.
- Indexación de repositorios multilingües EN/VI: equipos con documentación mixta inglés-vietnamita obtienen Recall@5 de 1,0000 en consultas mixtas (según la model card), adecuado para bases de código con desarrolladores en ambos idiomas.
- Despliegue en entornos air-gapped: al no realizar llamadas de red y pesar 39 MB, se puede empaquetar en binarios Rust o contenedores ligeros para sistemas sin acceso a Internet, como entornos de defensa o banca.
- Deduplicación y clustering de issues: genera embeddings de tickets y issues para agrupar reportes similares y detectar duplicados en herramientas de gestión de proyectos.

## Benchmarks y rendimiento

Resultados medidos en el conjunto private_test (2.314 consultas no vistas de repositorios reservados), según la model card:

| Variante | Escala de entrenamiento | Recall@5 | Recall@20 | NDCG@10 | MRR | VI Recall@5 (100q) | Mixto EN/VI Recall@5 (75q) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline FP32 (jina-embeddings-v2-small-en) | 0 | 0,7057 | 0,8608 | 0,5767 | 0,5109 | 0,7000 | 0,7733 |
| Piloto v2 FP32 (SWE puro, 512 tok) | 19.483 | 0,8587 | 0,9520 | 0,7173 | 0,6567 | 0,9000 | 1,0000 |
| v3 FP32 (multi-dominio 500K) | 494.849 | 0,8271 | 0,9343 | 0,6761 | 0,6114 | 0,9200 | 1,0000 |
| v3 ONNX INT8 (275 consultas estratificadas) | 494.849 | 0,8509 | 0,9709 | 0,6397 | 0,5425 | 0,7900 | 0,8267 |

Latencia en CPU (Apple M1 Pro, Rust FastEmbed 7.8, INT8): P50 de 5,86 ms y P95 de 9,52 ms para consulta única; 37,98 ms para lote de 5. Paridad entre Python ORT INT8 y Rust FastEmbed INT8 verificada con coincidencia a 5 decimales (min_cosine = 0,84144 frente al fixture FP32 dorado; max_abs_diff = 0,08580).

## Requisitos de hardware

- VRAM: no requiere GPU; está diseñado para inferencia en CPU. En GPU ocuparía menos de 1 GB en INT8.
- GPU recomendadas: no aplica; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el diseño apunta a CPU.
- Cabe en cualquier CPU consumer: el artefacto INT8 pesa 39,18 MB y el modelo base FP32 unos 131,84 MB.
- Opciones de despliegue: FastEmbed 7.8 (Rust), ONNX Runtime (Python y Rust), text-embeddings-inference, endpoints compatibles.
- Latencia medida: P50 de 5,86 ms y P95 de 9,52 ms por consulta en Apple M1 Pro; 37,98 ms para lote de 5.
- Sin dependencia de red en tiempo de ejecución, lo que permite despliegue en entornos air-gapped.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato | Enfoque |
|---|---|---:|---:|---|---|---|
| rlx-jina-v2-small-sdlc | ~33M | 512 | 512 | Apache 2.0 | ONNX INT8 | Recuperación SDLC/código, offline |
| jinaai/jina-embeddings-v2-small-en | ~33M | 8192 (ALiBi) | 512 | Apache 2.0 | safetensors, ONNX | Embeddings generales en inglés |
| BAAI/bge-small-en-v1.5 | ~33M | 512 | 384 | MIT | safetensors, ONNX | Embeddings generales en inglés |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M | 256 | 384 | Apache 2.0 | safetensors, ONNX | Embeddings generales ligeros |

Frente al modelo base, rlx-jina-v2-small-sdlc mejora el Recall@5 en el conjunto privado de 0,7057 a 0,8509 (INT8) y añade soporte de vietnamita, a costa de recortar la ventana de contexto de 8192 a 512 tokens. Frente a bge-small-en-v1.5 y all-MiniLM-L6-v2, se especializa en recuperación de código y SDLC en lugar de texto general, y ofrece un artefacto ONNX INT8 verificado para ejecución offline en Rust. No se dispone de comparaciones directas con estos modelos en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona ni soporta tool calling.
- Ventana de contexto limitada a 512 tokens, lo que restringe la recuperación de fragmentos de código largos o documentos extensos.
- Soporte de idiomas limitado a inglés y vietnamita; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de sesgos heredados del backbone y del corpus de entrenamiento, que no ha sido auditado para sesgos sociales o de representación.
- Los benchmarks provienen de un conjunto de test privado del propio autor (2.314 consultas), no de evaluaciones independientes; la comparación INT8 usa solo 275 consultas estratificadas, lo que reduce la significancia estadística.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento deben verificarse por separado para cumplir sus respectivas condiciones.
- En producción conviene validar la paridad de embeddings entre runtimes y monitorizar la deriva si se actualiza el backbone o el corpus.
- El autor es un desarrollador independiente; no hay garantías de mantenimiento ni soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niko0xdev/rlx-jina-v2-small-sdlc
- Dataset de entrenamiento: https://huggingface.co/datasets/niko0xdev/rlx-sdlc-memory-500k
- Modelo base: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Repositorio de la herramienta rlx: https://github.com/niko0xdev/rlx
- FastEmbed (Rust): no disponible en la informacion proporcionada
- Paper del backbone jina-embeddings-v2: no disponible en la informacion proporcionada
