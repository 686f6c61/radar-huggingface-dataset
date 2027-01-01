# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA es una cuantización GGUF de la familia L0xRE-NEXT (versión v0.3.3, variante V3-Mid-QSA-v2) del modelo base Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA en Hugging Face. El paquete está diseñado para ejecutarse en GPUs de gama de consumo de 16 GB de VRAM o superiores, con un archivo principal de 14,55 GB (13,55 GiB) que reparte el trunk y la cabeza en GPU (12,22 GiB) y mantiene los embeddings en CPU en formato Q8_0 (1,33 GiB).

La propuesta técnica se apoya en tres piezas: un trunk cuantizado con ESCHA (formato STQ de 1/8 bit por peso, 3,7596 bits por peso de media), una cabeza en Q6_K, y un borrador especulativo DFlash2 en INT4-Q4_K con hasta 7 tokens por paso y árboles de cuatro ramas. Incluye además un proyector de visión INT4 que se carga bajo demanda. El contexto declarado llega a 512K, y la model card reporta paridad de cuantización frente a BF16 con KLD medio de 0,01128 en WikiText-2 y 0,00787 en un conjunto mixto.

La relevancia inmediata es práctica: la card documenta que el modelo cabe en una RTX 4090 de 24 GB (16.034 MiB de pico) con decodificación sostenida de 204,5 tok/s en modo de razonamiento `low` y 170,6 tok/s en `xhigh`, y ofrece resultados de un banco de 150 escenarios (131/150 y 129/150 respectivamente) frente a cuantizaciones de Unsloth e ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa DFlash2 (borrador INT4-Q4_K, `n_max=7`, arboles de cuatro ramas); cuantizacion ESCHA/STQ en el trunk y Q6_K en la cabeza |
| Parametros totales | 8.519.964.173 segun metadatos del Hub; el nombre comercial indica 30B (no disponible la cifra exacta de parametros del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K declarados en tags; evaluacion con KV denso `q8_0` en GPU a `-c 131072` |
| Tipos de cuantizacion | GGUF: trunk ESCHA PAIR1-W18 STQ a 1/8 bit por peso (3,7596 bpw medios), cabeza Q6_K, embeddings `token_embd.weight` en CPU Q8_0, borrador DFlash2 INT4-Q4_K-v2, proyector de vision INT4 bajo demanda |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada del autor; no se detallan terminos en la informacion disponible) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento desde cero. El runtime L0xRE-NEXT v0.3.3 aplica un esquema de cuantizacion en etapas sobre el modelo Muse Glimmer 1.5 30B: el trunk se codifica con ESCHA versión 2 en formato PAIR1-W18 a 1/8 bit por peso, con una media de 3,7596 bpw, mientras que la cabeza de salida se mantiene en Q6_K y la matriz de embeddings se delega a la CPU en Q8_0. La decodificación especulativa se resuelve con un borrador DFlash2 cuantizado en INT4-Q4_K-v2 que genera árboles de cuatro ramas con hasta 7 tokens por paso, lo que explica las tasas de aceptación reportadas (44,70% en `xhigh` y 55,70% en `low`).

La card no documenta el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. Sí reporta verificaciones de paridad tras la cuantización: frente a BF16, KLD medio de 0,01128 con Top-1 del 95,83% y PPL de 8,3973 en WikiText-2 (65K), y KLD medio de 0,00787 con Top-1 del 97,41% y PPL de 3,9520 en el conjunto mixto. El runtime en C++ reproduce la PPL de WikiText-2 en 8,3846 (delta de -0,0127) con configuración `32x2048`. También se reportan comprobaciones anti-bucle (36/36 sin bucles) y una prueba de aguja en 17K con resultado satisfactorio.

## Capacidades

- Generación de texto conversacional en modo multi-turno, con dos niveles de esfuerzo de razonamiento declarados (`low` y `xhigh`).
- Razonamiento de varios pasos y resolución de tareas tipo agente, evaluado en el banco Club 3090 / BenchLocal 0.11.0 (150 escenarios, incluidos paquetes de CLI y "Core 6").
- Capacidad de visión mediante un proyector INT4 que se carga bajo demanda, según la descripción del paquete.
- Contexto largo: etiqueta de 512K y prueba de aguja superada en 17K.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Decodificación especulativa integrada con DFlash2, con fanout configurable (`--fanout 4`) y perfil de lanzador `glimmer-mid`.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente de código en estación de trabajo: con 12,22 GiB de trunk y cabeza en GPU, el modelo cabe en una RTX 4090 y sostiene 204,5 tok/s en `low`, suficiente para autocompletado y refactorización interactiva sin salir del equipo local.
- Atención al cliente multi-turno: la ventana declarada de 512K y el modo conversacional permiten mantener historiales largos de interacción; el reparto de embeddings en CPU libera VRAM para el KV cache.
- Procesamiento de documentos extensos con aguja en contexto: la prueba de aguja en 17K y el contexto declarado lo hacen apto para extracción de datos en contratos o informes largos.
- Análisis de imágenes bajo demanda: el proyector de visión INT4 se carga solo cuando la tarea lo requiere, de modo que el despliegue de texto no paga su coste en VRAM.
- Servicio local con endpoints compatibles: los tags `endpoints_compatible` y el perfil de lanzador `glimmer-mid` permiten exponerlo tras una API compatible con OpenAI en una máquina de 16 GB o más.
- Evaluación comparativa de cuantizaciones: el paquete incluye procedencia SHA-256 y metodología pública en el repositorio L0xRE-Runtime, útil para reproducir bancos de 150 escenarios en hardware de consumo.
- Inferencia por lotes en GPU de 24 GB: con `--fanout 4` se reportan 335,1 t/s agregados, apto para tareas de generación masiva con latencia no crítica.

## Benchmarks y rendimiento

Resultados del banco Club 3090 / BenchLocal 0.11.0 (150 escenarios, RTX 4090 de 24 GB, CUDA 13.3, L0xRE v0.3.3 `sm_89`, KV `q8_0` en GPU a `-c 131072`, `temp=1.0`, borrador DFlash2 INT4-Q4_K-v2 con `n_max=7`). Cada fila compara modelos emparejados por GB de pesos en GPU, no por tamaño de archivo.

Modo de razonamiento `low`:

| Modelo | GB en GPU | 4090 MiB | Pass@1 | Pass@3 | Core6 /90 | Total tokens | tok/s | Acept. DFlash2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Unsloth UD-Q3_K_XL | 13,35 | 16.262 | 136/150 (90,7%) | 139/150 | 86 | 63.331 | 179,8 | 53,19% |
| L0xRE V3-Low | 9,65 | 12.726 | 133/150 (88,7%) | 139/150 | 84 | 57.083 | 236,0 | 55,27% |
| L0xRE V3-Mid-v2 (este) | 13,12 | 16.034 | 131/150 (87,3%) | 139/150 | 86 | 57.032 | 204,5 | 55,70% |
| ISTA IQ3_S | 10,75 | 13.718 | 131/150 (87,3%) | 138/150 | 82 | 60.612 | 179,5 | 55,26% |
| ISTA IQ3_XXS | 9,94 | 12.940 | 131/150 (87,3%) | 137/150 | 83 | 62.612 | 175,9 | 55,73% |
| ISTA IQ2_S | 9,12 | 12.156 | 130/150 (86,7%) | 137/150 | 86 | 58.493 | 166,7 | 53,56% |
| Unsloth UD-IQ2_XXS | 10,15 | 13.150 | 130/150 (86,7%) | 137/150 | 83 | 62.928 | 166,5 | 53,28% |

Modo de razonamiento `xhigh`:

| Modelo | GB en GPU | 4090 MiB | Pass@1 | Pass@3 | Core6 /90 | Total tokens | tok/s | Acept. DFlash2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| L0xRE V3-Low | 9,65 | 12.726 | 134/150 (89,3%) | 137/150 | 88 | 231.818 | 193,3 | 43,44% |
| ISTA IQ3_XXS | 9,94 | 12.940 | 131/150 (87,3%) | 140/150 | 87 | 221.154 | 144,1 | 43,71% |
| L0xRE V3-Mid-v2 (este) | 13,12 | 16.034 | 129/150 (86,0%) | 138/150 | 88 | 217.510 | 170,6 | 44,70% |
| Unsloth UD-Q3_K_XL | 13,35 | 16.262 | 129/150 (86,0%) | 137/150 | 87 | 212.463 | 155,3 | 44,40% |
| Unsloth UD-IQ2_XXS | 10,15 | 13.150 | 127/150 (84,7%) | 135/150 | 88 | 216.294 | 140,4 | 43,87% |

Otras cifras reportadas:

| Metrica | Valor |
|---|---|
| WikiText-2 65K KLD medio / Top-1 / PPL | 0,01128 / 95,83% / 8,3973 |
| Conjunto mixto 65K KLD medio / Top-1 / PPL | 0,00787 / 97,41% / 3,9520 |
| PPL WikiText-2 en runtime C++ (`32x2048`) | 8,3846 (delta -0,0127) |
| Tiempo por ronda de código en sm_89 | 20,80 ms (frente a 21,31 ms de V2-Mid) |
| `mprof N=4` | 361,5 t/s |
| `--fanout 4` | 335,1 t/s agregados (+8,1% frente a V2-Mid) |
| Pruebas anti-bucle | 36/36 limpias |
| Aguja en contexto | 17K, superada |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,22 GiB para trunk y cabeza en GPU, más 1,33 GiB de embeddings en CPU; pico medido de 16.034 MiB en una RTX 4090 con `-b 512 -ub 512` y KV `q8_0`.
- Perfil de lanzador `glimmer-mid` orientado a GPUs de 16 GB o superiores; con `--low-vram on` se usa `-ub 256` con un pico de 15.100 MiB.
- GPU recomendadas: RTX 4090 (24 GB) como referencia de los benchmarks; el objetivo de diseño es el escalón de 16 GB, por lo que encajan tarjetas de 16 GB o más. No se aportan datos de A100, H100 ni de GPUs de 12 GB.
- Cabe en GPU de consumo: sí, con 16 GB o más; la card insiste en un ajuste limpio en escritorio de 16 GB manteniendo `-b 512 -ub 512`.
- Opciones de despliegue: runtime propio L0xRE-NEXT v0.3.3 con soporte `sm_89` y perfil `glimmer-mid`; el formato es GGUF, por lo que en principio es compatible con herramientas GGUF, aunque la card solo valida su runtime y menciona compatibilidad con endpoints. No se documenta despliegue en vLLM, Ollama ni TGI.
- Latencia y throughput: 204,5 tok/s en `low` y 170,6 tok/s en `xhigh` (decodificación sostenida, medida en el banco de 150 escenarios); 361,5 t/s en `mprof N=4` y 335,1 t/s agregados con `--fanout 4`; 20,80 ms por ronda de código.
- Espacio en disco: el repositorio ocupa 63,4 GB; el artefacto principal son 14,55 GB y el borrador DFlash2 1,78 GB.

## Comparativa con modelos similares

Comparativa con cuantizaciones del mismo modelo base evaluadas en igualdad de condiciones en la tabla de benchmarks anterior (emparejadas por GB en GPU):

| Aspecto | L0xRE V3-Mid-v2 (este) | Unsloth UD-Q3_K_XL | ISTA IQ3_XXS | L0xRE V3-Low |
|---|---|---|---|---|
| GB en GPU | 13,12 | 13,35 | 9,94 | 9,65 |
| Pass@1 `low` | 131/150 | 136/150 | 131/150 | 133/150 |
| Pass@1 `xhigh` | 129/150 | 129/150 | 131/150 | 134/150 |
| tok/s `low` | 204,5 | 179,8 | 175,9 | 236,0 |
| tok/s `xhigh` | 170,6 | 155,3 | 144,1 | 193,3 |
| Pico VRAM (MiB) | 16.034 | 16.262 | 12.940 | 12.726 |
| Aceptación DFlash2 (`xhigh`) | 44,70% | 44,40% | 43,71% | 43,44% |
| Licencia | other (del cuantizador) | no disponible | no disponible | other (del cuantizador) |
| Motor validado | L0xRE-NEXT v0.3.3 | no comparado en igualdad de runtime | no comparado en igualdad de runtime | L0xRE-NEXT v0.3.3 |

Diferencias de arquitectura de cuantizacion: los rivales comparados usan familias IQ y Q de ggml con cuantizacion dinámica; este paquete usa ESCHA/STQ de 1/8 bit por peso en el trunk con embeddings en CPU. Las comparaciones de rendimiento entre unsloth, ISTA-DASLab y L0xRE se realizaron con el mismo borrador DFlash2 INT4 y el mismo runtime, por lo que no equivalen a una comparativa de cuantizaciones puras sobre un servidor estándar.

## Limitaciones y advertencias

- Es una cuantizacion agresiva (3,7596 bpw medios en el trunk): aunque la card reporta KLD bajo frente a BF16, existe degradación esperada frente al modelo original en tareas de razonamiento largo o generación de código compleja.
- La licencia es `other` y no se detallan los términos en la información disponible; conviene leer el archivo de licencia antes de cualquier uso comercial. No se indica si la licencia del modelo base impone restricciones adicionales.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe no está verificado, en particular en castellano.
- No se documenta soporte de tool calling ni de function calling, a pesar de que el tag `endpoints_compatible` sugiere uso tras API; no debe asumirse integración fiable en agentes que dependan de esas capacidades.
- El despliegue recomendado depende de un runtime propio (L0xRE-NEXT v0.3.3) con optimizaciones específicas de `sm_89`; el rendimiento fuera de ese runtime (llama.cpp genérico, Ollama) no está cuantificado.
- Las cifras de rendimiento provienen de un único entorno (RTX 4090, Linux, CUDA 13.3) y de un banco propio del autor (Club 3090 / BenchLocal 0.11.0) de 150 escenarios; no equivalen a benchmarks académicos estandarizados.
- Sin resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks de referencia, la comparación con modelos de 30B de otros fabricantes no está respaldada por datos.
- El modelo base Muse Glimmer 1.5 30B no dispone de documentación de entrenamiento en la información disponible (datos, fases de alineamiento), lo que limita el análisis de sesgos.
- Riesgo de alucinación inherente a modelos conversacionales: la card reporta 36/36 pruebas anti-bucle, pero no cuantifica tasas de alucinación.
- El repositorio ocupa 63,4 GB; en el Hub figuran 5.077 descargas y 0 likes, y los metadatos no identifican al desarrollador original del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA
- Documentación de benchmarks y metodología: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
- Repositorio del runtime: https://github.com/seanyourhighness/L0xRE-Runtime
- Paper, blog o demo oficial del modelo base: no disponible
