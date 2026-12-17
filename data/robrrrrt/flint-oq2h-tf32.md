# robrrrrt/flint-oQ2h-tf32

## Resumen

`robrrrrt/flint-oQ2h-tf32` es un checkpoint cuantizado en formato oQh (trellis v2) del modelo base `RecursiveSI/flint`, publicado por el usuario robrrrrt. Se trata de una cuantizacion mixta de precision (oQ) que reduce los pesos a una media efectiva de 2,785 bits por peso, pasando de los 39,785 mil millones de parametros logicos del modelo original a un archivo de 13,9 GB. El objetivo es ejecutar un modelo de gran tamano en hardware con memoria limitada, en particular Macs con Apple silicon mediante el motor oMLX.

El modelo base `RecursiveSI/flint` presenta una arquitectura de mezcla de expertos (MoE), segun se deduce del desglose de almacenamiento que separa "routed experts", "shared experts" y capas de atencion. La cuantizacion se realizo en Linux con CUDA sobre una NVIDIA H200, usando el conversor independiente de oMLX, y no en Apple silicon. El autor marca explicitamente este checkpoint como beta y lo declara superado por `robrrrrt/flint-oQ2h`, una reconstruccion posterior con matmuls fp32 completos y probada en Apple silicon.

La relevancia de esta ficha es fundamentalmente tecnica: documenta un formato de cuantizacion experimental (oQh trellis v2) que no es compatible con mlx-lm ni mlx-vlm estandar y requiere una version concreta de oMLX (0.8.6rc2 o superior). Es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun el desglose de almacenamiento del checkpoint |
| Parametros totales | 39,785 mil millones (pesos logicos, segun la tabla de distribucion de bits) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (limite del modelo); en oMLX depende de la memoria del Mac (ver seccion de hardware) |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2.5-bit y 3-bit; affine 8-bit grupo 128 y grupo 64; BF16 para una fraccion minima |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, libreria mlx, formato oQh trellis v2 |
| Bits efectivos por peso | 2,785 (media del checkpoint completo) |
| Tamano del repositorio | 13,9 GB |
| Modelo base | RecursiveSI/flint (revision 2a247be0c0aec895ccb0ac7ca92229ec6df37288, pesos bfloat16) |
| Runtime requerido | oMLX 0.8.6rc2 o superior; no carga en mlx-lm ni mlx-vlm estandar |
| Calibracion | 128 muestras de 512 tokens |
| Hardware de construccion | NVIDIA H200 (140 GiB), driver 580.196.07, MLX 0.32.5.dev20261126+a8557f39 |
| Matmul precision | TF32 (valor por defecto de MLX en CUDA) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo `RecursiveSI/flint`, un transformer de mezcla de expertos con 39,785 mil millones de parametros logicos. La distribucion de almacenamiento muestra que el 85,0% del espacio corresponde a expertos enrutados (routed experts), un 10,2% a atencion, expertos compartidos y otras capas, y un 4,7% a embeddings y cabeza de salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica principal es el formato de cuantizacion oQh trellis v2. A diferencia de la cuantizacion affine clasica, que almacena pesos en niveles equiespaciados, oQh representa la mayoria de los pesos mediante codigos trellis, lo que conserva mas calidad por bit. El planificador oQ elige el numero de bits por tensor, de modo que el archivo ocupa un tamano similar al de oQe en el mismo nivel. La decodificacion es unos pocos por ciento mas lenta que oQe. Los expertos enrutados se almacenan como codigos trellis v2 (`tq_words`, signos de rotacion y escalas por fila y por experto), no en el formato v1.

El proceso de construccion se ejecuto con el conversor independiente de oMLX sobre Linux/CUDA, con 16 commits sobre el upstream `8460f8d2`. Un primer intento fallo al 92% por un desbordamiento de `segmented_mm` en MLX CUDA (capa 46, experto 36) y se reanudo con una modificacion en `omlx/oq.py` que recalcula las matrices de Gram no finitas mediante matmul. No se incluyo la cabeza MTP ni torres no textuales, por lo que el checkpoint es solo de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se documentan resultados especificos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no incluidas (el checkpoint es solo de texto; se omitieron torres no textuales).
- Modo de pensamiento (thinking): no disponible.
- Contexto largo: hasta 256K tokens segun el limite del modelo, sujeto a la memoria disponible en oMLX.

## Casos de uso

- Evaluacion de formatos de cuantizacion: el checkpoint sirve para comparar la calidad de oQh trellis v2 frente a oQe y otras cuantizaciones en el mismo modelo base, midiendo perplejidad y calidad de generacion a 2,785 bits por peso.
- Investigacion en inferencia de bajo bit en Apple silicon: permite estudiar el comportamiento de un MoE de 39,785B en Macs de 36 GB o mas, donde el modelo cabe con contexto completo de 256K.
- Desarrollo y depuracion del motor oMLX: al requerir oMLX 0.8.6rc2 o superior, es util para validar la carga de checkpoints oQh v2 y el planificador de bits.
- Reproduccion de builds CUDA: el repositorio documenta los commits, el contenedor y el procedimiento de construccion, por lo que sirve como referencia para reproducir cuantizaciones oQh en Linux/CUDA.
- Experimentos de contexto largo: con 3,5 GiB de cache KV por cada 128K tokens en fp16, permite probar cargas de 256K tokens en equipos de 36 GB o mas.
- Comparacion de precision de matmul: el autor mantiene este repo por referencia frente a la version fp32 (`flint-oQ2h`), por lo que es util para medir el impacto de TF32 frente a fp32 en la calidad del checkpoint.
- Prototipado de asistentes conversacionales en local: para entornos de desarrollo con Mac de 36 GB o mas, aunque no se recomienda para produccion por su estado beta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "No quality benchmarks yet".

## Requisitos de hardware

- VRAM / memoria para inferencia: el archivo pesa 13,9 GB; oMLX cuenta los pesos a 1,05 veces el tamano del archivo. La cache KV consume aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Contexto maximo en oMLX segun memoria del Mac (guardia de memoria "balanced", total de tokens entre peticiones concurrentes):

| Memoria del Mac | Contexto |
|---|---|
| 24 GB | 23K (limite 2/3) / 90K (limite 75%) |
| 36 GB | 256K (completo) |
| 48 GB | 256K (completo) |
| 64 GB | 256K (completo) |
| 96 GB | 256K (completo) |
| 128 GB | 256K (completo) |

- GPU recomendadas: Apple silicon con 36 GB o mas para contexto completo; NVIDIA H200 (140 GiB) fue la GPU usada para construir el checkpoint, no necesariamente para inferencia.
- Cabe en GPU consumer: si, en Macs de 36 GB o mas; en GPUs NVIDIA consumer no se documenta soporte, ya que el formato oQh v2 solo lo lee oMLX.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No es compatible con mlx-lm, mlx-vlm, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion es unos pocos por ciento mas lenta que oQe, sin cifras concretas.
- Ajuste de memoria: se puede ampliar el limite con `iogpu.wired_limit_mb`; en Macs de 24-36 GB el limite GPU por defecto es 2/3 o 75% de la RAM, y desde 48 GB se asume 75%.

## Comparativa con modelos similares

| Modelo | Parametros logicos | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| robrrrrt/flint-oQ2h-tf32 | 39,785B | 256K | oQh v2 trellis, oMLX 0.8.6rc2+ | Apache 2.0 | Beta, superado |
| robrrrrt/flint-oQ2h | 39,785B (mismo base) | 256K | oQh v2 trellis, oMLX, matmuls fp32 | Apache 2.0 | Recomendado por el autor |
| RecursiveSI/flint | 39,785B | 256K | bfloat16, safetensors | Apache 2.0 | Modelo base |
| oQe (formato alternativo de oMLX) | mismo base | 256K | MLX estandar, cualquier motor MLX | Apache 2.0 | Recomendado en oMLX por calidad |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado beta: construido con el conversor independiente Linux/CUDA de oMLX, que no es una release oficial; no probado en Apple silicon en esta version.
- Superado: el autor recomienda usar `robrrrrt/flint-oQ2h`, con matmuls fp32 completos y probado en Apple silicon; este repo se conserva solo por referencia.
- Compatibilidad restringida: requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo y mlx-lm / mlx-vlm estandar no lo leen.
- Precision de matmul: los matmuls float32 se ejecutaron con TF32 en CUDA, lo que puede afectar la calidad frente a la version fp32.
- Sin benchmarks de calidad publicados.
- Solo texto: se omitieron torres no textuales y la cabeza MTP.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion de bajo bit (2,785 bits por peso), es esperable cierta degradacion de calidad frente al modelo base en bfloat16, aunque no se cuantifica.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el estado beta y la dependencia de un runtime concreto desaconsejan su uso en produccion.
- El proceso de construccion tuvo un fallo intermedio (92%, desbordamiento de `segmented_mm`) y se reanudo con una modificacion en `omlx/oq.py`; el autor documenta que las matrices de Gram finitas son identicas bit a bit.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-tf32
- Version recomendada: https://huggingface.co/robrrrrt/flint-oQ2h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ (oMLX): https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Commit del build: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
- Contenedor CUDA helper: https://github.com/jundot/omlx-cuda-helper (digest sha256:5a07a74f8a39806172d71b151a4739eac4e7e65468c738579dd9d63c6d4815f4)
- Registro de build: `oq_build.json` en el repositorio de Hugging Face
