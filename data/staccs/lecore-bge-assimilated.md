# staccs/lecore-bge-assimilated

## Resumen

`staccs/lecore-bge-assimilated` es un repositorio derivado de `BAAI/bge-base-en-v1.5`, un modelo de embeddings de frases basado en arquitectura BERT. Lo publica el usuario `staccs` como un "open bake", es decir, un intento experimental de incorporar circuitos computacionales (SHA-256, QWork/1, Leanify/1) dentro de los pesos del modelo base. El repositorio declara explícitamente que el bake está en estado abierto y que el circuito no está probado en los pesos que se ejecutan en este commit.

El modelo base, BGE-base-en-v1.5, es un encoder BERT de 12 capas y ~110 millones de parámetros orientado a `feature-extraction` y recuperación semántica en inglés. El repositorio incluye pesos en safetensors (float32), PyTorch bin y ONNX, con un tamaño total de 4,4 GB. La licencia es MIT.

La relevancia de este repositorio es limitada y experimental: la propia model card retira afirmaciones previas sobre circuitos incrustados y marca varias comprobaciones como pendientes o fallidas. No debe considerarse un modelo listo para producción ni un sustituto del BGE base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (`BertModel`, `model_type: bert`) |
| Parametros totales | no disponible (el recuento del Hub no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el repositorio declara "quantized" en tags, pero la model card indica "Quant types: none in this repo" y "full-precision only" |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), pytorch_model.bin, ONNX |

## Arquitectura y entrenamiento

El modelo base es `BAAI/bge-base-en-v1.5`, un encoder transformer tipo BERT con pooling para generar embeddings de frases. El repositorio hereda esa arquitectura sin cambios declarados en la familia (`BertModel`). La model card indica que el bake no debe retargetear, renombrar, ensanchar ni reescalar el modelo base: la intención es añadir tensores nuevos, no modificar los existentes.

No se dispone de información sobre el entrenamiento del bake ni sobre datos adicionales. La model card describe un proceso de "bake" que intenta incrustar circuitos (SHA-256, QWork/1, Leanify/1) en los pesos, pero el estado de la puerta de validación (`Gate`) marca `forward-reads-circuit` como `fail` y varias filas como `pending`. La construcción declarada es "none: no conversion of this family has passed the gate". No hay evidencia de que el circuito esté operativo en los pesos publicados.

## Capacidades

- Generación de embeddings de texto en inglés (`feature-extraction`).
- Recuperación semántica y búsqueda vectorial, heredadas del modelo base BGE.
- Compatibilidad con `sentence-transformers` según los tags del repositorio.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según tags.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- No hay plantilla de chat (`chat template: none upstream`).
- Las capacidades de circuito (SHA-256, Leanify) están declaradas como pendientes y no probadas en este commit.

## Casos de uso

- Búsqueda semántica en inglés: el modelo puede generar embeddings para indexar y recuperar documentos por similitud semántica, aprovechando la arquitectura BGE base.
- Clasificación de texto por similitud: comparar embeddings de consultas y etiquetas para asignar categorías sin entrenamiento adicional.
- Deduplicación de contenido: calcular similitud entre documentos para detectar duplicados o near-duplicates.
- RAG (retrieval-augmented generation): usar los embeddings como componente de recuperación en pipelines de generación aumentada.
- Agrupamiento (clustering) de documentos: agrupar textos por proximidad en el espacio de embeddings.
- Filtrado de relevancia en pipelines de datos: puntuar pares consulta-documento para descartar resultados irrelevantes.
- Evaluación experimental de "bakes" de circuitos: el repositorio puede servir como artefacto de estudio para investigar la incorporación de circuitos en pesos, aunque el estado actual no lo valida para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica 0,69 GiB totales para safetensors float32 (0,41 GiB de pesos). Cabe en GPUs de 24 GB, 36 GB y 128 GB según la tabla del autor.
- GPU recomendadas: cualquier GPU consumer con al menos ~1 GB de VRAM libre para el checkpoint float32; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, según la tabla del repositorio.
- Opciones de despliegue: `transformers` y `vLLM` con safetensors; ONNX incluido en el repo. No hay GGUF cuantizado en este repositorio.
- TensorFold (ROCm, MLX, MPS): declarado como "coming", con PRs abiertos y sin tokens generados desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `staccs/lecore-bge-assimilated` | no disponible (base BERT ~110M) | no disponible | MIT | Experimental, gate fallido/pendiente |
| `BAAI/bge-base-en-v1.5` | ~110M | 512 tokens (típico BERT) | MIT | Producción, ampliamente usado |
| `BAAI/bge-small-en-v1.5` | ~33M | 512 tokens | MIT | Producción, versión reducida |
| `intfloat/e5-base-v2` | ~110M | 512 tokens | MIT | Producción, alternativa de embeddings |

La comparativa se basa en el modelo base declarado; no hay datos de rendimiento del bake para comparar empíricamente.

## Limitaciones y advertencias

- El repositorio declara el bake como "OPEN" y el circuito como no probado en los pesos que se ejecutan.
- La fila `forward-reads-circuit` del gate está en estado `fail`; varias comprobaciones están `pending`.
- La model card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados.
- No hay manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` incluido.
- El repositorio declara "quantized" en tags pero la model card indica "full-precision only" y "Quant types: none in this repo": hay contradicción entre metadatos y documentación.
- El modelo está orientado a inglés; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un encoder de embeddings, el riesgo de alucinación en generación no aplica directamente, pero sí el sesgo heredado del modelo base.
- Para uso comercial, la licencia MIT del repositorio permite uso amplio, pero el estado experimental del bake desaconseja su uso en producción.
- No hay plantilla de chat ni slot de herramientas nativo; cualquier integración conversacional requeriría capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/lecore-bge-assimilated
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
