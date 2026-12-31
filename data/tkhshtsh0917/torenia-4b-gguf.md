# tkhshtsh0917/torenia-4B-GGUF

## Resumen
torenia 4B GGUF es la distribucion cuantizada en formato GGUF de un modelo de 4.841 millones de parametros desarrollado por tkhshtsh0917 y especializado en tareas de ranking y recuperacion de documentos en japones. No es un modelo de generacion libre: su funcion es emitir una puntuacion ("decision") por cada par pregunta-pasaje, de modo que un motor de busqueda pueda ordenar resultados y priorizar los candidatos mas prometedores para revision humana.

El modelo destaca por su interfaz de inferencia propia, expuesta a traves del endpoint `/v1/systemone` del servidor `torenia`, y por una ventana de contexto maxima de 2.048 tokens que incluye prompt y esquema. La version v0.3.0 amplia el uso respecto a ediciones anteriores (donde el modelo solo actuaba como juez de parada de busqueda) hacia ranking de relevancia, seleccion de evidencia para dos requisitos y priorizacion de afirmaciones para verificacion, esta ultima marcada como funcionalidad en vista previa.

Su relevancia actual radica en que ofrece una alternativa ligera y no generativa para cascadas de recuperacion en japones, con pesos Q8_0, Q4_K_M y BF16 publicados y verificacion mediante sumas SHA256, ademas de una licencia Apache 2.0 sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision para ranking, con interfaz de inferencia propia; no se detalla el tipo de transformer) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 2.048 tokens, incluyendo prompt y esquema; los inputs superiores deben rechazarse |
| Tipos de cuantizacion | Q8_0 (recomendada), Q4_K_M y BF16 (GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); exportacion BF16 en Transformers en el repo base `tkhshtsh0917/torenia-4B` |
| Modelo base | tkhshtsh0917/torenia-4B |
| Pipeline | text-ranking |
| Tamano del repositorio | 68,8 GB |
| Descargas | 2.476 |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento
La model card no describre la arquitectura interna del modelo (número de capas, atencion, tipo de cabeza de salida) ni los detalles del corpus de entrenamiento, el volumen de tokens o el uso de RLHF/DPO. Lo que si queda documentado es el contanto de diseño: el modelo puntua un pasaje cada vez frente a una pregunta formulada mediante un esquema de preguntas tipadas (por ejemplo, tipo `noul` con instrucciones y criterios `true`/`false`), y el consumidor ordena por el campo `answers.q.noul`. La salida es una puntuacion por par, no texto generado.

Una innovacion operativa destacable es la separacion de modos sobre el mismo checkpoint: el modelo cargado permite atender por un lado la relevancia de candidatos de busqueda y por otro el orden de verificacion de afirmaciones frente a la fuente original (modo de revision de fuente unica, en vista previa). La version v0.3.0 mantiene sin cambios el prompt y los pesos de ranking de v0.2.0, de modo que la reproducibilidad se garantiza fijando la revision `v0.3.0`. La evaluacion de ranking documentada cubre 7.663 pasajes juzgados con 1.594 positivos usando el modelo de referencia Q8_0.

## Capacidades
- Ranking de pasajes en japones: puntua un pasaje cada vez para una pregunta dada y devuelve una puntuacion ordenable.
- Seleccion de evidencia para dos requisitos simultaneos.
- Priorizacion de afirmaciones para revision humana (modo en vista previa), ordenando las de menor puntuacion de soporte primero.
- Deteccion de evidencia insuficiente o contradictoria en el modo de revision de fuente unica.
- Interfaz de decision tipada con instrucciones y criterios booleanos por pregunta (`true`/`false`).
- Procesamiento de entradas con metadatos de evidencia (numero, fuente, titulo, texto) y respeto de los identificadores para conservar el orden de recuperacion en caso de empate.
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio; las pipelines estandar de Transformers de generacion de texto y clasificacion de secuencias no implementan su interfaz.
- Capacidad multilingue limitada al japones.

## Casos de uso
- Reordenacion (reranking) de resultados de busqueda en japones: el sistema lanza una recuperacion inicial y pasa cada candidato por el modelo para reordenar por probabilidad de responder al menos parte de la pregunta antes de mostrar los resultados al usuario.
- Revision asistida de resultados por analistas: se presentan primero los pasajes con mayor puntuacion y se indica explicitamente que el revisor debe comprobar todos los requisitos, ya que una puntuacion alta puede corresponder a una respuesta parcial.
- Seleccion de evidencia en pipelines de respuesta a preguntas: cuando una consulta exige dos condiciones, el modelo puntua que pasajes cubren cada requisito y suprime los que no cubren ninguno.
- Cola de verificacion de hechos: con el modo de revision, se puntua el soporte de cada afirmacion frente a uno o dos extractos de la misma fuente y se revisan primero las puntuaciones mas bajas, capturando tanto evidencia ausente como contradicciones.
- Curaduria de corpus japoneses: clasificacion de pasajes recuperados para descartar ruido (por ejemplo, pasajes sobre horarios de cierre frente a pasajes sobre anos de apertura en la consulta de ejemplo de la documentacion).
- Despliegue en entornos con recursos limitados: al ser GGUF y ejecutarse con llama.cpp, puede montarse en infraestructura CPU o en GPU de consumo como servicio local de ranking dentro de una red interna.
- Control de calidad de pipelines RAG: uso como filtro previo a un modelo generador, reduciendo el numero de contextos que se envian al LLM y, por tanto, el coste por consulta.

## Benchmarks y rendimiento
La model card no publica una tabla comparativa con MMLU, HumanEval, GSM8K ni similares, dado que el modelo no es de proposito general. Los unicos datos evaluativos disponibles son los siguientes, todos procedentes del autor y de caracter exploratorio:

| Evaluacion | Resultado |
|---|---|
| Ranking de pasajes (Q8_0 de referencia) | 7.663 pasajes juzgados, 1.594 positivos (no se detalla la metrica agregada en la informacion disponible) |
| Revision de afirmaciones, conjunto de 204 afirmaciones y 135 preguntas | 48 etiquetadas como insuficientemente soportadas y 3 como contradictorias por dos jueces de IA y un tercer adjudicador |
| Recall al revisar las 102 puntuaciones mas bajas | Q8_0: 47 de 51; modelo base: 45; GGUF BF16: 47; Q4_K_M: 48 |
| Intervalo de confianza del 95% emparejado para la diferencia de recall | -2,33 a +18,52 puntos porcentuales |
| Contradicciones no detectadas | Los tres formatos de torenia pasaron por alto una contradiccion |

El propio autor califica esta evidencia como exploratoria y advierte de que el ahorro de tiempo humano y la aprobacion automatica no estan verificados. Las mediciones en GGUF no constituyen un benchmark de la version Transformers.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; como referencia de orden de magnitud, 4.841 millones de parametros requieren aproximadamente 10 GB en BF16, unos 5,2 GB en Q8_0 y alrededor de 3 GB en Q4_K_M, sin contar el overhead de llama.cpp ni el contexto.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, el modelo encaja en GPU de consumo con 8 GB o mas en Q8_0 y en practicamente cualquier GPU con 6 GB o mas en Q4_K_M, asi como en A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q8_0 y de 6 GB o superiores con Q4_K_M.
- Opciones de despliegue: llama.cpp con el endpoint `/v1/systemone` (probado con el build 13368) a traves del servidor `torenia` en su version v0.8.1, lanzado con `uv run --locked torenia serve general`; la exportacion BF16 se ofrece via Transformers. No funciona con las pipelines estandar de `text-generation` ni `sequence-classification` de Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Advertencia de descarga: si la descarga con la CLI de Hugging Face se bloquea, reintentar con `HF_HUB_DISABLE_XET=1`; verificar siempre los ficheros contra `SHA256SUMS` y fijar la revision.

## Comparativa con modelos similares
No hay comparativas publicadas en la model card frente a otros rerankers japoneses. La tabla siguiente recoge unicamente los datos disponibles del propio modelo frente a su version base y su predecesor de relevancia:

| Aspecto | torenia-4B-GGUF (v0.3.0) | tkhshtsh0917/torenia-4B (BF16) | tkhshtsh0917/torenia-4B-relevance-GGUF |
|---|---|---|---|
| Parametros | 4.841.450.496 | 4.841.450.496 | no disponible |
| Contexto | 2.048 tokens | no disponible | no disponible |
| Formato | GGUF (Q8_0, Q4_K_M, BF16) | safetensors BF16 | GGUF |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Estado | Activo, revisiones v0.2.0 y v0.3.0 | Activo | Bloqueado como privado el 2027-01-26 a las 09:00 UTC |
| Funcion | Ranking, seleccion de evidencia y revision de afirmaciones | Base para la interfaz de decision | Ranking de relevancia |

## Limitaciones y advertencias
- El ranking puede premiar respuestas parciales: una puntuacion alta indica que el pasaje responde a al menos parte de la pregunta, no a todos los requisitos.
- No debe usarse para asignar etiquetas de verdad automaticas ni como unico criterio para detener una busqueda. Los autores recomiendan revisar manualmente tambien los candidatos con puntuacion baja.
- La evaluacion de revisión de afirmaciones es exploratoria: las puntuaciones no estan calibradas y su significado es distinto del de la relevancia de pasajes.
- El limite de 2.048 tokens incluye prompt y esquema; los inputs que lo superan deben rechazarse y no recortar la evidencia de forma silenciosa.
- El modelo solo soporta japones. No es un modelo conversacional ni de proposito general a pesar de la etiqueta `conversational`.
- Riesgo de sesgo y de alucinacion: no evaluado en la documentacion; al emitir puntuaciones y no texto, el riesgo se desplaza a falsos positivos y negativos en la ordenacion.
- Cambio de comportamiento por defecto: desde el 27 de diciembre de 2026, una descarga sin `--revision` devuelve la version general v0.3.0. Quien necesite la version de parada de busqueda debe fijar `v0.1.0` en un directorio separado, ya que el umbral de parada solo aplica a la configuracion original.
- El ID `tkhshtsh0917/torenia-4B-relevance-GGUF` pasara a ser privado el 26 de enero de 2027 a las 09:00 UTC; migrar a `tkhshtsh0917/torenia-4B-GGUF` con `--revision v0.3.0`.
- Los ficheros de distintas versiones comparten nombre, por lo que es obligatorio fijar la revision y usar directorios separados para evitar mezclas.
- Licencia Apache 2.0: permisiva, sin restricciones para uso comercial, con las obligaciones de atribucion habituales.
- Para produccion, conviene fijar el commit del repositorio y verificar cada fichero con el `SHA256SUMS` de esa misma revision.

## Enlaces
- Repositorio GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Revision v0.3.0: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.3.0
- Revision de parada v0.1.0: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.1.0
- Modelo base (exportacion BF16): https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.3.0
- Repositorio de codigo (v0.8.1): https://github.com/tkhshtsh0917/torenia/tree/v0.8.1
- Guia de relevancia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/relevance.md
- Guia de seleccion de evidencia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/selection.md
- Guia de revision de afirmaciones: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/review.md
- Guia de despliegue y version de parada: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/serve.md
