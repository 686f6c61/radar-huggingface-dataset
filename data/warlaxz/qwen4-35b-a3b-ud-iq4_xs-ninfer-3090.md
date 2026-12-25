# WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token. WarlaxZ publica en Hugging Face una conversion de la cuantizacion dinamica UD-IQ4_XS de Unsloth a un contenedor propietario `.ninfer`, optimizado para ejecutarse integramente en una GPU RTX 3090 de 24 GB.

El artefacto principal pesa 20,9 GB y, junto con un drafter MTP y un volumen de n-gramas de 11,7 GB, permite que todos los expertos enrutados residan en VRAM sin accesos a RAM del host durante la decodificacion. Segun las mediciones del autor en una sola RTX 3090, alcanza 248,6 tok/s con MTP y 269,3 tok/s combinando MTP con el drafter DFlash2 de RadixArk.

Es relevante porque demuestra que un MoE de este tamano puede servirse a velocidades superiores a 250 tok/s en hardware de consumo, algo inusual para modelos de 35B en 24 GB de VRAM. No obstante, requiere un fork especifico del motor NInfer (`ashalliants/ninfer-3090`), no es un checkpoint de Transformers ni un GGUF estandar, y esta conversion concreta no incluye torre de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, 8 activos) |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible (el KV cache documentado es de 32.768 tokens) |
| Tipos de cuantizacion | UD-IQ4_XS (expertos enrutados ~4,3 bits por peso: IQ4_XS en gate/up, Q4_K en down); densos y expertos compartidos en Q8_0/Q6_K/Q5_K; embeddings Q5_K; output head Q6_K; 302 tensores de texto y 15 del drafter redondeados a BF16; n-gramas IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer), derivado de GGUF; no es Safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados de los que se activan 8 por token. La conversion de WarlaxZ preserva los bloques GGML del GGUF UD-IQ4_XS de Unsloth byte a byte en el caso de los expertos enrutados, agrupando los 256 expertos de cada capa en un banco `ggml_expert_record_v1` para que cada experto pueda moverse entre RAM del host y GPU como un unico rango de bytes. Las proyecciones densas y los expertos compartidos conservan los bloques Q8_0, Q6_K o Q5_K elegidos por Unsloth, salvo 302 tensores de texto y 15 del drafter que se redondean a BF16 (error relativo maximo de 2^-8).

La innovacion principal es la integracion de un drafter MTP (bloque NextN, capa 40) y un volumen de n-gramas de 160.003.584 filas IQ4_NL procedente de "engram" (per-layer embedding). Ademas, el motor NInfer calcula los productos escalares K-quant en aritmetica entera exacta tanto en GPU como en CPU, lo que permite mantener el 97,4% de los expertos enrutados residentes en una tarjeta de 24 GB. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO, ya que la model card solo describe la conversion y el rendimiento del motor.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun los tags de la model card.
- Codigo y matematicas (la model card no detalla evaluaciones concretas).
- Decodificacion especulativa mediante drafter MTP integrado y, opcionalmente, drafter DFlash2.
- N-grama engram como mecanismo de recuperacion de contexto linguistico local.
- Solo texto: esta conversion no incluye torre de vision; es posible injertar `mmproj-BF16.gguf` de Unsloth para anadir imagenes, pero no viene de serie.
- Tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de chat en una RTX 3090: con 20,9 GB de pesos mas 32.768 tokens de KV cache en INT8 y 3,21 GiB de pesos densos, todo cabe en 24 GB y el modelo puede atender conversaciones multi-turno sin swapping de expertos.
- Generacion de codigo asistida en estacion de trabajo: la decodificacion a 248-269 tok/s con drafters hace viable autocompletado interactivo y ciclos rapidos de refactorizacion en local.
- Prototipado de aplicaciones RAG: el volumen de n-gramas (11,7 GB, leido en cada prompt) aporta recuperacion de patrones linguisticos y el modelo puede alimentar pipelines de generacion aumentada sobre documentos corporativos.
- Evaluacion de cuantizaciones: investigadores que quieran comparar UD-IQ4_XS frente a UD-Q4_K_XL en la misma GPU pueden usar este artefacto y el build de mayor precision publicado por el mismo autor.
- Servicio personal de bajo coste: despliegue como endpoint local en una unica GPU de consumo frente a alquiler de instancias A100/H100 para tareas no criticas en latencia pero sensibles a coste.
- Comparacion de motores de inferencia: el author publica registros de medicion frente a cifras declaradas por otros motores, util para decidir entre NInfer, llama.cpp u otras opciones en RTX 3090.

## Benchmarks y rendimiento

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad; solo cifras de velocidad en una RTX 3090 (media greedy de cinco prompts, 600 tokens, 315 W):

| Configuracion | Velocidad |
|---|---|
| Sin drafter | 171,4 tok/s |
| Con MTP | 248,6 tok/s |
| Con MTP + DFlash2 de RadixArk | 269,3 tok/s |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: ~20,9 GB para el modelo `.ninfer`; 11,7 GB adicionales de volumen de n-gramas (leido en cada prompt, puede residir en almacenamiento o RAM segun el motor).
- GPU de referencia: RTX 3090 (24 GB); el autor confirma que los 256 expertos por capa caben en VRAM junto a un KV cache INT8 de 32.768 tokens (10.239 frames con MTP, 9.974 con DFlash2).
- No esta documentada la ejecucion en otras GPU (A100, H100, RTX 4090) con este build; el fork apunta especificamente a RTX 3090.
- Despliegue: exclusivamente mediante el fork `ashalliants/ninfer-3090` compilado despues de v0.24.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 269,3 tok/s (MTP + DFlash2), 248,6 tok/s (MTP), 171,4 tok/s sin drafters en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090 | 35B totales, 3B activos | KV cache de 32.768 tokens | `.ninfer` (NInfer fork) | Apache 2.0 | HF (9.217 descargas) |
| WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090 | 35B totales, 3B activos | no disponible | `.ninfer` | Apache 2.0 | HF; mayor precision pero 73% residente |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Hugging Face estandar | Apache 2.0 | HF |

Las hasta tres alternativas son el build de mayor precision del mismo autor, el modelo base de Qwen y el GGUF original de Unsloth (enlazado en la model card). No se dispone de datos de rendimiento comparado de las tres frente a este artefacto.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario y solo funciona con el fork `ashalliants/ninfer-3090` compilado despues de v0.24.0; no es portable a otras herramientas.
- No incluye torre de vision: solo acepta texto salvo que se injerte `mmproj-BF16.gguf` de Unsloth; con `--partial-ram-residency` las fotos de mas de ~6,8 megapixeles se reescalan y la codificacion usa un buffer de 512 MiB.
- El volumen de n-gramas de 11,7 GB se lee en cada prompt y esta ligado por id al artefacto; el servidor rechaza cualquier otro.
- 302 tensores de texto y 15 del drafter se redondean a BF16 (error relativo maximo 2^-8); el impacto en la calidad de salida no ha sido medido.
- La cuantizacion a ~4,3 bits por peso de los expertos introduce perdida de precision no cuantificada frente a los pesos originales.
- El modelo base puede alucinar y presentar sesgos; la model card no documenta evaluaciones de seguridad ni sesgos.
- No se dispone de informacion sobre idiomas soportados ni sobre tool calling; el uso en produccion con agentes requiere validacion propia.
- La licencia es Apache 2.0 para este artefacto y el base Qwen4-35B-A3B, lo que permite uso comercial, pero la cadena de derivaciones (Unsloth GGUF, Qwen base) debe revisarse en el repositorio de origen.
- Los numeros de velocidad son del autor, medidos en una maquina y prompts concretos; la comparacion con otros motores no se ha reejecutado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Fork del motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Registro de mediciones de rendimiento: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance/measurement-log.md
- GGUF UD-IQ4_XS de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de mayor precision del mismo autor: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
