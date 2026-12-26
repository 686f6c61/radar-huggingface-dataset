# peenerbox/Gemma-4-Dark-Orthia-Untied-31B-exl3

## Resumen

Gemma-4-Dark-Orthia-Untied-31B-exl3 es una cuantizacion EXL3 de precision mixta publicada por el usuario peenerbox sobre el modelo base Nimbz/Gemma-4-Dark-Orthia-Untied-31B, un merge denso de 31B de la familia Gemma-4 orientado a roleplay y prosa sin censura, con `lm_head` "untied" (Pantheon). El paquete no es un modelo nuevo sino una receta de cuantizacion de 5,38 bits por peso efectivos disenada y verificada especificamente para `xe-serve v0.19.0+` y una unica GPU Intel Arc Pro B70 de 32 GB.

La relevancia practica esta en que permite ejecutar un modelo multimodal de 31B con ventana de 128K en una GPU de consumo profesional de 32 GB, manteniendo la torre de vision en BF16 sin cuantizar y el `lm_head` a 8 bpw para preservar la fidelidad de prosa que caracteriza al merge original. Incluye benchmarks en vivo de prefill y decodificacion, resultados de NIAH a 5.237 tokens y una receta reproducible de conversion con `exllamav3 v1.7.4`.

El repositorio ocupa 25,2 GB, tiene 50 descargas y 0 likes en el momento de la consulta, y declara licencia Apache 2.0. Los metadatos del Hub informan de 12.554.292.844 parametros de pesos completos, cifra que no coincide con la denominacion "31B" del nombre del modelo y que se reproduce tal cual sin interpretacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4 (transformer denso con torre de vision), formato de cuantizacion EXL3 (`mul1`) |
| Parametros totales | 31B segun denominacion del modelo; 12.554.292.844 segun metadatos de pesos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens (128K) verificado en `xe-serve`; tambien probado a 32K y 64K |
| Tipos de cuantizacion | EXL3 de precision mixta: atencion 6,0 bpw, MLPs de borde (capas 0-3 y 56-59) 6,0 bpw, MLPs centrales (capas 4-55) 5,0 bpw, `lm_head` 8,0 bpw; media efectiva 6,1461 bits/peso; 5,38 bpw nominales de la receta (`a6/m5/h8`) |
| Idiomas soportados | no disponible en metadatos; la model card menciona pruebas de roleplay en aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria `exllamav3`), bloque `had_block: 128` |

Datos adicionales de la inspeccion con `xe-serve v0.19.0 inspect`: arquitectura `gemma4`, `quant_method: exl3`, `format_version: 1.7.4`, tier `EXL3-5.38`. Desglose de tensores: 778 tensores en BF16 (3,6999 GiB) y 411 tensores EXL3 (19,6843 GiB), para un total de 23,3842 GiB en disco cargados.

## Arquitectura y entrenamiento

El modelo subyacente es un merge denso de Gemma-4 de 31B con la cabeza de salida `lm_head` desacoplada ("untied Pantheon"), una modificacion que segun el autor es lo que da al modelo su calidad de prosa en roleplay. El pipeline declarado es `image-text-to-text`, es decir, incluye torre de vision para entrada de imagenes y texto. La cuantizacion se realiza con `exllamav3` mediante un fichero de receta (`recipe.yaml`) y asignacion diferenciada de bits por tipo de tensor.

La receta busca un equilibrio explicito: se mantiene atencion a 6,0 bpw para conservar consistencia de personaje a largo plazo y activar la ruta rapida de desempaquetado INT8 de `xe-serve`; las capas MLP iniciales y finales (0-3 y 56-59) quedan a 6,0 bpw mientras las centrales (4-55) bajan a 5,0 bpw; el `lm_head` se protege a 8,0 bpw con una SQNR medida de 53,31; y tanto la torre de vision (`-vb 16`) como `embed_tokens` (`-eb 16`) permanecen en BF16, con las embeddings alojadas automaticamente en RAM del host por `xe-serve`. El proceso de conversion es reproducible con el comando documentado en la model card sobre una NVIDIA RTX PRO 6000 de 96 GB, usando `-cb mul1 -cr 125 -cc 4096`.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO para el modelo base. La funcion del repositorio es exclusivamente la cuantizacion, no el entrenamiento.

## Capacidades

- Generacion de texto conversacional y roleplay de personaje, con fidelidad de prosa reforzada por el `lm_head` untied a 8 bpw.
- Entrada multimodal imagen-texto a traves de la torre de vision en BF16 sin cuantizar; en los benchmarks publicados se desactiva con `--no-vision`, pero el modelo la incluye.
- Contexto muy largo: hasta 128K tokens, con prueba de aguja en un pajar superada (`NIAH_PASS = True`) a 5.237 tokens de prompt.
- Escritura creativa y textos con menos censura que el modelo base de Gemma, segun las etiquetas `uncensored` y `roleplay`.
- Capacidad multilingue parcial: hay pruebas explicitas de roleplay en aleman; no hay lista formal de idiomas.
- No se declara soporte de tool calling, function calling, modo agente, modo de razonamiento explicito ni audio en la informacion disponible.

## Casos de uso

- Roleplay conversacional a largo plazo: el modelo esta cuantizado con atencion a 6,0 bpw precisamente para sostener consistencia de personaje en sesiones extensas, y el contexto de 128K permite arrastrar ficha de personaje, historial y resumenes sin truncar.
- Servidores de chat local en una sola Intel Arc Pro B70 de 32 GB: con KV en `int8-shared` y 128K de ventana consume 24,84 GiB de VRAM y rinde unos 21,6 tok/s de decodificacion, suficiente para un servidor personal con un unico usuario activo.
- Ficcion interactiva con imagenes de referencia: la torre de vision en BF16 permite enviar imagenes junto al prompt textual, util para describir escenarios o personajes visuales y continuar la narracion.
- Generacion de prosa y narrativa en tareas de escritura asistida: la receta protege las capas MLP de borde y el `lm_head` para evitar degradacion tipica de cuantizaciones agresivas en tareas de estilo, lo que hace al modelo adecuado para continuar textos con tono sostenido.
- Evaluacion comparativa de cuantizaciones EXL3: la receta, el fichero `recipe.yaml` y los resultados de `xe-serve inspect` permiten reproducir y contrastar configuraciones de bpw sobre el mismo merge, como caso de estudio para gente que investiga compromisos de precision en cuantizacion de 31B.
- Pruebas de recuperacion a largo contextо: el resultado NIAH a 5.237 tokens con prefill de 838,4 tok/s y 6,25 s de TTFT sirve como referencia para validar despliegues que requieran recuperar informacion enterrada en documentos largos antes de comprometer el modelo en produccion.
- Integracion en el ecosistema `xe-serve` para usuarios de hardware Intel Arc: es una cuantizacion verificada frente a `xe_check_hf_quant.py` como COMPATIBLE, lo que reduce el riesgo de fallos de carga al servir el modelo en ese stack concreto.

## Benchmarks y rendimiento

Los resultados publicados son de rendimiento de inferencia medidos en vivo, no benchmarks academicos.

| Contexto (`--max-seq`) | KV (`--kv-dtype`) | Prompt | VRAM asignada | Prefill | Decode | Resultado |
|---|---|---:|---:|---:|---:|---|
| 32K | `bf16` (lossless) | corto | 24,78 GiB / 31,25 GiB | 111,6 tok/s | 21,46 tok/s | Roleplay en aleman limpio |
| 64K | `bf16` (lossless) | corto | 27,29 GiB / 31,25 GiB | — | ~21 tok/s | Entra en 1x B70 |
| 64K | `int8-shared` | corto | 23,55 GiB / 31,25 GiB | 106,4 tok/s | 20,52 tok/s | Roleplay en aleman limpio |
| 128K | `int8-shared` | corto (41 tok) | 24,84 GiB / 31,25 GiB | 248,2 tok/s | 21,62 tok/s | Roleplay en aleman limpio |
| 128K | `int8-shared` | 5.237 tok NIAH | 24,84 GiB / 31,25 GiB | 838,4 tok/s (6,25 s TTFT) | 18,95 tok/s | `NIAH_PASS = True` |

Configuracion de medida: 1x Intel Arc Pro B70 (32 GB, PCIe 4.0 x16), AMD Ryzen 7 3700X, 80 GB DDR4-3200, `xe-serve v0.19.0`, servidor caliente sin contencion, `--no-vision --temp 1.0 --top-p 0.95 --min-p 0.0 --top-k 64`, `weights=19,69 GiB` en VRAM, `embed=host-bf16`, `lm_head=exl3-b16`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 24,78 GiB con 32K en BF16; 27,29 GiB con 64K en BF16; 23,55 GiB con 64K en `int8-shared`; 24,84 GiB con 128K en `int8-shared`. Los pesos cuantizados ocupan 19,69 GiB y las embeddings se alojan en RAM del host en BF16.
- GPU verificada: 1x Intel Arc Pro B70 de 32 GB. Otro hardware no ha sido verificado en la model card.
- GPU utilizada para la conversion: NVIDIA RTX PRO 6000 de 96 GB (solo para reproducir el proceso de cuantizacion con `exllamav3 v1.7.4`).
- No cabe en GPU de consumo de 24 GB con contexto largo. Con 64K en `int8-shared` y 23,55 GiB de VRAM asignada tampoco entra en 24 GB con margen; en 32 GB si entra con holgura para 128K.
- Opciones de despliegue: `xe-serve v0.19.0+` es el runtime verificado; al ser formato EXL3, la compatibilidad principal es con el ecosistema `exllamav3`. No hay soporte declarado para GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: prefill entre 106,4 y 838,4 tok/s segun longitud de prompt y modo KV; decodificacion entre 18,95 y 21,62 tok/s en todos los escenarios medidos. TTFT de 6,25 s con prompt de 5.237 tokens y 128K de ventana.
- Parametros de muestreo recomendados para roleplay: `temp = 1.0`, `top_p = 0.95`, `min_p = 0.0`, `top_k = 64`, `repetition_penalty = 1.0` (desactivado). Para prosa mas contenida, `temp = 0.85-0.95` y `min_p = 0.02-0.05`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Dark-Orthia-Untied-31B-exl3 | 31B (denominacion) | 128K | 21,6 tok/s en 1x Arc Pro B70 a 128K | Apache 2.0 | ExL3 / `xe-serve` |
| Nimbz/Gemma-4-Dark-Orthia-Untied-31B | 31B (denominacion) | no disponible | no disponible | no disponible en la informacion | Modelo base en BF16 |
| Otras cuantizaciones EXL3 de Gemma-4 31B | 31B | no disponible | no disponible | no disponible | no disponibles en esta informacion |

No hay en la informacion proporcionada datos de rendimiento, contexto ni precio de modelos alternativos que permitan una comparacion cuantitativa en igualdad de condiciones. La unica comparacion directa disponible es con el modelo base del que deriva, donde la cuantizacion sacrifica precision a cambio de reducir el peso a 23,38 GiB en el formato EXL3 y hacer viable la ejecucion en una GPU de 32 GB.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de los modelos de lenguaje: no hay benchmarks de factualidad ni de razonamiento que lo acoten.
- El modelo es un merge orientado a roleplay y etiquetado como `uncensored`: produce contenido sin los filtros habituales de Gemma, lo que traslada al operador la responsabilidad del filtrado de salida en produccion.
- La licencia Apache 2.0 figura en el repositorio, pero el modelo base es un merge de terceros; conviene revisar los terminos del repositorio base antes de uso comercial.
- Compatibilidad limitada: el formato EXL3 solo se carga en `exllamav3` y `xe-serve v0.19.0+`. No hay via de despliegue declarada para llama.cpp, Ollama, vLLM ni TGI.
- La torre de vision se ha mantenido en BF16, pero todos los benchmarks publicados se ejecutaron con `--no-vision`; el rendimiento multimodal real no esta medido.
- Los datos de rendimiento corresponden a una configuracion concreta (1x Intel Arc Pro B70, Ryzen 7 3700X, 80 GB DDR4-3200) y no son extrapolables sin medicion previa a otras GPU o CPUs.
- KV cache en `int8-shared` es una cuantizacion del cache: a 128K se recomienda por consumo de VRAM, pero supone una perdida de precision frente a BF16 no cuantificado medido a 32K y 64K.
- Los metadatos del Hub informan de 12.554.292.844 parametros de pesos frente a la denominacion "31B" del modelo; esa discrepancia no viene explicada en la model card.
- No se declara lista de idiomas soportados; las pruebas de calidad solo cubren aleman.
- Repositorio con 50 descargas y 0 likes: el soporte comunitario y la validacion independiente son minimos.
- La receta y el badge "silicon-verified" son afirmaciones del autor de la cuantizacion; solo el resultado NIAH y las cifras de `xe-serve inspect` tienen detalle reproducible en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peenerbox/Gemma-4-Dark-Orthia-Untied-31B-exl3
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Dark-Orthia-Untied-31B
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
