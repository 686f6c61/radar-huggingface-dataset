# RedHatAI/Inkling-2-Mini-speculator.dflash2

## Resumen

Inkling-2-Mini-speculator.dflash2 es un modelo borrador (draft model) de decodificacion especulativa disenado para acelerar la inferencia del modelo verificador thinkingmachines/Inkling-2-Mini. Lo desarrolla RedHatAI y se ha entrenado con la libreria Speculators del proyecto vLLM. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo base verifica en paralelo, reduciendo la latencia por token generado sin alterar la distribucion de salida del verificador.

Tecnicamente es un transformer denso muy pequeno, de 3 capas y 385,8 millones de parametros en BF16, con atencion de 24 cabezas de consulta y 8 cabezas KV (GQA), dimension de cabeza 128 y tamano oculto 2.304. Emplea un esquema DFlash2 con bloques de borrador de tamano 8, muestreo de ancla y un selector de candidatos de rango 256 con los 16 mejores candidatos, sobre un vocabulario de 201.024 entradas.

Su relevancia practica esta en el ahorro de latencia en despliegues de vLLM: la model card reporta longitudes de aceptacion medias de 4,85 en GSM8K, 4,22 en HumanEval y 4,16 en Math500, y una aceptacion agregada del 27,83 % sobre SPEED-Bench. El checkpoint corresponde al paso 377.658 tras cinco epocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador para decodificacion especulativa DFlash2) |
| Parametros totales | 385.819.392 (385,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el verificador se sirve con `--max-model-len 32768` en el ejemplo y se reportan pruebas hasta 1.196.481 tokens con un limite experimental de 1.204.224 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (heredados del verificador Inkling-2-Mini) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` y configuracion propia de DFlash2) |

## Arquitectura y entrenamiento

El modelo es un decodificador denso de 3 capas con 24 cabezas de consulta y 8 cabezas KV, dimension de cabeza 128, tamano oculto 2.304 y FFN de 9.216. Consume las capturas del verificador identificadas por los IDs `[0, 41, 42, 47, 48]` y genera bloques de borrador de tamano 8 con muestreo de ancla activado. Un selector de candidatos de rango 256 filtra los 16 mejores candidatos antes de la propuesta, y el vocabulario de 201.024 entradas incluye el token de mascara con ID 200058.

El entrenamiento se realizo con la libreria Speculators de vLLM y el checkpoint final corresponde al paso 377.658 tras cinco epocas. La decodificacion especulativa se integra en vLLM mediante el metodo `dflash`, con muestreo del borrador probabilistico, rechazo estandar y verificacion adaptativa opcional; el numero de tokens especulativos se configura a 8 (o 7 para la configuracion de throughput de siete propuestas). La innovacion principal es el esquema DFlash2 de propuesta por bloques con seleccion de candidatos, que mantiene alta la tasa de aceptacion en las primeras posiciones del bloque.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Inkling-2-Mini; no genera texto de forma autonoma.
- Aceleracion de inferencia en vLLM con el metodo `dflash` y verificacion adaptativa.
- Aceptacion alta en tareas de matematicas y codigo: 4,85 de longitud de aceptacion en GSM8K y 4,22 en HumanEval.
- Rendimiento mantenido en contexto largo: longitud de aceptacion agregada de 4,481 en MRCR 8-needle sobre 800 peticiones.
- Soporte de razonamiento del verificador mediante el parser `inkling` en el servidor vLLM.
- Capacidades multilingues heredadas del verificador; la categoria Multilingual de SPEED-Bench registra 3,24 de aceptacion.
- No dispone de tool calling, vision ni audio propios: esas capacidades dependen exclusivamente del modelo verificador.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Inkling-2-Mini con este borrador en vLLM reduce el tiempo por token en conversaciones multi-turno, con una aceptacion del 28,29 % en MT-Bench y longitud media de 3,26.
- Generacion de codigo en produccion: con 4,22 de aceptacion en HumanEval y 4,20 en MBPP, el borrador acelera pipelines de autocompletado y generacion de tests sin modificar las salidas del verificador.
- Razonamiento matematico interactivo: en GSM8K y Math500 la aceptacion supera el 39 %, lo que resulta adecuado para asistentes de resolucion de problemas con requisitos de latencia estrictos.
- Recuperacion aumentada (RAG): la categoria RAG de SPEED-Bench muestra 3,71 de aceptacion, util para sistemas de pregunta-respuesta sobre documentacion con contexto largo.
- Procesamiento de documentos extensos: las pruebas de contexto largo mantienen aceptacion de 4,48 de media hasta mas de 1M de tokens, adecuado para resumen y analisis de expedientes largos.
- Resumen y redaccion asistida: las categorias Summarization (3,80) y Writing (2,88) permiten acelerar herramientas editoriales manteniendo la calidad del verificador.
- Despliegue con tensor parallelism: la configuracion de referencia usa `--tensor-parallel-size 1` y las pruebas de contexto largo usaron TP=4 sobre H100, lo que facilita escalar el servicio segun carga.

## Benchmarks y rendimiento

Resultados de aceptacion publicados en la model card (posiciones 1 a 8 del bloque de borrador):

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion del borrador |
|---|---:|---:|---:|
| GSM8K | 80 | 4,8453 | 48,07 % |
| HumanEval | 80 | 4,2151 | 40,19 % |
| Math500 | 80 | 4,1592 | 39,49 % |
| MBPP | 80 | 4,2027 | 40,03 % |
| MT-Bench | 160 | 3,2635 | 28,29 % |

Resultados agregados de SPEED-Bench (limite de salida de 4.096 tokens):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion del borrador |
|---|---:|---:|---:|
| Coding | 89 | 3,9592 | 36,99 % |
| Math | 36 | 5,1444 | 51,80 % |
| RAG | 105 | 3,7100 | 33,88 % |
| Summarization | 80 | 3,8049 | 35,06 % |
| Reasoning | 190 | 3,2913 | 28,64 % |
| Multilingual | 80 | 3,2435 | 28,04 % |
| QA | 80 | 3,1458 | 26,82 % |
| STEM | 12 | 2,9215 | 24,02 % |
| Writing | 84 | 2,8817 | 23,52 % |
| Roleplay | 158 | 2,6903 | 21,13 % |
| Humanities | 16 | 2,6824 | 21,03 % |
| Pooled | 930 | 3,2261 | 27,83 % |

Contexto largo (MRCR 8-needle, 800 peticiones, TP=4 en H100):

| Longitud de prompt | Peticiones | Longitud de aceptacion |
|---|---:|---:|
| 4K-8K | 89 | 4,225 |
| 8K-16K | 89 | 4,225 |
| 16K-32K | 101 | 4,279 |
| 32K-64K | 97 | 4,475 |
| 64K-128K | 109 | 4,671 |
| 128K-256K | 98 | 4,748 |
| 256K-512K | 98 | 4,558 |
| 512K-1M | 92 | 4,530 |
| Mas de 1M | 27 | 4,520 |
| Total | 800 | 4,481 |

No se han publicado resultados de benchmarks de calidad del verificador (MMLU, HumanEval del modelo base) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: unos 0,8 GB en BF16 (385,8 M de parametros); el repo ocupa 0,8 GB.
- VRAM total: dominada por el verificador Inkling-2-Mini, no por el borrador; el ejemplo de vLLM reserva memoria con `--gpu-memory-utilization 0.88`.
- GPU recomendadas: H100 para las pruebas de contexto largo con tensor parallel 4; A100 o RTX 4090 pueden servir para despliegues de menor contexto si el verificador cabe en memoria.
- Cabe en GPU de consumo: el borrador si; el verificador depende de su tamano, no disponible en la informacion.
- Despliegue: vLLM con soporte de Inkling-2-Mini y DFlash2; el metodo se selecciona con `--speculative-config '{"method":"dflash", ...}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Configuracion de referencia: `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `num_speculative_tokens` 8 (o 7 para throughput), `enable_adaptive_verification` activado.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo longitudes de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2 | 385,8 M | Depende del verificador (probado hasta 1,2M) | Borrador DFlash2 para vLLM | no disponible | Hugging Face (RedHatAI) |
| Modelos EAGLE-3 para Llama | no disponible | Depende del verificador | Borrador de decodificacion especulativa | no disponible | Comunidad |
| Medusa heads | no disponible | Depende del verificador | Cabezas de prediccion multiple | no disponible | Comunidad |
| Lookahead decoding (investigacion) | no disponible | Depende del verificador | Decodificacion sin modelo borrador | no disponible | Implementaciones de investigacion |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador thinkingmachines/Inkling-2-Mini y una build de vLLM con soporte de DFlash2; no funciona con llama.cpp, Ollama ni TGI.
- La licencia no esta declarada, por lo que el uso comercial queda sin garantia juridica hasta confirmacion del autor.
- La aceptacion cae rapidamente dentro del bloque: la posicion 1 acepta el 83,48 % en GSM8K, pero la posicion 8 solo el 23,92 %; en MT-Bench la posicion 8 baja al 6,76 %.
- El rendimiento es sensible al dominio: Math (51,80 %) y Coding (36,99 %) superan claramente a Roleplay (21,13 %) y Humanities (21,03 %).
- La configuracion de contexto largo es experimental: el limite de 1.204.224 tokens en vLLM no debe asumirse estable en produccion.
- El ejemplo de servicio desactiva el cache de prefijos (`--no-enable-prefix-caching`), lo que puede afectar al throughput en cargas con prompts repetidos.
- Los resultados publicados usan 80 conversaciones por benchmark y 930 peticiones en SPEED-Bench; muestras pequenas en categorias como STEM (12) y Humanities (16) limitan la fiabilidad de esas cifras.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica propios; dependen del verificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria Speculators de vLLM: https://github.com/vllm-project/speculators
- Repositorio de vLLM: https://github.com/vllm-project/vllm
