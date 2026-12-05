# nippipipi/ruri-v3-reranker-310m-llm2026-c1v2

## Resumen

ruri-v3-reranker-310m-llm2026-c1v2 es un modelo de reranking (juicio de relevancia) para recuperacion de informacion en japones, desarrollado por el usuario nippipipi como trabajo final del curso "LLM講座2 2026". Se trata de un fine-tuning del modelo cl-nagoya/ruri-v3-reranker-310m, un encoder ModernBERT de 315 millones de parametros especializado en puntuar pares consulta-documento. El modelo no genera texto: su unica funcion es asignar una puntuacion de relevancia a cada documento candidato dado un query, para reordenar los resultados de un sistema de recuperacion de dos etapas.

La relevancia practica de este modelo es acotada: es un artefacto academico con 513 descargas y 0 likes, entrenado en Google Colab durante una unica epoca sobre un conjunto de datos derivado de JEMHopQA, NIILC QA, JSQuAD/JGLUE y auto-wiki-qa, todos ellos mapeados mecanicamente contra un corpus fijo de chunks de Wikipedia japonesa. No incluye evaluacion publicada de benchmarks ni comparativas con alternativas, por lo que debe considerarse una prueba de concepto mas que un modelo listo para produccion.

Arquitectonicamente hereda la estructura ModernBERT del modelo base (encoder transformer con atencion eficiente y contexto extendido), pero el autor solo confirma que mantiene la misma estructura de config y tensores que el original, sin detallar cambios en la arquitectura. La licencia Apache-2.0 del modelo base se mantiene, aunque los datos de entrenamiento son CC BY-SA 4.0, lo que introduce una obligacion de atribucion y compartir-igual que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune del base cl-nagoya/ruri-v3-reranker-310m |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 (modelo); datos de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,3 GB |
| Tarea | reranking / relevance scoring (no generacion) |
| Modelo base | cl-nagoya/ruri-v3-reranker-310m (revision 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1) |
| Fecha de creacion | 2026-11-05 |
| Ultima actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de un encoder ModernBERT de 310M parametros configurado como cross-encoder para reranking. El autor verifica que la config y las claves y formas de todos los tensores coinciden con el modelo base, de modo que la arquitectura es identica al original; no se introducen cabezas nuevas ni cambios estructurales documentados. La funcion es puntuar pares (query, documento) y producir un score de relevancia, no generar respuestas.

El entrenamiento consistio en una unica epoca de aprendizaje listwise con 1 ejemplo positivo y 15 negativos por consulta, tasa de aprendizaje 1e-5, batch efectivo de 16, warmup de 0.05 y semilla 42, ejecutado en Google Colab. Los datos proceden de JEMHopQA train, NIILC QA dev, JSQuAD/JGLUE train v1.3 y auto-wiki-qa train, todos mapeados mecanicamente contra un corpus fijo de chunks de Wikipedia japonesa (dataset bumbuboon/llm-course-final-2026). El autor indica que no hubo creacion, edicion ni seleccion manual de preguntas y respuestas, y que se excluyeron mecanicamente los articulos de evidencia, sujeto y valor del conjunto de evaluacion para evitar filtraciones. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con que el modelo no sea generativo.

## Capacidades

- Puntuacion de relevancia consulta-documento en japones (reranking de segundo estadio).
- Reordenacion de resultados de un retriever de primera etapa (por ejemplo, BM25 o embeddings densos).
- Manejo de listas de candidatos con multiples negativos por consulta, gracias al entrenamiento listwise.
- Aplicable a pipelines de recuperacion aumentada (RAG) sobre corpus japoneses.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al japones.
- No se documentan capacidades de agentes ni de seguimiento de instrucciones.

## Casos de uso

- Reranking en pipelines RAG japoneses: tras recuperar los 50-100 chunks mas similares con un retriever denso o BM25, el modelo puntua cada par consulta-chunk y permite recortar a los 5-10 mejores antes de pasarlos a un LLM generador, mejorando la precision del contexto.
- Busqueda interna sobre documentacion corporativa en japones: integrar el modelo como segunda etapa en un motor de busqueda para reordenar resultados y priorizar los fragmentos que responden realmente a la consulta.
- Preguntas y respuestas sobre Wikipedia japonesa: el modelo fue entrenado especificamente sobre chunks de Wikipedia, por lo que es adecuado para prototipos de QA extractivo sobre ese dominio.
- Evaluacion de sistemas de recuperacion: usar el score del reranker como metrica auxiliar para comparar retrievers o estrategias de chunking en experimentos academicos.
- Filtrado de contexto en asistentes conversacionales japoneses: descartar documentos irrelevantes antes de construir el prompt, reduciendo coste de tokens y riesgo de alucinacion del generador.
- Experimentos docentes y de investigacion: al ser un fine-tune reproducible con hiperparametros documentados, sirve como referencia para estudiar el efecto del entrenamiento listwise en rerankers japoneses.
- Deduplicacion semantica de candidatos: agrupar y priorizar fragmentos casi identicos segun su score de relevancia frente a la consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de evaluacion (nDCG, MRR, Recall@k ni similares) sobre el conjunto de test ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, mas activaciones; en fp16/bf16 se reduce a unos 0,7 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion con alto throughput: A100, H100 o L4, aunque el tamano del modelo no las exige.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification o equivalente al base), Text Embeddings Inference (TEI) si se adapta la tarea de reranking, o exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles; dependen del numero de candidatos por consulta y del hardware.
- Para reranking de 100 candidatos por consulta conviene batchear; el coste dominante es el numero de pares consulta-documento, no el tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-llm2026-c1v2 | 315M | no disponible | ja | Apache-2.0 (datos CC BY-SA 4.0) | Fine-tune academico, sin benchmarks publicados |
| cl-nagoya/ruri-v3-reranker-310m (base) | 310M | no disponible | ja | Apache-2.0 | Modelo original de referencia, con evaluacion publicada por el autor |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | ja | Apache-2.0 | Variante de embeddings densos para recuperacion de primera etapa |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | multilingue | Apache-2.0 | Reranker multilingue generico, alternativa si se necesita cobertura fuera del japones |

La comparativa con el modelo base es la mas relevante: este fine-tune no documenta mejoras medibles frente a cl-nagoya/ruri-v3-reranker-310m, por lo que en ausencia de evaluacion conviene partir del original.

## Limitaciones y advertencias

- Modelo exclusivamente japones; no debe usarse con consultas o documentos en otros idiomas.
- No es un modelo generativo: no produce respuestas, solo scores de relevancia.
- No hay benchmarks publicados ni comparacion cuantitativa con el modelo base, por lo que se desconoce si el fine-tune mejora o degrada el rendimiento original.
- Entrenado en una sola epoca sobre un corpus fijo de chunks de Wikipedia; puede generalizar mal fuera de ese dominio y estilo de texto.
- Riesgo de sobreajuste al formato de los datos de entrenamiento (pares consulta-chunk con negativos muestreados mecanicamente).
- Los datos de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre usos derivados; revisar antes de uso comercial aunque el modelo se distribuya como Apache-2.0.
- Artefacto academico con 0 likes y 513 descargas; sin mantenimiento ni soporte documentado.
- No se documenta la longitud maxima de contexto, lo que impide planificar el truncado de documentos largos con seguridad.
- No se han documentado sesgos especificos, pero al derivar de Wikipedia japonesa hereda los sesgos de cobertura y redaccion de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-c1v2
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset de chunks distribuido: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
