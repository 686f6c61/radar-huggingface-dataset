# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un artefacto de despliegue, no un modelo entrenado desde cero: empaqueta el checkpoint FP8 oficial de Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token) para el motor de inferencia Infernix, un runtime en C++/CUDA desarrollado por Wallawalla47. El objetivo es ejecutar un modelo multimodal de gran tamano en una unica GPU de consumo, la RTX 5090 de 32 GB, manteniendo los pesos de Qwen sin alterar de forma bit-exacta.

La innovacion central es la gestion de memoria: los aproximadamente 30 GiB de expertos enrutados en FP8 no caben en la VRAM de la tarjeta junto al resto del modelo, por lo que Infernix los mantiene en RAM (o en SSD) detras de una cache de expertos en VRAM. El artefacto incluye ademas el cabezal MTP (multi-token prediction) actualizado de Qwen, el drafter DFlash2 de RadixArk para decodificacion especulativa, la torre de vision y una cabeza de propuesta para `--lm-head-draft`, todo en dos ficheros de 32 GB y 8,1 GB respectivamente.

Es relevante porque demuestra una via practica para servir un MoE multimodal de 35B en hardware de escritorio con velocidades de decodificacion medidas de 286-577 tok/s, a costa de un pipeline de conversion especifico y una dependencia estricta de una version concreta del motor Infernix. La licencia es Apache 2.0 y el autor advierte explicitamente que se trata de trabajo de aficionado generado en gran parte con asistencia de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con modulo MTP y drafter DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en pesos principales (Qwen oficial); proyecciones del drafter `q8_g32_fp16`; expertos enrutados del drafter `q4_g64_fp16`; cabezas en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` propietario (dos ficheros: 32.000.000.000 y 8.110.240.000 bytes), mas volumen `.ngram` de 20.480.462.848 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 35B parametros totales y 3B activos por token, con torre de vision para entrada image-text-to-text. Incluye un modulo de prediccion multi-token (MTP) que Qwen republico el 2026-12-07 para mejorar la velocidad de generacion, y un mecanismo de embeddings por capa (PLE) que lee una tabla n-gram de 160.003.584 filas, almacenada aparte como volumen `.ngram`.

Este artefacto no entrena nada: la conversion es bit-exacta para todos los pesos del modelo principal y de la torre de vision. Solo se recuantizan los drafters (MTP y DFlash2), que no alteran la salida de una peticion individual. La decodificacion especulativa combina el drafter MTP (`--spec mtp`) con el drafter DFlash2 de RadixArk mas una cabeza de propuesta (`--lm-head-draft`); el modo `--spec auto` prioriza DFlash2 por ser mas rapido. El motor Infernix gestiona los expertos enrutados con una cache en VRAM y offload a RAM/SSD, y soporta rutas de prompt aceleradas (`expert-fp8-pair`) y activaciones A8 (`--a8-activations`).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) mediante torre de vision incluida.
- Razonamiento y resolucion de problemas matematicos (el autor cita problemas de palabras y ecuaciones cuadraticas en sus pruebas).
- Generacion de codigo (se midio con prompts de Python).
- Decodificacion especulativa con dos drafters intercambiables (MTP y DFlash2) para acelerar la generacion.
- Soporte de lotes concurrentes: el motor permite drafting para hasta ocho peticiones simultaneas segun los commits citados.
- Sidecar opcional "refusal-cut" para modificar el comportamiento de rechazo.
- Adaptador de bucle (Looped Qwen4-35B-A3B, de Jason Titus, licencia MIT) para tecnicas de looping.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en una RTX 5090: el escenario disenado del artefacto; permite ejecutar un modelo de 35B con vision en hardware de consumo sacrificando VRAM por RAM y aceptando 286-577 tok/s de decodificacion.
- Asistente conversacional con contexto de imagen: al incluir torre de vision, puede gestionar dialogos donde el usuario adjunta capturas o diagramas y pide explicaciones o extraccion de informacion.
- Generacion de codigo en local: los benchmarks del autor incluyen prompts de Python; adecuado para autocompletado o generacion de scripts en entornos sin acceso a la nube.
- Razonamiento matematico asistido: util para resolver problemas de palabras y ecuaciones paso a paso, con la ventaja de privacidad al ejecutarse en local.
- Servicio de inferencia por lotes pequenos: el motor soporta drafting para hasta ocho peticiones concurrentes, lo que permite montar un endpoint interno para un equipo pequeno.
- Experimentacion con decodificacion especulativa: investigadores pueden comparar los drafters MTP y DFlash2 y medir tasas de aceptacion y throughput en su propio hardware.
- Investigacion sobre alineacion y rechazo: el sidecar "refusal-cut" permite estudiar como cambia el comportamiento del modelo al eliminar ciertos patrones de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones de velocidad de decodificacion propias:

| Configuracion | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| `--spec mtp --draft-tokens auto` (RTX 5090, greedy, 512 tokens, INT8 KV) | 3,38-4,55 | 286-351 tok/s |
| `--spec mtp` primera ejecucion (reaprendizaje de cache de expertos) | no disponible | 224 tok/s |
| DFlash2 con cabeza de propuesta | no disponible | 433-577 tok/s |

Las mediciones se realizaron el 2026-12-08 con la release windows-2026.12.07, tres prompts cortos (problema de palabras, codigo Python y una cuadratica), cada uno ejecutado dos veces, con colocacion por defecto de expertos (aproximadamente 6.100 en RAM y 8.300 en VRAM).

## Requisitos de hardware

- VRAM: la RTX 5090 de 32 GB es el objetivo; los expertos FP8 (aproximadamente 30 GiB) no caben junto al resto del modelo y se sirven desde RAM o SSD mediante cache.
- RAM: necesaria para alojar los expertos no residentes en VRAM; el autor no especifica el minimo exacto, pero la colocacion por defecto mantiene unos 6.100 expertos en RAM.
- Almacenamiento: se recomienda un directorio NVMe para la descarga (`hf download ... --local-dir <nvme dir>`); el artefacto ocupa 100,8 GB en total incluyendo la tabla n-gram.
- GPU recomendadas: RTX 5090 (Blackwell) es la plataforma validada; no se mencionan A100, H100 ni otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090, con offload de expertos a RAM.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), desde el commit `f07ff163c` (2026-12-05) o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 286-577 tok/s de decodificacion segun drafter y condiciones, medidos en la RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | no disponible | 286-577 tok/s en RTX 5090 (medicion del autor) | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix | 35B totales / 3B activos | no disponible | no disponible; expertos caben en VRAM | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | no disponible; expertos caben en VRAM | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las dos variantes NVFP4 citadas por el autor son alternativas mas rapidas porque mantienen todos los expertos en VRAM, a costa de usar la cuantizacion de RadixArk en lugar de los pesos FP8 originales de Qwen.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto, la receta de conversion, el motor y buena parte de la model card se generaron con IA y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Dependencia estricta de una version concreta de Infernix: builds anteriores a `f07ff163c` rechazan el artefacto; funcionalidades como `--a8-activations`, el drafting concurrente o la cabeza filtrada requieren commits posteriores especificos.
- El formato `.infernix` y el volumen `.ngram` son propietarios: no hay interoperabilidad con vLLM, llama.cpp, Ollama o TGI.
- El rendimiento depende del estado de la cache de expertos: la primera ejecucion tras un cambio de drafter bajo a 224 tok/s por reaprendizaje de la cache.
- El artefacto se actualizo el 2026-12-07 con el nuevo drafter MTP; descargas anteriores deben repetirse para obtenerlo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes a un modelo de lenguaje de este tipo.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingue o ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de correccion ni soporte.
- El sidecar "refusal-cut" modifica el comportamiento de rechazo del modelo; su uso en produccion puede tener implicaciones de seguridad y cumplimiento.
- El adaptador de bucle tiene licencia MIT propia (Jason Titus) y condiciones separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Variante NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Commit del motor `f07ff163c`: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Commit del motor `82581da76`: https://github.com/Wallawalla47/Infernix/commit/82581da76
- Commit del motor `93934e15b`: https://github.com/Wallawalla47/Infernix/commit/93934e15b
- Commit del motor `ae03f1ba0`: https://github.com/Wallawalla47/Infernix/commit/ae03f1ba0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
