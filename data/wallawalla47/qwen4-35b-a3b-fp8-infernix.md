# wallawalla47/Qwen4-35B-A3B-FP8-Infernix

## Resumen

Qwen4-35B-A3B-FP8-Infernix es un empaquetado del checkpoint oficial FP8 de Qwen4-35B-A3B (Qwen) para el motor de inferencia Infernix, un runtime en C++/CUDA desarrollado por Wallawalla47. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad multimodal imagen-texto, publicado por Qwen bajo licencia Apache 2.0. Este artefacto no modifica los pesos del modelo principal: la conversion es bit-exact y solo recuantiza los drafters de decodificacion especulativa.

La relevancia del artefacto es de infraestructura: permite ejecutar un modelo MoE de 35B con 30 GiB de expertos en FP8 en una unica GPU de consumo, la RTX 5090 de 32 GB, mediante una cache de expertos en VRAM respaldada por RAM o SSD. Incluye ademas el drafter MTP de Qwen (actualizado el 2026-12-07), el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. El repositorio ocupa 100,8 GB en total, incluyendo la tabla n-gram de PLE como volumen separado.

El autor advierte explicitamente que se trata de trabajo de aficionado asistido por IA y que puede no estar completo ni ser del todo preciso. El artefacto requiere una version concreta del motor Infernix (commit `f07ff163c` o posterior); versiones anteriores lo rechazan al arrancar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), con MTP y PLE (per-layer embeddings con tabla n-gram) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en expertos enrutados (30 GiB), proyecciones 8-bit `q8_g32_fp16`, expertos enrutados 4-bit `q4_g64_fp16` en el drafter MTP, cabezas en 2 bits, NVFP4 disponible en artefactos alternativos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` propietario (dos ficheros: 32 GB + 8,11 GB), tabla `.ngram` de 20,48 GB, `config.json` auxiliar |
| Tamano del repositorio | 100,8 GB |
| Motor de inferencia | Infernix (C++/CUDA), commit `f07ff163c` o posterior |
| Hardware objetivo | RTX 5090 (32 GB, arquitectura Blackwell) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con torre de vision para entrada imagen-texto. Incorpora embeddings por capa (PLE) que leen una tabla n-gram de 160.003.584 filas, almacenada aparte en el artefacto como volumen `.ngram` de 20,48 GB en formato FP8 con escala BF16. El checkpoint incluye cabezas de prediccion multi-token (MTP) republicadas por Qwen el 2026-12-07 para acelerar la generacion.

El empaquetado para Infernix mantiene bit-exactos todos los pesos del modelo principal y de la torre de vision; solo los drafters, que no alteran la salida de una peticion individual, se recuantizan. El motor implementa decodificacion especulativa con dos rutas: MTP (`--spec mtp`) y DFlash2 de RadixArk con cabeza de propuesta (`--lm-head-draft`), seleccionables con `--spec auto`. Tambien soporta offload de expertos a RAM/SSD con cache en VRAM, activaciones A8 (`--a8-activations`) y la ruta rapida de prompt `expert-fp8-pair`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas (el autor cita pruebas con problemas verbales de matemáticas y ecuaciones cuadraticas).
- Generacion de codigo (Python mencionado en las pruebas del autor).
- Vision: pipeline `image-text-to-text`, con torre de vision incluida en el artefacto.
- Decodificacion especulativa con MTP de Qwen y DFlash2 de RadixArk.
- Soporte de multiples peticiones concurrentes en el motor: drafting para hasta ocho peticiones a la vez segun los commits del motor.
- Sidecar opcional de "refusal-cut" (recorte de rechazos) y adaptador de bucle (Looped Qwen4-35B-A3B) de Jason Titus bajo licencia MIT.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una sola GPU de consumo: el artefacto esta disenado para ejecutarse en una RTX 5090 de 32 GB manteniendo los 30 GiB de expertos FP8 en RAM tras una cache en VRAM, lo que permite desplegar un modelo de esta escala en una estacion de trabajo sin servidores multi-GPU.
- Servicio conversacional con vision: al usar el pipeline `image-text-to-text` con torre de vision incluida, sirve para asistentes que reciben imagenes y texto en el mismo turno, por ejemplo soporte tecnico con capturas de pantalla.
- Generacion de codigo asistida en local: el autor valida el artefacto con prompts de codigo Python; encaja en entornos de desarrollo con requisitos de privacidad donde no se quiere enviar codigo a APIs externas.
- Prototipado e investigacion de decodificacion especulativa: al incluir dos drafters (MTP y DFlash2) y una cabeza de propuesta, permite comparar estrategias de aceleracion sobre el mismo checkpoint con `--spec mtp`, `--spec auto` o `--lm-head-draft`.
- Evaluacion de cuantizaciones FP8 frente a NVFP4: el autor publica artefactos alternativos NVFP4 con todos los expertos en VRAM, de modo que este artefacto sirve para comparar fidelidad de pesos (bit-exact frente a recuantizado) contra velocidad.
- Despliegue con concurrencia moderada: el motor soporta drafting para varias peticiones simultaneas (hasta ocho segun los commits citados), adecuado para un equipo pequeno que comparte una unica estacion con GPU.
- Experimentacion con adaptadores: el adaptador de bucle y el sidecar de recorte de rechazos permiten probar modificaciones de comportamiento sin tocar los pesos principales.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son mediciones del autor sobre este artefacto (2026-12-08, ventana de release windows-2026.12.07, una peticion, greedy, 512 tokens, KV en INT8, RTX 5090, tres prompts cortos ejecutados dos veces cada uno, colocacion por defecto de expertos: unos 6.100 en RAM y 8.300 en VRAM).

| Configuracion | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| `--spec mtp --draft-tokens auto` (drafter MTP nuevo) | 3,38 - 4,55 | 286 - 351 tok/s |
| Primera ejecucion con MTP (reaprendizaje de cache de expertos) | no disponible | 224 tok/s |
| DFlash2 con cabeza de propuesta | no disponible | 433 - 577 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB en la GPU objetivo (RTX 5090). Los 30 GiB de expertos FP8 no caben enteros en la tarjeta junto al resto del modelo, por lo que se sirven desde RAM o SSD tras una cache de expertos en VRAM.
- RAM: no se especifica una cifra exacta; el diseno implica mantener en memoria del sistema los expertos no residentes en VRAM (por defecto, unos 6.100 expertos en RAM y 8.300 en VRAM).
- Almacenamiento: repositorio de 100,8 GB; el autor recomienda descargarlo en un directorio NVMe.
- GPU recomendadas: RTX 5090 (Blackwell) como objetivo declarado. Otras GPU no se mencionan en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA) desde el commit `f07ff163c` o posterior. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.infernix`.
- Latencia y throughput: 286-351 tok/s con MTP y 433-577 tok/s con DFlash2 en las condiciones de prueba descritas; el autor senala que la primera ejecucion con MTP fue mas lenta (224 tok/s) por reaprendizaje de la cache de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Infernix (este) | 35B totales / ~3B activos | FP8 bit-exact, expertos en RAM | no disponible | 286-577 tok/s (RTX 5090) | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix | 35B totales / ~3B activos | NVFP4 (RadixArk), expertos en VRAM | no disponible | no disponible | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / ~3B activos | NVFP4 (RadixArk), expertos en VRAM | no disponible | no disponible | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-FP8 (oficial) | 35B totales / ~3B activos | FP8 oficial | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los dos artefactos NVFP4 son alternativas del mismo autor que mantienen todos los expertos en VRAM a costa de recuantizar los pesos; este artefacto conserva los pesos FP8 originales de Qwen a cambio de servir desde RAM los expertos que no caben en la tarjeta.

## Limitaciones y advertencias

- Artefacto de aficionado: el propio autor declara que el artefacto, la receta de conversion, el motor y buena parte de la model card se hicieron con IA y que es probable que no este completo ni sea del todo preciso.
- Dependencia estricta de version del motor: requiere Infernix desde el commit `f07ff163c`; builds anteriores rechazan el artefacto. Funciones como `expert-fp8-pair`, `--a8-activations`, el drafting concurrente y la cabeza filtrada dependen de commits concretos.
- Rendimiento condicionado por la cache de expertos: la primera ejecucion tras arrancar es notablemente mas lenta (224 tok/s frente a 286-351 tok/s) porque la cache de expertos debe reaprenderse; el rendimiento depende del patron de acceso a expertos de cada prompt.
- Formato propietario: los pesos `.infernix` no son compatibles con ecosistemas estandar (safetensors, GGUF); no se pueden usar con vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram de PLE no esta incluida en el artefacto principal: debe proporcionarse como volumen separado con `--ngram-volume`.
- Idiomas soportados y contexto maximo no documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion para el modelo base ni para este empaquetado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; el sidecar de recorte de rechazos y el adaptador de bucle son componentes opcionales con sus propias condiciones (el adaptador es MIT).
- El artefacto se actualizo el 2026-12-07 con un nuevo drafter MTP; descargas anteriores deben repetirse para obtenerlo (nuevo `artifact_id` `5acdac87027a475f833e65df64723959`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto NVFP4 alternativo: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Artefacto NVFP4 Dense8 alternativo: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Commit del motor con soporte FP8 Qwen4-35B-A3B: https://github.com/Wallawalla47/Infernix/commit/f07ff163c
- Commit con ruta `expert-fp8-pair` y `--a8-activations`: https://github.com/Wallawalla47/Infernix/commit/82581da76
- Commit con drafting concurrente y cabeza filtrada: https://github.com/Wallawalla47/Infernix/commit/93934e15b
- Commit con drafting para ocho peticiones: https://github.com/Wallawalla47/Infernix/commit/ae03f1ba0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
