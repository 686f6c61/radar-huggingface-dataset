# staccs/lecore-bge-assimilated

## Resumen

`staccs/lecore-bge-assimilated` es un repositorio de pesos derivado de `BAAI/bge-base-en-v1.5`, un modelo de embeddings de frases basado en BERT (arquitectura transformer encoder, 12 capas) orientado a extracción de características y búsqueda semántica en inglés. Lo publica el usuario `staccs` bajo licencia MIT y se presenta como un "open bake" experimental que pretende incorporar circuitos computacionales (SHA-256, QWork/1, Leanify/1) dentro de los pesos del modelo base.

El estado declarado en la propia model card es explícitamente incompleto: la puerta de verificación ("gate") marca como pendientes o fallidas la mayoría de comprobaciones (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant` en estado pending; `forward-reads-circuit` en estado fail). La card indica que la construcción no produjo tensores de circuito y que no se ha ejecutado una carga completa con `from_pretrained`. El repositorio no cambia los pesos del modelo base en esta revisión ("card revision (no weights changed)").

Por tanto, a efectos prácticos, el artefacto utilizable es el modelo base `BAAI/bge-base-en-v1.5` en formato safetensors (float32) y ONNX, con las capacidades estándar de un encoder BERT de 110 millones de parámetros para generar embeddings de texto en inglés. El interés principal del repositorio es documental: ilustra un formato de model card con verificación explícita de integridad y trazabilidad, no una mejora funcional sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, `BertModel`, `model_type: bert`), 12 capas |
| Parametros totales | no disponible (el recuento de parámetros del Hub no está verificado; el modelo base BAAI/bge-base-en-v1.5 tiene ~110 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base bge-base-en-v1.5 admite 512 tokens) |
| Tipos de cuantizacion | ninguno en este repositorio según la card ("Quant types: none in this repo"); el tag `quantized` aparece en los metadatos pero la card indica "full-precision only" |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 438 MB), `pytorch_model.bin` (438 MB), ONNX (`onnx/model.onnx`, 435,8 MB) |

## Arquitectura y entrenamiento

El modelo es un `BertModel` estándar (`model_type: bert`) con pooling configurado para sentence-transformers (`modules.json` y `1_Pooling/config.json` presentes). No es un modelo MoE ni híbrido: es un encoder transformer denso con atención bidireccional, pensado para producir embeddings de secuencia, no para generación autoregresiva. La card indica que no hay plantilla de chat ("Chat template: none upstream") ni ranura nativa de herramientas.

El entrenamiento declarado corresponde al modelo base `BAAI/bge-base-en-v1.5` (commit upstream `a5beb1e3e68b9ab74eb54cfd186867f64f240e1a`). No se proporcionan en la información disponible detalles sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento específicas de este repositorio. La card afirma que la revisión actual no modifica los pesos ("card revision (no weights changed)") y que el bake de circuitos no ha superado la puerta de verificación; el archivo `model-qwencoin-circuits.safetensors` mencionado en la card no está cubierto por ningún manifiesto y no se ha demostrado que la pasada forward lo lea.

## Capacidades

- Generación de embeddings de texto en inglés (`feature-extraction`, compatible con sentence-transformers).
- Búsqueda semántica y recuperación densa (dense retrieval) sobre documentos en inglés.
- Clasificación de texto por similitud coseno entre embeddings.
- Agrupamiento (clustering) y deduplicación semántica de textos.
- Reranking de candidatos mediante similitud de embeddings (uso indirecto, sin cross-encoder).
- Compatibilidad con `text-embeddings-inference` y `endpoints_compatible` según los tags del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento (es un encoder, no un modelo generativo).
- Multilingüe: no; solo inglés.

## Casos de uso

- Motor de búsqueda semántica en inglés: indexar documentos de una base interna y recuperar los más relevantes por similitud coseno de embeddings, usando el formato ONNX o safetensors en un servidor de embeddings.
- Sistemas de preguntas y respuestas extractivas (RAG): generar embeddings de fragmentos y consultas para alimentar un pipeline de recuperación antes de un modelo generador.
- Deduplicación de registros: comparar embeddings de descripciones de productos o tickets para detectar duplicados por umbral de similitud.
- Clasificación de tickets de soporte: agrupar incidencias por similitud con prototipos etiquetados y enrutarlas automáticamente.
- Filtrado de contenido: calcular similitud frente a un conjunto de frases de referencia para marcar contenido cercano a categorías no deseadas.
- Evaluación de integridad de artefactos: usar el repositorio como ejemplo de model card con puerta de verificación (hashes, conformance JSON) en un flujo de auditoría de modelos.
- Búsqueda en catálogos de documentación técnica en inglés: indexar manuales y devolver los pasajes más cercanos a una consulta del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,41 GiB de pesos en float32 (0,69 GiB totales según la card); en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; la card indica compatibilidad con entornos de 24 GB, 36 GB y 128 GB (Strix Halo), pero el modelo es mucho más pequeño que esos límites.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU.
- Opciones de despliegue: `transformers` (safetensors), vLLM para embeddings (según la card, "transformers / vLLM (safetensors)"), ONNX Runtime para el archivo `onnx/model.onnx`, y `text-embeddings-inference` según los tags. No hay GGUF en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Soporte ROCm, MLX y MPS: anunciado como "coming" mediante PRs abiertos en el repositorio TensorFold; la card indica que no se ha generado ningún token desde esos checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/lecore-bge-assimilated` | ~110 M (base BAAI) | no disponible (base: 512) | MIT | Hugging Face, ONNX, safetensors | Revisión de card sin cambios de pesos; bake de circuitos no verificado |
| `BAAI/bge-base-en-v1.5` | ~110 M | 512 | MIT | Hugging Face | Modelo base original; referencia de calidad para retrieval en inglés |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 | MIT | Hugging Face | Variante más pequeña y rápida, menor calidad de retrieval |
| `sentence-transformers/all-MiniLM-L6-v2` | ~22 M | 256 (según configuración) | Apache 2.0 | Hugging Face | Alternativa ligera muy extendida para embeddings en inglés |

Los datos de parámetros y contexto de los modelos comparables provienen de conocimiento general de esos modelos; la información proporcionada no incluye tablas comparativas oficiales.

## Limitaciones y advertencias

- El repositorio no ha superado su propia puerta de verificación: `forward-reads-circuit` está en estado fail y varias comprobaciones de conformidad están pendientes. No hay evidencia de que los circuitos SHA-256, QWork/1 o Leanify/1 estén operativos en los pesos.
- La card indica que la revisión actual no modifica los pesos del modelo base; el uso práctico equivale a `BAAI/bge-base-en-v1.5`.
- El archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto y su efecto en la inferencia no está demostrado.
- El tag `quantized` de los metadatos contradice a la card ("Quant types: none in this repo", "full-precision only"); conviene verificar el formato real antes de desplegar.
- Modelo solo en inglés: no es adecuado para consultas o corpus en castellano sin un modelo multilingüe.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede devolver pasajes irrelevantes si el umbral no se calibra.
- Licencia MIT: permite uso comercial, pero al derivar de `BAAI/bge-base-en-v1.5` conviene revisar también los términos del modelo base.
- El tamaño del repositorio (4,4 GB) incluye archivos auxiliares y artefactos no descritos completamente en la card; no todos los archivos son necesarios para inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/lecore-bge-assimilated
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- PRs de TensorFold mencionados en la card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la card (no relacionados con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de búsqueda web devueltos corresponden a un juego de cartas llamado STACCS (boardgamegeek.com, sticcy.cc, amazon.com) y no guardan relación con este modelo; se descartan como fuentes.
