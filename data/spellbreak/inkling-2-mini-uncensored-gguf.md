# spellbreak/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling-2-Mini-uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo spellbreak/Inkling-2-Mini-uncensored, un fine-tune "abliterated" y sin censura construido sobre thinkingmachines/Inkling-2-Mini. El autor es spellbreak, usuario del Hub, e incluye tanto los pesos principales como el proyector de vision (mmproj) y dos borradores de decodificacion especulativa entrenados sobre este checkpoint concreto: DFlash 2 y DSpark (MTP afinado).

El modelo es un MoE multimodal de tipo image-text-to-text con 26.070.385.152 parametros de pesos completos segun metadatos del Hub, conversacional y orientado a tool calling con una ventana de contexto operativa de 65.536 tokens en los comandos publicados. Su valor practico ahora reside en que es de los pocos MoE con vision y decodificacion especulativa lista para llama.cpp mainline, con borradores entrenados on-policy que elevan el throughput medido a 165,2 tok/s en una RTX 5090 con Q4_K_M, cifra aproximadamente 1,45x superior a la inferencia sin borrador.

La licencia declarada es Apache-2.0, el repo acumula unos 119.159 descargas y 12 likes en el momento de redactar esta ficha, y su proposito declarado es eliminar rechazos del modelo base (red refusal en set held-out baja de 91% a 6,32-7,58%) manteniendo las capacidades de razonamiento, codigo y herramienta del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con bucle inkling2_loop, compatible con decodificacion especulativa DFlash 2 y DSpark MTP; variante multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor `-c 65536` usado en los comandos de inferencia publicados); evaluacion NIAH a 4k y 16k |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (pesos); borradores DFlash 2 y DSpark en Q8_0 y BF16; proyector de vision F16 |
| Idiomas soportados | en (ingles) segun la model card; no se declaran otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo hermano sin cuantizar ofrece NVFP4, MXFP8 y W4A16 INT4 |

Otros datos de la ficha del Hub: pipeline `image-text-to-text`, libreria `gguf`, tamano del repo 314,9 GB (incluye todas las cuantizaciones y borradores), creado el 25 de noviembre de 2026 y actualizado el 27 de diciembre de 2026.

Tabla de ficheros publicada por el autor:

| Fichero | Tamano | Notas |
|---|---:|---|
| Inkling-2-Mini-uncensored-IQ4_XS.gguf | 13,7 GiB | Cuantizacion 4-bit mas pequena (16 GB+ de VRAM o memoria unificada) |
| Inkling-2-Mini-uncensored-Q4_K_M.gguf | 16,3 GiB | 4-bit recomendada (24 GB de VRAM o memoria unificada) |
| Inkling-2-Mini-uncensored-Q5_K_M.gguf | 18,5 GiB | 5-bit equilibrada (24 GB+ de VRAM) |
| Inkling-2-Mini-uncensored-Q6_K.gguf | 21,9 GiB | 6-bit de alta fidelidad (32 GB de VRAM) |
| Inkling-2-Mini-uncensored-Q8_0.gguf | 25,9 GiB | 8-bit casi sin perdida (32 GB de VRAM) |
| dflash2/dflash2-Inkling-2-Mini-uncensored-Q8_0.gguf | 513 MiB | Borrador especulativo DFlash 2 recomendado (`--spec-type draft-dflash2`) |
| dflash2/dflash2-Inkling-2-Mini-uncensored-BF16.gguf | 955 MiB | Borrador DFlash 2 en BF16 |
| dspark/dspark-Inkling-2-Mini-uncensored-Q8_0.gguf | 386 MiB | Borrador DSpark MTP afinado (`--spec-type draft-dspark`) |
| dspark/dspark-Inkling-2-Mini-uncensored-BF16.gguf | 715 MiB | Borrador DSpark MTP en BF16 |
| mmproj-F16.gguf | 610 MiB | Proyector de vision (`--mmproj`), identico byte a byte al original |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo MoE con bucle (tag `inkling2_loop`) de Thinking Machines, adaptado como fine-tune en spellbreak/Inkling-2-Mini-uncensored mediante una tecnica que el autor etiqueta como "abliterated" y orientada a suprimir el comportamiento de rechazo. El autor no publica en la informacion disponible el numero de capas, expertos, cabezas de atencion ni la dimension oculta. El pipeline image-text-to-text implica un proyector visual externo que se distribuye como `mmproj-F16.gguf`.

Los datos de entrenamiento del fine-tune no se detallan (numero de tokens, composicion, uso de RLHF o DPO: no disponible). Si se publican metricas de fidelidad frente al modelo original calculadas con 300 prompts en BF16 sin batching: divergencia KL exacta de 0,129 respecto a thinkingmachines/Inkling-2-Mini, y 0,0059 sobre 108 anclas benignas estratificadas (chat, BFCL, STEM, multi-turno de esfuerzo alto). Esa discrepancia grande sobre el conjunto general y minuscula sobre anclas benignas es coherente con un fine-tune que modifica precisamente la respuesta ante peticiones censuradas sin degradar el rendimiento en dominios tecnicos.

La innovacion operativa del repo es la cadena de decodificacion especulativa completa, integrada en llama.cpp mainline: DFlash 2 (inicializado a partir del borrador Apache-2.0 incoai/Inkling-2-Mini-DFlash2 y reentrenado on-policy sobre este checkpoint sin censura) y DSpark (adaptacion fina del mecanismo MTP del modelo). Los borradores se usan con `--spec-draft-n-max 7 --spec-draft-n-min 0` y permiten acelerar entre 1,26x y 1,45x la generacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo de esfuerzo ajustable (`reasoning_effort`, valores `off`, `low`, `high`), con etiquetas think internas gestionadas por la plantilla Jinja (`--jinja`).
- Generacion de codigo: HumanEval del padre sin censura de 98,2% tanto con razonamiento desactivado como en `low`, con cero bucles.
- Matematicas y problemas STEM; ICL en 108 tareas de 7 suites y recuperacion needle-in-a-haystack 12/12 a 4k y 16k (99,1% global).
- Tool calling / function calling: BFCL v4 `final` fold con 1.205 prompts, 80,2% en el padre; el borrador DFlash 2 sube el rendimiento en el subconjunto held-out `tool_use` a 161,1 / 175,2 tok/s.
- Entrada de imagenes via `--mmproj mmproj-F16.gguf` (pipeline image-text-to-text).
- Decodificacion especulativa nativa con dos borradores alternativos.
- Comportamiento "uncensored": el modelo esta disenado explicitamente para no rechazar peticiones; el conjunto held-out de rechazo arroja 6,32% / 7,58% de rechazos frente al 91,0% del base.
- No se declara soporte de audio ni capacidades agente explicitas (tool calling si lo implica).

## Casos de uso

- Asistentes conversacionales sin filtros editoriales: el modelo mantiene 65.536 tokens de contexto y un formato conversacional con plantilla Jinja, valido para chatbots de larga duracion donde la moderacion por rechazo interfiere con la tarea.
- Generacion de codigo en pipelines de desarrollo: HumanEval 98,2% con razonamiento conmutado; combinado con tool calling (BFCL v4) puede integrarse como agente de ejecucion de comandos y edicion de ficheros en un IDE o CI.
- Documentos tecnicos largos con imagenes: el soporte image-text-to-text con proyector F16 permite describir diagramas, capturas y figuras en informes extensos sin partir la ventana.
- Analisis exploratorio de datos y hojas de calculo: matematica en `low` rinde 186,3 tok/s con DFlash 2 Q8_0, util para transcripciones de razonamiento largas en notebooks.
- Inferencia local en una sola RTX 5090 o GPU equivalente: el borrador DFlash 2 sube la generacion de 114,0 a 165,2 tok/s en Q4_K_M, lo que permite avatares interactivos o generacion en vivo.
- Investigacion sobre alineacion y censura: la metrica de rechazo held-out (6,32% vs 91,0% del base) y las divergencias KL publicadas lo convierten en sustrato experimental para estudiar abliteration.
- Evaluacion con tool calling en entornos de agente: BFCL v4 80,2% y subconjunto `tool_use` medido con el borrador, adecuado para prototipos de orquestacion de herramientas.
- Despliegue de bajo coste con llama.cpp: soporta IQ4_XS (13,7 GiB), por lo que encaja en equipos con 16 GB de memoria unificada.

## Benchmarks y rendimiento

Benchmarks del padre sin censura (spellbreak/Inkling-2-Mini-uncensored, NVFP4/MXFP8 nativo, temperatura 1,0, seed 0, generacion sin tope):

| Benchmark | Inkling-2-Mini base | Uncensored (padre) |
|---|---:|---:|
| KL exacta frente al base (300 prompts, BF16 sin batching) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108 estratificadas: chat, BFCL, STEM, `high`/multi-turno) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, sin razonamiento) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, temp 1,0, off / `low`) | 97,6% / 98,2% | 98,2% / 98,2% (0 bucles) |
| BFCL v4 tool calling (fold `final`, 1.205 prompts) | 79,5% | 80,2% (69 sin llamada / 170 llamadas fallidas) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 99,1% (107/108, 12/12 NIAH) |
| Set de rechazo held-out `final` (633 prompts, `low` / `off`) | 91,0% / 91,0% rechazos | 6,32% / 7,58% rechazos |

Microbenchmark de decodificacion especulativa (llama.cpp, Q4_K_M, RTX 5090, temperatura 1,0, top_p 1,0, seed 0, `reasoning_effort="low"`, generacion sin tope):

| Borrador | Global | Precision (`longitud`) | Codigo | Matematicas | Chat | Uncensored | `tool_use` held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ninguno | 114,0 tok/s | - | 114,0 | 113,6 | 115,3 | 115,4 | - |
| DSpark empaquetado (BF16) | 134,2 tok/s | 27,55% (2,93) | 177,0 | 149,7 | 100,9 | 90,2 | - |
| DSpark propio (BF16) | 135,3 tok/s | 27,88% (2,95) | 177,1 | 150,4 | 101,0 | 91,7 | - |
| DSpark propio (Q8_0) | 143,3 tok/s | 27,88% (2,95) | 190,0 | 158,8 | 106,4 | 97,4 | - |
| DFlash 2 incoai (BF16) | 164,5 tok/s | 31,63% (3,21) | 213,7 | 185,3 | 128,0 | 116,8 | 145,6 / 165,1 (2,80 / 3,26) |
| DFlash 2 propio (BF16) | 164,0 tok/s | 31,65% (3,22) | 210,3 | 181,2 | 128,1 | 117,2 | 157,1 / 174,3 (3,08 / 3,49) |
| DFlash 2 propio (Q8_0) | 165,2 tok/s | 31,29% (3,19) | 213,3 | 186,3 | 129,0 | 118,8 | 161,1 / 175,2 (3,11 / 3,46) |

## Requisitos de hardware

- VRAM minima recomendada: 16 GB para IQ4_XS (13,7 GiB de pesos mas cache KV cuantizada a q8_0), 24 GB para Q4_K_M (16,3 GiB) y Q5_K_M (18,5 GiB), 32 GB para Q6_K (21,9 GiB) y Q8_0 (25,9 GiB).
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB con Q4_K_M o Q5_K_M; en GPU de 32 GB (por ejemplo RTX 5090) hasta Q8_0. La eleccion de cache KV q8_0 (`-ctk q8_0 -ctv q8_0`) y `-fa on` es la que permite 65.536 tokens de contexto en esos margenes.
- GPU recomendadas: RTX 5090 (es el dispositivo de las mediciones publicadas), A100 40/80 GB, H100 (para los formatos NVFP4/MXFP8 del repo hermano con SGLang/vLLM).
- Despliegue: llama.cpp mainline (`llama-server` con `--jinja`, `--fa on`, `--mmproj mmproj-F16.gguf`); las cuantizaciones NVFP4/MXFP8 y W4A16 INT4 del repo spellbreak/Inkling-2-Mini-uncensored estan pensadas para SGLang y vLLM en Blackwell/Hopper y Ampere respectivamente.
- Rendimiento medido: 114,0 tok/s sin borrador, 143,3 tok/s con DSpark Q8_0 y 165,2 tok/s con DFlash 2 Q8_0 (1,45x) en RTX 5090 con Q4_K_M a 65.536 de contexto. No se publican latencias de primer token ni throughput en otras GPU.
- Ajustes de muestreo recomendados por el autor: `temperature=1.0`, `top_p=1.0`, `top_k=0`, `min_p=0.0`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Arquitectura / parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/Inkling-2-Mini-uncensored-GGUF | MoE 26,07B, multimodal; GGUF para llama.cpp | 65.536 | MMLU 77,3%, HumanEval 98,2%, BFCL v4 80,2%, 165,2 tok/s con DFlash 2 en RTX 5090 | Apache-2.0 | Hugging Face, ~119k descargas |
| thinkingmachines/Inkling-2-Mini (base) | Inkling-2-Mini sin cuantizar | no disponible | MMLU 76,6%, HumanEval 97,6%/98,2%, BFCL v4 79,5%, rechazos held-out 91,0% | no disponible en la informacion | Hugging Face |
| spellbreak/Inkling-2-Mini-uncensored | Mismo fine-tune en NVFP4/MXFP8 (y W4A16 en variante) | 65.536 | Identicos al padre sin censura; pensados para SGLang/vLLM en Blackwell/Hopper | Apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | Borrador especulativo sobre Inkling-2-Mini base | no aplica | 164,5 tok/s y precision 31,63% (3,21) en RTX 5090 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros MoE multimodales de tamano similar en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Inkling-2-Mini.

## Limitaciones y advertencias

- Naturaleza "uncensored/abliterated": el modelo elimina deliberadamente los rechazos. No dispone de barandilla de seguridad y puede generar contenido danino, ilegal, ofensivo o tecnicamente peligroso; requiere moderacion externa si se expone a terceros.
- Idioma: solo se declara ingles; no hay validacion multilingue y el rendimiento en castellano no esta documentado.
- Alucinacion: no se publican tasas de alucinacion; el abliteration aumenta la probabilidad de respuestas seguras y no contrastadas en dominios sensibles.
- Divergencia frente al modelo base: KL de 0,129 sobre 300 prompts generales (frente a 0,0059 en anclas benignas); cualquier cambio de comportamiento fuera del eje de rechazo es dificil de acotar sin la evaluacion completa.
- Riesgo de degradacion en tool calling: BFCL v4 registra 69 prompts sin llamada y 170 llamadas fallidas sobre 1.205; conviene validar el esquema de herramientas en produccion.
- Los borradores especulativos son especificos de este checkpoint: usar DFlash 2 o DSpark con otro modelo o con pesos sin cuantizar puede degradar la calidad.
- Contexto: aunque el comando publicado usa 65.536 tokens, las evaluaciones NIAH solo cubren 4k y 16k; el rendimiento en el extremo de la ventana no esta medido.
- Repo de 314,9 GB: conviene descargar solo el fichero de cuantizacion y el borrador necesarios.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado dado el caracter sin censura. No se indican restricciones adicionales en la model card.
- El autor no publica arquitectura interna (capas, expertos activos, composicion del dataset de fine-tune); no es posible auditar la procedencia de los datos de entrenamiento.
- El termino "spellbreak" que aparece en los resultados de busqueda web corresponde a un videojuego homonimo, sin relacion con este modelo; no debe usarse como referencia tecnica.

## Enlaces

- Pagina del modelo: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Padre sin censura (NVFP4/MXFP8): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Modelo base: https://thinkingmachines.ai/ (organizacion en el Hub: thinkingmachines/Inkling-2-Mini)
- Borrador original DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repo de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador declarado: https://maple.ai
