# thangalin/KeenLore-Grammar-4-GGUF

## Resumen

KeenLore Grammar 4 es un adaptador LoRA publicado en formato GGUF para el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo desarrolla el autor thangalin con el objetivo concreto de detectar errores gramaticales en narrativa en ingles y devolverlos como un objeto JSON estructurado, indicando el fragmento erroneo, una razon breve y la correccion propuesta. Es, por tanto, una herramienta de correccion y revision de estilo orientada a un flujo de trabajo de proofreading, no un modelo de proposito general.

La relevancia de esta ficha es doble. Por un lado, muestra como un adaptador pequeno (el repositorio ocupa 0,4 GB y el adaptador se exporta en f32) puede modificar el comportamiento de un MoE grande cuantizado sin reentrenar los expertos enrutados. Por otro lado, ilustra una tecnica de destilacion practica: el adaptador aprende a reproducir los hallazgos de un modelo profesor (Qwen3.6-35B-A3B en bf16) en una forma mas compacta, con una perdida en el conjunto de validacion de 0,155.

El modelo esta pensado para ejecutarse en llama.cpp sobre una GPU con 8 GB de memoria, manteniendo los expertos en RAM del sistema mediante la opcion `--cpu-moe`. Su licencia es Apache-2.0 y el unico idioma declarado es el ingles, con variantes de ortografia canadiense, estadounidense y britanica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, capas de prediccion multi-token y tabla de embeddings de n-gramas (modelo base Qwen4-35B-A3B); el adaptador es un LoRA de rango 64 |
| Parametros totales | 108.380.160 (adaptador LoRA); modelo base de 35.000 millones |
| Parametros activos | Aproximadamente 3.000 millones por token en el modelo base (MoE) |
| Longitud de contexto | 16.384 tokens segun el comando de ejemplo (`-c 16384`); no se especifica el maximo del modelo base |
| Tipos de cuantizacion | Base en GGUF `UD-Q4_K_XL` (dos partes); adaptador exportado en f32 GGUF |
| Idiomas soportados | Ingles (ortografia canadiense, estadounidense y britanica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base y adaptador); LoRA convertido con `convert_lora_to_gguf.py` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con proyecciones Gated DeltaNet, un indexador de atencion, hiperconexiones y una tabla de embeddings de n-gramas, ademas de capas de prediccion multi-token que el autor aprovecha para decodificacion especulativa (`--spec-type draft-mtp`). El adaptador LoRA, de rango 64 y alpha 64, solo modifica las proyecciones de atencion, las proyecciones Gated DeltaNet y el experto compartido; los expertos enrutados, el indexador de atencion, las hiperconexiones y la tabla de n-gramas permanecen intactos. Esta decision reduce drasticamente el numero de parametros entrenables y explica el tamano contenido del adaptador.

El entrenamiento es una destilacion desde un profesor: Qwen3.6-35B-A3B en bf16, ejecutado con vLLM en modo greedy y con el razonamiento desactivado, reviso un conjunto de pasajes con el mismo prompt que usara el alumno. Se filtraron las respuestas que no parseaban, las truncadas y los pasajes en los que el profesor no detectaba un error plantado. El profesor reescribio 10.885 razones de mas de 15 palabras para dejarlas en una sola frase de 12 palabras o menos. El conjunto final consta de 12.000 pares de entrenamiento y 200 de validacion; 7.229 pares de entrenamiento contienen hallazgos y 4.992 de los pares de ficcion y PG-19 incluyen un error plantado. La optimizacion uso tasa de aprendizaje 2e-4, calentamiento del 3%, decaimiento lineal, tamano de lote 32 y 2 epocas (750 pasos), con un coste de 107 minutos en una NVIDIA H200. El checkpoint exportado es el paso 562, el de menor perdida en validacion (0,155). Los datos provienen de Qwen3.6-35B-A3B Fiction (9.064 pares), PG-19 (2.312), OpenWebText (488) y C4_200M (136), con ortografia canadiense en torno al 60%, estadounidense al 25% y britanica al 15%.

## Capacidades

- Deteccion de errores gramaticales en textos de ficcion en ingles, devolviendo un objeto JSON con los campos `paragraph`, `text`, `reasoning` y `suggestion`.
- Generacion de correcciones concretas y razones de una sola frase, con un limite practico de 12 palabras por razon.
- Procesamiento de pasajes numerados de hasta 2.400 caracteres, con un maximo de 2.048 tokens nuevos por respuesta.
- Soporte de las tres convenciones ortograficas del ingles: canadiense, estadounidense y britanica.
- Manejo de nombres propios y palabras inventadas mediante una linea adicional en el mensaje de sistema que los enumera.
- Ejecucion con plantilla de chat y razonamiento desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking` a falso.
- Decodificacion especulativa con las capas de prediccion multi-token del modelo base, que acelera la generacion.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso; el modelo esta especializado en una unica tarea.

## Casos de uso

- Revision editorial de narrativa: el modelo recibe parrafos numerados de una novela o relato y devuelve en JSON cada error con su correccion, lo que permite integrar el resultado en un editor o en un sistema de comentarios de revision sin postprocesar texto libre.
- Correccion automatizada en pipelines de publicacion: al devolver JSON estructurado, las sugerencias pueden aplicarse de forma programatica o presentarse a un editor humano para aprobacion, reduciendo el trabajo manual en flujos de maquetacion.
- Control de calidad de traducciones al ingles: dado un texto traducido, el modelo detecta articulos, preposiciones y concordancias incorrectas y propone la forma corregida, util para agencias que trabajan con variantes canadiense, estadounidense o britanica.
- Revision de documentacion tecnica y articulos: aunque entrenado con ficcion, el formato de parrafos numerados y el JSON de salida encajan en la revision de manuales y entradas de blog en ingles antes de publicar.
- Herramienta de escritura asistida en local: con una GPU de 8 GB y llama.cpp, el modelo puede ejecutarse en una estacion de trabajo sin enviar el texto a servicios externos, lo que resulta adecuado para material confidencial o bajo embargo.
- Evaluacion comparativa de correctores: el formato de salida y el conjunto de validacion de 200 pasajes permiten medir de forma reproducible la cobertura y la precision de un corrector frente a otros sistemas, con metricas como hallazgos detectados, identicos y extra.
- Filtrado previo en un sistema de proofreading mayor: el adaptador puede actuar como primera pasada que marca errores evidentes y deja los casos dudosos a un revisor humano o a un modelo mayor, optimizando el coste por documento.

## Benchmarks y rendimiento

La model card incluye una evaluacion de acuerdo con el profesor sobre 200 pasajes de validacion, en los que el profesor realizo 178 hallazgos. La tabla compara el modelo base sin adaptador con KeenLore Grammar 4:

| Modelo | Detectados | Identicos | Extra | Legibles | Tokens generados |
|---|---:|---:|---:|---:|---:|
| Base (sin adaptador) | 90 | 45 | 11 | 200 | 6.957 |
| KeenLore Grammar 4 | 139 | 63 | 29 | 200 | 9.503 |

Los campos significan: detectados (hallazgos del profesor con solapamiento), identicos (mismo texto y misma correccion), extra (hallazgos sin correspondencia en el profesor), legibles (respuestas que parsean correctamente) y tokens generados en los 200 pasajes. No se han publicado resultados en benchmarks publicos estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU son suficientes segun el autor, ya que los expertos del MoE se mantienen en RAM del sistema con `--cpu-moe` y la GPU solo aloja las capas restantes y el adaptador.
- GPU recomendadas: cualquier GPU con 8 GB o mas; el entrenamiento se realizo en una NVIDIA H200, pero la inferencia no requiere hardware de ese nivel.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, como la RTX 3060 de 12 GB, la RTX 4060 Ti de 16 GB o la RTX 4070.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de LoRA, `--cpu-moe`, plantilla Jinja (`--jinja`), decodificacion especulativa (`--spec-type draft-mtp`) y cache de prompt. Se requiere una version igual o posterior al commit `72a780e` (release b12974); las releases anteriores a b12969 no cargan Qwen4.
- Latencia y throughput: no se publican cifras concretas. El uso de decodificacion especulativa con `--spec-draft-n-max 3` y `--spec-draft-ngl 999` sugiere que el autor busca reducir la latencia, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeenLore Grammar 4 | 108 M (adaptador) sobre base de 35.000 M | 16.384 tokens en el ejemplo | Correccion gramatical en ingles con salida JSON | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35.000 M totales, 3.000 M activos | No disponible | Modelo generativo de proposito general | No disponible en la informacion | GGUF en Hugging Face |
| Qwen3.6-35B-A3B (profesor) | 35.000 M totales, aproximadamente 3.000 M activos | No disponible | Modelo generativo de proposito general usado como profesor | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de otros correctores gramaticales especializados con los que contrastar parametros, contexto o rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza su comportamiento en otros idiomas ni en variantes distintas de las tres ortografias cubiertas.
- La tarea esta acotada a la deteccion de errores gramaticales en ficcion; no es un modelo de proposito general y su uso fuera de ese dominio puede degradar la calidad de las respuestas.
- El limite de 2.400 caracteres por pasaje y de 2.048 tokens nuevos por respuesta restringe el tamano de los textos que puede procesar en una sola peticion.
- El razonamiento debe desactivarse por peticion con `chat_template_kwargs`; el parametro `--reasoning-budget 0` por si solo no lo desactiva en Qwen4, lo que puede provocar respuestas no deseadas si se configura mal.
- Las respuestas que no parsean como JSON no producen hallazgos, por lo que un fallo de formato equivale a una revision vacia; conviene validar la salida en produccion.
- En la evaluacion, el modelo genero 29 hallazgos extra sin correspondencia en el profesor, lo que indica una tasa de falsos positivos que debe gestionarse con revision humana.
- El adaptador no modifica los expertos enrutados ni la tabla de n-gramas, de modo que su comportamiento depende fuertemente del modelo base cuantizado `UD-Q4_K_XL`; otras cuantizaciones pueden alterar los resultados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad del modelo para fines concretos.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere una validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangalin/KeenLore-Grammar-4-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp (requerido, commit `72a780e`, release b12974): https://github.com/ggml-org/llama.cpp
- PG-19 (DeepMind): https://github.com/deepmind/pg19
- OpenWebText: https://github.com/jcpeterson/openwebtext
- C4_200M y articulo de Stahlberg y Kumar, BEA 2021: https://arxiv.org/abs/2109.03810
- Articulo de C4 (Raffel et al., 2020): https://arxiv.org/abs/1910.10683
