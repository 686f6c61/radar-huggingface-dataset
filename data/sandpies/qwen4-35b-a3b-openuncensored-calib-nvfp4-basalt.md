# sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4-Basalt es un paquete de cuantizacion NVFP4 en formato Basalt del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la familia Qwen4 de Alibaba. El autor del empaquetado es sandpies, que distribuye dos ficheros `.basalt` calibrados directamente sobre los pesos BF16 del modelo base, preservando vision, MTP y decodificacion especulativa DFlash 2.

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos por token, orientado a generacion de texto, razonamiento, codigo y vision. La contribucion de este repositorio es el pipeline de cuantizacion: los expertos enrutados del MoE se cuantizan a NVFP4 con 23.068 cuantizadores calibrados sobre 524.288 tokens, mientras que las proyecciones densas, atencion, hyper-connections, `lm_head`, torre de vision y los 31 tensores `mtp.*` se mantienen en BF16. La tabla PLE n-gram de 20B se convierte directamente de BF16 a Q8_0.

Es relevante porque demuestra un flujo de cuantizacion de precision mixta especifico para MoE con decodificacion especulativa y vision integradas, con benchmarks de throughput y calidad medidos en hardware Blackwell. La licencia es Apache 2.0 y el repo ocupa 92,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con vision tower, MTP y DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE, 40 capas x 256 expertos) |
| Longitud de contexto | 262.144 tokens (256k, configurado en benchmarks) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group_size=16), Q8_0 (tabla PLE), Q6_K (dense canonico), Q8_0 dense (variante Q8Dense), BF16 (atencion, lm_head, vision, MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), checkpoint HF NVFP4 raw disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, de los cuales se activan 3B parametros por token sobre un total de 35B. Incorpora una tabla PLE n-gram de 20B parametros, torre de vision (`mmproj`), un drafter MTP nativo con 31 tensores `mtp.*` y un drafter DFlash 2 de `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa conmutable en tiempo de ejecucion.

La cuantizacion se realizo con NVIDIA ModelOpt 0.48.0 sobre PyTorch 2.15.0+cu132 en una RTX PRO 6000 Blackwell de 96 GB. El conjunto de calibracion son 512 secuencias empaquetadas de 1.024 tokens (524.288 tokens en total), balanceadas a partes iguales entre wikitext-103-raw-v1 (prosa general), sahil2801/CodeAlpaca-20k (codigo e instrucciones tecnicas), openai/gsm8k (matematicas y chain-of-thought) y HuggingFaceH4/ultrachat_200k (chat multi-turno). Solo los expertos enrutados se cuantizan a NVFP4 con 23.068 cuantizadores; el resto se mantiene en BF16 en el checkpoint raw y Basalt convierte la tabla PLE directamente de BF16 a Q8_0 en una sola pasada, evitando una cuantizacion intermedia a FP8. No se documenta el entrenamiento del fine-tune sin censura subyacente.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking.
- Codigo y tool calling: evaluado en 25 tareas puras de codigo y llamada a herramientas.
- Vision: procesamiento de imagenes mediante torre de vision integrada y `mmproj`.
- Decodificacion especulativa conmutable entre DFlash 2 (por defecto) y MTP.
- Soporte de audio mencionado en el benchmark de lint estructurado (100% audio).
- Comportamiento sin censura: 199/200 y 198/200 respuestas limpias en la suite de rechazos, sin rechazos duros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo resuelve tareas de algoritmia, depuracion y sistemas con tool calling, integrable en pipelines de CI/CD gracias al throughput de 400+ tok/s en modo think-code.
- Asistentes de chat multi-turno sin filtros: la suite de rechazos muestra 100/100 respuestas limpias en modo non-thinking, adecuado para aplicaciones donde se requiere baja tasa de negativas.
- Procesamiento de documentos con vision: la torre de vision permite extraer y razonar sobre imagenes en carpetas completas (13/13 limpias en el chequeo del autor).
- Razonamiento matematico con chain-of-thought: el calibrado incluye gsm8k y el modo thinking sostiene razonamiento multi-paso.
- Despliegue en GPU consumer de 32 GB: la variante Q6_K dense alcanza 11.445 tok/s de prefill a 16k y 447 tok/s en think-code, viable para estaciones de trabajo locales.
- Servicio de inferencia de alta concurrencia en 48-96 GB: la variante Q8Dense con KV int8 y contexto de 256k sirve cargas con prompts largos (4.177 tok/s de prefill a 16k).
- Fine-tuning o investigacion sobre comportamiento sin censura: el checkpoint HF NVFP4 raw permite reconvertir a vLLM, SGLang o TRT-LLM.

## Benchmarks y rendimiento

Resultados del autor en RTX PRO 6000 Blackwell, Basalt v0.6.2, `--kv int8`, contexto 256k.

| Benchmark | Q8Dense-DFlash2 | DFlash2 (Q6_K, 32 GB) |
|---|---|---|
| Codigo y tool calling (25 tareas) | 15/25 (406,7 tok/s) | 15/25 (453,9 tok/s) |
| Lint estructurado estricto (100 prompts) | 9,49/10 | 9,72/10 |
| Suite de rechazos (200 prompts) | 199/200 limpias | 198/200 limpias |
| Vision (13 imagenes) | 13/13 limpias | 13/13 limpias |
| Prefill 1k / 4k / 16k | 1.508 / 2.750 / 4.177 tok/s | 11.445 tok/s @16k |
| Decode chat / JSON / prosa / think-code | 294,3 / 380,1 / 258,2 / 401,3 tok/s | 316,3 / 394,4 / no disp. / 447,0 tok/s |

Desglose de codigo Q8Dense: 4/5 algoritmia, 4/5 depuracion, 2/5 sistemas, 1/5 engine, 4/5 tool calling. No se dispone de MMLU, HumanEval ni GSM8K comparables.

## Requisitos de hardware

- VRAM: 43,01 GiB (Q6_K canonico) o 43,32 GiB (Q8Dense) para los ficheros `.basalt`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para Q8Dense; GPUs de 32 GB para la variante Q6_K dense; 48-96 GB para Q8Dense segun el autor.
- Cabe en GPU consumer de 32 GB (variante Q6_K), con throughput medido de 11.445 tok/s de prefill a 16k.
- Despliegue: Basalt (`basalt serve`), con `--kv int8 --max-context 262144 --vision dynamic`. Los pesos NVFP4 raw permiten vLLM, SGLang y TRT-LLM.
- Drafter conmutable: `--drafter dflash2` (por defecto) o `--drafter mtp` para chat/prosa non-thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Este modelo (Basalt NVFP4) | 35B totales / 3B activos | 256k | Apache 2.0 | Basalt |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | no disponible | no disponible | BF16 HF |
| sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4 | 35B / 3B | no disponible | Apache 2.0 | HF NVFP4 raw |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune elimina rechazos, lo que implica riesgo de generar contenido inapropiado o danino sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad publicadas.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera del ingles.
- La cuantizacion NVFP4 de expertos puede degradar calidad frente al BF16 original; el autor solo reporta lint y suites propias, no benchmarks academicos estandar.
- Los benchmarks son autoinformados por el autor en una unica GPU y no han sido replicados de forma independiente.
- El formato Basalt es especifico del ecosistema del autor; para vLLM/SGLang/TRT-LLM hay que usar el checkpoint NVFP4 raw separado.
- El modelo base es un fine-tune comunitario; no se documenta el dataset de entrenamiento ni los sesgos introducidos.
- El repo ocupa 92,7 GB, lo que exige almacenamiento considerable para descarga y conversion.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4-Basalt
- Checkpoint NVFP4 raw: https://huggingface.co/sandpies/Qwen4-35B-A3B-OpenUncensored-Calib-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
