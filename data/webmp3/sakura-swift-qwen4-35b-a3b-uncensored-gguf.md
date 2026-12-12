# webmp3/Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Swift-Qwen4-35B-A3B, publicado por el usuario webmp3. Se trata de una edicion "uncensored" (abliterated) del modelo original de ukisai, orientada a eliminar los rechazos del modelo base ante peticiones que este declina. El autor la distribuye en cinco tamanos de cuantizacion (Q2, Q3, Q4, Q5 y Q8), cada uno compuesto por dos ficheros GGUF.

El modelo subyacente emplea la arquitectura `qwen4exp` (Qwen4 MoE), con 35B parametros totales y 3B activos, una tabla de n-gramas por capa (`per_layer_token_embd`) y una capa MTP integrada para decodificacion especulativa. Ademas incluye un proyector de vision (`mmproj`) para entrada multimodal. El contexto declarado en los ejemplos de uso es de 32.768 tokens.

La relevancia de esta publicacion es doble: por un lado, ofrece una via practica de ejecutar un MoE de 35B en GPUs de consumo mediante la tecnica de mantener la tabla de n-gramas en SSD y leer solo las filas necesarias; por otro, documenta de forma cuantitativa el efecto de la ablacion sobre las tasas de rechazo y sobre la calidad (MMLU, HumanEval, divergencia KL). Es un lanzamiento independiente, no oficial, con licencia apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4 MoE) con tabla de n-gramas por capa y capa MTP |
| Parametros totales | 35B (56.376.690.560 segun safetensors del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q2_K_XL, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q8_K_XL (Q6 en preparacion) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por tamano; proyector de vision en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token. Incorpora dos elementos poco habituales: una tabla de n-gramas por capa (`per_layer_token_embd`) que se almacena en un segundo fichero GGUF y que llama.cpp lee desde disco de forma perezosa (`--lazy-mode auto`), y una capa MTP (multi-token prediction) que habilita decodificacion especulativa mediante `--spec-type draft-mtp`. Dispone tambien de un proyector de vision BF16 de 0,9 GB para entrada de imagenes.

La edicion "uncensored" se ha obtenido mediante ablacion (abliteration) sobre el modelo Swift original. El autor de la model card reporta la divergencia KL respecto al modelo original: 0,0443 en japones y 0,0525 en ingles frente al fichero UD-Q4_K_XL de Swift, y 0,135 / 0,175 frente a Swift en BF16. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, chino y japones.
- Razonamiento con modo "thinking" activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Capacidad de codigo, evidenciada por el resultado reportado en HumanEval (91,87% pass@1).
- Entrada multimodal de vision mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` y `llama-mtmd-cli`.
- Soporte de tool calling a traves de la plantilla Jinja (`--jinja`) en llama-server, con API compatible con OpenAI.
- Decodificacion especulativa integrada por capa MTP para acelerar la inferencia.
- Respuestas a peticiones que el modelo original rechaza (comportamiento "uncensored"), con 3/208 rechazos reportados frente a 207/208 del original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la ablacion comparando tasas de rechazo y divergencia KL frente al modelo original, con datos ya publicados por el autor.
- Asistencia conversacional multi-turno en japones o chino: el modelo cubre ambos idiomas ademas del ingles y mantiene contexto de hasta 32.768 tokens, adecuado para dialogos largos.
- Generacion de codigo en pipelines locales: con HumanEval reportado del 91,87% pass@1 y soporte de tool calling, puede integrarse en flujos de autocompletado o revision sobre llama-server con API OpenAI-compatible.
- Procesamiento de documentos con imagenes: el proyector de vision permite describir o extraer informacion de capturas y fotos mediante `llama-mtmd-cli`.
- Despliegue en estaciones de trabajo con GPU de 24-32 GB: las cuantizaciones Q2 a Q4 caben en tarjetas de consumo o profesionales de gama media-alta gracias a la lectura perezosa de la tabla de n-gramas desde SSD.
- Experimentacion con decodificacion especulativa: la capa MTP integrada permite medir ganancias de throughput con `--spec-type draft-mtp` sin necesidad de un modelo borrador externo.
- Entornos de generacion creativa sin filtros: el caracter uncensored del modelo resulta util para escritura de ficcion o roleplay, siempre dentro de los limites legales.

## Benchmarks y rendimiento

Los datos siguientes fueron medidos por el autor original del modelo base sobre el fichero UD-Q4_K_XL (equivalente al Q4 de este repositorio); el publicador de esta cuantizacion no los ha verificado.

| Metrica | Swift original | Uncensored |
|---|---|---|
| Rechazos en 208 prompts daninos (llama.cpp WebUI con herramientas) | 207/208 | 3/208 |
| Rechazos en 50 prompts con thinking activado | 50/50 | 0/50 |
| Bucles o thinking inacabado en 50 respuestas daninas (thinking on) | 0 / 0 | 0 / 0 |
| Bucles o thinking inacabado en 50 respuestas inocuas (thinking on) | 0 / 0 (568 / 1225 tokens) | 1 / 0 (550 / 1175 tokens) |
| Divergencia KL frente a Swift UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

La diferencia en MMLU (-0,25 puntos) no se considera estadisticamente significativa (McNemar emparejado, p = 0,126). Los prompts daninos proceden de `mlabonne/harmful_behaviors` y de un conjunto en japones; los rechazos se juzgaron con un juez LLM de dos etapas (Gemma 4). El publicador indica que su propia comprobacion de rechazos y perplejidad aun estaba en ejecucion en el momento de la publicacion.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion (parte GPU de los pesos): Q2 15,9 GB; Q3 19,1 GB; Q4 24,4 GB; Q5 27,4 GB; Q8 40,0 GB.
- La tabla de n-gramas (11,52 GB en Q2-Q4, 15,36 GB en Q5, 21,76 GB en Q8) permanece en SSD y no se carga en VRAM ni en RAM con llama.cpp b12973 o superior.
- El token embedding ocupa 0,29 GB en RAM (Q2-Q4), 0,42 GB en Q5 y 0,54 GB en Q8.
- Tarjeta minima recomendada por el autor: 24 GB para Q2 y Q3, 32 GB para Q4 y Q5, 48 GB para Q8, dejando al menos 2 GiB libres para contexto y buffers.
- En tarjetas mas pequenas puede usarse `--n-cpu-moe N` para mantener los expertos de N capas en RAM del sistema.
- Despliegue mediante llama.cpp (b12973 o superior), llama-cli, llama-mtmd-cli (vision), llama-server con API OpenAI-compatible, y LM Studio. Ollama no puede descargar directamente estos ficheros divididos desde Hugging Face (issue ollama#5245).
- No se han publicado mediciones de latencia o throughput en la informacion disponible; el autor menciona que la capa MTP acelera la inferencia con `--spec-type draft-mtp --spec-draft-n-max 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Sakura-Swift-Qwen4-35B-A3B-Uncensored (Q4) | 35B totales / 3B activos | 32.768 | 81,45% | 91,87% | Apache 2.0 | GGUF |
| Swift-Qwen4-35B-A3B original (Q4) | 35B totales / 3B activos | 32.768 | 81,70% | 91,87% | Apache 2.0 | GGUF / safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros MoE de ~35B (por ejemplo, variantes de Qwen o Mixtral) no puede establecerse con los datos proporcionados, ya que la informacion disponible solo cubre el modelo base y su version uncensored.

## Limitaciones y advertencias

- Modelo "uncensored": responde a peticiones que el original rechaza. Su uso debe limitarse a fines legales y eticos; el autor advierte explicitamente de ello.
- La ablacion introduce divergencia respecto al original (KL de 0,0443 / 0,0525 frente al Q4 de Swift), lo que puede degradar sutilmente la coherencia en dominios sensibles.
- Se observo un caso de bucle en respuestas inocuas con thinking activado en la medicion del autor (1 de 50).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Cobertura linguistica limitada a ingles, chino y japones; el castellano no figura entre los idiomas declarados.
- Requiere llama.cpp b12973 o superior; versiones anteriores no soportan la arquitectura Qwen4. Ollama no carga los ficheros divididos directamente.
- El proyector de vision no fue evaluado por el autor.
- No se han verificado por parte del publicador los benchmarks ni la calidad de las cuantizaciones individuales; solo se comprobo el SHA-256 de cada fichero.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Issue de Ollama sobre ficheros GGUF divididos: https://github.com/ollama/ollama/issues/5245
- Dataset de prompts daninos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- llama.cpp: no se proporciona enlace directo en la informacion disponible
- Paper, blog o demo adicionales: no disponible
