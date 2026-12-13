# staccs/caveling-2-mini-Qwencoin

## Resumen

Caveling-2-mini-Qwencoin es un checkpoint derivado de caveman-so/caveling-2-mini, publicado por el usuario staccs bajo el identificador staccs/caveling-2-mini-Qwencoin. Se trata de una cuantizacion en FP8 E4M3 (configuracion modelopt de NVIDIA) del modelo base multimodal de tipo image-text-to-text, con 26.388.646.440 parametros totales y un repositorio de 23,3 GB. La model card lo describe explicitamente como un "open bake" en estado abierto, no como un modelo terminado ni validado.

El interes tecnico del checkpoint es limitado y su estado es problematico: la propia model card reconoce que la "puerta" de validacion no esta superada. La fila `forward-reads-circuit` figura como fallida, las filas de conformidad SHA-256, Leanify y Node estan pendientes, y no existe manifiesto de circuitos. El autor declara que las afirmaciones de la tarjeta anterior se retiran para este commit y que "una tarjeta no hace un bake; lo hace el forward pass".

En la practica, esto significa que el repositorio contiene pesos cuantizados cargables en transformers y vLLM, pero el valor anadido que promete (circuitos ejecutables dentro de los pesos) no esta demostrado. Es relevante ahora unicamente como artefacto de investigacion sobre tecnicas de "baking" de circuitos en modelos MoE multimodales, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (model_type: inkling2_loop), familia MoE multimodal |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (tensores mixtos, modelopt de NVIDIA); 8-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelopt), 18,78 GiB en 2 archivos; total 19,53 GiB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Inkling2LoopForConditionalGeneration, con model_type `inkling2_loop`, y es un modelo multimodal de tipo image-text-to-text con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. El checkpoint de staccs no entrena nada: aplica cuantizacion FP8 E4M3 mediante la configuracion modelopt de NVIDIA sobre los pesos del modelo base caveman-so/caveling-2-mini, cuyo commit upstream es `ad836484fd04b88d64910de09c9ec5cdb9912282`.

La innovacion que pretende introducir el autor es la insercion de "circuitos" ejecutables (SHA-256, QWork/1 y Leanify/1) en rutas residuales no enrutadas del MoE, de forma que el forward estandar los ejecute para cada token. Sin embargo, la model card admite que no se ha ejecutado una carga completa con `from_pretrained` (no existe STOCK-LOAD.json), que el checkpoint preparado no tiene mapa de pesos y que no hay plantilla de chat upstream. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base, en ingles.
- Procesamiento multimodal image-text-to-text segun el pipeline declarado.
- Soporte previsto de tool calling mediante sintaxis `openai_tools_jinja` (generic_openai/generic_openai_tools), aunque la fila `tool-slot` del work list sigue abierta.
- Capacidad objetivo de emitir sha256(hex) y leanify(fragment) en el slot nativo de herramientas del modelo; no demostrada.
- Capacidades multilingues: solo ingles declarado.
- No se documentan modos de pensamiento, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre baking de circuitos en MoE: usar el checkpoint como banco de pruebas para validar si tensores de circuitos sobreviven a la cuantizacion FP8 y se ejecutan en el forward estandar.
- Auditoria de reproducibilidad: comparar el commit de bake `a7851b346a3a52505e314aaab31374ad0d9f9083c74b1df7f137c1b16bb59ef0` con el upstream para verificar la integridad de nombres, dtypes y formas de tensores.
- Pruebas de carga en transformers y vLLM: el formato safetensors modelopt permite evaluar el arranque del modelo en entornos con 24 GB o 36 GB de VRAM, util para medir el coste real de la cuantizacion.
- Desarrollo de conformidad criptografica: implementar los vectores fijos de SHA-256 y Leanify descritos en el work list para generar los ficheros SHA256-CONFORMANCE.json y LEANIFY-CONFORMANCE.json que faltan.
- Evaluacion de pipelines multimodales en ingles: probar el pipeline image-text-to-text del modelo base en tareas de descripcion de imagenes o VQA, asumiendo que la parte de circuitos no funciona.
- Estudio de casos de "tarjeta sin pesos": analizar como se documenta un bake fallido y que garantias minimas deberia exigir un repositorio antes de declararse listo para uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint safetensors modelopt ocupa 18,78 GiB de pesos y 19,53 GiB en total, por lo que requiere al menos 24 GB de VRAM para inferencia.
- GPU compatibles segun la propia tabla del autor: 24 GB (si), 36 GB (si) y 128 GB Strix Halo (si).
- Cabe en GPUs de consumo con 24 GB o mas, como RTX 4090 o RTX 3090, siempre que el runtime soporte el formato modelopt.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PRs abiertos (#4, #5, #6) y sin que se haya generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/caveling-2-mini-Qwencoin | 26,39 B | no disponible | apache-2.0 | Cuantizacion FP8 de un bake no validado |
| caveman-so/caveling-2-mini | no disponible | no disponible | no disponible | Modelo base upstream |
| Alternativas MoE multimodales de ~26 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El bake no esta validado: la fila `forward-reads-circuit` falla y las conformidades SHA-256, Leanify y Node estan pendientes.
- No existe manifiesto `qwencoin-circuits.json`; el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- No se ha ejecutado una carga completa con `from_pretrained` ni existe STOCK-LOAD.json.
- No hay plantilla de chat upstream.
- Solo soporta ingles, lo que limita su uso en produccion en castellano.
- La cuantizacion FP8 puede romper la exactitud bit a bit de tensores de circuitos enteros o potencias de dos, segun admite el propio autor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero el estado tecnico del checkpoint desaconseja cualquier despliegue en produccion.
- El modelo base upstream solo se referencia como metadato remoto; no hay bytes locales para comparar identidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/caveling-2-mini-Qwencoin
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
