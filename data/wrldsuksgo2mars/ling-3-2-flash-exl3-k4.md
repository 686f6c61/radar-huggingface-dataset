# wrldsuksgo2mars/Ling-3.2-flash-EXL3-K4

## Resumen

Ling-3.2-flash-EXL3-K4 es una cuantizacion de 4 bits del checkpoint inclusionAI/Ling-3.2-flash, un modelo de lenguaje de tipo mixture-of-experts (MoE) con capacidad de vision, publicado por el usuario wrldsuksgo2mars. La cuantizacion afecta exclusivamente a los expertos enrutados de las capas 4 a 71 (104.448 proyecciones), que se almacenan con el codebook EXL3 `mul1` a 4 bits por peso; el resto del checkpoint (atencion, MLPs densos, expertos compartidos, routers, normas, capa MTP 72, torre de vision, proyector, embeddings y cabeza) se conserva byte a byte en su formato original FP8 E4M3 o BF16.

El paquete pesa 302 GB frente a los 575 GB del checkpoint fuente, una reduccion cercana al 47 %. El modelo base es un MoE de 162.427.499.056 parametros totales (segun los safetensors del repo), lo que lo situa en la categoria de modelos frontera open source, con licencia MIT tanto en origen como en la cuantizacion.

La relevancia de esta ficha es doble: por un lado documenta un modelo de gran tamano con vision y arquitectura MoE; por otro, advierte de que la cuantizacion, aunque supero las comprobaciones de formato, identidad byte a byte y validacion en held-out, **todavia no es servible** con la libreria cuteafd, ya que los kernels de Ling y la receta del paquete estan en construccion. No se reclama ningun resultado de carga, velocidad o fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con torre de vision, tipo `bailing_moe_v3_vl` |
| Parametros totales | 162.427.499.056 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1` a 4 bits por peso en expertos enrutados; FP8 E4M3 con escalas de bloque 128x128 en el nucleo; BF16 en vision, proyector, embeddings y cabeza |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `cuteafd`) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura MoE con torre de vision integrada, identificada en los tags como `bailing_moe_v3_vl`. La cuantizacion respeta la estructura original: los expertos enrutados de las capas 4 a 71 se cuantizan a 4 bits con EXL3, mientras que la atencion, los MLPs densos, los expertos compartidos, los routers y las normas permanecen en FP8 E4M3 con sus escalas de bloque `weight_scale_inv` de 128x128. La capa MTP (multi-token prediction) 72, incluidos sus expertos, se mantiene intacta, igual que la torre de vision, el proyector, los embeddings y la cabeza en BF16.

El proceso de cuantizacion uso el codificador `tpurtell/GPTQModel` sobre el checkpoint `inclusionAI/Ling-3.2-flash@e3042e5f...`, con calculo de Hessianas en productos FP32 sobre como maximo 128 filas, suma externa en FP64 y almacenamiento FP32. La calibracion se realizo sobre el dataset `wrldsuksgo2mars/agentic-quant-panel-v3`, con 1.808 prompts y 1.949.098 tokens en una unica pasada causal. La aritmetica de forward se hizo en FP32, con los puntos de redondeo y el limite de SwiGLU en las capas 64-71 alineados con la implementacion de vLLM del modelo. La recuperacion de routing se limita a candidatos de los grupos de expertos seleccionados por cada token, con sustitucion de la ultima ruta, renormalizacion y escalado por 2.5. El error de reconstruccion en held-out de las proyecciones muestreadas es como maximo 5,5e-3 (MSE normalizado), y el fichero `per-module-errors.csv` detalla el error de cada proyeccion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Ling-3.2-flash, aunque no se documentan capacidades especificas en la informacion disponible.
- Vision: el checkpoint conserva la torre de vision, el proyector y los embeddings en BF16 sin cambios, por lo que se espera soporte de entrada de imagenes, si bien no se detalla en la model card.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Capacidades especiales: la presencia de una capa MTP (multi-token prediction) en la capa 72 sugiere decodificacion especulativa o prediccion multi-token, pero no se confirma su uso en la informacion disponible.

## Casos de uso

- Investigacion sobre cuantizacion EXL3: el paquete sirve como material de referencia para estudiar el impacto de cuantizar solo los expertos enrutados a 4 bits mientras se preserva el nucleo en FP8, con errores por modulo documentados en `per-module-errors.csv`.
- Evaluacion de fidelidad de cuantizaciones MoE: el error de reconstruccion en held-out (maximo 5,5e-3) permite comparar tecnicas de cuantizacion sobre un modelo de 162.000 millones de parametros.
- Desarrollo de kernels para cuteafd: al no ser servible todavia, el paquete es un banco de pruebas para implementar y validar los kernels de Ling en la libreria cuteafd.
- Despliegue de un modelo frontera con vision en infraestructura propia: una vez disponibles los kernels, el paquete de 302 GB reduce a la mitad el almacenamiento respecto al checkpoint original de 575 GB, lo que facilita su alojamiento en clusters con GPUs de gran memoria.
- Pipelines multimodales de investigacion: la conservacion intacta de la torre de vision y el proyector en BF16 permite experimentar con tareas vision-lenguaje sin degradacion en la parte visual.
- Reproducibilidad de recetas de cuantizacion: la model card documenta commit, dataset, codificador y parametros de calibracion, lo que permite reproducir o auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun resultado de carga, velocidad o fidelidad, ya que cuteafd no puede servir el paquete todavia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El paquete ocupa 302 GB en disco; para cargarlo en memoria se requiere un pool de GPUs con al menos esa capacidad agregada, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Por el tamano del paquete, se necesitarian multiples GPUs de 80 GB (A100, H100) o soluciones con memoria unificada; no cabe en una RTX 4090 (24 GB) ni en GPUs consumer.
- Cabe en consumer GPU: no.
- Opciones de despliegue: la model card menciona que los kernels de Ling se estan construyendo para cuteafd y que la aritmetica de forward se alineo con la implementacion de vLLM del modelo; no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash-EXL3-K4 (esta ficha) | 162,4 B | no disponible | MIT | Paquete de 302 GB, no servible todavia |
| inclusionAI/Ling-3.2-flash (base) | 162,4 B | no disponible | MIT | Checkpoint FP8/BF16 de 575 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es servible con cuteafd en el momento de su publicacion: los kernels de Ling y la receta del paquete estan en construccion, por lo que no se puede cargar ni ejecutar.
- No se reclama ningun resultado de fidelidad, velocidad o calidad; el unico dato de calidad es el error de reconstruccion en held-out (maximo 5,5e-3 de MSE normalizado) de las proyecciones muestreadas.
- El proceso de cuantizacion introduce un error adicional sobre el checkpoint FP8 original; el fichero `per-module-errors.csv` debe consultarse antes de confiar en modulos concretos.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia es MIT, lo que permite uso comercial, pero la ausencia de benchmarks y de validacion de serving en produccion desaconseja su uso en entornos criticos sin evaluacion previa.
- El modelo base no documenta en esta ficha su longitud de contexto, idiomas ni capacidades de tool calling, por lo que no se pueden garantizar esos extremos.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; se trata de un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ling-3.2-flash-EXL3-K4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Libreria cuteafd: https://github.com/tpurtell/cuteafd
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Codificador GPTQModel: https://github.com/tpurtell/GPTQModel
