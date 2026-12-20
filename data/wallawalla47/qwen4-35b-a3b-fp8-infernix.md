# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un empaquetado del checkpoint FP8 oficial de Qwen4-35B-A3B (modelo MoE multimodal de Qwen) preparado por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime C++/CUDA orientado a ejecutar modelos MoE grandes en una unica GPU de consumo. El artefacto conserva los pesos FP8 originales de Qwen sin recuantizar el modelo principal ni el tower de vision; solo los drafters de decodificacion especulativa se recuantizan.

La particularidad tecnica es el esquema de offload de expertos: los aproximadamente 30 GiB de expertos enrutados en FP8 no caben en los 32 GB de una RTX 5090 junto al resto del modelo, por lo que residen en RAM (o SSD) detras de una cache de expertos en VRAM. El repositorio integra ademas el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, el tower de vision, una proposal head para `--lm-head-draft` y copias de 2 bits de las heads, mas una tabla PLE n-gram separada de 20,48 GB.

Es relevante porque demuestra que un MoE de 35B totales con vision puede servirse en hardware Blackwell de gama alta de consumo (RTX 5090) con decodificacion especulativa, alcanzando cientos de tokens por segundo segun las mediciones del autor. No obstante, el propio autor advierte que es trabajo de aficion asistido por IA y que los artefactos NVFP4 recomendados son mas rapidos porque sus expertos caben integramente en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con tower de vision, drafter MTP y drafter DFlash2 |
| Parametros totales | 35B (segun la denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el modelo principal y tower de vision (bit-exact respecto al checkpoint oficial); drafters recuantizados: proyecciones en `q8_g32_fp16` y expertos enrutados en `q4_g64_fp16`; copias de 2 bits de las heads |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.infernix` (dos ficheros, 32.000.000.000 y 8.110.240.000 bytes), `conversion.json`, tabla `.ngram` (20.480.462.848 bytes), `config.json` |
| Tamano del repositorio | 100,8 GB |
| Pipeline | image-text-to-text |
| Libreria | infernix |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 35B parametros totales con 3B activos por token, desarrollado por Qwen. El artefacto no reentrena ni modifica los pesos: la conversion es bit-exact, de modo que cada peso del modelo principal y del tower de vision es el de Qwen, sin cambios. Solo los drafters, que no alteran la salida de una peticion individual, se recuantizan. El motor Infernix ejecuta el modelo con un esquema de offload de expertos: los expertos enrutados en FP8 (unos 30 GiB) permanecen en RAM o SSD y se sirven a traves de una cache en VRAM, lo que permite encajar el modelo en una RTX 5090 de 32 GB.

El artefacto incluye ademas el modulo MTP (multi-token prediction) de Qwen, actualizado el 2026-12-07 con nuevas cabezas de drafting, el drafter DFlash2 de RadixArk, una proposal head para `--lm-head-draft` y copias de 2 bits de las heads. La tabla PLE n-gram se distribuye como volumen separado (20,48 GB) con los codigos FP8 y la escala BF16 de Qwen sin modificar. La decodificacion especulativa se selecciona con `--spec auto` (DFlash2) o `--spec mtp`. Segun las mediciones del autor, `--spec mtp --draft-tokens auto` acepta entre 3,38 y 4,55 tokens por ronda y decodifica 286-351 tok/s, mientras que DFlash2 con proposal head alcanza 433-577 tok/s en las mismas ejecuciones (una peticion, greedy, 512 tokens, KV INT8, RTX 5090, tres prompts cortos).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas (el autor menciona pruebas con problemas de palabras y cuadraticas).
- Generacion de codigo (Python en las pruebas del autor).
- Capacidades multimodales de imagen a texto mediante el tower de vision incluido.
- Decodificacion especulativa con dos drafters intercambiables (MTP y DFlash2) y proposal head.
- Soporte de peticiones concurrentes con drafting: el motor soporta drafting para entre tres y siete peticiones a la vez (commit `93934e15b`) y hasta ocho peticiones (commit `ae03f1ba0`).
- Cache de expertos en VRAM con aprendizaje progresivo (el autor reporta una primera ejecucion a 224 tok/s que "reaprende" la cache).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Servicio de inferencia multimodal en una unica RTX 5090: el modelo puede atender peticiones image-text-to-text en hardware de consumo gracias al esquema de offload de expertos, sin necesidad de GPUs de centro de datos.
- Asistente conversacional con contexto multimodal: integrable en aplicaciones de chat que reciben imagenes y texto, siempre que el despliegue acepte la latencia de servir expertos desde RAM.
- Generacion de codigo asistida en estacion de trabajo local: las pruebas del autor incluyen generacion de Python a 286-577 tok/s segun el drafter, adecuado para autocompletado o generacion de fragmentos en un entorno de desarrollo individual.
- Procesamiento por lotes de varias peticiones simultaneas: el motor soporta drafting para hasta ocho peticiones concurrentes, util para evaluaciones o pipelines internos de moderado volumen.
- Investigacion sobre decodificacion especulativa y offload de expertos: el artefacto y el motor Infernix permiten experimentar con MTP frente a DFlash2, placement de expertos y caches en VRAM.
- Evaluacion comparativa de cuantizaciones: al coexistir con artefactos NVFP4 del mismo autor, sirve para medir el compromiso entre fidelidad bit-exact FP8 con offload y velocidad con expertos en VRAM.
- Pruebas de razonamiento y matematicas en local: los prompts de referencia del autor (problemas de palabras, cuadraticas) muestran un uso viable como banco de pruebas de razonamiento en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones de velocidad de decodificacion en RTX 5090 (una peticion, greedy, 512 tokens, KV INT8, tres prompts cortos, dos ejecuciones cada uno):

| Configuracion | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| `--spec mtp --draft-tokens auto` (drafter MTP nuevo) | 3,38-4,55 | 286-351 tok/s (primera ejecucion: 224 tok/s) |
| DFlash2 + proposal head (`--spec auto`) | no disponible | 433-577 tok/s |

## Requisitos de hardware

- VRAM: el modelo completo en FP8 ocupa mas de 32 GB; los expertos enrutados (unos 30 GiB) se sirven desde RAM o SSD mediante cache en VRAM. El autor indica que con el placement por defecto del CLI quedan aproximadamente 6.100 expertos en RAM y 8.300 en VRAM.
- GPU recomendada: una RTX 5090 (32 GB, Blackwell) es el objetivo declarado del artefacto.
- No cabe integramente en GPUs consumer de menor VRAM; el offload de expertos a RAM/SSD es obligatorio en ese caso.
- Almacenamiento: el repositorio ocupa 100,8 GB, incluyendo la tabla PLE n-gram de 20,48 GB.
- Motor de despliegue: exclusivamente Infernix (C++/CUDA), desde el commit `f07ff163c` (2026-12-05) o posterior; builds anteriores rechazan el artefacto al arranque. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 286-351 tok/s con MTP y 433-577 tok/s con DFlash2 en las condiciones de prueba del autor; no se reportan metricas de latencia de primer token ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix (este) | 35B totales / 3B activos | no disponible | 286-577 tok/s en RTX 5090 segun drafter | apache-2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | no disponible (el autor lo recomienda por ser mas rapido) | apache-2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-FP8 (oficial de Qwen) | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face |

Los artefactos NVFP4 del mismo autor mantienen todos los expertos en VRAM, a diferencia de este, que conserva los pesos FP8 de Qwen a costa de servir desde RAM los expertos que no caben en la tarjeta.

## Limitaciones y advertencias

- El propio autor declara que el artefacto, la receta de conversion, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficion, probablemente incompleto o no del todo exacto.
- Dependencia estricta de una version concreta del motor Infernix (commit `f07ff163c` o posterior); builds antiguos rechazan el artefacto. Las rutas rapidas de prompt y `--a8-activations` requieren commits posteriores.
- Rendimiento dependiente del aprendizaje de la cache de expertos: la primera ejecucion tras un cambio puede ser notablemente mas lenta (224 tok/s frente a 286-351 tok/s).
- El artefacto no es compatible con los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI); solo funciona con Infernix.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar cobertura multilingue.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K), solo mediciones de velocidad; el riesgo de alucinacion y los sesgos del modelo base no estan evaluados en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el autor recomienda los artefactos NVFP4 para produccion por su mayor velocidad y porque sus expertos caben en VRAM.
- Si se descargo el artefacto antes del 2026-12-07, debe descargarse de nuevo para obtener el drafter MTP actualizado (`artifact_id` 5acdac87027a475f833e65df64723959).
- El repositorio incluye una carpeta `ablation/refusal-cut-v1-qwen4-35b-a3b/` cuyo contenido no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Commit de soporte FP8: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Commit de ruta rapida de prompt y `--a8-activations`: https://github.com/Wallawalla47/Infernix/commit/82581da76
- Commit de drafting concurrente y head filtrada: https://github.com/Wallawalla47/Infernix/commit/93934e15b
- Commit de drafting para ocho peticiones: https://github.com/Wallawalla47/Infernix/commit/ae03f1ba0
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Alternativa NVFP4 recomendada: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Alternativa NVFP4: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Alternativa NVFP4 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Alternativa NVFP4 Dense8 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
