# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8

## Resumen

Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8 es un modelo "drafter" para decodificacion especulativa (speculative decoding) del tipo DFlash-2, disenado para acelerar la inferencia del modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` (y su variante INT4). Lo desarrolla el usuario `nxtlvltech` y sepublica con licencia Apache 2.0. No es un modelo conversacional autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica de forma matematicamente sin perdidas.

La innovacion principal es que se trata de un drafter "full-weight unfrozen" con 2.772.159.744 parametros entrenables distribuidos en las 5 capas DFlash-2, es decir, 32,4 veces mas parametros entrenables que el drafter LoRA de la fase anterior del autor. Se entreno integramente en VRAM sobre 8 GPU Intel Arc Pro B70 de 32 GiB con capturas on-policy de 6.000 prompts procedentes de 11 datasets publicos, libres de contaminacion (0 coincidencias exactas y 0 solapamientos de 8-gramas con los conjuntos de evaluacion reservados).

Su relevancia actual es practica: el repositorio distribuye pesos tanto en `safetensors` (BF16) como en GGUF (`bf16`, `q8_0` y `q4_k_m`), con lo que se puede integrar en `llama.cpp` en NVIDIA, AMD, Intel y Apple Silicon, y reduce el coste de decodificacion del modelo objetivo de 30B sin modificar su distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (decodificacion especulativa; arquitectura GGUF `dflash`) sobre `meta-models/Muse-Glimmer-1.5-30B` |
| Parametros totales | 2.772.159.744 (2,77B) |
| Parametros activos | no disponible (no es MoE; todas las capas DFlash-2 son entrenables, con `embed_tokens` y `lm_head` congelados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 con 5 capas y un tamano de bloque de 16 (`dflash.block_size = 16`), que enlaza con las capas del modelo objetivo `[2, 14, 26, 38, 50]`. En el GGUF se verifican 81/81 tensores y la arquitectura declarada es `dflash`. Frente al drafter LoRA de la fase previa (DBlaze-P7), DBlaze-P8 descongela todos los pesos salvo `embed_tokens` y `lm_head`, lo que multiplica por 32,4 el numero de parametros entrenables.

El entrenamiento se realizo en VRAM sobre 8 GPU Intel Arc Pro B70 (32 GiB) con capturas on-policy del modelo objetivo, a partir de 6.000 prompts de 11 datasets publicos, con verificacion explicita de cero contaminacion frente a los conjuntos de evaluacion (0 coincidencias exactas y 0 solapamientos de 8-gramas). El autor indica que no se ha publicado el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO en el proceso.

## Capacidades

- Aceleracion de la decodificacion del modelo objetivo `Muse-Glimmer-1.5-30B` y `Muse-Glimmer-1.5-30B-INT4` mediante borrador especulativo (drafting) y verificacion por el modelo objetivo.
- Preservacion exacta de la distribucion de salida del modelo objetivo: con `temp > 0` y con `temp = 0` la verificacion es matematicamente sin perdidas (argmax identico token a token).
- Compatibilidad multiplataforma declarada: NVIDIA, AMD, Intel y Apple Silicon a traves de `llama.cpp` con soporte DFlash-2.
- Optimizado y validado en Intel Arc Pro B70/B60 mediante el servidor B-Line (`bline-server`), con repack oficial INT4 QAT `g256`, vocabulario completo de 202.048 tokens (`--draft-vocab 0`).
- Sin capacidades de generacion autonoma mas alla del drafting: no es un modelo conversacional independiente aunque el Hub lo etiquete como `conversational`.
- No se documentan capacidades de vision, audio, tool calling ni agentes propias de este artefacto (dependerian del modelo objetivo).

## Casos de uso

- Servicio de inferencia LLM en produccion: desplegar el modelo objetivo Muse-Glimmer-1.5-30B junto con DBlaze-P8 como drafter en `llama-server`, con `--spec-type draft-dflash2` y `--spec-draft-n-max 15`, para aumentar el throughput de tokens por segundo sin alterar la distribucion de salida.
- Entornos con GPU Intel Arc: es el caso de uso principal para el que se desarrollo, ya que se entreno y concreto sobre B-Line (Arc Pro B70/B60) con QAT INT4 g256.
- Despliegue en hardware modesto con Q4_K_M (1,53 GiB, 4,71 BPW): permite anadir especulacion a un servidor que ejecuta el modelo objetivo cuantizado con una huella de VRAM adicional muy reducida.
- Tareas de razonamiento y matematicas: el autor reporta mejoras medibles en un suite GSM8K reservado de 20 prompts (`max_tokens=600`) y en un mix de cinco dominios (Math, Code, Chat, Prose, Tool Use), por lo que es adecuado cuando el modelo objetivo se usa en generacion de respuestas de razonamiento.
- Generacion de codigo y uso de herramientas: el mix de cinco dominios incluye Code y Tool Use y el drafter reduce el tiempo total de generacion en esas tareas sin cambiar el contenido final.
- Evaluacion comparativa de drafters: el repositorio documenta cuatro configuraciones (Stock, P6, P7, P8) sobre identico servidor B-Line v1.4.0-rc2, lo que sirve como referencia reproducible para estudiar el efecto de descongelar pesos en decodificacion especulativa.
- Integracion en pipelines CI/CD de inferencia: al distribuir GGUF con `convert_hf_to_gguf.py --target-model-dir` y `SHA256SUMS` verificados, los ficheros se pueden validar por hash antes de empaquetar en imagenes de contenedor.

## Benchmarks y rendimiento

Datos publicados por el autor sobre servidor B-Line v1.4.0-rc2 (repack INT4 QAT `g256`, `--draft-vocab 0`, `XEN_MUSE_QAT_HEAD=1`, `XEN_MUSE_WIRE_I8=1`, `--copy-lookup 0`, `--kv int8`, `FAULT_DELTA=0`). Formato: `pooled / mediana tok/s (tok/step)`.

Muestreo de model card (`temp=1.0, top_p=0.95, top_k=64`, thinking activado):

| Hardware | Meta Stock | DBlaze-P7 | DBlaze-P8 (2,77B) |
|---|---:|---:|---:|
| 1x B70 `tw23` (`T=1.4`) | 158,5 / 157,6 (6,29) | 162,6 / 162,3 (6,46) | 165,4 / 164,7 (6,58) |
| 1x B70 `tw15` | 154,5 / 158,6 (5,81) | 160,8 / 164,9 (6,08) | 156,5 / 165,4 (5,92) |
| 2x B70 `tw15` | 230,1 / 228,4 (5,69) | 243,7 / 244,3 (6,06) | 239,2 / 241,9 (5,94) |
| 2x B70 `tw23` (`T=1.4`) | 226,3 / 227,0 (6,22) | 235,4 / 234,3 (6,49) | 240,1 / 237,7 (6,64) |
| 1x B70 mix 5 dominios (`tw15`) | 129,3 (5,028) | 132,7 (5,198) | 132,7 (5,160) |

Greedy (`temp=0.0`):

| Hardware / Modo | Meta Stock | DBlaze-P7 | DBlaze-P8 (2,77B) |
|---|---:|---:|---:|
| 2x B70 HTTP Greedy (`tw15`) | 278,0 / 271,2 (6,83) | 292,4 / 295,7 (7,23) | 295,4 / 302,6 (7,30) |
| 1x B70 HTTP Greedy (`tw23`) | 188,4 / 186,9 (7,46) | 193,8 / 194,8 (7,69) | 196,8 / 198,8 (7,82) |
| 1x B70 HTTP Greedy (`tw15`) | 182,0 / 177,4 (6,85) | 193,3 / 194,2 (7,29) | 194,4 / 196,9 (7,34) |
| 2x B70 CLI Greedy (`max-new 256`) | 352,4 / 379,5 (8,58) | 361,3 / 400,4 (8,78) | 364,9 / 392,4 (8,90) |

Mejoras declaradas por el autor: +4,5% en 1x B70 `tw23` `temp=1.0`; +11,6% en mediana greedy 2x B70; +11,0% en mediana greedy 1x B70 `tw15`; maximo CLI de 524,3 tok/s. El autor indica que el throughput en `llama.cpp` no ha sido medido todavia.

## Requisitos de hardware

- VRAM extra para el drafter: 5,16 GiB en safetensors BF16; 5,18 GiB en GGUF BF16; 2,76 GiB en Q8_0; 1,53 GiB en Q4_K_M (4,71 BPW). El modelo objetivo de 30B se ejecuta aparte.
- GPU empleadas en el desarrollo y benchmarking: 1x o 2x Intel Arc Pro B70 (32 GiB); el autor declara tambien soporte para B60.
- Cabe en GPU consumer: si, con Q4_K_M o Q8_0, ya que el drafter por si solo consume menos de 3 GiB; el limite real lo marca el modelo objetivo de 30B. No se especifican modelos concretos de GPU consumer (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (requiere build con soporte Muse-Glimmer DFlash-2, parametros `--spec-type draft-dflash2`, `-md <gguf>`, `--spec-draft-n-max 15`, `-ngl 99 -fa on`) y servidor B-Line (`bline-server`) en Intel Arc. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en B-Line INT4 QAT, entre 129,3 y 364,9 tok/s segun configuracion (ver tabla de benchmarks). Los valores de `llama.cpp` en otras GPU no estan disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento (B-Line, ref.) | Licencia |
|---|---|---:|---|---|---|
| DBlaze-P8 (este repo) | Drafter DFlash-2 | 2,77B (full unfrozen) | no disponible | Mejor en 1x B70 `tw23` `temp=1.0` (165,4 tok/s) y en todas las suites greedy; 302,6 tok/s mediana HTTP | apache-2.0 |
| Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7 | Drafter DFlash-2 (LoRA) | no disponible (≈32,4x menos que P8) | no disponible | Mejor en 2x B70 `tw15` `temp=1.0` (244,3 tok/s) | no disponible |
| Muse-Glimmer-1.5-30B-B-Line-DBlaze-P6 | Drafter DFlash-2 (fase 6) | no disponible | no disponible | Mejor en mix de 5 dominios 1x B70 `tw15` (135,9 tok/s) | no disponible |
| Drafter stock de Meta (Muse Glimmer) | Drafter DFlash-2 | no disponible | no disponible | Referencia base; 158,5 tok/s en 1x B70 `tw23` `temp=1.0` | no disponible |

No se dispone de comparativas con otros drafters de terceros (por ejemplo, variantes de borrado especulativo de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo general: usarlo sin el modelo objetivo Muse-Glimmer-1.5-30B no tiene sentido funcional.
- Los benchmarks presentados provienen del servidor B-Line en Intel Arc Pro B70 con repack INT4 QAT g256 y condiciones de compilacion especificas; no son extrapolables directamente a otras GPU o a `llama.cpp` sin medir.
- El autor reconoce que el throughput en `llama.cpp` no ha sido evaluado todavia, por lo que las cifras de `llama.cpp` no estan disponibles.
- Requiere un build de `llama.cpp` con soporte especifico de Muse-Glimmer DFlash-2; builds estandar no cargaran la arquitectura `dflash`.
- No se documentan idiomas soportados, longitud de contexto ni sesgos del drafter; el comportamiento linguistico hereda del modelo objetivo, que no se detalla en esta ficha.
- Riesgo de alucinacion: inherente al modelo objetivo; la especulacion es sin perdidas solo en el sentido de que la verificacion reproduce la distribucion del objetivo, no elimina los errores de este.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` tiene sus propias condiciones que deben verificarse por separado.
- Tamano de bloque 16 (`--spec-draft-n-max 15`): configurar valores superiores puede degradar la tasa de aceptacion.
- Repositorio recien publicado (creado el 2026-12-20) con 0 likes; el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DBlaze-P7 (comparativa del autor): https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Sumas de verificacion: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8/blob/main/SHA256SUMS
- Los resultados de busqueda web proporcionados no contienen enlaces relevantes a este modelo (corresponden a una entidad bancaria checa sin relacion).
