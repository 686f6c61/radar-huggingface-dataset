# RedHatAI/NemoChonk-Nano-95B-A7B-Preview-speculator.dflash2

## Resumen

NemoChonk Nano 95B A7B Preview DFlash2 es un modelo borrador (*drafter*) para decodificacion especulativa publicado por RedHatAI, disenado para acelerar la inferencia del modelo verificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste por token generado sin alterar la distribucion de salida si se aplica rechazo estandar.

El borrador es un transformer denso pequeno, de 3 capas decodificadoras y aproximadamente 489 millones de parametros en BF16 (488.997.632 parametros segun los metadatos del Hub), con atencion de 24 cabezas de consulta y 4 cabezas KV (dimension 128), tamano oculto de 3.072 y FFN de 8.192. Utiliza el mecanismo DFlash2 con bloques de borrador de tamano 8, muestreo de ancla y un selector de candidatos de rango 256 con top 16, sobre un vocabulario de 262.144 entradas.

Su relevancia practica radica en la aceptacion medida: en GSM8K alcanza una longitud de aceptacion de 5,07 tokens con un 50,90% de aceptacion por posicion, y en HumanEval 4,04 tokens con 37,96%, mientras que en contextos largos de MRCR 8-needle mantiene 4,071 tokens de longitud de aceptacion agrupada hasta 524.288 tokens de contexto. El repositorio ocupa 1,0 GB y se distribuye en safetensors para su uso con el fork de vLLM de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 3 capas decodificadoras (modelo borrador DFlash2 para decodificacion especulativa) |
| Parametros totales | 488.997.632 (489,0M en BF16) |
| Parametros activos | No aplica (no es MoE; es un drafter denso) |
| Longitud de contexto | No disponible para el borrador; el verificador se sirve con `max-model-len` 196608 y las pruebas de contexto largo se ejecutan con limite de 524.288 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el Hub; la model card remite a la licencia original de Mistral (`LICENSE.md`) |
| Formato de pesos | safetensors (libreria `speculators`, `custom_code`) |

Detalles adicionales de arquitectura declarados por el autor:

| Componente | Valor |
|---|---|
| Cabezas de atencion | 24 cabezas Q, 4 cabezas KV, dimension de cabeza 128 |
| Hidden size / FFN | 3.072 / 8.192 |
| Entrada | IDs de captura del verificador `[33, 34, 35, 37, 38]` |
| Bloque de borrador | Tamano 8, muestreo de ancla activado |
| Selector de candidatos | Rango 256, top 16 candidatos |
| Vocabulario | 262.144 entradas, ID de token de mascara 999 |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2: recibe como entrada los IDs de captura del verificador (`[33, 34, 35, 37, 38]`) y genera bloques de 8 tokens candidatos que el verificador NemoChonk Nano 95B A7B evalua. La arquitectura interna es un transformer denso de solo 3 capas, con atencion agrupada (24 cabezas Q frente a 4 KV), hidden size 3.072 y FFN 8.192, lo que explica sus 489 millones de parametros. El mecanismo de seleccion de candidatos opera con rango 256 y top 16, y el vocabulario empleado es el del verificador (262.144 entradas, con token de mascara en la posicion 999).

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un drafter, el objetivo de entrenamiento es la coincidencia con las predicciones del verificador y no la calidad generativa. La innovacion principal es el esquema DFlash2 con muestreo de ancla y rechazo estandar, integrado en el fork de vLLM de Mistral mediante un parche (`runtime/nemochonk-vllm.patch`) y la variable de entorno `VLLM_MISTRAL_SP_RESIDUAL=0`. La configuracion recomendada usa `num_speculative_tokens` 8, `draft_sample_method` probabilistica, `rejection_sample_method` estandar y verificacion adaptativa desactivada.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa sobre el verificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Generacion de bloques de 8 tokens por paso de verificacion, con aceptacion verificada por el modelo grande.
- Muestreo de ancla y seleccion de candidatos mediante ranking (rango 256, top 16) para mejorar la tasa de aceptacion.
- Integracion nativa con vLLM (fork de Mistral) mediante `speculative-config` con metodo `dflash`.
- Soporte de lotes concurrentes: la configuracion de ejemplo usa CUDA graphs completas para lotes uniformes de hasta 128 peticiones (`max-num-seqs` 128).
- Funcionamiento en contextos largos: se han medido aceptaciones con prompts de hasta 524.288 tokens en MRCR 8-needle.
- No es un modelo conversacional: no genera respuestas por si mismo ni tiene capacidades de vision, audio o tool calling propias.

## Casos de uso

- Aceleracion de servidores de inferencia en produccion: desplegar el par verificador + drafter en vLLM con `speculative-config` para elevar los tokens aceptados por paso de verificacion. Con aceptacion de 5,07 tokens en GSM8K y 4,04 en HumanEval, el coste por token generado se reduce de forma sustancial frente a la decodificacion autoregresiva pura.
- Razonamiento matematico de alto volumen: en cargas de trabajo tipo GSM8K o Math500, el borrador mantiene longitudes de aceptacion de 5,07 y 4,14 tokens respectivamente, lo que resulta adecuado para servicios de resolucion de problemas matematicos con muchas peticiones concurrentes.
- Generacion de codigo asistida: en HumanEval y MBPP la aceptacion agregada ronda el 38% con longitudes de aceptacion de 4,04 y 4,06 tokens; es util en asistentes de codigo donde el verificador de 95B A7B aporta calidad y el drafter reduce la latencia.
- Recuperacion aumentada (RAG): la categoria RAG de SPEED-Bench obtiene 3,90 tokens de aceptacion y 36,24% de aceptacion, siendo una de las mejores del suite junto con summarization (3,95). Encaja en pipelines de pregunta-respuesta sobre documentos.
- Resumen de documentos extensos: summarization alcanza 3,95 tokens de aceptacion y 36,93%, por lo que el borrador es apropiado para tareas de compresion de textos largos con salidas de hasta 2.048 tokens.
- Contextos muy largos (analisis de documentos masivos): con MRCR 8-needle y prompts de 131.073 a 524.288 tokens la longitud de aceptacion agrupada se mantiene en 4,071, lo que permite servir ventanas de cientos de miles de tokens con aceleracion especulativa.
- Despliegue multi-cliente uniforme: la configuracion con CUDA graphs completas para lotes de hasta 128 peticiones y 4.096 tokens por lote hace viable el uso en servicios con trafico homogeneo y baja latencia de decodificacion.

## Benchmarks y rendimiento

Aceptacion por posicion del borrador (porcentaje de pasos de verificacion que aceptan el token correspondiente):

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion global | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 | Pos 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 5,0719 | 50,90% | 86,62% | 73,50% | 61,48% | 51,24% | 42,95% | 36,03% | 30,18% | 25,19% |
| HumanEval | 164 | 4,0368 | 37,96% | 79,97% | 60,91% | 46,16% | 35,14% | 27,27% | 21,82% | 17,77% | 14,63% |
| Math500 | 500 | 4,1369 | 39,21% | 81,00% | 63,03% | 48,81% | 37,70% | 29,35% | 22,61% | 17,62% | 13,56% |
| MBPP | 500 | 4,0569 | 38,21% | 80,64% | 62,02% | 46,88% | 35,72% | 27,62% | 21,59% | 17,24% | 14,00% |
| MT-Bench | 160 | 3,2852 | 28,57% | 73,07% | 50,57% | 34,63% | 24,01% | 17,13% | 12,51% | 9,39% | 7,21% |

Nota del autor: MT-Bench incluye los dos turnos de 80 conversaciones; una peticion de MBPP tuvo exito en reintento y cuenta una sola vez.

Aceptacion por categoria en SPEED-Bench (880 conversaciones, 1.138 peticiones, limite de salida de 2.048 tokens):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion global |
|---|---:|---:|---:|
| Coding | 89 | 3,7045 | 33,81% |
| Humanities | 88 | 2,9053 | 23,82% |
| Math | 98 | 3,2827 | 28,53% |
| Multilingual | 80 | 3,5446 | 31,81% |
| QA | 80 | 3,2202 | 27,75% |
| RAG | 105 | 3,8989 | 36,24% |
| Reasoning | 190 | 3,4784 | 30,98% |
| Roleplay | 158 | 2,9796 | 24,74% |
| STEM | 86 | 3,0678 | 25,85% |
| Summarization | 80 | 3,9548 | 36,93% |
| Writing | 84 | 2,8052 | 22,57% |
| Pooled | 1.138 | 3,2466 | 28,08% |

Aceptacion en contexto largo (MRCR 8-needle, primeras 100 peticiones, una H200, ocho clientes concurrentes, limite de contexto de 524.288 tokens):

| Longitud de prompt | Peticiones unicas | Longitud de aceptacion agrupada |
|---|---:|---:|
| 131.073–262.144 | 95 | 4,075 |
| 262.145–524.288 | 5 | 3,998 |
| Total | 100 | 4,071 |

Los prompts evaluados abarcaron de 135.972 a 265 (valor truncado en la informacion disponible).

## Requisitos de hardware

- El borrador tiene 489,0M de parametros en BF16, es decir, aproximadamente 1,0 GB de pesos (el repositorio del Hub ocupa 1,0 GB). Esa huella es marginal respecto a la memoria del verificador y puede residir en la misma GPU o en GPU dedicadas.
- La configuracion de referencia del verificador usa `--tensor-parallel-size 8` con `--gpu-memory-utilization 0.9` y `--dtype bfloat16`; por tanto, el despliegue esperado es multi-GPU de gama alta (se menciona una H200 para las pruebas de contexto largo). No se indica el modelo de GPU exacto del servidor de referencia.
- No se dispone de datos sobre ejecucion del borrador aislado en GPU de consumo (por ejemplo, RTX 4090); con 489M de parametros en BF16 cabria en memorias de 24 GB, pero al requerir el verificador de 95B A7B el conjunto completo no es desplegable en una sola GPU de consumo con el `tensor-parallel-size` 8 indicado.
- Opciones de despliegue mencionadas: fork de vLLM de Mistral con soporte DFlash2 y parche `runtime/nemochonk-vllm.patch`. La informacion disponible no menciona soporte en llama.cpp, Ollama ni TGI.
- Ajustes de despliegue relevantes: `--max-model-len 196608`, `--max-num-seqs 128`, `--max-num-batched-tokens 4096`, `--enable-chunked-prefill`, `--no-enable-prefix-caching`, `--compilation-config` con `cudagraph_mode` `FULL_DECODE_ONLY`, `max_decode_cudagraph_capture_requests` 128 y `max_decode_cudagraph_capture_tokens` 1152, y `VLLM_MISTRAL_SP_RESIDUAL=0` en el entorno del servidor.
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput en la informacion disponible. Las metricas disponibles son las tasas de aceptacion y longitudes de aceptacion recogidas en las tablas anteriores.

## Comparativa con modelos similares

No se han publicado en la informacion disponible resultados frente a otros borradores especulativos (por ejemplo, EAGLE, Medusa o borradores nativos de Mistral). La unica referencia directa es el verificador al que acompana.

| Modelo | Tipo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| RedHatAI/NemoChonk-Nano-95B-A7B-Preview-speculator.dflash2 | Borrador DFlash2 (3 capas densas) | 489,0M | No disponible (probado hasta 524.288 tokens en el verificador) | Aceleracion especulativa | No disponible (remite a licencia de Mistral) | Hugging Face, libreria `speculators` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Verificador (modelo base) | 95B totales, 7B activos segun el nombre | 196.608 tokens en la configuracion de servicio | Generacion principal | Licencia original de Mistral | Hugging Face |
| Otros borradores especulativos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no es generativo por si solo: requiere el verificador `mistralai/NemoChonk-Nano-95B-A7B-Preview` y el fork de vLLM de Mistral con soporte DFlash2; no funciona en vLLM estandar sin el parche indicado.
- La licencia no figura en los metadatos del Hub; la model card remite a la licencia original de Mistral (`LICENSE.md`). Debe revisarse ese archivo antes de cualquier uso comercial.
- El acceso al borrador requiere una cuenta de Hugging Face con permiso sobre el draft, segun la model card.
- La aceptacion cae de forma marcada con la posicion del bloque: en GSM8K se pasa del 86,62% en la posicion 1 al 25,19% en la posicion 8; en MT-Bench, del 73,07% al 7,21%. Configurar mas de 8 tokens especulativos no esta respaldado por datos.
- El rendimiento del borrador es dependiente del dominio: las mejores categorias de SPEED-Bench son summarization (3,95) y RAG (3,90), mientras que writing (2,81), humanities (2,91) y roleplay (2,98) quedan claramente por debajo.
- Las pruebas de contexto largo se basan en una muestra pequena en el rango mas extremo: solo 5 peticiones entre 262.145 y 524.288 tokens, frente a 95 en el rango de 131.073 a 262.144.
- El borrador no corrige errores del verificador: la calidad final depende del modelo grande; una aceptacion baja incrementa el coste de verificacion sin mejorar la salida.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica del borrador; estas propiedades pertenecen al verificador.
- Las metricas se obtuvieron con ajustes concretos de servidor (CUDA graphs completas, `max-num-seqs` 128, sin prefix caching); otros ajustes pueden ofrecer cifras distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/NemoChonk-Nano-95B-A7B-Preview-speculator.dflash2
- Modelo base (verificador): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral con soporte NemoChonk: https://github.com/mistral/Mistral5-NemoChonk-Preview/tree/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Parche de runtime DFlash2 para vLLM: `runtime/nemochonk-vllm.patch` (incluido en el repositorio del modelo)
- Dataset MRCR 8-needle: https://huggingface.co/datasets/openai/mrcr/tree/f4c69fae7cf81f7ca26b9fee34b392a50f6b8a1d/8needle
- Licencia original de Mistral: `LICENSE.md` (referenciado en la model card)
