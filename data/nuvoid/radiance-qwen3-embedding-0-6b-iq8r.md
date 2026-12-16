# nuvoid/radiance-qwen3-embedding-0.6b-iq8r

## Resumen

`nuvoid/radiance-qwen3-embedding-0.6b-iq8r` es una conversión al contenedor RAD2 del motor Radiance del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B` de Alibaba Qwen, publicado bajo licencia Apache-2.0. No es un modelo nuevo: es una reempaquetado con cuantización selectiva de las capas feed-forward (FFN) a int8, manteniendo el resto de la red en bf16, para su despliegue en el runtime Radiance 2.9.0.

El modelo base es un transformer de 0,6 mil millones de parámetros orientado a generación de embeddings de texto y reranking, con pooling de último token y una ventana de contexto declarada en la configuración de servicio de 32.768 tokens. La conversión aplica la receta `qwen3-retrieval-ffn-iq8r-rtn`, que rota las matrices `gate_up` y `ffn_down` con una transformada de Hadamard de 128 elementos (`fwht128`) y las cuantiza a int8 con grupos de 128 y escalas bf16 por fila, sin datos de calibración.

Su relevancia es práctica: reduce el peso del checkpoint a 892,61 MiB (935.968.768 bytes) frente a los aproximadamente 1,2 GB del modelo original en bf16, con un error de cuantización máximo declarado de 6,35e-03 según el informe top-20 del autor, y lo empaqueta en un formato listo para servir embeddings vía API compatible con `/v1/embeddings`. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (arquitectura declarada `qwen3`, variante `qwen3_embed`) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado como `max-model-len` en el ejemplo de servicio) |
| Tipos de cuantizacion | IQ8R en FFN: int8 con grupos de 128 y rotación Hadamard fwht128, escalas bf16 por fila; proyecciones de atención, tabla de tokens, normas y filas de score en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor RAD2 (`.rad`) del motor Radiance; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint es una conversión directa de `Qwen/Qwen3-Embedding-0.6B` en el commit `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`, realizada el 16 de diciembre de 2026 con la herramienta `rad-convert` de `stilldeadcode/radiance:2.9.0` y la receta `qwen3-retrieval-ffn-iq8r-rtn.recipe`. La arquitectura subyacente es un transformer denso de Qwen3 adaptado a recuperación: el flag `retrieval.type=embedding` marca el checkpoint como modelo de embeddings en lugar de generativo, y el pooling se realiza sobre el último token.

La innovación técnica de esta conversión es la cuantización IQ8R aplicada exclusivamente a las capas FFN. Cada matriz `gate_up` y `ffn_down` se transforma con una Hadamard de 128 elementos antes de cuantizar a int8 con grupos de 128 y búsqueda de escala por redondeo al más cercano (`rule=search`), sin calibración. El descriptor de cuantización `w8a8_ffn_fwht128` es obligatorio para que la arquitectura `qwen3_embed` declare correctamente la ruta de activación int8 en el tronco. El autor no documenta datos de entrenamiento propios ni procesos de RLHF o DPO: todo el entrenamiento corresponde al modelo original de Qwen, no disponible en esta ficha.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información (retrieval).
- Reranking de documentos, según la descripción de la arquitectura `qwen3_embed` ("text embeddings and reranking").
- Pooling de último token, adecuado para representaciones de secuencias completas.
- Ventana de contexto de hasta 32.768 tokens en la configuración de servicio de ejemplo.
- Servicio vía API HTTP compatible con el endpoint `/v1/embeddings` del motor Radiance.
- Soporte de tensor parallelism configurable (`tp: 1` en el ejemplo, por lo que cabe en una sola GPU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles; el checkpoint está marcado explícitamente como modelo de recuperación, no generativo.

## Casos de uso

- Búsqueda semántica en bases documentales: el modelo genera vectores densos para indexar y consultar corpus de hasta 32.768 tokens por fragmento, con un checkpoint de menos de 1 GB que cabe en cualquier GPU de consumo.
- Reranking en pipelines RAG: la arquitectura `qwen3_embed` declara soporte de reranking, por lo que puede reordenar los candidatos recuperados por un retriever inicial antes de pasarlos al modelo generador.
- Deduplicación y agrupación de documentos: los embeddings permiten calcular similitud coseno entre textos largos para detectar duplicados o agrupar por temática en procesos batch.
- Motor de recomendación de contenido: representar ítems y consultas de usuario en el mismo espacio vectorial para recuperar ítems relevantes con baja latencia.
- Clasificación zero-shot por prototipos: comparar el embedding de un texto contra embeddings de etiquetas predefinidas para asignar categorías sin entrenamiento adicional.
- Servicio de embeddings en producción con Radiance: el contenedor `.rad` se despliega directamente en el motor con `fleet.yaml`, con `max-num-seqs: 32` y `tp: 1`, exponiendo `/v1/embeddings` para integrarse en aplicaciones existentes.
- Filtrado de spam o moderación semántica: comparar mensajes contra embeddings de ejemplos conocidos de abuso para puntuar similitud en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico es el error de cuantización máximo declarado por el autor: 6,35e-03 (informe top-20). No se proporcionan métricas de MTEB, retrieval o reranking para esta conversión ni comparaciones con el modelo original en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 892,61 MiB (935.968.768 bytes) en disco; en memoria, con overhead del runtime y buffers de activación para contexto de 32.768 tokens, se estima un rango de 1,5 a 3 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el ejemplo de servicio usa `tp: 1`, por lo que no requiere multi-GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en GPUs de datacenter (A100, H100) con uso muy bajo de memoria.
- Opciones de despliegue: exclusivamente el motor Radiance 2.9.0 con el contenedor RAD2; no hay pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-qwen3-embedding-0.6b-iq8r | 0,6B | 32.768 tokens (config. servicio) | RAD2 | Apache-2.0 | Solo motor Radiance |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | No disponible en esta ficha | Safetensors (formato original) | Apache-2.0 | Hugging Face, ecosistema estándar |
| Alternativas de embeddings de ~0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo original `Qwen/Qwen3-Embedding-0.6B`: misma arquitectura, mismos parámetros y misma licencia, pero la conversión IQ8R reduce el tamaño en disco a 892,61 MiB y la restringe al runtime Radiance. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo es utilizable con el motor Radiance 2.9.0 o superior; no es compatible con vLLM, llama.cpp, Ollama, TGI ni con la librería `transformers` estándar.
- La cuantización IQ8R introduce un error máximo declarado de 6,35e-03 en las capas FFN; no se han publicado evaluaciones que cuantifiquen el impacto en métricas de retrieval o reranking frente al modelo en bf16.
- El repositorio no registra descargas ni likes, y el autor no publica benchmarks ni evaluación independiente; el uso en producción debería validarse con datos propios.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe del modelo base Qwen3-Embedding no se detalla en la información proporcionada.
- Riesgo de sesgo y alucinación: no evaluado para esta conversión; al ser un modelo de embeddings, el riesgo se traslada a sesgos en la recuperación (sesgo de representación en el espacio vectorial).
- Licencia Apache-2.0 heredada del modelo original: permite uso comercial con atribución, pero el autor no añade garantías ni soporte.
- La fecha de conversión (16 de diciembre de 2026) y la versión del motor (2.9.0) implican que cambios futuros en Radiance podrían afectar la compatibilidad del descriptor de cuantización `w8a8_ffn_fwht128`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-qwen3-embedding-0.6b-iq8r
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio del motor Radiance: `stilldeadcode/radiance` (versión 2.9.0, referenciada en la model card; no se proporciona URL directa)
- Checksum SHA-256 del contenedor: `2d090798a9a2a3fe42119272246d18000a7b3a0fb70ed21f2c87a0eba578135e` (también en `qwen3-embedding-0.6b-iq8r.rad.sha256` dentro del repositorio)
