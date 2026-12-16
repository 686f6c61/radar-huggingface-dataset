# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un artefacto de cuantizacion en FP8 del modelo multimodal Qwen4-35B-A3B de Qwen, empaquetado especificamente para el motor de inferencia Infernix, un runtime en C++/CUDA desarrollado por el mismo autor (wallawalla47). El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, con capacidad de entrada imagen-texto y salida de texto.

El problema que resuelve este artefacto es el despliegue del checkpoint FP8 oficial de Qwen en una unica GPU de consumo RTX 5090 (32 GB de VRAM). Los cerca de 30 GiB de expertos enrutados en FP8 no caben en la tarjeta junto con el resto del modelo, por lo que Infernix los mantiene en RAM (o en SSD) detras de una cache de expertos en VRAM, con decodificacion especulativa mediante cabezas MTP y el drafter DFlash2 de RadixArk. La conversion es bit-exacta para todos los pesos del modelo principal y de la torre de vision.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo mediante offload selectivo de expertos y decodificacion especulativa, alcanzando velocidades de decodificacion de cientos de tokens por segundo en una RTX 5090 segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal, con torre de vision y cabezas de decodificacion especulativa MTP y DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos oficiales de Qwen); drafters re-cuantizados a 8-bit `q8_g32_fp16` (proyecciones) y 4-bit `q4_g64_fp16` (expertos enrutados); copias de cabezas en 2-bit; tabla PLE n-gram en FP8 con escala BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (dos ficheros: 32 GB y 8,11 GB) mas tabla `.ngram` de 20,48 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, e incluye una torre de vision para tareas de imagen-texto a texto. El artefacto de Infernix conserva todos los pesos del modelo principal y de la torre de vision sin modificacion (conversion bit-exacta), y anade un drafter MTP (multi-token prediction) actualizado el 2026-12-07 a partir del checkpoint oficial `Qwen/Qwen4-35B-A3B-FP8`, el drafter DFlash2 de RadixArk, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas.

La innovacion tecnica principal es el offload de expertos: los expertos enrutados en FP8 (unos 30 GiB) residen en RAM o SSD y se sirven a traves de una cache en VRAM. En la configuracion por defecto del CLI, aproximadamente 6.100 expertos quedan en RAM y 8.300 en VRAM. La decodificacion especulativa se apoya en dos mecanismos: MTP (`--spec mtp`) y DFlash2 (`--spec auto`, que lo prefiere por ser mas rapido). Segun el autor, con `--spec mtp --draft-tokens auto` se aceptan entre 3,38 y 4,55 tokens por ronda y se decodifican 286-351 tok/s, mientras que DFlash2 alcanza 433-577 tok/s en las mismas pruebas (una peticion, greedy, 512 tokens, KV en INT8, RTX 5090). No hay informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento y resolucion de problemas (el autor menciona pruebas con problemas verbales y ecuaciones cuadraticas).
- Generacion de codigo (el autor menciona pruebas con codigo Python).
- Decodificacion especulativa con cabezas MTP y drafter DFlash2 para acelerar la generacion.
- Soporte de inferencia en lotes: el motor admite drafting para entre tres y ocho peticiones simultaneas segun la version del commit.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: el modelo acepta imagenes y texto y puede ejecutarse en una unica RTX 5090 con los expertos en RAM, lo que permite asistentes con vision sin depender de la nube.
- Generacion de codigo asistida en local: el modelo base cubre generacion de codigo Python y el artefacto prioriza velocidad de decodificacion (cientos de tok/s), adecuado para autocompletado interactivo en un IDE.
- Razonamiento matematico y problemas verbales: las pruebas del autor incluyen problemas verbales y ecuaciones cuadraticas, lo que indica utilidad para tutoria o resolucion asistida de ejercicios.
- Servicio de chat conversacional de baja latencia: con DFlash2 se alcanzan 433-577 tok/s en una sola peticion, suficiente para conversaciones multi-turno fluidas en local.
- Procesamiento por lotes de peticiones concurrentes: el motor soporta drafting para tres a ocho peticiones simultaneas, util para servir a un pequeno equipo o para pipelines internos.
- Evaluacion e investigacion de tecnicas de offload de expertos y decodificacion especulativa: el artefacto y el motor Infernix sirven como banco de pruebas reproducible para estudiar el equilibrio entre VRAM, RAM y throughput en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta mediciones de velocidad de decodificacion en una RTX 5090 (una peticion, greedy, 512 tokens, KV en INT8, tres prompts cortos ejecutados dos veces cada uno):

| Configuracion | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| `--spec mtp --draft-tokens auto` (drafter MTP del 2026-12-07) | 3,38-4,55 | 286-351 tok/s |
| `--spec mtp` en primera ejecucion (reaprendizaje de cache de expertos) | no disponible | 224 tok/s |
| DFlash2 con cabeza de propuesta | no disponible | 433-577 tok/s |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM: el artefacto esta disenado para una RTX 5090 de 32 GB; los expertos enrutados en FP8 (unos 30 GiB) no caben junto al resto del modelo y se sirven desde RAM o SSD mediante cache en VRAM. El repositorio ocupa 100,8 GB en total, incluyendo la tabla PLE n-gram de 20,48 GB.
- RAM: no se especifica una cantidad minima, pero el offload por defecto deja unos 6.100 expertos en RAM, lo que exige memoria del sistema considerable (no cuantificada en la informacion disponible).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado. No se mencionan A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090; no hay informacion sobre otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), desde el commit `f07ff163c` (2026-12-05) o posterior; las versiones anteriores rechazan el artefacto al arrancar. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 286-351 tok/s con MTP y 433-577 tok/s con DFlash2 en las condiciones de prueba del autor (una peticion, greedy, 512 tokens, KV INT8, RTX 5090). No se reporta latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix (este) | 35B totales / 3B activos | no disponible | 286-577 tok/s en RTX 5090 (medicion del autor) | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / 3B activos (base) | no disponible | no disponible; el autor lo recomienda y sus expertos caben en VRAM | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix | 35B totales / 3B activos (base) | no disponible | no disponible; expertos en VRAM | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix / NVFP4-Dense8-Infernix (RadixArk) | 35B totales / 3B activos (base) | no disponible | no disponible; expertos en VRAM | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-FP8 (oficial de Qwen) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, checkpoint oficial |

Los artefactos NVFP4 son alternativas del mismo autor que cuantizan a NVFP4 y permiten mantener todos los expertos en VRAM, a cambio de no conservar los pesos FP8 originales de Qwen. Este artefacto FP8 prioriza la fidelidad bit-exacta respecto al checkpoint oficial.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversion, el motor y buena parte de la model card se hicieron con IA y que es trabajo de aficionado, probablemente incompleto o no del todo preciso.
- Dependencia estricta de una version concreta del motor Infernix (commit `f07ff163c` o posterior); no es portable a otros runtimes.
- Requiere offload de expertos a RAM o SSD, lo que introduce latencia dependiente de la memoria del sistema y del estado de la cache; la primera ejecucion tras un cambio de drafter puede ser mas lenta (224 tok/s frente a 286-351 tok/s) mientras se reaprende la cache.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fiabilidad.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto depende de un motor y de drafters de terceros cuyas condiciones deben verificarse por separado.
- Los drafters (MTP, DFlash2) estan re-cuantizados y no son bit-exactos; segun el autor no alteran la salida de una peticion aislada, pero conviene validarlo en produccion.
- El artefacto se actualizo el 2026-12-07 con nuevas cabezas MTP; las descargas anteriores deben repetirse para obtener el drafter nuevo (`artifact_id` `5acdac87027a475f833e65df64723959`).
- El campo `inference: false` en la model card indica que no hay inferencia gestionada en el Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Commit minimo del motor: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Alternativa recomendada NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Alternativa NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Alternativa NVFP4 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Alternativa NVFP4 Dense8 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
