# tkhshtsh0917/torenia-4B-GGUF

## Resumen

torenia-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo torenia-4B, una familia de modelos japoneses disenados como "decision model" para tareas de busqueda, recuperacion y reranking de pasajes. Lo desarrolla el usuario tkhshtsh0917 y esta pensado para puntuar, uno a uno, pares pregunta-pasaje en japones, ordenando los resultados de recuperacion segun la probabilidad de que el pasaje responda al menos parcialmente a la pregunta.

El modelo no es un generador de texto conversacional al uso: expone una interfaz de decision propia (endpoint `/v1/systemone` sobre llama.cpp) que devuelve una puntuacion por par pregunta-pasaje. La version actual de los pesos es la v0.3.0, acompanada del codigo `torenia v0.8.1`. Ademas del ranking de relevancia, soporta una funcion en vista previa de revision de afirmaciones (asignar prioridad de comprobacion humana a claims segun su apoyo en el texto original).

Los pesos completos del modelo base suman 4.841.450.496 parametros, con una ventana maxima de 2.048 tokens (prompt y esquema incluidos). Se distribuye bajo licencia Apache 2.0, unicamente en japones, y el repositorio GGUF ocupa 68,8 GB con varias cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens incluyendo prompt y esquema (limite maximo; los inputs superiores deben rechazarse, no recortarse) |
| Tipos de cuantizacion | GGUF: Q8_0 (recomendada), Q4_K_M y BF16 citadas en la evaluacion; exportacion BF16 para Transformers |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y BF16 para Transformers (repo `tkhshtsh0917/torenia-4B`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base: no se especifican tipo de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. Lo que si se documenta es la interfaz de inferencia: el modelo no se usa con los pipelines estandar de Transformers (text-generation ni sequence-classification), sino mediante una interfaz de decision propia que recibe un estado con la pregunta y una lista de evidencias numeradas, y un conjunto de "questions" con tipo (`noul`), instrucciones y criterios booleanos. La respuesta se ordena por el campo `answers.q.noul` dentro de cada pregunta.

En la practica, el modelo evalua si un pasaje "responde explicitamente a al menos parte de la pregunta", lo que permite que un pasaje con una respuesta parcial quede por delante de otro que no responde nada. En la evaluacion de ranking de pasajes se menciona que el modelo de referencia Q8_0 puntuo 7.663 pasajes juzgados (1.594 positivos), aunque los resultados numericos no aparecen en la informacion proporcionada. Existe tambien una revision combinada (vista previa) que usa el mismo modelo para priorizar afirmaciones segun su apoyo en una o dos citas de la misma fuente.

## Capacidades

- Ranking de relevancia de pasajes en japones: puntua pares pregunta-pasaje y ordena los candidatos para revision humana.
- Seleccion de evidencia para dos requisitos: el modelo puede comprobar requisitos de forma independiente antes de usar un pasaje.
- Priorizacion de afirmaciones para revision (vista previa): ordena claims para verificacion humana; las puntuaciones bajas pueden indicar tanto evidencia ausente como contradiccion.
- Interfaz de decision propia: endpoint `/v1/systemone` en llama.cpp (probado con el build 13368), con entrada JSON que incluye estado y preguntas con criterios.
- Uso multi-pregunta con el mismo modelo cargado: relevancia de pasajes y orden de comprobacion de afirmaciones se manejan por separado.
- Sin capacidades documentadas de generacion libre, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- Multilingue: solo japones.

## Casos de uso

- Reranking en pipelines de busqueda y RAG en japones: tras una recuperacion inicial (BM25 o embeddings), se puntua cada pasaje candidato uno a uno con el endpoint de decision y se reordena por `answers.q.noul` antes de entregar el contexto a un generador.
- Revision humana asistida de resultados de busqueda: el modelo prioriza los pasajes con mayor probabilidad de responder a la pregunta, reduciendo el tiempo de inspeccion manual; los candidatos de baja posicion deben revisarse igualmente.
- Seleccion de evidencia para requisitos multiples: cuando una consulta exige dos datos (por ejemplo, dos fechas de apertura), el modelo permite comprobar ambos requisitos por separado y decidir que pasajes cubren cada uno.
- Verificacion de afirmaciones en flujos de fact-checking: en la funcion de vista previa, se introduce una pregunta, un claim y una o dos citas de la misma fuente, y se revisan primero las puntuaciones de apoyo mas bajas.
- Control de calidad de respuestas generadas: dado un borrador y las fuentes recuperadas, se priorizan las afirmaciones que requieren comprobacion manual antes de publicar.
- Despliegue local con llama.cpp: al ser GGUF, se puede servir en un servidor propio sin GPU de gran tamano y con verificacion de integridad mediante SHA256SUMS y `--revision` fijada para reproducibilidad.
- Busqueda documental interna en japones: ordenacion de resultados de un corpus propio con foco en evidencia explicita, util en bibliotecas, archivos o bases de conocimiento internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion que aparecen en la model card son de la revision de afirmaciones (vista previa): sobre 204 afirmaciones de 135 preguntas, dos jueces de IA y un tercer adjudicador etiquetaron 48 como insuficientemente apoyadas y 3 como contradichas. Revisando las 102 puntuaciones mas bajas se encontraron 47 de esas 51 con Q8_0 frente a 45 con el modelo base; el intervalo de confianza pareado al 95 % para la diferencia de recall fue de -2,33 a +18,52 puntos porcentuales. GGUF BF16 encontro 47 y Q4_K_M 48; los tres formatos de torenia pasaron por alto una contradiccion. El autor califica estos datos como evidencia exploratoria y advierte de que las mediciones GGUF no evaluan Transformers.

## Requisitos de hardware

- VRAM estimada: no disponible como dato oficial. Como referencia por tamano de pesos, Q8_0 ocupa del orden de ~5 GB, Q4_K_M ~3 GB y BF16 ~10 GB para 4,84 mil millones de parametros; estas cifras son estimaciones derivadas del numero de parametros, no publicadas en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo podria ejecutarse en GPUs consumer, pero no hay recomendaciones verificadas.
- Cabe en GPU consumer: previsiblemente si con Q4_K_M o Q8_0 segun las estimaciones anteriores, pero no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (build con el endpoint `/v1/systemone`, probado con el build 13368) mediante el CLI de torenia (`uv run --locked torenia serve general ...`); exportacion BF16 del repo base para Transformers, aunque la interfaz de decision no se implementa con los pipelines estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Notas de descarga: el CLI de Hugging Face descarga solo el archivo de pesos recomendado y la lista de checksums; si la descarga se cuelga, reintentar con `HF_HUB_DISABLE_XET=1`. El repo ocupa 68,8 GB en total por incluir varias cuantizaciones.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de ranking en japones ni de modelos de la misma familia distintos del torenia-4B base.

## Limitaciones y advertencias

- Solo japones: los metadatos indican exclusivamente el idioma `ja`; no hay datos de rendimiento en otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el modelo no genera texto, sino puntuaciones; el riesgo principal es ordenar mal los pasajes. El autor advierte de que el ranking puede premiar respuestas parciales: antes de usar un pasaje hay que comprobar todos los requisitos.
- No usar para asignar etiquetas de correccion automatica ni para detener la busqueda; revisar tambien los candidatos de baja posicion.
- Las puntuaciones de la revision de afirmaciones no estan calibradas y tienen un significado distinto al de la relevancia de pasajes; pueden indicar tanto evidencia ausente como contradiccion, y los tres formatos de torenia pasaron por alto una contradiccion en la evaluacion exploratoria.
- Limite estricto de 2.048 tokens incluyendo prompt y esquema; los inputs que lo superen deben rechazarse y no se debe recortar la evidencia en silencio.
- Interfaces: no funciona con los pipelines estandar de Transformers (text-generation, sequence-classification); requiere la interfaz de decision de torenia y el endpoint `/v1/systemone` de llama.cpp.
- Cambio de comportamiento por version: desde el 27 de diciembre de 2026, las descargas sin version fijada devuelven el modelo general v0.3.0; el modelo original de parada de busqueda debe fijarse con `--revision v0.1.0` en otro directorio. El antiguo repo `tkhshtsh0917/torenia-4B-relevance-GGUF` pasara a privado despues del 26 de enero de 2027 a las 09:00 UTC.
- Los nombres de archivo se solapan entre versiones: fijar siempre `--revision` y verificar cada archivo contra `SHA256SUMS`.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de la licencia.
- El ahorro de tiempo humano y la aprobacion automatica no estan verificados.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Exportacion BF16: https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.3.0
- Version v0.1.0 (modelo de parada de busqueda): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.1.0
- Repositorio de codigo torenia: https://github.com/tkhshtsh0917/torenia/tree/v0.8.1
- Guia de ranking de relevancia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/relevance.md
- Guia de seleccion de evidencia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/selection.md
- Guia de revision de afirmaciones: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/review.md
- Guia de servicio y modelo de parada: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/serve.md
