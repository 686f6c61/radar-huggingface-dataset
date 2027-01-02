# Scientist42/Nemotron-Cascade-3-30B-A3B-DFlash2-Q4_0-GGUF

## Resumen

`Nemotron-Cascade-3-30B-A3B-DFlash2-Q4_0-GGUF` es un modelo borrador (*drafter*) de decodificacion especulativa en formato GGUF, publicado por el usuario Scientist42, para el modelo objetivo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. No es un modelo de proposito general: es una red auxiliar de 5 capas que predice 7 tokens candidatos por pasada paralela (bloques de 8 posiciones) y que el modelo objetivo verifica en un unico paso por lotes mediante rechazo muestral exacto, lo que garantiza una distancia de variacion total nula (TVD = 0) respecto a ejecutar el objetivo solo.

El borrador ocupa 291,28 MiB en cuantizacion `Q4_0` y se apoya en estados ocultos extraidos de las capas 21, 28, 35, 44 y 50 del modelo objetivo. Se inicializo a partir de `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` y se destilo con cuantizacion consciente (`Q4_0`-STE) sobre trayectorias *on-policy* del modelo objetivo congelado, en 10 dominios equilibrados y con un 50 % de modo *thinking* activado y un 50 % desactivado.

Su relevancia practica es acotada pero concreta: permite acelerar la inferencia de un MoE de 30 000 millones de parametros con 3 000 millones activos en `llama.cpp` sin alterar la distribucion de salida, con una huella de memoria minima y una ventana de contexto declarada de 1 048 576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash2 de 5 capas, bloques paralelos de 8 posiciones, atencion de ventana deslizante de 2048 tokens en las 5 capas, GQA 32:2 (d_model = 2688, FFN = 7168) |
| Parametros totales | 528 123 648 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE; depende del modelo objetivo MoE `Nemotron-Labs-Cascade-3-30B-A3B`, 30B-A3B) |
| Longitud de contexto | 1 048 576 tokens (declarada en el GGUFs) |
| Tipos de cuantizacion | `Q4_0` (unico archivo publicado) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (81 tensores, 291,28 MiB) |

## Arquitectura y entrenamiento

El drafter implementa decodificacion especulativa por bloques: en una sola pasada *forward* paralela predice `block_size - 1 = 7` tokens candidatos usando estados ocultos tomados de 5 capas del objetivo (`[21, 28, 35, 44, 50]`). El modelo objetivo verifica las 8 posiciones en un pase por lotes y aplica rechazo muestral exacto, de modo que los pesos del objetivo no se modifican y la distribucion de salida coincide con la inferencia del objetivo sin borrador (TVD = 0). Las 5 capas usan atencion de ventana deslizante de 2048 tokens (`sliding_window_pattern = [true, true, true, true, true]`), lo que mantiene constante la memoria KV incluso con contextos de hasta 1M de tokens y limita la huella a 291,28 MiB.

El entrenamiento parte de `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` como *warm start* y aplica destilacion consciente de cuantizacion (`Q4_0`-STE) sobre 600 trayectorias *on-policy* codiciosas (296 con *thinking* activado y 304 desactivado) generadas por `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` congelado, repartidas en 10 dominios. Posteriormente se fusiono de forma estatica en FP32 IEEE con `wise_ft_alpha = 0.9258`, sin coste adicional de LoRA en tiempo de ejecucion. Los metadatos del GGUF verificados incluyen tokens especiales `bos = 1`, `eos = 11` y `mask = 18`.

## Capacidades

- Generacion de texto asistida como borrador especulativo de 7 tokens por bloque para el modelo objetivo `Nemotron-Labs-Cascade-3-30B-A3B`.
- Verificacion sin perdidas (TVD = 0): la salida reproduce exactamente la del modelo objetivo sin borrador.
- Soporte de modo *thinking* activado y desactivado, entrenado con reparto 50/50.
- Cobertura de dominios medida: agentes JSON (`json_agent`), parches de git (`git_diff_patch`), refactorizacion de codigo, prosa en aleman, matematicas, biomedicina y clinica, RAG de contexto largo, prosa en ingles, ciencia y STEM, y chat en Markdown.
- Cumplimiento del contrato de rechazo muestral con `llama.cpp` upstream (`--spec-type draft-dflash2`).
- Capacidades multilingues limitadas a ingles y aleman.
- No dispone de tool calling, vision, audio ni razonamiento autonomo propios: su funcion es exclusivamente servir de borrador al modelo objetivo.

## Casos de uso

- Aceleracion de `llama-server` con el modelo objetivo: arrancar el servidor con `-m` apuntando a una cuantizacion GGUF de `Nemotron-Labs-Cascade-3-30B-A3B` y `-md` al drafter, con `--spec-type draft-dflash2` y `--spec-draft-n-max 7`, para reducir el numero de pasadas del modelo principal sin alterar las salidas.
- Agentes JSON en produccion: es el dominio con mayor ganancia medida (`2.621 -> 2.850` en aceptacion media, `+0.229`), por lo que es adecuado para servicios que generan respuestas estructuradas de forma continua y requieren baja latencia por token verificable.
- Generacion de parches de git en pipelines de revision: con `git_diff_patch` mejorando `+0.208`, el borrador acelera la salida de diferencias de codigo en flujos automatizados de integracion.
- Refactorizacion de codigo en IDE o servidor interno: el dominio `code_refactor` pasa de `3.022` a `3.187` bloque, apto para asistentes de edicion de codigo con contexto medio-largo.
- Prosa en aleman: unico dominio no ingles con ganancia relevante (`+0.152`), util para servicios de generacion en castellano-aleman o documentacion bilingue con el objetivo.
- RAG sobre documentos extensos: el drafter mantiene la memoria KV constante hasta 1M tokens gracias a la ventana deslizante de 2048, lo que lo hace adecuado como acompañante en consultas de contexto largo (`+0.039` en `long_ctx_rag`).
- Matematicas y ciencia en modo razonamiento: con `math` en `2.655 -> 2.878` (delta `+0.106`) y `stem_science` en `2.404 -> 2.433` (`+0.030`), sirve para acelerar la fase de razonamiento en entornos con GPU amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son las tasas de aceptacion del borrador en 202 rollouts *on-policy* fuera de dominio (10 dominios, `K = 7`), comparando el borrador base de `leventct` con este drafter:

| Dominio no visto | Base `leventct` E[tau] | Este drafter E[tau] | Delta |
|---|---|---|---|
| `json_agent` | 2.621 | 2.850 | +0.229 |
| `git_diff_patch` | 2.733 | 2.942 | +0.208 |
| `code_refactor` | 3.022 | 3.187 | +0.165 |
| `de_prose` | 1.936 | 2.088 | +0.152 |
| `math` | 3.772 | 3.878 | +0.106 |
| `biomedical_clinical` | 2.246 | 2.306 | +0.060 |
| `long_ctx_rag` | 2.102 | 2.140 | +0.039 |
| `en_prose` | 2.366 | 2.403 | +0.038 |
| `stem_science` | 2.404 | 2.433 | +0.030 |
| `chat_markdown` | 2.315 | 2.319 | +0.005 |
| Media 10 dominios (1 bloque) | 2.552 | 2.655 | +0.103 (10/10) |
| Media 10 dominios (2 bloques encadenados) | 2.644 | 2.634 | -0.011 |

El autor indica explicitamente que no ha medido tanto `tok/s` de extremo a extremo en `llama.cpp` como una prueba contrapesada de tiempo de reloj `N = 6 AB/BA` sobre hardware local.

## Requisitos de hardware

- VRAM adicional del drafter: 291,28 MiB en `Q4_0`, independiente de la longitud de contexto gracias a la ventana deslizante de 2048 tokens en las 5 capas.
- El grueso de la VRAM lo determina el modelo objetivo de 30B-A3B en su cuantizacion GGUF elegida; no disponible el dato exacto de VRAM total del objetivo en esta ficha.
- Con `-ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0` y `-fa on`, la cache KV del objetivo y del drafter se comprime a 8 bits.
- La configuracion de ejemplo usa `-ngl 99 -ngld 99` (descarga completa en GPU del modelo y del drafter). Cabe en GPU de consumo para el drafter; el objetivo de 30B-A3B en Q4_K_M no se puede estimar con los datos disponibles.
- Opciones de despliegue: `llama-server`/`llama.cpp` (version `>= b12416` con soporte DFlash2 y flag `--spec-type draft-dflash2`). No se indica compatibilidad con vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el benchmark de `tok/s` esta pendiente.
- Recomendacion de ejecucion: un solo bloque con `--spec-draft-n-max 7`; el autor desaconseja bloques encadenados porque la media de 2 bloques empeora (`-0.011`).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (Scientist42, `Q4_0`) | 291,28 MiB / 528M params | 1 048 576 | Borrador especulativo DFlash2 para Cascade-3-30B-A3B | OpenMDW-1.1 | GGUF en Hub |
| `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` | No disponible | No disponible | Borrador base del que parte este | No disponible | Hub (modelo base) |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 30B totales, 3B activos (MoE) | No disponible | Modelo objetivo de proposito general | OpenMDW-1.1 | Hub, GGUF en `llama.cpp` |
| Alternativas de drafter estandar (p. ej. borradores MTP o *draft* pequenos de otros MoE) | No disponible | No disponible | Borrador especulativo | No disponible | No disponible |

La comparativa directa con borradores equivalentes no esta disponible; las cifras de aceptacion E[tau] del drafter base y del drafter actual se encuentran en la seccion de benchmarks de esta ficha.

## Limitaciones y advertencias

- Sesgos: no se reportan evaluaciones de sesgo ni de toxicidad. El modelo hereda cualquier sesgo del modelo objetivo `Nemotron-Labs-Cascade-3-30B-A3B`, del que se destila.
- Alucinacion: el drafter no introduce alucinaciones propias, ya que la verificacion por rechazo muestral garantiza la misma distribucion de salida que el objetivo (TVD = 0); cualquier alucinacion proviene del objetivo.
- Idiomas: entrenado solo en ingles y aleman; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: el drafter declara 1 048 576 tokens, pero la atencion es de ventana deslizante de 2048, por lo que no considera contexto fuera de esa ventana para predecir candidatos; en contextos muy largos la aceptacion cae (`long_ctx_rag` apenas `+0.039`).
- Licencia: OpenMDW-1.1, con condiciones de atribucion y uso; conviene revisar el texto completo antes de uso comercial, ya que no es una licencia permisiva clasica tipo MIT o Apache-2.0.
- Rendimiento no medido: no hay cifras de `tok/s` ni de ganancia en tiempo de reloj; el autor marca este punto como pendiente de medicion.
- Uso de bloques encadenados: desaconsejado por el autor; 2 bloques encadenados empeoran la aceptacion media (`-0.011`).
- Compatibilidad de runtime: requiere `llama.cpp` upstream de version `>= b12416` con soporte DFlash2; versiones anteriores no reconoceran el tipo de borrador.
- Riesgo de uso indebido: el drafter es inutil sin el modelo objetivo; intentar usarlo como modelo generativo autonomo produce salidas sin sentido.
- Adopcion practica: sin datos de descargas ni *likes* al crear la ficha, no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/Nemotron-Cascade-3-30B-A3B-DFlash2-Q4_0-GGUF
- Modelo objetivo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Borrador base: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Checksum del archivo GGUF: `908f99abd0b685678628b734b90283edbeecded7cd5be46c79080746e2c315b7`
- Repositorio de `llama.cpp` (no enlazado en la informacion proporcionada): no disponible
