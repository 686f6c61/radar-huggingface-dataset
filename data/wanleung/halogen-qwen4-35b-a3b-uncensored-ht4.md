# wanleung/halogen-qwen4-35b-a3b-uncensored-ht4

## Resumen

`wanleung/halogen-qwen4-35b-a3b-uncensored-ht4` es una cuantizacion comunitaria en formato `.hgn` (4 bits por peso) del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante "abliterated" (sin las capas de rechazo) del Qwen4-35B-A3B de arquitectura MoE. La build la publica el usuario `wanleung` usando la herramienta `halogen quant` del motor de inferencia halogen, disenado especificamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395).

El checkpoint ocupa 18,4 GB en disco y se acompana de una tabla n-gram ("Engram") de 20,5 GB que se lee desde disco, un drafter de 510 MB para decodificacion especulativa y una torre de vision opcional de 893 MB. El modelo soporta un contexto nativo de 1.048.576 tokens (sin YaRN), aunque el servidor lo arranca por defecto a 262.144 y el autor lo ha probado a 524.288.

Es relevante porque demuestra que un MoE de 35B con 3B activos puede servirse a velocidad de lectura de memoria en un APU de 128 GB, con 116-159 tok/s de decode y 3.710 tok/s de prefill, superando ampliamente a llama.cpp Vulkan sobre el mismo hardware. Es una build no oficial: no cuenta con el respaldo de peonist-ai ni de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; motor halogen para AMD gfx1151 |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 por defecto en halogen; probado a 524.288 |
| Tipos de cuantizacion | 4 bits por peso (formato halogen HT, `.hgn`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (halogen HT); solo carga en halogen, no en transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es `Qwen4-35B-A3B-Uncensored`, una variante abliterated de Qwen4-35B-A3B. La arquitectura es MoE con 35B parametros totales y 3B activos por token. El proceso de "uncensoring" (abliteration) elimina las direcciones de rechazo del modelo original; segun la model card upstream, el MMLU no se degrada con la edicion (70,0% a 71,3%).

La innovacion tecnica de esta build es el formato `.hgn` de halogen, que combina: (1) pesos cuantizados a 4 bits (18,4 GB), (2) una tabla n-gram "Engram" de 20,5 GB leida desde disco mediante page cache para acelerar la decodificacion, (3) un drafter de 510 MB para decodificacion especulativa (halogen 0.22.4+) y (4) una torre de vision opcional de 893 MB. El checkpoint incluye un `card.json` con verificaciones estaticas, pero el paso KL de `halogen verify --measure` fallo y no se ha medido la divergencia KL frente al modelo stock.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat incluida en `tokenizer/`.
- Razonamiento y codigo: el autor reporta 159 tok/s en generacion de codigo de 512 tokens.
- Modo "thinking" desactivable (los benchmarks de velocidad se midieron con thinking off).
- Vision: torre de vision opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB) activable con `HALOGEN_VISION_TOWER=1`.
- Contexto largo: hasta 1.048.576 tokens nativos; el autor lo ha probado a 524.288.
- Decodificacion especulativa mediante drafter dedicado.
- API compatible con OpenAI en el puerto 8731 del servidor halogen.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD Strix Halo: el modelo genera codigo a 159 tok/s con prefill de 3.710 tok/s, lo que permite ciclos de edicion interactivos sin depender de la nube y sin coste por token.
- Analisis de documentos largos (hasta 512k tokens): contratos, expedientes o codebases completos caben en una sola peticion; el KV pool de 524.288 posiciones ocupa unos 12,6 GiB, asequible en un APU de 128 GB.
- Procesamiento de imagenes con la torre de vision: activando `HALOGEN_VISION_TOWER=1`, el modelo puede describir o extraer informacion de capturas, diagramas o documentos escaneados.
- Generacion de contenido sin filtros editoriales: al ser una variante abliterated, es adecuada para investigacion sobre seguridad, red teaming o generacion de ficcion sin restricciones de rechazo.
- Inferencia privada en local: al ejecutarse en un unico equipo con API OpenAI-compatible, los datos no salen del host, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de agentes y pipelines: la API OpenAI-compatible en el puerto 8731 permite conectar clientes existentes (LangChain, LiteLLM, etc.) sin adaptadores.
- Evaluacion comparativa de motores de inferencia: el repo incluye scripts y datos crudos en GitHub para reproducir las mediciones frente a llama.cpp Vulkan.

## Benchmarks y rendimiento

Velocidad medida en un Ryzen AI Max+ 395 (128 GB), halogen 0.22.4, una peticion a la vez, greedy, thinking off, mediana de 3 ejecuciones, sin reutilizacion de prompt cache:

| Motor / fichero | Respuesta corta (tok/s) | Codigo 512 tokens (tok/s) | Prefill 9,3k tokens (tok/s) |
|---|---|---|---|
| halogen, este repo | 116 | 159 | 3.710 (2,5 s) |
| halogen, stock ht4 | 116 | 164 | 3.728 |
| llama.cpp Vulkan, GGUF Q4_K_M + MTP | 60 | 68 | 1.059 |
| llama.cpp Vulkan, GGUF Q8_0 + MTP | 48 | 57 | 1.072 |
| llama.cpp Vulkan, GGUF Q4_K_M | 53 | 53 | 1.133 |
| llama.cpp Vulkan, GGUF Q8_0 | 42 | 42 | 1.139 |

Calidad (`halogen verify --measure` frente al stock `peonist-ai/halogen-qwen4-35b-a3b-ht4`, misma GPU):

| Metrica | Stock ht4 | Este repo |
|---|---|---|
| halogen quiz, seed 1 | 77 / 120 | 80 / 120 |
| halogen quiz, seed 2 | 83 / 120 | 80 / 120 |
| Quiz total | 160 / 240 | 160 / 240 |
| Decode (bloques A/B intercalados) | 102,3 tok/s | 100,8 tok/s (-1,45%, IC 95% -1,8 a -1,1%) |
| Prefill | 1.428 tok/s | 1.428 tok/s (sin diferencia) |

El quiz no muestra diferencia (delta 0,0, IC 95% ±5,4 puntos), pero halogen marca la medida como "underpowered": 240 respuestas no descartan una perdida de 5 puntos. La divergencia KL no se midio. Benchmarks academicos (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible para esta build; la model card upstream cita MMLU 70,0% -> 71,3% tras la edicion de uncensoring.

## Requisitos de hardware

- VRAM / memoria: 18,4 GB para el checkpoint `.hgn`, 20,5 GB para la tabla Engram (leida desde disco, no residente), 510 MB para el drafter, 893 MB para la torre de vision. El KV pool cuesta unos 24 KiB por posicion: 262k posiciones = ~6,3 GiB (default 2x CTX = 1.048.576 posiciones = ~25 GiB); 524.288 posiciones = ~12,6 GiB.
- GPU: disenado para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB). No hay soporte para NVIDIA ni para otras GPU.
- Consumer GPU: no cabe en GPU consumer con menos de 40 GB de memoria unificada; el objetivo es un APU con 128 GB. No es compatible con RTX 4090 (24 GB) ni similares.
- Despliegue: exclusivamente halogen (`ghcr.io/peonist-ai/halogen-flash-server:0.22.4` via Docker o Podman). No carga en transformers, vLLM ni llama.cpp. Para otros motores, usar los pesos BF16 o los GGUF del modelo base.
- Latencia y throughput: 116 tok/s en respuesta corta, 159 tok/s en codigo, 3.710 tok/s de prefill con prompt de 9,3k tokens. Prompts muy largos tardan minutos en prefill. La calidad y velocidad por encima de 262k no se han medido.
- Requisitos del host: driver de GPU configurado, acceso a `/dev/kfd` y `/dev/dri`, `--ipc=host`, `--ulimit memlock=-1:-1`. Con Podman rootless, `--group-add keep-groups` solo funciona con runtime `crun`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (halogen-qwen4-35b-a3b-uncensored-ht4) | 35B / 3B | 1.048.576 nativo (262k default, 512k probado) | Apache 2.0 | `.hgn` (halogen) | HF, 0 descargas, 5 likes |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 (stock) | 35B / 3B | 1.048.576 nativo | Apache 2.0 | `.hgn` (halogen) | HF, build oficial de halogen |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B / 3B | 1.048.576 nativo | Apache 2.0 | safetensors BF16 | HF, modelo base |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B | 1.048.576 nativo | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | HF, para llama.cpp |

Frente al stock ht4, la diferencia es el uncensoring (quiza con una perdida de decode del 1,45%) y la tabla Engram de 20,5 GB. Frente a los GGUF, halogen ofrece 2-3x mas throughput en el mismo hardware Strix Halo, pero queda restringido a ese motor y esa GPU.

## Limitaciones y advertencias

- Build no oficial: no esta publicada ni respaldada por peonist-ai (halogen) ni por OpenUncensored.
- Solo carga en halogen: los pesos `.hgn` no funcionan en transformers, vLLM ni llama.cpp.
- Solo AMD Strix Halo (gfx1151): no hay soporte para NVIDIA ni para otras GPU AMD.
- Riesgo de alucinacion: no cuantificado; la divergencia KL frente al stock no se ha medido.
- Verificacion incompleta: el paso KL de `halogen verify --measure` fallo; solo hay verificaciones estaticas en `card.json`.
- Calidad a contexto largo: no medida por encima de 262k; el quiz de 240 respuestas esta marcado como "underpowered" y no descarta una perdida de 5 puntos.
- Rendimiento a contexto largo: un prompt de 512k puede consumir todo el KV pool y bloquear otras peticiones; el prefill de prompts muy largos tarda minutos y requiere RAM libre para la tabla Engram.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante abliterated elimina los rechazos de seguridad; el responsable del despliegue debe anadir sus propias salvaguardas.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Sesgos conocidos: no disponibles; al ser una variante abliterated, es esperable que reproduzca contenido que el modelo original rechazaria.
- El repo tiene 0 descargas y 5 likes; es una build muy reciente (creada el 2026-12-09) sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wanleung/halogen-qwen4-35b-a3b-uncensored-ht4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pesos BF16 del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Build stock de halogen: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Scripts y datos de velocidad: https://github.com/wanleung/halogen-qwen4-35b-a3b-uncensored
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
