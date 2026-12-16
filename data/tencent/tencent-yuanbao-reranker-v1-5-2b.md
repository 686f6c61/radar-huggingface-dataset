# tencent/Tencent-Yuanbao-Reranker-v1.5-2B

## Resumen

Tencent-Yuanbao-Reranker-v1.5-2B es un modelo reranker denso de tipo cross-encoder, desarrollado por Tencent, que puntúa pares consulta-documento para ordenar resultados de recuperación de información. Se obtiene podando estructuralmente el checkpoint Yuanbao-Reranker v1 (4.022B, 36 capas) en tres ejes simultáneos: anchura de la FFN, grupos de cabezas GQA y profundidad, y recuperando después la calidad de ranking mediante un objetivo de entrenamiento consciente de la tarea.

El resultado es un modelo de 2.370B parámetros con arquitectura Qwen3 densa estándar, sin máscaras ni kernels personalizados, que carga con la ruta normal de `transformers` y se sirve en cualquier stack compatible con Qwen3. La relevancia se calcula como la probabilidad del token "yes" frente a "no" en la última posición real del prompt, lo que permite usarlo como puntuador punto a punto dentro de pipelines de búsqueda o RAG.

Su interés actual radica en que ofrece un reranker compacto (4.41 GiB en bfloat16) con contexto de hasta 8192 tokens y soporte multilingüe (inglés, chino y otros idiomas), pensado para desplegarse en infraestructura modesta sin renunciar a la calidad de un modelo fuente de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (decoder-only, GQA) |
| Parametros totales | 2.370.212.864 (2.370B, embedding atado contado una vez) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (usado en la evaluacion del autor) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | tencent-yuanbao-reranker-license (licencia "other") |
| Formato de pesos | safetensors (4.41 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Yuanbao-Reranker v1 (4.022B, 36 capas, FFN de 9728, atencion Q32/KV8) y se poda estructuralmente: la FFN intermedia baja de 9728 a 8192, las cabezas pasan de Q32/KV8 a Q24/KV6 manteniendo el ratio G = 4, y la profundidad se reduce de 36 a 24 capas (prefijo contiguo, descartando el sufijo). El tamano oculto (2560) y la dimension de cabeza (128) no cambian, y el vocabulario es de 151.669 tokens.

Tras la poda, el modelo conserva el 58.93% de los parametros del fuente, el 54.55% de los FLOPs lineales y el 54.20% de los FLOPs del decoder con T = 2048. La recuperacion de calidad se realiza con un objetivo consciente de ranking a la profundidad completa del modelo fuente, junto con destilacion de conocimiento (segun las etiquetas de la model card). La poda de cabezas elimina un 6.2% adicional de parametros respecto al objetivo de poda solo de FFN y capas (2.527B) a cambio de 0.55 puntos medios.

El prompt de inferencia sigue el formato v1 de Yuanbao-Reranker: bloque de sistema que instruye a responder "yes" o "no", seguido de los campos `<Instruct>`, `<Query>` y `<Document>` separados por lineas en blanco, y un bloque de razonamiento vacio (etiquetas think) antes de la posicion de lectura. Los logits de relevancia se leen en la ultima posicion real del prompt, que es exactamente la posicion cuyo siguiente token fue la respuesta durante el entrenamiento.

## Capacidades

- Puntuacion de relevancia consulta-documento (text-ranking) en modo pointwise: devuelve P(yes) por par.
- Cross-encoder: procesa consulta y documento conjuntamente, no como bi-encoder.
- Ordenacion de resultados: la probabilidad es monotona en el margen z_yes - z_no, por lo que ordenar por margen o por probabilidad produce el mismo ranking.
- Instrucciones personalizables por consulta mediante el campo `<Instruct>` (por defecto, recuperacion de pasajes relevantes para una busqueda web).
- Capacidad multilingue declarada (ingles, chino y multilingue).
- Contexto de hasta 8192 tokens por par consulta-documento.
- Procesamiento por lotes con padding a cualquier lado (la mascara de atencion selecciona la ultima posicion real).
- No dispone de tool calling, modo agente ni generacion libre de texto: es un puntuador, no un generador.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un bi-encoder, el modelo reordena los candidatos con puntuaciones P(yes) y se conservan los N mejores antes de alimentar al LLM generador; su contexto de 8192 tokens permite pasajes largos.
- Busqueda web y empresarial: ordenar resultados de un indice invertido o vectorial usando instrucciones especificas por consulta (por ejemplo, "recupera pasajes que respondan a la consulta") para adaptar el criterio de relevancia.
- Filtrado de documentos por umbral: descartar pasajes con P(yes) por debajo de un umbral calibrado antes de la etapa de generacion, reduciendo coste y alucinaciones en el LLM final.
- Atencion al cliente con base de conocimiento: seleccionar los articulos de ayuda mas relevantes para la pregunta del usuario en un sistema de FAQ automatizado, con soporte para consultas en ingles y chino.
- Evaluacion de calidad de recuperacion: puntuar pares consulta-documento etiquetados para medir o monitorizar el rendimiento de un sistema de busqueda en produccion.
- Deduplicacion y ordenacion de candidatos en motores de recomendacion de contenido textual: priorizar items textuales segun su afinidad con la consulta o el perfil expresado en texto.
- Despliegue en infraestructura modesta: al ser un modelo denso de 2.37B en bfloat16 (4.41 GiB), puede servirse en una unica GPU consumer de gama alta para reranking de baja latencia en entornos con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de cinco paneles y cifras medias de perdida de calidad por la poda de cabezas (0.55 puntos medios), pero los valores concretos de los benchmarks no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.5-5 GiB en bfloat16 (pesos de 4.41 GiB mas activaciones y cache KV para 8192 tokens); en cuantizacion de 8 bits rondaria los 2.5-3 GiB y en 4 bits alrededor de 1.5-2 GiB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para serving de alto throughput; RTX 4090, RTX 3090 o A10G son suficientes para inferencia en produccion moderada.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16 (RTX 3060 Ti/3070 en adelante); con cuantizacion podria caber en GPUs de 6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (ruta estandar, sin `trust_remote_code`), y cualquier stack compatible con Qwen3 (vLLM, TGI, llama.cpp/Ollama si se generan GGUF). El modelo no usa kernels personalizados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tencent-Yuanbao-Reranker-v1.5-2B | 2.370B | 8192 tokens | Cross-encoder pointwise | tencent-yuanbao-reranker-license | Hugging Face |
| Yuanbao-Reranker v1 (fuente) | 4.022B | no disponible | Cross-encoder pointwise | no disponible | Hugging Face |
| Yuanbao-Reranker-8B | 8B (aprox.) | no disponible | Cross-encoder pointwise | no disponible | Hugging Face (Yuanbao-Search) |

La comparativa con rerankers de otros fabricantes (BGE-reranker, Cohere Rerank, Jina Reranker) no esta disponible en la informacion proporcionada. Frente a su modelo fuente, el v1.5-2B reduce parametros en un 41% y FLOPs del decoder en un 46% a T = 2048, con una perdida media de calidad documentada de 0.55 puntos por la poda de cabezas.

## Limitaciones y advertencias

- Riesgo de puntuaciones sin sentido si el prompt no respeta el formato exacto: cualquier otro final del turno del asistente (por ejemplo, cuatro saltos de linea sin el bloque think) desplaza la posicion de lectura a una posicion no vista en entrenamiento y no lanza ningun error.
- Omitir las etiquetas `<Instruct>`, `<Query>` o `<Document>` degrada la puntuacion de forma mas leve pero igualmente incorrecta.
- La lectura de logits debe hacerse en la ultima posicion real del prompt (seleccionada con la mascara de atencion), no asumiendo `-1`; con padding a la derecha, `-1` apunta a un token de relleno.
- Modelo especializado en ranking: no es un generador de texto ni soporta tool calling o razonamiento multi-paso; usarlo fuera de su tarea produce resultados no validos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado principalmente en ingles y chino, el rendimiento en otros idiomas puede ser inferior.
- Restricciones de licencia: la licencia tencent-yuanbao-reranker-license es de tipo "other"; deben revisarse los terminos del archivo LICENSE antes de cualquier uso comercial.
- La evaluacion publicada se realizo con el prompt exacto de la model card a 8192 tokens; cambios en la plantilla invalidan la comparabilidad de las puntuaciones.
- No se han publicado datos de cuantizacion oficiales ni benchmarks detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-2B
- Modelo fuente relacionado: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Web de Tencent: https://www.tencent.com/
- Wikipedia (Tencent): https://en.wikipedia.org/wiki/Tencent
