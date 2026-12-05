# niko0xdev/rlx-jina-v1-turbo-reranker-sdlc

## Resumen

rlx-jina-v1-turbo-reranker-sdlc es un cross-encoder de reordenación (reranker) derivado de jinaai/jina-reranker-v1-turbo-en, afinado por el usuario niko0xdev para su uso dentro de la herramienta de línea de comandos rlx. Su función es puntuar pares consulta-documento y reordenar candidatos recuperados por un sistema de búsqueda, en este caso orientado a memorias de contexto de ingeniería de software (SDLC). El modelo se distribuye como un pack ONNX cuantizado dinámicamente a INT8 de 48,36 MB, pensado para ejecución offline en Rust mediante FastEmbed 7.8.

El backbone es un transformer BERT de aproximadamente 37,8 millones de parámetros con atención ALiBi y longitud máxima de 512 tokens. El ajuste fino se realizó sobre 118.449 pares balanceados con negativos duros extraídos del dataset niko0xdev/rlx-sdlc-memory-500k, con foco en contenido en inglés y vietnamita. La revisión publicada es v3-500k-int8, con un puntero de rollback a pilot-v2-25k-int8.

La relevancia del modelo reside en su tamaño reducido (menos de 50 MB) y su latencia en CPU: P50 de 25,09 ms y P95 de 41,99 ms para reordenar tres documentos en un Apple M1 Pro. Esto lo hace apto para entornos sin GPU, pipelines de CI y herramientas de desarrollo que necesitan reordenación semántica local sin dependencias de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT con atención ALiBi (backbone jina-reranker-v1-turbo-en) |
| Parametros totales | ~37,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length con buffers ALiBi recortados) |
| Tipos de cuantizacion | INT8 dinámica (QUInt8) sobre ONNX; el modelo base admite FP32 |
| Idiomas soportados | inglés (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx); el modelo base en safetensors |
| Tamano del artefacto | 48,36 MB (INT8) frente a 156,27 MB en FP32 |
| Pipeline | text-ranking |
| Revisión | v3-500k-int8 (rollback: pilot-v2-25k-int8) |
| Semántica de puntuación | logit crudo de cross-encoder sin calibrar |
| Dataset de ajuste | niko0xdev/rlx-sdlc-memory-500k (118.449 pares) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par consulta-documento concatenado y produce un logit único de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. El backbone jina-reranker-v1-turbo-en emplea atención con sesgo ALiBi en lugar de posiciones absolutas, lo que permite recortar los buffers a 512 tokens y reducir el tamaño del artefacto. Sobre esa base se aplicó un ajuste fino supervisado con 118.449 pares balanceados que incluyen negativos duros, construidos a partir del dataset rlx-sdlc-memory-500k y orientados a memorias de contexto de ciclo de vida de desarrollo de software.

El entrenamiento se organizó en etapas: una etapa piloto v2 con 58.449 pares puros de ingeniería de software y una etapa v3 multi-dominio con 118.449 pares. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencias. La cuantización es dinámica a INT8 sobre ONNX, y el autor reporta paridad exacta de ranking frente a la referencia FP32 en Python (exact_rank_match = true), con una diferencia absoluta máxima de 0,86312 en los logits crudos sin calibrar.

## Capacidades

- Reordenación de pares consulta-documento mediante puntuación de cross-encoder.
- Recuperación semántica orientada a memorias y contexto de SDLC (código, incidencias, documentación técnica).
- Soporte bilingüe inglés y vietnamita, con evaluación separada por idioma y en mezcla.
- Ejecución offline en Rust mediante FastEmbed 7.8, sin llamadas de red.
- Integración en pipelines de búsqueda como segunda fase tras un recuperador bi-encoder.
- Puntuación con logits crudos, apta para ordenar pero no calibrada como probabilidad.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Reordenación en búsqueda de código interna: tras recuperar candidatos con un índice vectorial, el cross-encoder puntúa cada par consulta-fragmento y reordena los resultados; su contexto de 512 tokens encaja con fragmentos de código y descripciones de incidencias.
- Memoria de contexto para asistentes de desarrollo: dentro de rlx, el modelo selecciona qué memorias previas del proyecto son relevantes para la consulta actual, usando el bundle combinado de 87,54 MB junto a rlx-jina-v2-small-sdlc.
- Herramientas CLI sin conexión: al ejecutarse vía FastEmbed en Rust, permite reordenación local en estaciones de trabajo sin GPU y sin enviar código a servicios externos.
- Pipelines de CI/CD: la latencia P50 de 25 ms en CPU permite insertar una etapa de reordenación en flujos automatizados de búsqueda de documentación o duplicados de incidencias sin penalizar el tiempo de ejecución.
- Soporte a equipos con contenido en vietnamita: el ajuste incluye pares en vi y la evaluación reporta Top-1 de 0,97 en vietnamita, útil para bases de conocimiento bilingües.
- Filtrado de resultados en documentación técnica: dado un conjunto de páginas candidatas, el modelo ordena por relevancia antes de presentarlas al usuario, reduciendo el ruido de la recuperación inicial.

## Benchmarks y rendimiento

Evaluación sobre private_test con 2.314 grupos no vistos de repositorios reservados:

| Variante | Pares de entrenamiento | Top-1 Acc | NDCG@10 | MRR | EN Top-1 (2.139 g) | VI Top-1 (100 g) | Mixed Top-1 (75 g) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline FP32 (jina-reranker-v1-turbo-en) | 0 | 0,6884 | 0,8733 | 0,8294 | 0,6704 | 0,9500 | 0,8533 |
| Stage 1 pilot v2 FP32 (SWE puro, 512 tok) | 58.449 | 0,9084 | 0,9650 | 0,9527 | 0,9023 | 0,9800 | 0,9600 |
| Stage 3 v3 FP32 (multi-dominio 500K) | 118.449 | 0,8531 | 0,9437 | 0,9239 | 0,8439 | 0,9700 | 0,9600 |
| Stage 3 v3 ONNX INT8 (275 grupos estratificados) | 118.449 | 0,9200 | 0,9695 | 0,9588 | 0,8500 | 0,9600 | 0,9600 |

Latencia en CPU (Apple M1 Pro), reordenación de 3 documentos: P50 = 25,09 ms, P95 = 41,99 ms. Paridad de ranking frente a la referencia FP32 en Python: coincidencia exacta de orden, con max_abs_diff de 0,86312 en logits sin calibrar.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto INT8 de 48,36 MB cabe en memoria RAM convencional (estimación inferior a 100 MB en ejecución).
- GPU recomendadas: no aplica para el pack INT8; el modelo base FP32 puede ejecutarse en cualquier GPU con al menos 1 GB de memoria.
- GPU de consumo: cabe en cualquier GPU de consumo, aunque el diseño apunta a CPU.
- Despliegue: FastEmbed 7.8 en Rust (vía rlx) y ONNX Runtime; el modelo base puede servirse con frameworks compatibles con ONNX o transformers.
- Latencia: P50 de 25,09 ms y P95 de 41,99 ms por reordenación de 3 documentos en Apple M1 Pro.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 (private_test) | Licencia | Formato |
|---|---|---:|---:|---|---|
| rlx-jina-v1-turbo-reranker-sdlc (INT8) | ~37,8 M | 512 | 0,9200 | Apache 2.0 | ONNX INT8 |
| jina-reranker-v1-turbo-en (FP32) | ~37,8 M | 512 | 0,6884 | Apache 2.0 | safetensors |
| Stage 1 pilot v2 FP32 (mismo autor) | ~37,8 M | 512 | 0,9084 | Apache 2.0 | FP32 |

La comparación se limita a variantes del mismo backbone porque la información disponible no incluye otros rerankers de referencia. El ajuste fino eleva el Top-1 del baseline de 0,6884 a 0,9200 en la variante INT8, con mejora especialmente marcada en inglés (0,6704 a 0,8500). La etapa piloto v2 obtiene mejor Top-1 global en FP32 (0,9084) que la v3 FP32 (0,8531), aunque la v3 amplía la cobertura multi-dominio.

## Limitaciones y advertencias

- Los logits son crudos y no calibrados: no deben interpretarse como probabilidades sin un paso de calibración.
- El ajuste se centra en inglés y vietnamita; el rendimiento en castellano u otros idiomas no está evaluado.
- La ventana de 512 tokens limita la longitud de los documentos; fragmentos más largos deben truncarse o dividirse.
- El ajuste fino sobre un dataset específico de SDLC puede reducir la generalización a otros dominios frente al modelo base.
- La evaluación INT8 se realizó sobre 275 grupos estratificados, un subconjunto menor que los 2.314 del test completo; la comparación entre variantes no es estrictamente homogénea.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de ordenación errónea en consultas fuera de distribución.
- Licencia Apache 2.0 permite uso comercial; conviene conservar los avisos de atribución del modelo base.
- El pack está diseñado para FastEmbed en Rust; su uso fuera de ese entorno requiere validar la compatibilidad ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niko0xdev/rlx-jina-v1-turbo-reranker-sdlc
- Dataset de ajuste: https://huggingface.co/datasets/niko0xdev/rlx-sdlc-memory-500k
- Repositorio rlx: https://github.com/niko0xdev/rlx
- Modelo base: https://huggingface.co/jinaai/jina-reranker-v1-turbo-en
