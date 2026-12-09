# theundisputedgoat/naam-rerank

## Resumen

naam-rerank es un modelo de 2.274 millones de parametros (2B) desarrollado por el usuario theundisputedgoat para una tarea muy concreta: el reranking de candidatos en resolucion de entidades indicas romanizadas. Dado un nombre tal y como lo escribe un usuario en alfabeto latino (por ejemplo, "sachan", "vaaranasi" o "zomato"), el modelo recibe una lista corta de seis entidades de Wikidata y devuelve el numero de la opcion correcta o, implicitamente, se abstiene. No es un linker de entidades autonomo, sino la segunda etapa de un pipeline cuyo recall depende de un retriever determinista previo.

El modelo parte de Qwen/Qwen3.5-2B y se ha afinado mediante LoRA (r=32, alpha=64) sobre 10.632 filas de prompt/completion derivadas de 1.329 consultas de entidades de entrenamiento por ocho listas cortas cada una. El adaptador se ha fusionado aritmeticamente en los pesos fp16 del modelo base, de modo que se carga como un `Qwen3_5ForConditionalGeneration` estandar sin necesidad de infraestructura de adaptadores. La libreria de referencia es MLX, lo que orienta el despliegue hacia hardware Apple Silicon.

Su relevancia es doble: por un lado, aborda un problema practico poco cubierto como es la resolucion de entidades en idiomas indicos con entrada romanizada; por otro, destaca por una documentacion metodologica inusualmente honesta, que reporta el resultado principal como un empate estadistico (p=0.1006 en McNemar) en lugar de presentar una mejora como consolidada. La licencia es Apache-2.0 y los pesos heredan los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), adaptacion LoRA fusionada |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | hi, ta, bn, mr (consultas en alfabeto latino romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16, fusionados), config.json, tokenizer, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parametros. La adaptacion se realizo mediante LoRA con rango 32, alpha 64 y dropout 0.05, aplicada exclusivamente a la torre de texto (los bloques de vision quedan excluidos). Los modulos objetivo son las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down`. El adaptador se entreno contra `togethercomputer/Qwen3.5-2B` y posteriormente se fusiono aritmeticamente en los shards fp16 del modelo base, de forma que el checkpoint publicado se carga como un modelo plano.

El entrenamiento uso 10.632 filas de prompt/completion generadas a partir de 1.329 consultas de entidades de entrenamiento multiplicadas por ocho listas cortas. Las filas derivan unicamente de consultas reales unidas: etiquetas y alias de Wikidata (CC0) emparejados con pares de Aksharantar auditados en licencia. No se emplearon filas generadas ni aumentadas. El schedule fue de 4 epocas y 84 pasos con un objetivo de win rate de 0.70, alcanzando un maximo de 0.6537. La perdida final de entrenamiento fue 0.0082 sin lotes con NaN. La tarea se formula como seleccion de una opcion entre seis, con respuesta consistente en un unico entero del 1 al 6.

Una innovacion metodologica destacable es el protocolo de evaluacion: el holdout se sello con SHA-256 antes de cualquier ejecucion de entrenamiento y cada scorer verifica el sello antes de leer el fichero. Ademas, la evaluacion se ejecuta con la plantilla de chat y el modo de razonamiento desactivado; si se deja el modo por defecto, el modelo escribe un "Thinking Process:" numerado y un presupuesto de 8 tokens lee el primer punto del plan como respuesta, lo que produce una puntuacion de 0.1935, exactamente la tasa a la que la opcion 1 es la correcta.

## Capacidades

- Reranking de candidatos: recibe una lista de seis entidades y devuelve el numero de la opcion correcta.
- Abstención implicita: cualquier respuesta no parseable se trata como abandono del reranker y se recurre al top-1 del retriever.
- Resolucion de entidades indicas romanizadas: maneja nombres en alfabeto latino tal y como los escriben los usuarios.
- Cobertura multilingue de entrada: consultas asociadas a hindi, tamil, bengali y marathi (siempre en su renderizacion latina).
- Sin alucinacion de entidades: el modelo no puede inventar un QID fuera de la lista corta proporcionada.
- Generacion de texto conversacional: hereda la capacidad de `text-generation` del modelo base, aunque el uso previsto es la seleccion de opciones.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso en el uso previsto; de hecho, el modo de razonamiento debe desactivarse.

## Casos de uso

- Desambiguacion en buscadores de personas: en un buscador interno de politicos, actores o deportistas, el usuario teclea "sachan" y el sistema recupera seis candidatos con un retriever determinista; naam-rerank elige el correcto y reduce los falsos positivos del top-1.
- Normalizacion de entidades en pipelines de datos: al ingestar registros con nombres de empresas o ciudades escritos de forma variable ("zomato", "vaaranasi"), el modelo rerankea contra una tabla de 16.246 entidades y permite consolidar duplicados antes de la carga.
- Enriquecimiento de bases de datos de contacto: dado un nombre romanizado en un CRM, el sistema propone la entidad de Wikidata correspondiente entre seis opciones, con abstención cuando la confianza del retriever es baja (umbral 0.69, cobertura 0.866).
- Verificacion de citas y referencias: en un sistema de gestion bibliografica o periodistica, el modelo comprueba si un nombre mencionado corresponde a la entidad esperada entre un conjunto de candidatos plausibles.
- Preprocesamiento para motores de busqueda en idiomas indicos: como etapa de reranking sobre los resultados de un retriever lexico, mejora la precision de la primera posicion en consultas de entidades.
- Moderacion y deduplicacion de listas: al consolidar listados de entidades (por ejemplo, universidades o distritos) con variantes ortograficas, el modelo selecciona la coincidencia correcta dentro de la lista corta suministrada.
- Evaluacion de pipelines de entity resolution: sirve como brazo de comparacion frente a heuristicas deterministas (transliterar y emparejar exacto), que en el holdout sellado rinden muy por debajo (0.3482 frente a 0.7976).

## Benchmarks y rendimiento

Resultados sobre el holdout sellado de 336 filas, con las mismas listas de seis opciones para todos los brazos:

| Brazo | Descripcion | top-1 | Delta pareado vs brazo 2 | IC 95 % |
|---|---|---|---|---|
| 1 | modelo base, zero-shot | 0.5982 | −0.1548 | −0.2173…−0.0923 |
| 2 | retriever determinista (baseline) | 0.7530 | — | — |
| 3 | transliterar y emparejar, exacto | 0.3482 | −0.4048 | −0.4583…−0.3542 |
| 4 | este checkpoint | 0.7976 | +0.0446 | −0.0060…0.0982 |

El delta de +4.5 puntos es una estimacion puntual: el intervalo de confianza bootstrap cruza cero y el test exacto de McNemar sobre las 73 filas discordantes (44 victorias del modelo, 29 del retriever) arroja p = 0.1006. Con este tamano de efecto serian necesarias aproximadamente 848 filas selladas para una potencia del 80 %; con n = 336 la potencia es de aproximadamente 0.42. La abstención se mide sobre el retriever determinista con umbral 0.69 elegido solo con entidades de entrenamiento: cobertura 0.866 y precision sobre respondidas 0.814 en el holdout sellado (con umbral 0.60, 0.963 y 0.756).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB.
- El repo ocupa 4,6 GB, coherente con pesos fp16 de 2B parametros.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano. En consumer, cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores.
- Libreria de referencia: MLX (`mlx_lm`), orientada a Apple Silicon (M1/M2/M3/M4 con memoria unificada de 8 GB o mas).
- Opciones de despliegue adicionales: al ser un checkpoint safetensors plano de Qwen3.5-2B, es susceptible de cargarse con vLLM, TGI o transformers; no se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naam-rerank | 2,27B | no disponible | Reranking de entidades indicas (6 opciones) | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Retriever determinista (baseline naam) | no aplica | no aplica | Recall de entidades | no disponible | Codigo del harness naam (MIT) |
| Brazo transliterar y emparejar | no aplica | no aplica | Matching exacto | no disponible | Codigo del harness naam (MIT) |

No se dispone de datos de benchmarks de otros modelos de reranking de entidades indicas en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Solo romanizacion: las consultas deben estar en alfabeto latino; la entrada en escritura nativa corresponde al brazo de transliterar y emparejar, no a este modelo.
- Cobertura de entidades limitada: la tabla contiene 16.246 entidades de peliculas, politicos, jugadores de cricket, empresas, universidades, distritos y ciudades, limitada por numero de paginas y no exhaustiva.
- El conjunto de datos es un 93 % mas pequeno de lo que aparenta: la mayoria de pares de Aksharantar se excluyen por licencia de la fuente, y el conjunto de consultas es de 1.665 consultas sobre 834 entidades.
- El resultado principal es un empate estadistico: +4,5 puntos con p = 0.10, no un umbral superado; el campo `beats_arm2` es `false`.
- No es un modelo de link prediction ni de desambiguacion sobre todas las entidades: solo rerankea una lista corta que se le entrega.
- Riesgo de alucinacion de entidad nulo por diseno (no puede inventar un QID), pero si de respuestas no parseables, que se contabilizan como fallo.
- El modo de razonamiento debe desactivarse explicitamente; dejarlo activado degrada la puntuacion a 0.1935 por el efecto del presupuesto de tokens sobre el plan numerado.
- Licencia Apache-2.0 heredada de Qwen3.5-2B; el codigo del harness naam es MIT. El uso comercial esta permitido bajo los terminos de Apache-2.0.
- Sesgos conocidos: no documentados en la informacion disponible; la seleccion de entidades depende de la cobertura y sesgos de Wikidata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theundisputedgoat/naam-rerank
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base del adaptador: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/theundisputedgoat/naam-indic-entity-resolution
- Repositorio del harness naam: no disponible como enlace directo en la informacion proporcionada
- Fichero REPRODUCE.md: incluido en el repositorio del modelo
