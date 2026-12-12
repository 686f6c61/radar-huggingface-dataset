# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

Qwen4-35B-A3B-GGUF-noimatrix es una colección no oficial de cuatro cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado por el usuario rafikiaos. El modelo base pertenece al equipo Qwen de Alibaba Cloud y emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). El repositorio ofrece versiones IQ4_XS, Q4_K_M, Q5_K_M y Q6_K en un único archivo cada una, pensadas para ejecutarse con llama.cpp en equipos que no pueden alojar el GGUF Q8_0 de referencia (49,0 GB).

La particularidad de estas cuantizaciones es que se generaron sin importance matrix ni datos de calibración, partiendo de una conversión BF16 única de los pesos originales. El autor mantiene en Q8_0 los tensores sensibles (embeddings de entrada y salida, proyecciones de atención y expertos compartidos) y aplica el tipo de cuantización nominal al resto. El objetivo declarado es ofrecer una alternativa funcional en memoria reducida con pérdida de calidad medida y documentada.

Es relevante ahora porque permite desplegar un MoE de 35B en GPUs de 24 GB (Q4_K_M, 23,6 GiB tras carga) manteniendo velocidades de decodificación prácticamente idénticas a Q8_0 en el banco de pruebas del autor. La licencia Apache 2.0 del modelo base se conserva. El repositorio no incluye el proyector de visión (mmproj) ni el modelo borrador de predicción multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); nombre de arquitectura GGUF `qwen4exp` |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens probados en el banco del autor; máximo oficial no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (sin importance matrix) |
| Idiomas soportados | No disponible (el autor probó tres idiomas en su suite: captions en tres lenguas, sin detallar cuáles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único por cuantización, sin shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas Mixture of Experts: de los 55.518 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un denso de tamaño equivalente. La arquitectura GGUF se registra como `qwen4exp`, lo que exige una build de llama.cpp que la soporte (el autor usó el commit `1579b02545274244eb159d204218d8dfab37baf0`). El modelo base incorpora además un proyector de visión (mmproj) y un modelo borrador de predicción multi-token (MTP) para decodificación especulativa, aunque estas cuantizaciones contienen únicamente el backbone de texto.

El proceso de cuantización partió de una conversión BF16 única de los pesos originales (revisión `849378c8db0d4537b7c6731738147378729d8920`), evitando la acumulación de errores que ocurre al cuantizar desde otra cuantización. Se aplicó una keep-list que fija en Q8_0 los embeddings de entrada y salida, las proyecciones de atención y los expertos compartidos; el embedding por capa se mantiene en IQ4_NL y algunos tensores pequeños en BF16 o F32. No se usó importance matrix ni datos de calibración. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat heredada del modelo base.
- Razonamiento y planificación: el autor evaluó tareas de planificación en su suite de 36 tareas.
- Generación de código con tests: incluida en la suite de evaluación del autor.
- Extracción estructurada de JSON: evaluada en el banco de pruebas.
- Tool calling / function calling: evaluado por el autor, aunque advierte que no probó el comportamiento de elección de herramienta entre distintos clientes.
- Capacidades multilingües: el autor probó captions en tres idiomas, sin especificar cuáles; el resto de idiomas no está verificado.
- Modo de razonamiento (reasoning effort): el modelo base lo soporta; en las pruebas del autor se desactivó.
- Visión: el modelo base la soporta, pero estas cuantizaciones no incluyen el mmproj, por lo que no está disponible en este repositorio.
- Decodificación especulativa: el modelo base dispone de MTP, pero el borrador no está incluido ni probado con estos archivos.

## Casos de uso

- Despliegue en GPU de 24 GB: con Q4_K_M (23,6 GiB tras carga) se puede ejecutar un MoE de 35B en una RTX 4090 o similar, algo imposible con el Q8_0 de referencia (37,3 GiB). Adecuado para prototipado local y entornos de desarrollo con VRAM limitada.
- Servicio de chat multi-turno con contexto largo: la ventana probada de 131.072 tokens permite mantener conversaciones extensas o resumir documentos largos; el autor verificó decodificación estable hasta 32k.
- Extracción de datos estructurados: la tarea de extracción JSON de la suite del autor valida su uso en pipelines de parseo de documentos a esquemas, con la cautela de que todas las cuantizaciones fallaron algunas tareas en todas las pasadas.
- Asistencia de código en CI/CD: la tarea de generación de código con tests sugiere integración en flujos de revisión o generación de tests, aunque conviene validar la salida automáticamente dado el riesgo de alucinación.
- Agentes con tool calling: soporta llamadas a funciones, útil para orquestación de agentes; el autor no probó el comportamiento de selección de herramienta entre clientes, por lo que requiere validación propia.
- Generación de contenido SEO y descripciones: la suite incluye bloques SEO y captions multilingües, lo que lo hace apto para generación de metadatos y descripciones a escala.
- Planificación de tareas: evaluado en la suite del autor; puede emplearse en descomposición de objetivos en pasos, con verificación humana en producción.

## Benchmarks y rendimiento

Datos del banco de pruebas del autor (una GPU de 96 GB, llama.cpp, contexto 131.072, una petición simultánea, caché KV q8_0, flash attention, sin decodificación especulativa, sin visión, reasoning effort desactivado, temperatura 0,7; referencia Q8_0 de ggml-org):

| Cuantizacion | Tamano (GB) | GPU tras carga (GiB) | Decode 1k (tok/s) | Decode 32k (tok/s) | Puntuacion tareas (media de 3 pasadas) | Perplejidad |
|---|---|---|---|---|---|---|
| Q8_0 (referencia) | 49,0 | 37,3 | 150,5 | 134,6 | 0,945 | 7,6390 |
| Q6_K | 41,2 | 30,0 | 149,5 | 133,9 | 0,938 | 7,6274 |
| Q5_K_M | 37,6 | 26,7 | 151,3 | 134,3 | 0,948 | 7,6272 |
| Q4_K_M | 34,3 | 23,6 | 151,2 | 134,5 | 0,937 | 7,6313 |
| IQ4_XS | 32,1 | 21,6 | 150,3 | 134,2 | 0,942 | 7,6573 |

La suite consta de 36 tareas propias (captions en tres idiomas, extracción JSON, código con tests, planificación, tool calls, bloques SEO), con evaluadores automáticos y 3 pasadas con semillas fijas. Los rangos de aprobación de las cinco builds se solapan, por lo que el autor no puede distinguirlas en estas tareas. La velocidad de decodificación fue plana entre todas las cuantizaciones. La perplejidad se midió sobre texto propio reservado, ventanas de 512 tokens, 189 ventanas, y no es comparable con cifras de otros textos. IQ4_XS presentó la mayor perplejidad (+0,24 % frente a Q8_0) y violaciones de reglas duras en dos pasadas; Q4_K_M registró la pasada individual más baja (0,918). No se probó contexto más allá de 32k, peticiones paralelas, visión, ni idiomas fuera de los tres de la suite. No hay afirmaciones sobre cuantizaciones con imatrix.

## Requisitos de hardware

- VRAM estimada tras carga: 21,6 GiB (IQ4_XS), 23,6 GiB (Q4_K_M), 26,7 GiB (Q5_K_M), 30,0 GiB (Q6_K), 37,3 GiB (Q8_0 de referencia).
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M e IQ4_XS.
- En GPU de consumo: Q4_K_M (23,6 GiB) e IQ4_XS (21,6 GiB) caben ajustadamente en una RTX 4090 de 24 GB; Q5_K_M y Q6_K requieren más de 24 GB.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `qwen4exp` (commit indicado por el autor). No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: decodificación de 149,5 a 151,3 tok/s a 1k de contexto y de 133,9 a 134,6 tok/s a 32k, con una sola petición y en la máquina del autor; el rendimiento con peticiones paralelas no se probó.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (Q8_0, ggml-org) | 55,5B | ~3B | 131.072 probado | Apache 2.0 | GGUF | Referencia de calidad; 49,0 GB, 37,3 GiB tras carga |
| Qwen4-35B-A3B Q4_K_M (este repo) | 55,5B | ~3B | 131.072 probado | Apache 2.0 | GGUF | 34,3 GB, 23,6 GiB tras carga; puntuación 0,937 frente a 0,945 |
| Qwen4-35B-A3B IQ4_XS (este repo) | 55,5B | ~3B | 131.072 probado | Apache 2.0 | GGUF | 32,1 GB, 21,6 GiB tras carga; mayor perplejidad y violaciones en dos pasadas |
| Otras alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Cuantizaciones sin importance matrix ni calibración: la pérdida de calidad no está optimizada, y el autor no hace afirmaciones sobre cuantizaciones con imatrix.
- IQ4_XS mostró la mayor perplejidad (+0,24 % frente a Q8_0) y violaciones de reglas duras en dos pasadas; Q4_K_M registró la peor pasada individual (0,918).
- Todas las builds, incluida Q8_0, fallaron varias de las mismas tareas en todas las pasadas: existe un suelo de error inherente al modelo base en la suite del autor.
- No se probó contexto más allá de 32k, peticiones paralelas, visión, comportamiento de elección de herramienta entre clientes ni idiomas fuera de los tres de la suite.
- El proyector de visión (mmproj) y el modelo borrador MTP no están incluidos; usar los archivos de ggml-org para esas funciones queda bajo responsabilidad del usuario.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en esta ficha; se remite a la model card upstream.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio es no oficial y no está afiliado ni respaldado por el equipo Qwen ni por ggml-org.
- Requiere una build de llama.cpp que soporte la arquitectura `qwen4exp`; versiones sin ese soporte no cargarán los archivos.
- La suite de evaluación y los prompts crudos no se publican, por lo que los resultados no son reproducibles de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado por el autor: `1579b02545274244eb159d204218d8dfab37baf0`
- Repositorio ggml-org con GGUF Q8_0 de referencia: no disponible en la información proporcionada
