# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix es un artefacto de cuantización empaquetado para el motor de inferencia Infernix, derivado de la conversión NVFP4-QAD de NVIDIA sobre el modelo Qwen3.8-Flash-Next. Lo publica el usuario wallawalla47 (Wallawalla47 en GitHub) como trabajo de aficionado, y su objetivo es hacer correr un modelo MoE multimodal de gran tamano en una unica GPU de consumo RTX 5090 con 32 GB de VRAM. El modelo base es la destilacion con conciencia de cuantizacion (QAD) que NVIDIA preparo en 100 actualizaciones de optimizador a partir de un profesor BF16 congelado, con expertos compartidos y proyecciones en NVFP4 y MXFP8.

La arquitectura es un transformer MoE multimodal con 48 capas, 512 expertos enrutados por capa (top 10) y un experto compartido NVFP4 por capa, ademas de un drafter MTP y una torre de vision. La variante Dense8 mantiene bit a bit los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8 de NVIDIA, y comprime a 8 bits las clases que el checkpoint guarda en BF16 (mezcladores de hiperconexion, proyecciones PLE, mezclador final y `lm_head`). El repo ocupa 76,8 GB y se distribuye en tres ficheros `.infernix`.

Es relevante porque demuestra una ruta practica para servir un MoE de este tamano en hardware de consumo mediante offload selectivo de expertos a RAM del host y lectura de la tabla PLE n-gram desde NVMe, con velocidades de decodificacion en torno a 254-269 tok/s segun las mediciones del autor. La contrapartida es que depende de un motor concreto, de un volumen n-gram externo de 52 GB y de una version minima del runtime, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 48 capas, 512 expertos enrutados por capa (top 10), experto compartido NVFP4 por capa, drafter MTP y torre de vision |
| Parametros totales | no disponible (24.576 expertos enrutados, 63,3 GiB en NVFP4) |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atencion e indexer), 8 bits (mezcladores de hiperconexion, proyecciones PLE, mezclador final y `lm_head`), FP8 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (con aviso de Qwen Community License 1.0 en el repo) |
| Formato de pesos | `.infernix` (tres particiones, 76,8 GB en total) |

## Arquitectura y entrenamiento

El checkpoint base procede de NVIDIA: una destilacion con conciencia de cuantizacion (QAD) de 100 actualizaciones de optimizador desde un profesor BF16 congelado, que cuantiza mas componentes que la release NVFP4 original. En concreto, los expertos compartidos pasan de BF16 a NVFP4 entrenado por QAD, y las proyecciones GDN, de atencion y del indexer pasan de BF16 a MXFP8 (el indexer queda congelado). La tabla n-gram PLE, el drafter MTP, la vision, los routers y el `lm_head` se mantienen congelados desde la release NVFP4. NVIDIA valido el checkpoint en GB300 con vLLM y MTP desactivado, y no reporta una ganancia de precision estadisticamente estable frente a la misma receta sin QAD.

La conversion de Infernix preserva bit a bit los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8, y guarda en 8 bits las clases que el checkpoint mantiene en BF16. El motor ejecuta el experto compartido NVFP4 como un registro de experto mas por capa, residente en VRAM, como ultima tarea de la llamada a los expertos enrutados, reutilizando la aritmetica de 4 bits y las escalas de activacion de estos. Los 24.576 expertos enrutados (63,3 GiB) se reparten entre una cache en VRAM, que retiene los calientes, y RAM del host fijada (pinned), que retiene el resto; la CPU calcula parte de los fallos de cada capa. La tabla PLE n-gram de 52 GB se lee desde una unidad NVMe. El borrador MTP solo afecta a la velocidad, ya que el modelo completo verifica cada borrador.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline `image-text-to-text`).
- Procesamiento multimodal de imagen y texto, con torre de vision integrada.
- Razonamiento de multiples pasos mediante el drafter MTP, que acelera la decodificacion sin cambiar la verificacion del modelo completo.
- Soporte de decodificacion especulativa con verificacion completa por parte del modelo principal.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling y function calling: no documentados en la informacion disponible.
- Uso como agente: no documentado en la informacion disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE multimodal en una RTX 5090: el artefacto esta disenado para correr en 32 GB de VRAM con offload de expertos a RAM del host, lo que permite experimentar con un modelo de escala grande en una sola GPU de consumo.
- Prototipado de asistentes de vision y lenguaje: al ser un pipeline `image-text-to-text`, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales y dialogos que combinan imagen y texto.
- Investigacion sobre cuantizacion NVFP4 y MXFP8: el repo incluye un informe de conversion (`conversion.json`) con fuentes, metodos y formatos por objeto, util para estudiar el efecto de la QAD y de la compresion a 8 bits de las clases BF16.
- Evaluacion de decodificacion especulativa: el drafter MTP y la verificacion completa permiten medir el impacto del borrado en throughput y latencia sobre hardware Blackwell.
- Benchmarking de motores de inferencia: la comparacion entre esta variante Dense8 y la alternativa bit-exacta (perplejidad 3,4385 frente a 3,4422; 254,0 y 269,4 tok/s frente a 249,4 y 250,8 tok/s) sirve para analizar el equilibrio entre fidelidad de pesos y velocidad.
- Experimentacion con adaptadores de bucle: el repo incluye `loop-adapter/`, el adaptador de bucle de Qwen3.8-Flash-Next (Jason Titus, tras alesha-pro; licencia MIT), para probar tecnicas de looping sobre el modelo.
- Servicio de inferencia con almacenamiento NVMe: la lectura de la tabla PLE n-gram desde disco permite plantear despliegues donde el almacenamiento rapido sustituye a VRAM adicional.

## Benchmarks y rendimiento

| Metrica | Dense8 (este artefacto) | Alternativa bit-exacta |
|---|---|---|
| Perplejidad | 3,4385 | 3,4422 |
| Decodificacion, ejecucion 1 (tok/s) | 254,0 | 249,4 |
| Decodificacion, ejecucion 2 (tok/s) | 269,4 | 250,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. NVIDIA no reporta una ganancia de precision estadisticamente estable de la QAD frente a la misma receta sin QAD, y no evaluo MTP sobre estos pesos.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090; los 24.576 expertos enrutados (63,3 GiB) se reparten entre cache en VRAM y RAM del host fijada.
- GPU recomendadas: RTX 5090 (Blackwell) como objetivo declarado; NVIDIA valido el checkpoint base en GB300 con vLLM.
- Cabe en GPU de consumo: si, en RTX 5090; no se documenta su funcionamiento en GPUs de menor VRAM.
- Almacenamiento: unidad NVMe para el volumen PLE n-gram de 52 GB (FP8), descargado aparte y pasado con `--ngram-volume`.
- Motor: Infernix compilado desde GitHub `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`; builds anteriores fallan al cargar con el error "missing logical parameter text/layers/0/moe/shared/gate".
- RAM del host: no se especifica la cantidad exacta; debe alojar la parte no cacheada de los 63,3 GiB de expertos enrutados.
- Latencia y throughput: 254,0 y 269,4 tok/s en dos ejecuciones de decodificacion segun el autor.
- Opciones de despliegue: Infernix (C++/CUDA); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix (este) | no disponible (MoE 512 expertos/capa, top 10) | no disponible | NVFP4, MXFP8, 8 bits | nvidia-open-model-license | Hugging Face, formato `.infernix` |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix | no disponible (mismo modelo base) | no disponible | NVFP4, MXFP8, BF16 bit-exacto | nvidia-open-model-license | Hugging Face, formato `.infernix` |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD | no disponible | no disponible | NVFP4, MXFP8 | nvidia-open-model-license | Hugging Face, pesos originales |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | NVFP4 | nvidia-open-model-license | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de parametros, contexto ni rendimiento de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El autor advierte que el artefacto, la receta de conversion, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5), y que es trabajo de aficionado probablemente incompleto o inexacto.
- Requiere un volumen PLE n-gram externo de 52 GB que no esta en el repositorio; sin el, el modelo no funciona correctamente.
- Dependencia estricta de una version concreta de Infernix; builds anteriores rechazan la carga.
- Licencia NVIDIA Open Model License, con aviso de Qwen Community License 1.0 en el repo; conviene revisar las condiciones para uso comercial antes de producción.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo con garantias.
- El rendimiento medido (254-269 tok/s) corresponde a una RTX 5090 con el modelo repartido entre VRAM, RAM del host y NVMe; en otros entornos las cifras no son extrapolables.
- NVIDIA no reporta ganancia de precision estadisticamente estable de la QAD frente a la misma receta sin QAD, y no evaluo MTP sobre estos pesos.
- El pipeline declarado es `image-text-to-text`, pero no se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Alternativa bit-exacta: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Volumen n-gram FP8 de 52 GB: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Informe de conversion: `Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix-00001-of-00003.infernix.conversion.json` (en el repo)
- Adaptador de bucle: `loop-adapter/` (en el repo; Jason Titus, tras alesha-pro; MIT)
