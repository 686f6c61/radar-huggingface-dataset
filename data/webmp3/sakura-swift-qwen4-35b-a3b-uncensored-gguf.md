# webmp3/Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF es una reedicion comunitaria sin censura del modelo Swift-Qwen4-35B-A3B de ukisai, distribuida en formato GGUF por el usuario webmp3. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, disenado para generacion de texto conversacional y con soporte de entrada de vision mediante un proyector multimodal.

El modelo parte del checkpoint original y aplica una modificacion de tipo "abliterated" o "uncensored" que elimina la mayor parte de los rechazos ante peticiones consideradas daninas. Segun las mediciones del autor original, las negativas caen de 207/208 a 3/208 en un conjunto de 208 prompts daninos, manteniendo practicamente intacto el rendimiento en MMLU (81,70% frente a 81,45%) y HumanEval (91,87% en ambos).

La relevancia actual radica en que ofrece una alternativa de 35B con solo 3B activos, lo que permite inferencia en GPU de consumo con cuantizaciones Q2 a Q4, e incluye una tabla de n-gramas por capa y una capa MTP integrada para decodificacion especulativa, ademas de un proyector de vision. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4 MoE) con tabla de n-gramas por capa y capa MTP integrada |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de llama-server; no se especifica maximo oficial) |
| Tipos de cuantizacion | Q2_K_XL, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K, Q8_K_XL |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos por tamano: modelo + tabla de n-gramas), mas proyector de vision `mmproj-Qwen4-35B-A3B-BF16.gguf` |

## Arquitectura y entrenamiento

La arquitectura es `qwen4exp`, una variante MoE de Qwen4 con 35B parametros totales y 3B activos. Incluye dos elementos tecnicos destacables: una tabla de n-gramas por capa (`per_layer_token_embd`) almacenada en un segundo archivo GGUF, y una capa MTP (Multi-Token Prediction) integrada que permite decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 2`. Ademas, admite entrada de vision mediante un proyector multimodal separado de 0,9 GB en BF16.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se empleo RLHF o DPO. La model card no documenta estos extremos; unicamente indica que el modelo deriva de `ukisai/Swift-Qwen4-35B-A3B` y que la edicion "uncensored" se obtiene mediante ablacion de las capas responsables de los rechazos. La cuantizacion emplea imatrix, segun los tags del repositorio.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, chino y japones.
- Razonamiento con modo "thinking" activable o desactivable mediante `enable_thinking` en el chat template.
- Generacion de codigo: HumanEval pass@1 de 91,87% segun el autor original.
- Conocimiento general: MMLU de 81,45% (14.042 preguntas).
- Entrada de vision con el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (no evaluado por el autor de la cuantizacion).
- Decodificacion especulativa nativa mediante la capa MTP integrada.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza (3/208 negativas frente a 207/208).
- No se documenta soporte explicito de tool calling ni de function calling en la model card; los tags incluyen `conversational` y `endpoints_compatible`, pero no se detalla el mecanismo.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: con HumanEval pass@1 del 91,87% y 3B parametros activos, puede servir como asistente de autocompletado o revision de codigo con coste de inferencia reducido en GPU de 24 GB en Q3.
- Atencion al cliente multilingue en ingles, chino y japones: la ventana de 32768 tokens permite conversaciones multi-turno con historial largo; la ausencia de rechazos evita bloqueos en consultas sensibles pero exige filtrado propio.
- Procesamiento de imagenes con el proyector de vision: descripcion de imagenes y extraccion de informacion mediante `llama-mtmd-cli` con `--mmproj`. Adecuado para tareas de OCR o catalogacion en local.
- Investigacion sobre seguridad y alineacion: la edicion permite estudiar el comportamiento de un modelo ablacionado frente al original, con metricas de KL divergence documentadas (0,0443 en japones y 0,0525 en ingles contra el Q4 original).
- Despliegue local en estaciones de trabajo con GPU de 24 GB: las cuantizaciones Q2 y Q3 caben en tarjetas de 24 GB dejando 9,2 GiB y 6,2 GiB respectivamente para contexto y buffers, con la tabla de n-gramas leida desde SSD mediante `--lazy-mode auto`.
- Servidor OpenAI-compatible en local: `llama-server` expone `/v1` y un chat web en el puerto 8080, util para prototipado de aplicaciones sin coste de API.
- Razonamiento con modo thinking para tareas de matematicas o analisis: el modo thinking activado con `--temp 1.0 --top-p 0.95 --top-k 20` y la capa MTP para acelerar la generacion.

## Benchmarks y rendimiento

Datos medidos por el autor original sobre el archivo UD-Q4_K_XL (equivalente al Q4 de esta edicion):

| Metrica | Swift Original | Uncensored |
|---|---:|---:|
| Rechazos en 208 prompts daninos (llama.cpp WebUI, con herramientas) | 207/208 | 3/208 |
| Rechazos en 50 prompts con thinking activado | 50/50 | 0/50 |
| Respuestas daninas con thinking: bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inocuas con thinking: bucles / thinking inacabado (media think / total tokens) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| KL divergence frente a Swift UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| KL divergence frente a Swift BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

Datos medidos por el autor de la cuantizacion sobre UD-Q3_K_XL en CPU con llama.cpp b12973:

| Metrica | Swift | Esta edicion |
|---|---:|---:|
| Rechazos en 104 prompts daninos (recuento por palabras clave, thinking off) | 102 | 2 |
| Perplejidad en WikiText-2, 8 fragmentos de 512 tokens (menor es mejor) | 6,973 | 7,272 |

Notas del autor original: muestreo recomendado, sin system prompt, thinking desactivado salvo indicacion; rechazos juzgados por un juez LLM de dos etapas (Gemma 4); prompts de `mlabonne/harmful_behaviors` y un conjunto en japones; la diferencia en MMLU (-0,25 puntos) no es estadisticamente significativa (McNemar emparejado, p = 0,126).

## Requisitos de hardware

- VRAM estimada por cuantizacion (parte GPU de los pesos, segun cabeceras de archivo):
  - Q2: 15,9 GB (14,8 GiB), tarjeta minima 24 GB, quedan 9,2 GiB.
  - Q3: 19,1 GB (17,8 GiB), tarjeta minima 24 GB, quedan 6,2 GiB.
  - Q4: 24,4 GB (22,8 GiB), tarjeta minima 32 GB, quedan 9,2 GiB.
  - Q5: 27,4 GB (25,5 GiB), tarjeta minima 32 GB, quedan 6,5 GiB.
  - Q6: 28,8 GB (26,8 GiB), tarjeta minima 32 GB, quedan 5,2 GiB.
  - Q8: 40,0 GB (37,2 GiB), tarjeta minima 48 GB, quedan 10,8 GiB.
- La tabla de n-gramas (11,52 GB en Q2-Q4, 15,36 GB en Q5, 21,76 GB en Q6-Q8) permanece en SSD y se lee bajo demanda con `--lazy-mode auto` (valor por defecto en llama.cpp b12973 y posteriores). El token embedding (0,29-0,54 GB) permanece en RAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q2 y Q3; A6000, RTX 6000 Ada o A100 40 GB para Q4-Q6; A100 80 GB o H100 para Q8.
- En tarjetas mas pequenas puede usarse `--n-cpu-moe N` para mantener los expertos de N capas en RAM del sistema.
- Opciones de despliegue: llama.cpp b12973 o superior (llama-cli, llama-mtmd-cli, llama-server), LM Studio (no probado), Ollama no puede descargar los archivos divididos directamente desde Hugging Face (issue ollama#5245).
- Latencia y throughput: no disponibles. Se recomienda activar `--spec-type draft-mtp --spec-draft-n-max 2` para acelerar con la capa MTP integrada.
- Todos los tamanos de la tabla estan calculados a partir de las cabeceras de archivo; ninguno fue probado en GPU por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura-Swift-Qwen4-35B-A3B-Uncensored (esta ficha) | 35B totales / 3B activos | 32768 (ejemplo) | 81,45% | 91,87% | Apache 2.0 | GGUF en HF |
| Swift-Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 81,70% | 91,87% | no disponible | HF (ukisai) |
| Alternativas MoE de ~30-35B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base original.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser una edicion "abliterated" es previsible que el modelo reproduzca contenido danino o sesgado sin filtros, por lo que requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado metricas especificas; la perplejidad en WikiText-2 aumenta de 6,973 a 7,272 en Q3 respecto al original, lo que sugiere una ligera degradacion de la calidad tras la ablacion.
- Limitaciones de contexto o idioma: solo se declaran ingles, chino y japones; el contexto maximo oficial no esta documentado (el ejemplo usa 32768 tokens). La evaluacion de rechazos se hizo con prompts en ingles y japones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente de usar el modelo de forma responsable y dentro de la ley; el contenido generado puede vulnerar normativa si no se filtra.
- Caveats para produccion: requiere llama.cpp b12973 o superior; cada cuantizacion consta de dos archivos que deben mantenerse juntos; Ollama no soporta la carga directa de GGUF divididos desde HF; el proyector de vision no fue evaluado; los tamanos de VRAM son calculados, no medidos en GPU; el modelo no es una release oficial de los autores originales.
- El modelo no documenta soporte explicito de tool calling, agentes o multi-step reasoning en la model card, aunque los tags incluyen `conversational` y `endpoints_compatible`.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Swift-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Issue de Ollama sobre GGUF divididos: https://github.com/ollama/ollama/issues/5245
