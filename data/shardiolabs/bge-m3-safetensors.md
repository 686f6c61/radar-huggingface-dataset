# shardiolabs/bge-m3-safetensors

## Resumen
`shardiolabs/bge-m3-safetensors` es un reempaquetado sin pérdidas de los pesos densos de `BAAI/bge-m3` en formato `safetensors`, publicado por el usuario shardiolabs. No se trata de un modelo nuevo ni de un fine-tune: es una conversión del archivo original `pytorch_model.bin` (revisión fijada `5617a9f61b028005a4858fdac845db406aefb181`) a `model.safetensors`, pensada para motores de inferencia de embeddings que solo aceptan pesos en ese formato.

El modelo subyacente es un encoder basado en XLM-RoBERTa con 567.754.752 parámetros, orientado a `feature-extraction` y empaquetado como pipeline de `sentence-transformers`. El repositorio conserva únicamente los pesos del encoder denso, los archivos del tokenizador y los metadatos de pooling; se han omitido las cabezas sparse (`sparse_linear.pt`) y ColBERT (`colbert_linear.pt`) del repositorio original.

Su relevancia práctica es acotada pero clara: permite cargar bge-m3 en entornos que exigen `.safetensors` por seguridad o compatibilidad (por ejemplo, ciertos servidores de text-embeddings-inference), con paridad bit a bit verificada frente al original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-26.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 2.271.064.456 bytes) |

Otros datos técnicos disponibles: 391 tensores, todos en `torch.float32`; SHA-256 del artefacto `993b2248881724788dcab8c644a91dfd63584b6e5604ff2037cb5541e1e38e7e`; tamaño del repositorio 2,3 GB; modelo base `BAAI/bge-m3`.

## Arquitectura y entrenamiento
El modelo subyacente emplea una arquitectura de encoder transformer del tipo XLM-RoBERTa con 567,7 millones de parámetros. Esta ficha describe un reempaquetado: no hubo entrenamiento ni fine-tuning adicionales por parte de shardiolabs, sino una conversión de formato desde `pytorch_model.bin` (float32) a `model.safetensors`, con paridad bit a bit comprobada (`max_abs_diff == 0.0` en los 391 tensores).

El detalle del entrenamiento original de bge-m3 (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) no se incluye en la información proporcionada. La model card solo confirma que la fuente es la revisión fijada `5617a9f61b028005a4858fdac845db406aefb181` de `BAAI/bge-m3`, bajo licencia MIT.

## Capacidades
- Generación de embeddings densos de texto para recuperación semántica (pipeline `feature-extraction`).
- Compatible con la librería `sentence-transformers`: incluye `1_Pooling/config.json`, `modules.json`, `sentence_bert_config.json` y `config_sentence_transformers.json`.
- Compatible con text-embeddings-inference según las etiquetas del repositorio (`text-embeddings-inference`, `endpoints_compatible`).
- Capacidades multilingües: los idiomas no están detallados en la información proporcionada.
- Búsqueda sparse y ColBERT multivector: no disponibles en este repositorio, porque se han omitido `sparse_linear.pt` y `colbert_linear.pt`.
- Tool calling, agentes, razonamiento multi-paso, visión y audio: no aplica, es un modelo de embeddings, no un modelo generativo.

## Casos de uso
- Búsqueda semántica en producción con motores que exigen `.safetensors`: el repo permite desplegar embeddings densos en servidores de text-embeddings-inference sin tener que convertir pesos en tiempo de despliegue.
- Pipelines de RAG con `sentence-transformers`: carga directa mediante `SentenceTransformer` y generación de vectores para indexación en bases vectoriales.
- Deduplicación y clustering de documentos: agrupar textos por similitud coseno con un encoder de 567,7 M de parámetros en float32.
- Sistemas de recomendación basados en contenido: representar ítems textuales (descripciones, reseñas) como vectores densos para calcular similitud.
- Filtrado de seguridad y moderación por similitud: comparar entradas de usuario contra un conjunto de ejemplos etiquetados usando embeddings.
- Evaluación offline de recuperadores: sustituir el checkpoint original por este repack sin cambios numéricos (`max_abs_diff == 0.0`) para garantizar resultados idénticos en benchmarks internos.
- Clasificación zero-shot basada en prototipos: comparar el embedding de un documento con embeddings de etiquetas o descripciones de clase.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento disponible es la verificación de paridad: `max_abs_diff == 0.0` en los 391 tensores frente a `BAAI/bge-m3@5617a9f61b028005a4858fdac845db406aefb181`, lo que implica resultados numéricamente idénticos al modelo original en inferencia de embeddings densos.

## Requisitos de hardware
- VRAM estimada: con pesos en float32 (567,7 M de parámetros), se requieren aproximadamente 2,3 GB solo para los pesos, más memoria para activaciones y batch; en float16/bfloat16 el modelo ocuparía en torno a 1,1 GB, aunque este repack está en `torch.float32`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en float32 con batches pequeños; para mayor throughput se recomiendan GPU de centro de datos como A100 o H100, aunque no son estrictamente necesarias.
- GPU de consumo: cabe en tarjetas consumer modernas (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090) sin problema en float32.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (etiqueta del repo) y, en general, cualquier motor que acepte formato `safetensors`. No consta soporte GGUF específico para este repo, aunque el modelo base bge-m3 dispone de conversiones comunitarias no incluidas aquí.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/bge-m3-safetensors (este repo) | 567.754.752 | no disponible | safetensors (solo encoder denso) | MIT | HF, 0 descargas |
| BAAI/bge-m3 (original) | no disponible en la info | no disponible | `pytorch_model.bin` + cabezas sparse y ColBERT | MIT | HF, modelo base de este repack |
| Alternativas de la misma categoría (encoders de embeddings densos multilingües) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Este repositorio no incluye las cabezas sparse (`sparse_linear.pt`) ni ColBERT (`colbert_linear.pt`): no permite recuperación híbrida sparse+densa ni multivector a partir de este repo.
- Los idiomas soportados no están documentados en la información proporcionada; el modelo base bge-m3 tiene capacidades multilingües, pero este repack no las detalla.
- La longitud de contexto máxima no está indicada en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-26: es un repack nuevo sin adopción ni validación comunitaria verificable.
- Los pesos están en float32: el consumo de memoria y disco es el doble que en fp16/bf16.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí existe riesgo de similitud engañosa en búsqueda semántica si no se calibra el umbral de similitud.
- Uso comercial: la licencia MIT lo permite, con la condición habitual de mantener el aviso de copyright y la licencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/shardiolabs/bge-m3-safetensors
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Revisión fijada del modelo base: `BAAI/bge-m3@5617a9f61b028005a4858fdac845db406aefb181` (sin enlace directo en la información proporcionada)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
