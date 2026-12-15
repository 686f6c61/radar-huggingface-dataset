# WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto conversacional y razonamiento. Esta ficha cubre una conversion especifica realizada por el usuario WarlaxZ: una cuantizacion dinamica `UD-IQ4_XS` de Unsloth, reempaquetada en el contenedor propietario `.ninfer` para el motor NInfer en su fork para RTX 3090 (`ashalliants/ninfer-3090`).

El artefacto ocupa 20,9 GB (mas un volumen n-gram de 11,7 GB) y esta optimizado para que todos los expertos enrutados quepan en la VRAM de una GPU de 24 GB, evitando lecturas desde RAM del host durante la decodificacion. Incluye el drafter MTP (Multi-Token Prediction) del propio modelo y alcanza 269,3 tok/s en una RTX 3090 con decodificacion especulativa (DFlash2 + MTP), segun cifras del autor.

Es relevante porque demuestra una via practica para servir un MoE de 35B en hardware consumer, aunque con fuertes restricciones: no es un checkpoint de Transformers, ni Safetensors, ni GGUF estandar, y requiere ejecutables especificos del fork NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, 8 activos) con drafter MTP (NextN, capa 40) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (la KV cache usada en las pruebas es de 32.768 tokens en INT8) |
| Tipos de cuantizacion | UD-IQ4_XS (expertos enrutados: gate y up IQ4_XS, down Q4_K; proyecciones densas Q8_0/Q6_K/Q5_K; embedding Q5_K; cabeza de salida Q6_K; tabla n-gram IQ4_NL; algunos tensores redondeados a BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 40 capas, 256 expertos enrutados por capa y 8 expertos activos por token. La conversion preserva los bloques GGML de Unsloth byte a byte: cada capa agrupa sus 256 expertos en un banco `ggml_expert_record_v1`, de modo que un experto se mueve entre RAM del host y GPU como un unico rango de bytes. El motor calcula los productos escalares K-quant en aritmetica entera exacta, tanto en GPU como en CPU.

La unica excepcion a la preservacion byte a byte son 302 tensores de texto y 15 del drafter que se decodifican a FP32 y se redondean una vez a BF16 (error relativo maximo de 2^-8). El drafter MTP corresponde a la actualizacion de Qwen del 7 de diciembre de 2026, convertida desde la revision `400b9113d44de8dfb8541a690aebbeaf8f597d3b` de Unsloth. La tabla n-gram por capa ("engram") contiene 160.003.584 filas IQ4_NL en un fichero separado de 11,7 GB que se lee en cada prompt. No se han publicado en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo texto (esta conversion no incluye torre de vision).
- Razonamiento y generacion de codigo como capacidades esperables del modelo base, aunque no se detallan en la informacion disponible.
- Decodificacion especulativa nativa mediante el drafter MTP incluido y compatible con el drafter DFlash2 de RadixArk.
- Soporte de volumen n-gram ("engram") por capa para memoria de contexto.
- Vision opcional: se puede injertar `mmproj-BF16.gguf` de Unsloth con `tools.convert.add_mmproj` para obtener un fichero de 21,8 GB y servir con `--vision`.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en una RTX 3090: el modelo completo (todos los expertos enrutados) cabe en 24 GB de VRAM, lo que permite conversaciones multi-turno sin lecturas de expertos desde RAM del host.
- Despliegue en estaciones de trabajo con GPU consumer: para desarrolladores que quieren un MoE de 35B con throughput alto (hasta 269,3 tok/s con DFlash2 + MTP) sin infraestructura de centro de datos.
- Generacion de codigo asistida en local: el motor NInfer y el formato `.ninfer` estan pensados para baja latencia en una sola GPU, adecuado para asistentes de programacion en el puesto de trabajo.
- Experimentacion con decodificacion especulativa: el artefacto incluye el drafter MTP y permite comparar MTP solo (248,6 tok/s) frente a sin drafts (171,4 tok/s) y frente a DFlash2 + MTP (269,3 tok/s).
- Evaluacion de cuantizaciones MoE: sirve para estudiar el impacto de IQ4_XS en expertos enrutados frente a la variante UD-Q4_K_XL (73% residente en VRAM) del mismo autor.
- Procesamiento de prompts largos con memoria n-gram: el volumen "engram" de 11,7 GB se lee en cada prompt y aporta memoria de contexto adicional al modelo.
- Vision opcional en local: injertando `mmproj-BF16.gguf` se habilita entrada de imagenes con `--vision`, con buffer de 512 MiB y reescalado de fotos por encima de ~6,8 megapixeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica cifras de velocidad en una RTX 3090 a 315 W, media greedy de cinco prompts y 600 tokens:

| Configuracion | Tokens por segundo |
|---|---|
| DFlash2 + MTP | 269,3 (276,6 en seis prompts) |
| MTP solo | 248,6 |
| Sin drafts | 171,4 |

## Requisitos de hardware

- VRAM: el fichero del modelo ocupa 20,9 GB; con KV cache INT8 de 32.768 tokens y 3,21 GiB de pesos densos, la cache de expertos alberga 10.239 frames con MTP y 9.974 (97,4% de los 10.240 expertos enrutados, 15,8 GiB) junto al drafter DFlash2.
- GPU recomendada: RTX 3090 (24 GB), unica GPU validada segun la informacion disponible.
- GPU consumer: cabe en tarjetas de 24 GB; no se indica compatibilidad con GPUs de menos VRAM.
- Despliegue: requiere el fork `ashalliants/ninfer-3090` con ejecutables compilados despues de v0.24.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Almacenamiento: 20,9 GB para el modelo mas 11,7 GB para el volumen n-gram (32,6 GB en total).
- Latencia y throughput: 269,3 tok/s con DFlash2 + MTP, 248,6 tok/s con MTP solo y 171,4 tok/s sin drafts en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090 | 35B totales / 3B activos | no disponible | `.ninfer` (NInfer) | Apache 2.0 | Hugging Face, 7667 descargas |
| WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090 | 35B totales / 3B activos | no disponible | `.ninfer` (NInfer) | Apache 2.0 | Hugging Face, mayor precision pero 73% residente en VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Safetensors | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face |

La variante UD-Q4_K_XL es la hermana de mayor precision pero solo el 73% de los expertos reside en VRAM; esta UD-IQ4_XS es mas pequena y rapida a cambio de menor precision en los expertos enrutados.

## Limitaciones y advertencias

- No es un checkpoint de Transformers, Safetensors ni GGUF estandar: solo funciona con los ejecutables del fork `ashalliants/ninfer-3090` compilados despues de v0.24.0.
- El artefacto esta vinculado al id de su volumen n-gram; el servidor rechaza cualquier otro volumen.
- Esta conversion no incluye torre de vision: solo acepta texto salvo que se injerte `mmproj-BF16.gguf` manualmente.
- El redondeo a BF16 de 302 tensores de texto y 15 del drafter introduce un error relativo de hasta 2^-8; el efecto sobre la salida no se ha medido.
- La cuantizacion IQ4_XS en expertos enrutados reduce la precision frente a Q4_K_XL; no hay benchmarks de calidad publicados que cuantifiquen la perdida.
- El volumen n-gram de 11,7 GB se lee en cada prompt, lo que anade latencia y consumo de memoria.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor propietario y de un fork concreto limita la portabilidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo efectivo.
- El autor advierte de que las cifras de otros motores incluidas en su comparativa son propias, de otras maquinas y prompts, y no se han reproducido.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Comparativa de rendimiento: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante UD-Q4_K_XL: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
