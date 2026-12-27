# Ridopandi/qwen3-4b-text2cypher-en-id-qlora

## Resumen
qwen3-4b-text2cypher-en-id-qlora es un adaptador LoRA/QLoRA entrenado sobre Qwen/Qwen3-4B por el usuario Ridopandi para una tarea muy concreta: convertir preguntas en lenguaje natural, en indonesio o ingles, en consultas Cypher ejecutables sobre el esquema Neo4j Movies. El repositorio contiene solo los pesos del adaptador PEFT (0,3 GB), no el modelo base completo, por lo que su uso exige cargar Qwen3-4B y aplicar el adaptador.

Su interes principal es metodologico: el autor publica una evaluacion de 400 preguntas (200 pares bilingues) que compara el modelo base con el adaptador. R4 acierta 178/400 (44,50 %) frente a 36/400 (9,00 %) del Qwen3-4B sin adaptar, una mejora de 35,50 puntos porcentuales. Ademas detalla las limitaciones (125 consultas que se ejecutan pero fallan la evaluacion semantica) y enlaza cuadernos de auditoria reproducibles.

Es relevante ahora como ejemplo de micro-entrenamiento especializado: con un presupuesto minimo de GPU (Colab T4), un adaptador pequeno mejora de forma sustancial una tarea estructurada de generacion de grafo de consultas, aunque el techo de calidad sigue muy lejos de ser apto para produccion sin supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre Qwen3-4B, transformer decoder-only |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-4B con 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | LoRA (entrenado con QLoRA); cuantizacion del adaptador no disponible; el modelo base admite las cuantizaciones habituales de Qwen3-4B |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors/peft (repositorio PEFT); requiere cargar el modelo base Qwen/Qwen3-4B |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT en formato LoRA, entrenado con QLoRA segun las etiquetas del repositorio, sobre el modelo base Qwen/Qwen3-4B. No se publican datos sobre rango, dimensiones ni modulo objetivo del adaptador, ni sobre el numero de pasos de entrenamiento, tasa de aprendizaje o configuracion de cuantizacion durante el ajuste.

El conjunto de entrenamiento declarado es Ridopandi/movies-text2cypher-en-id-r4, orientado specificamente al esquema Movies de Neo4j. El autor divide la evaluacion en 236 preguntas sinteticas y 164 de curacion manual. La evaluacion se realizo con 200 pares de preguntas en indonesio e ingles, comprobando cuatro condiciones: ejecucion de la consulta en Neo4j, coincidencia de la tabla resultado en el grafo Movies, coincidencia en cuatro grafos distintos (con datos y relaciones alterados) y equivalencia semantica juzgada por dos evaluadores IA y un tercer evaluador de arbitraje. Los resultados por condicion fueron: 303 consultas ejecutables, 239 tablas correctas en Movies, 231 en los cuatro grafos y 178 completamente validas.

## Capacidades
- Generacion de consultas Cypher a partir de preguntas en lenguaje natural sobre un unico esquema (Neo4j Movies).
- Procesamiento bilingue: empareja consultas equivalentes en indonesio e ingles (71/200 pares correctos en ambos idiomas).
- Manejo de agregaciones y logica de filtrado: el ejemplo de la model card muestra uso correcto de `DISTINCT`, `count(DISTINCT ...)`, `WITH` y condiciones `WHERE`.
- Ejecucion asistida: las consultas generadas pueden probarse contra Neo4j para verificacion manual.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, vision, audio, ni modo thinking.
- No se declara soporte de agentes.

## Casos de uso
- Borrador de consultas para analistas: dado un esquema fijo de peliculas, el modelo genera una primera version de Cypher que el analista revisa y corrige antes de lanzarla en produccion, ahorrando el tipado inicial.
- Interfaz de busqueda conversacional sobre bases de grafos pequenas: un usuario plantea preguntas en indonesio o ingles y el sistema produce una consulta candidata que se ejecuta tras filtrar y validar su estructura.
- Evaluacion interna de modelos text-to-SQL/Cypher: el repositorio y los cuadernos de auditoria sirven como arnes de pruebas para cuantificar la mejora de un adaptador frente al modelo base (178/400 versus 36/400).
- Prototipado educativo: permite mostrar a estudiantes de bases de datos como un modelo pequeno aprende a traducir lenguaje natural a Cypher con recursos modestos (adaptador de 0,3 GB, entrenamiento en Colab T4).
- Generacion de plantillas de consulta: para patrones repetidos (top-N actores, peliculas por ano, colaboraciones entre personas) el modelo produce esqueletos reutilizables que se parametrizan.
- Traduccion de preguntas entre idiomas con verificación semantica: el enfoque de pares bilingues puede reutilizarse para comprobar que dos formulaciones de una misma pregunta generan consultas equivalentes.
- Generacion de datos sinteticos de entrenamiento: el adaptador sirve como generador de consultas candidatas que se validan con Neo4j para ampliar conjuntos de datos de text-to-Cypher.

## Benchmarks y rendimiento
El autor publica un benchmark propio sobre 400 preguntas historicas (200 pares indonesio/ingles). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | Indonesia | Ingles | Ambos idiomas correctos en el par | Total |
|---|---:|---:|---:|---:|
| Qwen3-4B base | 16/200 | 20/200 | 12/200 | 36/400 (9,00 %) |
| Qwen3-4B + R4 | 79/200 | 99/200 | 71/200 | 178/400 (44,50 %) |

| Etapa de evaluacion | Base | Con R4 |
|---|---:|---:|
| Consulta ejecutable en Neo4j | 163 | 303 |
| Tabla coincide en el grafo Movies | 74 | 239 |
| Tabla coincide en los cuatro grafos | 58 | 231 |
| Cumple todas las condiciones, incluida la semantica | 36 | 178 |

La mejora es de 142 preguntas y 35,50 puntos porcentuales; el intervalo bootstrap apareado al 95 % es de 29,75 a 41,25 puntos (10.000 remuestreos, respetando idioma y proporcion de origen). El autor desglosa aciertos en 76/164 preguntas de curacion y 102/236 sinteticas.

## Requisitos de hardware
- VRAM estimada: no disponible para el adaptador (0,3 GB en disco). El modelo base Qwen3-4B en bf16 ocupa aproximadamente 8 GB; en cuantizacion de 8 bits en torno a 4-5 GB y en 4 bits en torno a 2,5-3 GB (estimaciones habituales para 4.000 millones de parametros).
- GPU recomendadas: el autor demuestra el uso en una Colab T4 (16 GB), lo que sugiere que tareas de inferencia y evaluacion caben en GPU consumer-media. Para Qwen3-4B en precision completa se recomienda al menos una GPU de 16 GB o cuantizacion.
- El modelo cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: PEFT con `transformers` para cargar el adaptador; el modelo base puede servirse con vLLM, llama.cpp u Ollama (cuantizado) y combinarse con el adaptador mediante herramientas que soporten LoRA. No hay ficheros GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-Cypher (dataset propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B base | 4.000 millones | no disponible | 36/400 (9,00 %) | Apache 2.0 | Hugging Face |
| Qwen3-4B + R4 (este) | 4.000 millones + adaptador LoRA | no disponible | 178/400 (44,50 %) | Apache 2.0 | Hugging Face |
| Alternativas text-to-Cypher publicas de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con evaluacion publica sobre el mismo esquema y conjunto de preguntas; la comparacion significativa es la del adaptador frente a su modelo base.

## Limitaciones y advertencias
- Tarea extremadamente restringida: las consultas se evaluan solo sobre el esquema Neo4j Movies; no hay evidencia de generalizacion a otros grafos ni esquemas.
- Tasa de acierto del 44,50 %: mas de la mitad de las preguntas del conjunto de prueba no se responden correctamente. No es apto para uso autonomo en produccion sin validacion humana o automatica.
- 125 consultas se ejecutan pero fallan la evaluacion (semantica, orden, duplicados o uso de valores); la model card documenta errores concretos como invertir la direccion de una relacion (`FOLLOWS` de Angela) o retornar un subconjunto incompleto de actores.
- En el caso 320, el modelo interpreta mal una restriccion de longitud de titulo (filtra por caracteres en lugar de contar longitud).
- Evaluacion realizada con jueces IA de la misma familia, sin revision humana final; puede existir sesgo de evaluador. En 7 preguntas el panel cuestiono la referencia; si se relajase el criterio de referencia el resultado subiria a 185/400.
- Idiomas limitados a indonesio e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion de nombres de propiedades, relaciones o valores del grafo no observables en el esquema.
- No hay informacion sobre el impacto del termino "en-id" en la calidad cuando la pregunta mezcla idiomas o usa jerga de dominio.
- Licencia Apache 2.0 en el adaptador, pero el uso debe respetar tambien la licencia del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/Ridopandi/movies-text2cypher-en-id-r4
- Cuaderno de auditoria: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora/blob/main/audit_r4.ipynb
- Comparacion base frente a R4: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora/blob/main/try_model.ipynb
- Cuaderno Neo4j Movies: https://huggingface.co/Ridopandi/qwen3-4b-text2cypher-en-id-qlora/blob/main/movies_neo4j.ipynb
- Notas de curacion de referencias: https://huggingface.co/datasets/Ridopandi/movies-text2cypher-en-id-r4/blob/main/curation/review_queue.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
