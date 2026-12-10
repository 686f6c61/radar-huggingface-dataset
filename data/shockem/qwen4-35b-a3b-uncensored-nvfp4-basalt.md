# Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint BF16 sin censura `kitaniai/Qwen4-35B-A3B-Uncensored`, derivado a su vez del modelo base `Qwen/Qwen4-35B-A3B`. Lo publica Shockem, autor de la conversion y cuantizacion, no el desarrollador original del modelo. El pack esta pensado para servirse con el motor Basalt, que integra decodificacion especulativa mediante el drafter DFlash 2 y el MTP oficial.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token, lo que lo situa en la categoria de modelos grandes con coste de inferencia contenido. La particularidad de esta version es doble: por un lado, el checkpoint base ha sido modificado con Heretic 2.1.0, que aplica una ablacion ortogonal que preserva la magnitud sobre 34 tensores de proyeccion para eliminar el comportamiento de rechazo; por otro, los pesos se han cuantizado a NVFP4 en los expertos enrutados y a int8 en las proyecciones densas, con embeddings y cabeza de salida en Q8_0.

Es relevante ahora porque demuestra un pipeline de cuantizacion agresiva (FP4 en expertos, int8 en densas, FP8 en hiperconexiones) sobre un MoE de 35B con vision y drafters especulativos integrados en un unico fichero de 41,8 GiB, lo que reduce drasticamente los requisitos de VRAM frente al BF16 original. El repositorio acumula 423.244 descargas, lo que indica adopcion practica pese a su naturaleza experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hiperconexiones y proyecciones GDN; incluye proyector de vision |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas int8 (escala FP32 por fila, amax/127); tabla n-gram Q8_0; hiperconexiones FP8 (E4M3 con escala BF16 por fila); drafter DFlash 2 en BF16; expertos MTP en Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (formato Basalt version 2), no safetensors ni GGUF |
| Tamano del fichero | 41.798 GiB (44.880.788.958 bytes) |
| Tamano del repositorio | 230,3 GB |
| Modelo base | kitaniai/Qwen4-35B-A3B-Uncensored (revision base c06f0c1) |
| Motor requerido | Basalt 0.7.1 (engine 02b525dd1) |
| Drafter especulativo | DFlash 2 (5 capas, block size 8, lee capas 19, 23, 27, 31 y 35) y MTP oficial |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con proyecciones densas de atencion, proyecciones GDN (probablemente un mecanismo de atencion lineal o gated) y expertos compartidos, ademas de un proyector de vision (`model.visual.*`) que conserva la capacidad multimodal del modelo base. El checkpoint incorpora hiperconexiones con matrices de bajada y subida, y una tabla n-gram (`per_layer_token_embd.weight`) de 160.003.584 filas de 128 dimensiones procedente de los shards BF16 `ngram_embedding`, lo que sugiere un mecanismo de memoria o recuperacion n-grama integrado en el modelo.

El checkpoint sin censura se genero aplicando Heretic 2.1.0, una tecnica de ablacion ortogonal que preserva la magnitud, sobre 34 tensores de proyeccion, manteniendo el layout upstream. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el empaquetado: cuantizacion NVFP4 de expertos enrutados mediante `convert.py` con la regla de Model Optimizer, int8 como unica copia de las proyecciones densas, y la integracion de dos drafters especulativos (DFlash 2 y MTP) en el mismo fichero, con seleccion automatica segun el numero de GPUs.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: el pack incluye el proyector visual (`vision/mmproj` y `vision/text_vocab`) del checkpoint original.
- Comportamiento sin censura: la ablacion sobre 34 tensores de proyeccion reduce los rechazos del modelo, segun la model card.
- Decodificacion especulativa integrada: DFlash 2 como drafter por defecto en una GPU y MTP en configuraciones multi-GPU.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU con decodificacion especulativa: el pack esta disenado para servirse con `basalt serve` en una GPU, usando DFlash 2 como drafter por defecto, lo que reduce la latencia de decodificacion frente a un modelo denso de tamano equivalente.
- Investigacion sobre alineacion y censura: el checkpoint sin censura permite estudiar el efecto de la ablacion ortogonal de Heretic 2.1.0 sobre el comportamiento de rechazo, comparando con el modelo base sin modificar.
- Evaluacion de cuantizacion extrema en MoE: la combinacion NVFP4 en expertos, int8 en densas y FP8 en hiperconexiones sirve como caso de estudio para medir la degradacion de calidad frente al BF16 en tareas de generacion y razonamiento.
- Servicio multimodal en produccion: al conservar el proyector de vision, el modelo puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque no se han publicado benchmarks que cuantifiquen su rendimiento.
- Experimentacion con drafters especulativos: el fichero incluye tanto DFlash 2 como MTP, lo que permite comparar ambas estrategias de decodificacion especulativa en el mismo modelo y hardware.
- Prototipado de asistentes conversacionales de dominio abierto: el tamano de 41,8 GiB y la cuantizacion FP4/int8 permiten desplegar el modelo en entornos con VRAM limitada frente al BF16 original, util para pruebas de concepto sin infraestructura de gran escala.
- Investigacion sobre memoria n-grama: la tabla n-gram de 160 millones de filas integrada en el fichero permite estudiar mecanismos de recuperacion n-grama en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 41,798 GiB, por lo que se necesita al menos esa cantidad de VRAM para cargarlo completo en una GPU; con overhead del motor, se recomienda un minimo de 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con GPUs de 24 GB o 48 GB (el autor reporta carga correcta con tres GPUs peer y `--spec 2`).
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en una sola unidad; requiere al menos una GPU de 48 GB (RTX 6000 Ada, A6000) o reparto multi-GPU.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt serve`), version 0.7.1 (engine 02b525dd1). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario de ese motor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona que el motor alcanzo el estado READY con tres GPUs peer y `--spec 2`, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | apache-2.0 | Basalt 0.7.1 |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors (BF16) | no disponible | Transformers y afines |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | no disponible | Transformers y afines |
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | apache-2.0 | Basalt 0.7.1 |

La diferencia principal frente a los checkpoints originales es el formato y la cuantizacion: el pack Basalt ocupa 41,8 GiB frente al BF16 completo, y anade drafters especulativos. La version Abliterated del mismo autor aplica una ablacion completa en lugar de la ablacion selectiva de 34 tensores de esta version.

## Limitaciones y advertencias

- El modelo es una modificacion sin censura: la ablacion de 34 tensores de proyeccion puede degradar la coherencia en dominios sensibles y aumentar la probabilidad de generar contenido inapropiado. No se han publicado evaluaciones de seguridad.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la fidelidad factual, y la cuantizacion NVFP4 en expertos puede introducir degradacion adicional frente al BF16.
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto soportada ni sobre los idiomas cubiertos.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el modelo base y el checkpoint intermedio no declaran licencia en la informacion disponible, lo que conviene verificar antes de un uso comercial.
- Dependencia de un motor propietario: el formato `.basalt` solo se carga con Basalt 0.7.1 o superior; no hay soporte para ecosistemas estandar como llama.cpp o vLLM.
- El autor advierte de un fallo en una subida anterior (47.149.995.709 bytes) que no cargaba por duplicacion de nombres de hiperconexion; la version publicada corrige el problema con `--one-copy`, pero conviene validar la carga en el entorno propio.
- La model card indica que este pack no es una abliteracion completa; quien busque ese comportamiento debe usar el pack Abliterated del mismo autor.
- El repositorio ocupa 230,3 GB, muy superior al fichero final, por lo que la descarga selectiva del `.basalt` es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base sin censura: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack Abliterated del mismo autor: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
