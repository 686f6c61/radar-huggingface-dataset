# ozymandias211/bge-reranker-v2-m3-coreml-int8

## Resumen

bge-reranker-v2-m3-coreml-int8 es una conversión a Core ML del modelo de reranking BAAI/bge-reranker-v2-m3, publicada por el usuario ozymandias211. No se trata de un modelo nuevo ni de un entrenamiento propio: es un artefacto de despliegue que empaqueta el checkpoint original de BAAI en formato `mlpackage` con cuantización lineal de pesos a int8 (8 bits, simétrica, por canal), partiendo del paquete fp16 de arlenecc. El objetivo es ejecutar un cross-encoder de reranking en hardware Apple, aprovechando la Neural Engine, sin depender de frameworks de servidor como PyTorch o vLLM.

El modelo base, bge-reranker-v2-m3, es un cross-encoder basado en XLM-RoBERTa que puntúa pares consulta-documento para reordenar resultados de recuperación en pipelines RAG y búsqueda semántica. Esta conversión mantiene esa función: recibe `input_ids` y `attention_mask` con forma `[1, 512]` y devuelve un único logit en escala Float32, útil solo para ordenar candidatos, no como probabilidad calibrada.

La relevancia de esta ficha es acotada pero concreta: permite integrar reranking multilingüe en aplicaciones macOS/iOS nativas con un paquete de 0,6 GB y latencias del orden de 0,7-1,3 segundos para lotes de 10-20 pasajes en un Apple M2. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, y con mediciones realizadas en un único host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (XLM-RoBERTa) convertido a Core ML `mlprogram` |
| Parametros totales | no disponible (pesos cuantizados a int8: 569.861.760 bytes en `weight.bin`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado y padding fijos) |
| Tipos de cuantizacion | int8 lineal simetrica, granularidad por canal (`linear_symmetric`, `per_channel`) |
| Idiomas soportados | no disponible en la model card (el modelo base XLM-R es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `mlpackage` (sin compilar); tokenizer no incluido |

## Arquitectura y entrenamiento

El artefacto es un `mlprogram` de Core ML generado con coremltools a partir del paquete fp16 de arlenecc, que a su vez deriva del checkpoint BAAI/bge-reranker-v2-m3 (revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`). La cuantización se aplica con `cto.linear_quantize_weights` sobre las capas lineales, en modo simétrico int8 con granularidad por canal, y se guarda como `variant_int8_linear.mlpackage`. El paquete final incluye `Manifest.json`, `model.mlmodel` (316.240 bytes) y `weight.bin` (569.861.760 bytes).

No hay información sobre el entrenamiento original en la model card: no se indican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado. Lo que sí documenta el autor es el perfilado de ejecución: 582 de 595 operaciones quedan planificadas para la Neural Engine (frente a 0 de 595 en el paquete fp16), lo que explica la mejora de latencia en hardware Apple. La interfaz es rígida: entrada `input_ids` y `attention_mask` de tipo Int32 con forma `[1, 512]`, layout de par XLM-R `<s> query </s></s> doc </s>`, y salida `var_1787` de tipo Float32 con forma `[1, 1]`.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder: produce un logit por par, válido únicamente para ordenar candidatos.
- Procesamiento multilingüe heredado del modelo base XLM-RoBERTa, aunque la model card no enumera los idiomas concretos.
- Ejecución en Neural Engine de Apple mediante Core ML, con 582 de 595 operaciones planificadas para dicho acelerador.
- Entrada de hasta 512 tokens por par, con truncado y padding fijos gestionados por el llamador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es un modelo de scoring, no generativo.
- No dispone de modo thinking, visión ni audio.
- No incluye tokenizer: debe obtenerse `tokenizer.json` del checkpoint fuente.

## Casos de uso

- Reranking en pipelines RAG sobre macOS: tras una recuperación inicial con un modelo bi-encoder, este cross-encoder reordena los 10-50 candidatos según relevancia real consulta-documento, con latencias de 741,8 ms para 10 pasajes de 500 tokens en un M2.
- Búsqueda semántica en aplicaciones iOS/macOS nativas: al ser un `mlpackage` compilable en dispositivo con `MLModel.compileModel(at:)`, se puede empaquetar en una app y ejecutar sin servidor ni conexión de red.
- Asistentes de documentación offline: para un corpus local indexado, el modelo reordena fragmentos recuperados y mejora la precisión del contexto entregado al LLM generativo, todo en local.
- Filtrado de resultados en herramientas de escritorio: integración en clientes de correo, notas o gestores de archivos que necesiten ordenar coincidencias por relevancia semántica sin salir del dispositivo.
- Evaluación de calidad de recuperación: el logit permite comparar configuraciones de retrieval (chunking, embeddings, filtros) midiendo nDCG@5 sobre conjuntos de prueba, como hace el autor con sus cuatro conjuntos.
- Prototipado rápido en investigación: al ser un artefacto Core ML ligero (0,6 GB) y con licencia Apache-2.0, sirve para validar hipótesis de reranking en entornos Apple antes de invertir en infraestructura GPU.
- Privacidad por diseño: al ejecutarse íntegramente en el dispositivo, es apto para dominios con datos sensibles (legal, sanitario) donde no se permite enviar consultas a servicios externos.

## Benchmarks y rendimiento

El autor publica mediciones de nDCG@5 comparando el paquete fp16 de origen con este paquete int8, realizadas el 2026-12-07 en un único host (Mac14,2, Apple M2, 24 GB, macOS 27.3):

| Medicion | Paquete fp16 | Este paquete int8 |
|---|---:|---:|
| nDCG@5, conjunto sintetico (400 consultas) | 0,886 | 0,886 |
| nDCG@5, conjunto sensible (90 consultas) | 0,868 | 0,868 |
| nDCG@5, conjunto real (33 consultas) | 0,950 | 0,946 |
| nDCG@5, conjunto duro (300 consultas) | 0,969 | 0,970 |
| Mismo pasaje top que el paquete fp16 | no aplica | 813 de 823 |
| Operaciones planificadas en Neural Engine | 0 de 595 | 582 de 595 |
| Tiempo medio, 10 pasajes de 500 tokens, Neural Engine | no comparable | 741,8 ms |
| Tiempo medio, 20 pasajes de 500 tokens, Neural Engine | no comparable | 1.272,6 ms |

El autor indica que ninguna consulta produjo error, puntuación no finita ni puntuación constante. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria unificada de Apple Silicon. El paquete ocupa 0,6 GB en disco y los pesos int8 suman 569.861.760 bytes.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores) con Neural Engine; las mediciones se hicieron en un M2 con 24 GB.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML nativo (`MLModel.compileModel(at:)` en dispositivo); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 741,8 ms para 10 pasajes de 500 tokens y 1.272,6 ms para 20 pasajes de 500 tokens, en el host medido.
- Throughput: no disponible más allá de los tiempos medios anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ozymandias211/bge-reranker-v2-m3-coreml-int8 | no disponible (pesos int8 de 570 MB) | 512 tokens | Core ML `mlpackage` | Apache-2.0 | Hugging Face, 0 descargas |
| arlenecc/bge-reranker-v2-m3-coreml (fp16) | no disponible | 512 tokens | Core ML `mlpackage` | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible en esta ficha | no disponible en esta ficha | safetensors (PyTorch) | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, otros cross-encoders como bge-reranker-large o mxbai-rerank) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de conversión, no modelo entrenado: cualquier limitación del checkpoint BAAI/bge-reranker-v2-m3 se hereda sin cambios.
- Contexto fijo de 512 tokens: consultas o documentos más largos se truncan, lo que puede degradar la relevancia en pasajes extensos.
- Salida no calibrada: el logit `var_1787` sirve solo para ordenar; no debe interpretarse como probabilidad ni usarse con umbrales absolutos sin calibración previa.
- Tokenizer no incluido: hay que descargar `tokenizer.json` de la revisión concreta del checkpoint fuente, lo que introduce un paso manual y un riesgo de desalineación.
- Paquete sin compilar: requiere `MLModel.compileModel(at:)` en el dispositivo antes del primer uso.
- Interfaz rígida: formas fijas `[1, 512]` y nombres de tensor específicos (`var_1787` en lugar de `logits`), lo que rompe la compatibilidad directa con código escrito para el paquete fp16.
- Mediciones en un único host (Mac14,2, M2, 24 GB, macOS 27.3): los tiempos y la precisión pueden variar en otro hardware o versión de sistema.
- Sin datos de sesgos, alucinación o cobertura idiomática en la model card; el modelo base es multilingüe, pero no se documenta el rendimiento por idioma.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia del checkpoint fuente y del paquete fp16 intermedio.
- Cero descargas y cero likes: no hay validación comunitaria ni evidencia de uso en producción.
- No apto para generación de texto, tool calling ni agentes; usarlo fuera de la tarea de ranking producirá resultados sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozymandias211/bge-reranker-v2-m3-coreml-int8
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Licencia del modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3/blob/main/LICENSE
- Paquete fp16 de origen: https://huggingface.co/arlenecc/bge-reranker-v2-m3-coreml
- Documentación de coremltools: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
