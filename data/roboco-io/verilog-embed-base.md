# roboco-io/verilog-embed-base

## Resumen

verilog-embed-base es un modelo de embeddings de texto especializado en recuperar módulos Verilog y SystemVerilog a partir de una descripción en lenguaje natural. Lo desarrolla roboco-io (Silicon Model Factory, un proyecto operado por agentes) mediante fine-tuning de nomic-ai/CodeRankEmbed sobre pares comentario-módulo extraídos de repositorios de GitHub con licencias permisivas. Resuelve un problema concreto: la búsqueda semántica de código de descripción de hardware, donde los embeddings generalistas de código rinden peor que en lenguajes de software convencionales.

El modelo tiene 136.731.648 parámetros (~137 M), una longitud de contexto configurable de hasta 512 tokens y se distribuye en formato safetensors con código de arquitectura propio (nomic_bert) que requiere `trust_remote_code=True`. Su relevancia actual radica en que es un modelo pequeño y desplegable en una sola GPU consumer, con una mejora medible y documentada sobre su modelo base en una tarea de recuperación específica de HDL, y con un protocolo de evaluación precomprometido y reproducible.

No es un modelo generativo: es un encoder de frases (sentence-transformers) que produce vectores normalizados para similitud coseno, orientado a pipelines de búsqueda y no a generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (nomic_bert, código propio copiado del modelo base) |
| Parametros totales | 136.731.648 (~137 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens (configurable vía `max_seq_length`) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; el repo solo contiene safetensors) |
| Idiomas soportados | no disponible (las descripciones de entrenamiento son comentarios de código; el idioma de los mismos no se especifica) |
| Licencia | Apache-2.0 (modelo base MIT; código copiado bajo MIT) |
| Formato de pesos | safetensors (requiere `model_kwargs={"safe_serialization": True}`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT (nomic_bert) heredado de nomic-ai/CodeRankEmbed, con 137 M de parámetros. Se entrena con `CachedMultipleNegativesRankingLoss`, batch size 64, 3 épocas, learning rate 2e-5 y longitud máxima de entrada de 512 tokens, durante 396 pasos en una única Tesla T4. La selección del checkpoint se hizo exclusivamente con el split de desarrollo.

Los datos de entrenamiento son 8.482 pares comentario-módulo. Cada par consiste en el comentario escrito inmediatamente encima de una declaración `module` y el código del módulo. Las fuentes son repositorios de GitHub de Verilog/SystemVerilog con licencias MIT, Apache-2.0, BSD-3-Clause, BSD-2-Clause y CC0-1.0, filtrados por al menos 10 estrellas, no fork, no archivados, y con exclusión de ficheros con avisos de copyright de proveedor, código generado o marcadores privados. Se eliminaron testbenches, módulos duplicados y descripciones duplicadas, y el split se hizo por propietario para evitar fuga de información. No se usaron descripciones generadas por LLM. El código de arquitectura copiado del modelo base se modificó el 2026-11-29 para funcionar tanto con `transformers` 4.x como 5.x (la versión upstream llamaba a `get_extended_attention_mask`, eliminado en 5.x para esta clase).

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline `sentence-similarity`).
- Recuperación de módulos Verilog/SystemVerilog a partir de descripciones en lenguaje natural.
- Producción de vectores normalizados aptos para similitud coseno y búsqueda por vecino más cercano.
- Uso de prefijo de consulta específico (`Represent this query for searching relevant code: `) aplicado solo a la query, no al código.
- Compatibilidad con `sentence-transformers` 5.7.0 y 6.3.0, y con `transformers` 4.57.6 y 5.24.1.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un encoder.

## Casos de uso

- Búsqueda semántica de módulos en un repositorio de HDL: indexar todos los módulos de un proyecto y permitir consultas como "synchronous FIFO with configurable depth" para recuperar el módulo relevante por similitud de embeddings. Adecuado porque el modelo está entrenado exactamente en ese mapeo descripción-módulo.
- Asistente de descubrimiento de IP interna: en una empresa con catálogo de bloques Verilog, construir un buscador que devuelva los módulos candidatos a partir de una descripción funcional, reduciendo el tiempo de localización de reutilización de IP.
- Recomendación de código en entornos de diseño: sugerir módulos existentes mientras un ingeniero escribe un comentario de cabecera, usando el comentario como query contra un índice de embeddings.
- Deduplicación y catalogación semántica: agrupar módulos funcionalmente equivalentes calculando similitud entre embeddings de sus descripciones y código, para auditorías de catálogo.
- Enriquecimiento de documentación: dado un módulo sin comentario, buscar módulos similares ya documentados y proponer descripciones candidatas (con revisión humana).
- Filtrado en pipelines de minería de repositorios: puntuar pares candidatos descripción-módulo durante la recolección de datasets de HDL, priorizando los de mayor similitud semántica.
- Búsqueda en documentación técnica de hardware: indexar descripciones de módulos y responder consultas de ingenieros en un portal interno, dado el bajo coste de despliegue en una sola GPU.

## Benchmarks y rendimiento

Evaluación sobre el test set `verilog-comment-module-heldout-v1` (1.642 pares retenidos de propietarios no vistos en entrenamiento; una query = un comentario, corpus = todos los módulos del test, un módulo relevante por query). Intervalos del 95 % por bootstrap con 1.000 remuestreos.

| Modelo | nDCG@10 | Intervalo 95 % | MRR@10 | Recall@1 | Recall@10 |
|---|---|---|---|---|---|
| verilog-embed-base | 0.7492 | 0.7307-0.7651 | 0.7068 | 0.6102 | 0.8800 |
| nomic-ai/CodeRankEmbed | 0.6920 | 0.6726-0.7098 | 0.6464 | 0.5512 | 0.8350 |

Diferencia en nDCG@10: +0.0572. Criterio de aceptación precomprometido: superar al baseline en al menos 0.04 nDCG@10; resultado: cumplido. Ambas mediciones se hicieron el 2026-11-27 en la misma GPU y con el mismo script.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~0,55 GB solo de pesos (137 M × 4 bytes), más activaciones y overhead; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más. El repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una Tesla T4, lo que da una referencia de que la inferencia es trivial en ese hardware.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante, RTX 3060/4060, etc.).
- Opciones de despliegue: `sentence-transformers` (con `trust_remote_code=True` y `safe_serialization=True`), Text Embeddings Inference (tag del repo), y endpoints compatibles. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponible (no se publican cifras de latencia ni throughput en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 en test HDL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| verilog-embed-base | 137 M | 512 | 0.7492 | Apache-2.0 | Hugging Face |
| nomic-ai/CodeRankEmbed | no disponible en la información | 512 (medido a 512) | 0.6920 | MIT | Hugging Face |
| Embeddings de código generalistas (p. ej. modelos de sentence-transformers para código) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos medidos en la misma tarea es frente a su modelo base CodeRankEmbed, sobre el que mejora +0.0572 nDCG@10. No se han publicado en la información disponible comparaciones con otros modelos de embeddings de código o de HDL.

## Limitaciones y advertencias

- Las descripciones de entrenamiento son comentarios escritos por los autores originales de los módulos; las queries reales pueden ser más cortas, más vagas o estar en otros idiomas, y el modelo no se evaluó en esos casos.
- El test set tiene un único módulo relevante por query: un módulo que encaje igual de bien pero no sea el etiquetado cuenta como fallo, lo que puede infravalorar el rendimiento real.
- El filtro de duplicados compara código y nombres de módulos; copias renombradas del mismo módulo entre repositorios pueden permanecer y elevar las puntuaciones.
- El filtro de licencias se basa en el fichero de licencia del repositorio y coincidencias de palabras clave por fichero; puede pasar por alto ficheros cuya licencia difiera de la del repositorio.
- No se evaluó en recuperación código-a-código ni en otros lenguajes de descripción de hardware como VHDL o Chisel.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí existe riesgo de recuperaciones semánticamente plausibles pero funcionalmente incorrectas.
- Sesgos conocidos: no documentados explícitamente; el corpus se limita a repositorios con licencias permisivas y ≥10 estrellas, lo que puede sesgar hacia estilos de código y documentación de proyectos populares.
- Requiere `trust_remote_code=True` y el flag `safe_serialization=True`; el código copiado se modificó para compatibilidad con `transformers` 5.x, por lo que versiones futuras podrían requerir ajustes.
- Licencia Apache-2.0 permite uso comercial; el modelo base es MIT y el código copiado se distribuye bajo MIT, con la modificación descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roboco-io/verilog-embed-base
- Modelo base: https://huggingface.co/nomic-ai/CodeRankEmbed
- Fichero de fuentes de datos del repo: `data-sources.json` (en el repositorio del modelo)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
