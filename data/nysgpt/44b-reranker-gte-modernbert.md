# NYSgpt/44b-reranker-gte-modernbert

## Resumen

El modelo `NYSgpt/44b-reranker-gte-modernbert` es un cross-encoder de reordenamiento (reranker) para recuperacion de informacion, afinado a partir de `Alibaba-NLP/gte-reranker-modernbert-base` mediante la libreria `sentence-transformers`. Lo publica el usuario NYSgpt y esta orientado a la puntuacion de relevancia de pares consulta-documento, con enfasis declarado en documentos cientificos y revision por pares. Al ser un cross-encoder, recibe simultaneamente consulta y pasaje y devuelve una puntuacion de relevancia, lo que lo hace adecuado para la segunda etapa de un pipeline de busqueda (recuperacion inicial seguida de reranking).

El modelo se apoya en la arquitectura ModernBERT, un transformer encoder con atencion de contexto largo, y cuenta con 149.605.633 parametros segun los metadatos del Hub, con un repositorio de 0,6 GB en formato safetensors. Su relevancia actual radica en que los rerankers basados en ModernBERT ofrecen una alternativa eficiente en coste computacional a los cross-encoders basados en BERT clasico para tareas de ranking en dominios tecnicos, y este afinado concreto apunta a literatura cientifica.

La ficha se elabora con la informacion disponible en la tarjeta del Hub; el modelo tiene acceso restringido (gated) y muy poca traccion publica (0 descargas, 2 likes en el momento de la consulta), por lo que faltan datos de entrenamiento, benchmarks y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, cross-encoder para ranking) |
| Parametros totales | 149.605.633 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ModernBERT soporta hasta 8192 tokens en su configuracion base; valor exacto de este afinado no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-nc-4.0 (uso no comercial) |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |
| Modelo base | Alibaba-NLP/gte-reranker-modernbert-base |
| Tamano del repositorio | 0,6 GB |
| Acceso | Restringido (gated) |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT, la arquitectura encoder de Alibaba-NLP que introduce atencion de contexto largo (hasta 8192 tokens), rotary positional embeddings y mejoras de eficiencia frente a BERT clasico. Al tratarse de un reranker, la cabeza de clasificacion puntua la relevancia de un par (consulta, pasaje) en lugar de generar representaciones independientes, lo que tipicamente mejora la precision del ranking a costa de mayor coste de inferencia respecto a bi-encoders.

No se dispone de informacion sobre el dataset de afinado, el numero de tokens de entrenamiento, la composicion de los datos ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por contrastive ranking. Los tags indican especializacion en `scientific-documents`, `information-retrieval` y `peer-review`, lo que sugiere un ajuste orientado a literatura cientifica, pero no se detallan los corpus concretos ni el procedimiento de minado de negativos.

## Capacidades

- Puntuacion de relevancia consulta-documento mediante cross-encoder (pipeline `text-ranking`).
- Reordenamiento de resultados en pipelines de recuperacion de informacion (segunda etapa de reranking).
- Especializacion declarada en documentos cientificos, revision por pares e informacion academica.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face, lo que facilita su despliegue como servicio de ranking.
- Integracion con la libreria `sentence-transformers` mediante la clase `CrossEncoder`.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Tool calling, agentes, vision, audio y modo de razonamiento: no aplican a un modelo de ranking.

## Casos de uso

- Busqueda academica en repositorios de articulos: el modelo reordena los candidatos recuperados por un retriever (BM25 o bi-encoder) puntuando pares consulta-resumen o consulta-fragmento, mejorando la precision en la primera pagina de resultados gracias a su especializacion en literatura cientifica.
- Revision sistematica y scoping reviews: se usa para priorizar articulos candidatos frente a una pregunta de investigacion estructurada, reduciendo el numero de documentos que un revisor humano debe examinar.
- Asistente de revision por pares: dado un manuscrito y una consulta sobre trabajos relacionados, el reranker ordena las referencias mas pertinentes para que el revisor las consulte primero.
- Motor de busqueda interna en plataformas editoriales: integrado en la segunda etapa de un pipeline de recuperacion para ordenar resultados de busqueda en catalogos de revistas y preprints.
- RAG sobre documentacion cientifica: como etapa de reranking entre la recuperacion vectorial y la generacion, seleccionando los fragmentos mas relevantes para el contexto del modelo generador y reduciendo alucinaciones por contexto irrelevante.
- Deduplicacion y agrupacion de citas: puntuando pares de fragmentos para identificar pasajes muy relacionados dentro de un corpus, util en herramientas de gestion bibliografica.
- Filtrado de alertas bibliograficas: ordenar notificaciones de nuevos articulos segun su relevancia para los intereses declarados de un investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149,6 M de parametros en fp32 se requieren aproximadamente 0,6 GB de pesos; en fp16/bf16 unos 0,3 GB; en int8 unos 0,15 GB. A esto hay que sumar memoria para activaciones y batch, que crece con la longitud de contexto (hasta 8192 tokens en ModernBERT).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16 con batches moderados; GPU de datacenter (A100, H100, L40S) solo son necesarias para alto throughput o contextos muy largos con batches grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para volumenes bajos.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `text-embeddings-inference` (compatible segun los tags), endpoints de Hugging Face, y servidores propios con ONNX o PyTorch. No se declara soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser un cross-encoder, el coste escala con el numero de pares consulta-documento a puntuar, por lo que el throughput depende del batch y de la longitud de los pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NYSgpt/44b-reranker-gte-modernbert | 149,6 M | No disponible (base ModernBERT hasta 8192) | Cross-encoder reranker, dominio cientifico | cc-by-nc-4.0 | Gated en Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base | ~149 M (base) | Hasta 8192 tokens | Cross-encoder reranker general | Apache-2.0 (segun modelo base) | Publico en Hugging Face |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | Cross-encoder reranker general | MIT | Publico en Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568 M | 8192 tokens | Cross-encoder reranker multilingue | Apache-2.0 | Publico en Hugging Face |

Nota: los datos de los modelos comparables provienen de conocimiento general de la comunidad y no de la informacion proporcionada en esta busqueda; deben verificarse en sus tarjetas respectivas. El modelo objeto de esta ficha es un afinado del primero de la tabla, por lo que hereda su arquitectura y tamano.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa; no es apta para productos o servicios de pago.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a despliegues automatizados.
- No se declaran idiomas soportados; el rendimiento fuera del ingles (idioma dominante en literatura cientifica y en el modelo base) es incierto.
- No hay benchmarks publicados ni evaluacion en dominios distintos al cientifico; el rendimiento en otros dominios (legal, financiero, web general) no esta validado.
- Al ser un cross-encoder, la latencia crece linealmente con el numero de candidatos a reordenar; no es adecuado como retriever de primera etapa sobre corpus grandes.
- Riesgo de sesgo heredado del modelo base y de los datos de afinado, no documentado.
- La tarjeta no detalla el dataset de entrenamiento ni el procedimiento de negativos, lo que dificulta evaluar riesgos de sobreajuste al dominio cientifico.
- Traccion muy baja (0 descargas, 2 likes): no hay evidencia comunitaria de robustez en produccion.
- No se declara soporte de cuantizacion ni formatos GGUF, lo que limita opciones de despliegue en entornos con llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/NYSgpt/44b-reranker-gte-modernbert
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Libreria sentence-transformers: https://www.sbert.net/
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
