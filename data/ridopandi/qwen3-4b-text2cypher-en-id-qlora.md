# Ridopandi/qwen3-4b-text2cypher-en-id-qlora

## Resumen

`Ridopandi/qwen3-4b-text2cypher-en-id-qlora` es un adaptador QLoRA bilingue (indonesio e ingles) sobre el modelo base Qwen3-4B, entrenado para traducir preguntas en lenguaje natural a consultas Cypher sobre el esquema de grafos de peliculas de Neo4j (Movies). Lo desarrolla el usuario de Hugging Face Ridopandi y se publica bajo licencia Apache 2.0.

El adaptador resuelve un problema muy acotado: generar consultas Cypher correctas y ejecutables a partir de preguntas en dos idiomas, con especial atencion a la equivalencia semantica entre ambas versiones de la pregunta y a la robustez frente a variaciones del grafo. Segun la model card, pasa de 36/400 aciertos (9,00 %) con el modelo base a 178/400 (44,50 %) con el adaptador, una mejora de 35,50 puntos porcentuales sobre el mismo conjunto de evaluacion.

Es relevante porque demuestra un caso de uso de fine-tuning ligero (33 millones de parametros de adaptador, 0,3 GB de repositorio) para una tarea estructurada de generacion de consultas, con evaluacion publicada y reproducible en un notebook de Colab sobre GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA/QLoRA acoplado |
| Parametros totales | No disponible para el adaptador; 33.030.144 parametros de adaptador sobre Qwen/Qwen3-4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | QLoRA con cuantizacion NF4 de doble cuantizacion durante el entrenamiento; inferencia en FP16 sobre el modelo base cuantizado |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre Qwen/Qwen3-4B mediante QLoRA (cuantizacion NF4 con doble cuantizacion). El entrenamiento uso 3.192 ejemplos (1.596 pares de preguntas en indonesio e ingles con variantes de redaccion) del dataset `Ridopandi/movies-text2cypher-en-id-r4`, con optimizador AdamW, tasa de aprendizaje 0,0002, una epoca, tamano de lote 8, 399 pasos y semilla 456.

La seleccion del checkpoint se hizo entre 12 entrenamientos, eligiendo el de mayor puntuacion combinada de validacion (179/300 sobre la referencia de validacion en el momento de la seleccion). La evaluacion final se ejecuto en una Tesla T4 con cuantizacion NF4 de doble cuantizacion, FP16, lote 8, decodificacion greedy, sin modo de razonamiento (sin etiquetas think) y un maximo de 256 tokens nuevos. Las consultas generadas se validaron contra Neo4j 5.26.30.

## Capacidades

- Generacion de consultas Cypher a partir de preguntas en lenguaje natural en indonesio e ingles.
- Traduccion implicita entre ambos idiomas: la misma pregunta en indonesio e ingles produce consultas equivalentes en 71/200 pares evaluados.
- Razonamiento sobre esquema de grafo: uso de `MATCH`, `WHERE`, `WITH`, agregaciones (`count`, `DISTINCT`) y filtros por propiedades como `m.released`.
- Manejo de semantica de agregacion (por ejemplo, contar peliculas distintas cuando un actor tiene varios creditos en la misma pelicula).
- Generacion de borradores de consulta para revision humana antes de su ejecucion; el notebook de ejemplo no se conecta a ninguna base de datos.
- Capacidades generales de Qwen3-4B heredadas del modelo base (generacion de texto, codigo, matematicas, tool calling, agentes), aunque el adaptador esta especializado en la tarea text-to-Cypher.

## Casos de uso

- Asistente de consultas sobre grafos de peliculas en Neo4j: el modelo traduce preguntas de analistas o usuarios finales a Cypher ejecutable sobre el esquema Movies, con soporte para preguntas en indonesio e ingles en la misma interfaz.
- Generacion de borradores de consulta para revision humana: el flujo del notebook produce la consulta y la muestra sin ejecutarla, lo que permite revisarla antes de lanzarla contra una base de datos con permisos de solo lectura.
- Analitica conversacional bilingue: equipos que trabajan en indonesio e ingles pueden formular la misma pregunta en cualquiera de los dos idiomas y obtener consultas equivalentes, util para validacion cruzada.
- Integracion en pipelines de datos: el adaptador puede invocarse desde scripts Python (`infer.py`) para convertir preguntas de negocio en consultas Cypher dentro de procesos de extraccion o informes automatizados.
- Evaluacion y benchmarking de text-to-Cypher: el repositorio incluye `evaluation/results.jsonl` con 400 resultados, util como referencia para comparar otros adaptadores o modelos base en la misma tarea.
- Prototipado en Google Colab: el notebook `try_model.ipynb` permite probar el adaptador en una GPU T4 gratuita, adecuado para demos y validacion rapida antes de desplegar en local.
- Educacion y formacion en Neo4j: el modelo sirve para mostrar como se construyen consultas Cypher con agregaciones y filtros a partir de preguntas naturales, con ejemplos revisables.

## Benchmarks y rendimiento

Evaluacion sobre 200 pares de preguntas (400 preguntas en total), con el mismo esquema y configuracion de generacion para ambos modelos, una oportunidad por pregunta y contando los fallos:

| Modelo | Indonesia | Ingles | Ambos idiomas correctos en el mismo par | Combinado |
|---|---:|---:|---:|---:|
| Qwen3-4B base | 16/200 | 20/200 | 12/200 | 36/400 (9,00 %) |
| Qwen3-4B + R4 | 79/200 | 99/200 | 71/200 | 178/400 (44,50 %) |

Desglose por etapa de verificacion:

| Etapa | Modelo base | Con R4 |
|---|---:|---:|
| Consulta ejecutable en Neo4j | 163 | 303 |
| Tabla conforme a la referencia en Movies | 74 | 239 |
| Tabla conforme a la referencia en los cuatro grafos | 58 | 231 |
| Todos los requisitos, incluido el significado | 36 | 178 |

La mejora es de 142 preguntas adicionales correctas, con intervalo bootstrap pareado del 95 % de 29,75 a 41,25 puntos porcentuales (10.000 remuestreos). El adaptador pasa 76/164 preguntas de curacion y 102/236 sinteticas. La evaluacion semantica final la realizaron dos evaluadores de IA de la misma familia, con un tercero para discrepancias; no hubo evaluacion humana final.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,3 GB en el repositorio y se carga sobre Qwen3-4B. Con cuantizacion NF4 de doble cuantizacion y FP16, el modelo base de 4B cabe en GPU de 16 GB.
- GPU recomendadas: Tesla T4 (usada en la evaluacion oficial), A100, H100 para mayor throughput; RTX 4090 como alternativa consumer de gama alta.
- GPU consumer: si, cabe en GPUs con al menos 16 GB de VRAM en cuantizacion 4-bit; el notebook de Colab esta pensado para T4.
- Opciones de despliegue: PyTorch con CUDA y soporte de cuantizacion 4-bit; el repositorio incluye `requirements.txt`, `verify.py` e `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion uso lote 8, greedy y maximo 256 tokens nuevos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B base | 4B | No disponible | 36/400 (9,00 %) en el mismo conjunto | Apache 2.0 | Hugging Face |
| Qwen3-4B + R4 (este) | 4B + 33M adaptador | No disponible | 178/400 (44,50 %) | Apache 2.0 | Hugging Face |
| Otros adaptadores text-to-Cypher | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados limitados al esquema Movies de Neo4j y a un unico adaptador seleccionado; no hay evidencia de generalizacion a otros esquemas de grafo.
- 82 pares de curacion se usaron en evaluaciones previas del proyecto y 118 pares sinteticos provienen de 18 familias de preguntas, lo que puede inflar la estimacion.
- Los evaluadores de IA pertenecen a la misma familia de modelos y pueden compartir sesgos; no hubo evaluacion humana final.
- Caso de error documentado: en la pregunta 320, el usuario pedia titulos de 16 caracteres y el modelo filtro titulos que contenian esos caracteres.
- En 7 preguntas el panel acepto la respuesta de R4 pero cuestiono la referencia; contando solo la adecuacion del candidato tras los cuatro grafos el resultado seria 185/400, aunque la puntuacion principal se mantiene en 178/400.
- Las consultas generadas pueden ser incorrectas o no ejecutables (97 de 400 no se ejecutaron correctamente); se recomienda revision humana y cuenta de base de datos con permisos de solo lectura.
- Cobertura linguistica limitada a indonesio e ingles.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora
- Dataset: https://huggingface.co/datasets/Ridopandi/movies-text2cypher-en-id-r4
- Notebook de prueba: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora/resolve/main/try_model.ipynb
- Resultados de evaluacion (400 preguntas): https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora/blob/main/evaluation/results.jsonl
- Notas de curacion de referencias: https://huggingface.co/datasets/Ridopandi/movies-text2cypher-en-id-r4/blob/main/curation/review_queue.jsonl
- Modelo base Qwen/Qwen3-4B (revision usada): https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
