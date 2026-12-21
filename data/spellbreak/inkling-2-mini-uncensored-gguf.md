# spellbreak/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling-2-Mini-uncensored-GGUF es la distribucion en formato GGUF de la variante "uncensored" (abliterated) del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario spellbreak. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 26.070.385.152 parametros totales en pesos completos, con capacidad multimodal image-text-to-text, y que la model card describe como compatible con decodificacion especulativa mediante DFlash 2 y DSpark (MTP).

El repositorio incluye cuantizaciones de 4 a 8 bits (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) generadas con llama.cpp mainline, el proyector de vision `mmproj-F16.gguf` y dos borradores de decodificacion especulativa entrenados especificamente sobre este checkpoint. La relevancia practica radica en que permite ejecutar un MoE multimodal de ~26.000 millones de parametros en GPU de consumo (a partir de 16 GB de VRAM en IQ4_XS) con aceleracion especulativa medida en una RTX 5090 (165,2 tok/s con DFlash 2 Q8_0).

La licencia declarada es Apache-2.0 y el modelo base es `thinkingmachines/Inkling-2-Mini`. El repo acumula 111.620 descargas y 9 likes en el momento de la extraccion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tag `inkling2_loop`; multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en los comandos de ejemplo de llama-server); no se declara un maximo oficial en la model card |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); NVFP4/MXFP8 y W4A16 INT4 en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo padre y en los repos NVFP4/MXFP8 y W4A16 |

## Arquitectura y entrenamiento

El modelo es un finetune (relacion `base_model_relation: finetune`) del checkpoint `thinkingmachines/Inkling-2-Mini`, posteriormente sometido a un proceso de abliteration para eliminar los mecanismos de rechazo, dando lugar a `spellbreak/Inkling-2-Mini-uncensored`. La arquitectura es Mixture of Experts con el tag `inkling2_loop` y soporte multimodal (pipeline `image-text-to-text`), con proyector de vision separado en el repo GGUF (`mmproj-F16.gguf`, 610 MiB, identico byte a byte al original). No se detallan en la informacion disponible el numero de expertos, los parametros activos por token, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el ecosistema de decodificacion especulativa: el repo incluye un borrador DFlash 2 (recomendado, 513 MiB en Q8_0 y 955 MiB en BF16, inicializado a partir de `incoai/Inkling-2-Mini-DFlash2`) y un borrador DSpark (MTP afinado, 386 MiB en Q8_0 y 715 MiB en BF16), ambos entrenados "on-policy" sobre este checkpoint concreto. La model card reporta que la abliteration preserva el comportamiento del modelo base: KL exacta de 0,129 frente al base en 300 prompts, y KL de 0,0059 en anclas benignas (108 prompts estratificados de chat, BFCL, STEM y multi-turno).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto configurable hasta 65.536 tokens.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, valores como `low` u `off` citados en los benchmarks).
- Generacion de codigo: HumanEval de 98,2% en el checkpoint padre sin censura.
- Matematicas y tareas STEM.
- Entrada de imagenes mediante el proyector `mmproj-F16.gguf` (pipeline image-text-to-text).
- Tool calling / function calling: BFCL v4 con 80,2% en el fold final de 1.205 prompts.
- Recuperacion en contexto largo (ICL / NIAH): 99,1% en 108 tareas de 7 suites, con 12/12 en NIAH a 4k y 16k.
- Comportamiento "uncensored": el conjunto de rechazo held-out (633 prompts) baja del 91,0% de rechazos del base al 6,32% (modo `low`) y 7,58% (modo `off`).
- Decodificacion especulativa nativa con DFlash 2 y DSpark MTP en llama.cpp mainline.
- Etiquetas think para razonamiento explicito (mencionadas en la model card como modo de razonamiento).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite incluir historial extenso, politicas de la empresa y documentacion de producto en el mismo prompt; el tool calling BFCL v4 (80,2%) habilita integracion con CRM y sistemas de ticketing.
- Generacion de codigo en produccion: con 98,2% en HumanEval y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores de compilacion.
- Asistentes de vision para soporte tecnico: el proyector de vision permite analizar capturas de pantalla, diagramas o fotografias de errores y responder con instrucciones paso a paso, combinando el analisis de imagen con el razonamiento textual.
- Investigacion en seguridad de IA y red teaming: al ser una variante abliterated con tasa de rechazo del ~6-7% en un conjunto held-out, sirve para estudiar comportamientos no filtrados, evaluar riesgos de jailbreak y comparar con el modelo base censurado.
- Agentes autonomos multi-paso: el modelo soporta tool calling y razonamiento multi-paso, y los borradores DFlash 2/DSpark aceleran la generacion en bucles de agente donde la latencia por token es critica (165,2 tok/s en RTX 5090 con DFlash 2 Q8_0).
- Procesamiento de documentos largos con recuperacion: el 99,1% en ICL y 12/12 en NIAH a 16k lo hace adecuado para extraccion de informacion de contratos, informes o expedientes extensos en local, sin enviar datos a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ4_XS (13,7 GiB) cabe en 16 GB de VRAM o memoria unificada, permitiendo ejecutar un MoE multimodal de 26B en portatiles o equipos con RTX 4080/4090.

## Benchmarks y rendimiento

Resultados del checkpoint padre sin censura (`spellbreak/Inkling-2-Mini-uncensored`, NVFP4/MXFP8, temperatura 1.0, seed 0, generacion sin limite):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta frente al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL BF16 en anclas benignas (108 prompts) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6% | 77,3% |
| HumanEval (164 problemas, temp 1.0, off / low) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling (fold final, 1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 99,1% (107/108, 12/12 NIAH) |
| Conjunto de rechazo held-out (633 prompts, low / off) | 91,0% / 91,0% rechazos | 6,32% / 7,58% rechazos |

Rendimiento de decodificacion especulativa (llama.cpp, Q4_K_M, RTX 5090, temperatura 1.0, seed 0, `reasoning_effort="low"`):

| Borrador | Global (tok/s) | draft_acc (len) | Codigo | Matematicas | Chat | Uncensored | tool_use held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ninguno | 114,0 | — | 114,0 | 113,6 | 115,3 | 115,4 | — |
| DSpark BF16 incluido | 134,2 | 27,55% (2,93) | 177,0 | 149,7 | 100,9 | 90,2 | — |
| DSpark BF16 afinado | 135,3 | 27,88% (2,95) | 177,1 | 150,4 | 101,0 | 91,7 | — |
| DSpark Q8_0 afinado | 143,3 | 27,88% (2,95) | 190,0 | 158,8 | 106,4 | 97,4 | — |
| DFlash 2 BF16 (incoai) | 164,5 | 31,63% (3,21) | 213,7 | 185,3 | 128,0 | 116,8 | 145,6 / 165,1 (2,80 / 3,26) |
| DFlash 2 BF16 afinado | 164,0 | 31,65% (3,22) | 210,3 | 181,2 | 128,1 | 117,2 | 157,1 / 174,3 (3,08 / 3,49) |
| DFlash 2 Q8_0 afinado | 165,2 | 31,29% (3,19) | 213,3 | 186,3 | 129,0 | 118,8 | 161,1 / 175,2 (3,11 / 3,46) |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 13,7 GiB (16 GB+), Q4_K_M 16,3 GiB (24 GB), Q5_K_M 18,5 GiB (24 GB+), Q6_K 21,9 GiB (32 GB), Q8_0 25,9 GiB (32 GB). Hay que sumar 610 MiB del proyector de vision y 386-955 MiB del borrador especulativo.
- GPU recomendadas: RTX 5090 (mediciones oficiales de la model card), RTX 4090 y RTX 4080 para Q4_K_M; A100/H100 para despliegues con vLLM o SGLang en NVFP4/MXFP8; GPUs Blackwell y Hopper para los formatos NVFP4/MXFP8 del repo padre; Ampere para W4A16 INT4.
- Cabe en GPU de consumo: si, a partir de 16 GB de VRAM o memoria unificada con IQ4_XS; Q4_K_M cabe en 24 GB.
- Opciones de despliegue: llama.cpp mainline (`llama-server`), con soporte de `--spec-type draft-dflash2` y `--spec-type draft-dspark`, `--jinja`, `-fa on`, `-ctk q8_0 -ctv q8_0`; SGLang y vLLM para NVFP4/MXFP8 en Blackwell y Hopper; vLLM con W4A16 INT4 en Ampere.
- Latencia y throughput: 114,0 tok/s sin especulacion en RTX 5090 con Q4_K_M; 143,3 tok/s con DSpark Q8_0 (1,26x); 165,2 tok/s con DFlash 2 Q8_0 (1,45x). Muestreo recomendado: `temperature=1.0`, `top_p=1.0`, `top_k=0`, `min_p=0.0`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored-GGUF (este) | 26,07B totales (MoE) | 65.536 (configurado) | MMLU 77,3%; HumanEval 98,2%; BFCL v4 80,2%; 6,32% rechazos | Apache-2.0 | GGUF en HF; NVFP4/MXFP8 y W4A16 en repos hermanos |
| Inkling-2-Mini (base, thinkingmachines) | 26,07B totales (MoE) | no disponible | MMLU 76,6%; HumanEval 97,6%; BFCL v4 79,5%; 91,0% rechazos | no disponible en la informacion | HF |
| Inkling-2-Mini-uncensored (padre, spellbreak) | 26,07B totales (MoE) | no disponible | Identico al GGUF (es el mismo checkpoint en NVFP4/MXFP8) | Apache-2.0 | HF |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (borrador especulativo) | no aplica | 164,5 tok/s en RTX 5090 con Q4_K_M | Apache-2.0 | HF |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes de tamano o categoria similares.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo en la model card.
- Riesgo de alucinacion: no se reportan metricas de factualidad; el modelo conserva el comportamiento generativo del base (KL 0,129), por lo que el riesgo de alucinacion es el propio de un modelo de 26B sin verificacion externa.
- La variante "uncensored" reduce los rechazos al 6,32-7,58% en un conjunto held-out; esto implica que puede generar contenido que el modelo base rechazaria, con las implicaciones legales y de seguridad que ello conlleva en produccion.
- La abliteration puede degradar ligeramente el comportamiento en dominios sensibles; la model card reporta KL de 0,129 frente al base, lo que indica divergencia no nula.
- Limitaciones de contexto o idioma: no se declara lista de idiomas soportados; el contexto maximo oficial no se especifica (los ejemplos usan 65.536 tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` no tiene licencia declarada en la informacion disponible; conviene verificar la licencia del base antes de uso comercial.
- Caveat de produccion: los borradores especulativos DFlash 2 y DSpark son especificos de este checkpoint; usar borradores de otros modelos puede reducir la tasa de aceptacion. El repo ocupa 314,9 GB, por lo que conviene descargar solo los ficheros necesarios.
- El muestreo recomendado es temperatura 1.0 con top_p 1.0, sin top_k ni min_p; valores mas conservadores pueden degradar la calidad segun la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Checkpoint padre sin censura (NVFP4/MXFP8): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash 2 original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Patrocinador: https://maple.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
