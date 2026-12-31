# NeuralNotwerk/gavel-1-flash-Glint-d1q

## Resumen

`gavel-1-flash-Glint-d1q` es una conversión cuantizada del modelo `grafanalabs/gavel-1-flash`, publicada por NeuralNotwerk el 28 de diciembre de 2026. No es un modelo nuevo: es un paquete de pesos re-codificados en los formatos `d1q` (enteros y coma flotante de precisión reducida) que consume el Glint Decision Server (`gds`), un servidor ligero que responde preguntas tipadas —`noul`, `choice` y `score`— sobre un estado dado. El modelo se etiqueta como `text-classification` / `decision-model` y solo es ejecutable dentro de Glint.

La relevancia práctica está en el empaquetado: 200 matrices del modelo de lenguaje (almacenadas como 208 lineales enteras) se recodifican en códigos de 8 y 4 bits, mientras que la torre de visión se copia sin cuantizar. El repositorio ofrece variantes desde 4,35 GB (`int4`) hasta 6,24 GB (`mxfp8`), con el build `w8a8` (pesos y activaciones int8) de 6,13 GB como referencia de calidad, capaz de mantener 0 cambios en 185 respuestas de evaluación en SYCL, HIP y Vulkan para Intel, AMD y NVIDIA.

El uso previsto es inferencia en hardware de matrices enteras de Intel, AMD y NVIDIA, o en CPU, con throughputs medidos de hasta 8.861 tokens/s en CUDA (NVIDIA hasta Ada) y 7.205 tokens/s en HIP. Las cifras de la model card no permiten reconstruir la arquitectura base ni el tamaño de parámetros del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `grafanalabs/gavel-1-flash`; la model card menciona bloques de atención, secciones `gdn_in`/`gdn_out` y feed-forward por capas L0-L31, sin detallar el tipo de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8 (`w8a8`), int4 x int8 (`w4a8`), int4 x int4 mixto (`int4`, con secciones críticas a int8), int4 x int4 completo (`int4-all`), FP8 E4M3 (`fp8`), MXFP8 (`mxfp8`); todos calibrados con GPTQ sobre estadísticas de activación de peticiones reales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`.d1q.safetensors`); torre de visión en `gavel-1-flash.vision.safetensors` sin cuantizar |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base, solo el proceso de conversión. Los pesos originales de `grafanalabs/gavel-1-flash` se re-codifican con GPTQ: cada código de peso se resuelve frente a estadísticas de activación obtenidas de peticiones reales, y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea directamente. En los ficheros enteros, el factor de paso de las entradas se calibra por matriz; en los ficheros de coma flotante, el paso de cada fila se deriva en tiempo de ejecución de su valor máximo y los pesos se resuelven contando con el ruido que eso introduce.

La estructura visible en el reparto de precisión del build `int4` revela 32 capas (L0-L31) con proyecciones de atención en capas 3, 7, 11, 15, 19, 23, 27 y 31, secciones `gdn_in`/`gdn_out` en capas pares hasta L30, y proyecciones de feed-forward en todas las capas. En ese build, int4 x int4 cubre el 44 % del trabajo de multiplicación y el 15 % del fichero (salida de feed-forward L9-L31, entrada de feed-forward L10-L31), mientras que int8 x int8 cubre el 56 % restante del trabajo y el 37 % del fichero. La torre de visión y su proyector se copian byte a byte sin cuantizar y solo son necesarios si se procesan imágenes.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` y `score`, según define el Glint Decision Server.
- Clasificación de texto (`pipeline_tag: text-classification`, etiqueta `decision-model`).
- Procesamiento de imágenes mediante la torre de visión incluida (`gavel-1-flash.vision.safetensors`), necesaria solo para entradas visuales.
- Ejecución nativa en hardware de matrices enteras: SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada, y Blackwell para algunos formatos), Vulkan en Intel, AMD y NVIDIA, Metal en Apple y NPU de Rockchip RK3588.
- Ejecución en CPU (documentada como "runs, not judged", sin métricas de fidelidad).
- No se documentan: tool calling, uso como agente, modo de razonamiento, soporte multilingüe ni generación de texto libre fuera del servidor Glint.

## Casos de uso

- Clasificación de peticiones en un servidor de decisión: el modelo responde preguntas `choice` sobre un estado, por lo que encaja como clasificador de etiquetas cerradas dentro de `gds` sin capa de post-procesado adicional.
- Puntuación de candidatos: las preguntas `score` permiten ordenar alternativas con un valor numérico, útil para ranking de respuestas o selección de acciones en un flujo automatizado.
- Verificación booleana de condiciones: las preguntas `noul` sirven para compuertas de decisión binarias (permitir/denegar, válido/inválido) en pipelines internos.
- Inferencia en CPU sin GPU: el build `w8a8` está documentado como ejecutable en CPU a 81 tokens/s, lo que permite desplegar en máquinas sin acelerador dedicado.
- Despliegue en hardware Intel con SYCL: el build `w8a8` rinde 5.295 tokens/s de forma nativa con 0 respuestas cambiadas de 185, adecuado para servidores con GPU Intel.
- Despliegue en AMD con HIP: 7.205 tokens/s nativos y 0 cambios de 185 respuestas en el build `w8a8`, para entornos con GPU AMD.
- Despliegue en NVIDIA hasta Ada con CUDA: 8.861 tokens/s nativos con 1 cambio de 185 respuestas, la cifra más alta publicada en la tabla.
- Rutas Vulkan (Intel, AMD, NVIDIA) y Metal: 2.854, 2.799 y 3.162 tokens/s respectivamente con 0 cambios en el build `w8a8`, para entornos sin stack propietario.
- Evaluación de compromiso precisión/rendimiento: los builds `w4a8` e `int4` reducen el tamaño a 4,35 GB, aunque el autor los marca explícitamente como "outside our limits" por la deriva frente al modelo float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). La model card sí publica métricas de fidelidad de la cuantización frente al modelo float32 sobre 185 respuestas, y throughput por backend para el build `w8a8`:

| Fichero | Tamano | Deriva (media / p99 / max) | Respuestas cambiadas | Throughput medido |
|---|---|---|---|---|
| `gavel-1-flash-w8a8.d1q.safetensors` | 6,13 GB | 0,0062 / 0,044 / 0,110 | 1 de 185 (0,5 %) | CPU 81 tok/s; SYCL 5.295; HIP 7.205; CUDA (hasta Ada) 8.861; Vulkan Intel 2.854; Vulkan AMD 2.799; Vulkan NVIDIA 3.162 |
| `gavel-1-flash-w4a8.d1q.safetensors` | 4,35 GB | 0,0137 / 0,134 / 0,147 | 1 de 185 (0,5 %), fuera de límites | SYCL: 1 cambio; resto sin probar o ensanchado a int8 |
| `gavel-1-flash-int4.d1q.safetensors` | 5,34 GB | 0,0211 / 0,137 / 0,181 | 1 de 185 (0,5 %), fuera de límites | SYCL: 1 cambio; resto sin probar |
| `gavel-1-flash-int4-all.d1q.safetensors` | 4,35 GB | 0,0770 / 0,680 / 0,789 | 11 de 185 (5,9 %), fuera de límites | SYCL: 11 cambios; resto sin probar |
| `gavel-1-flash-fp8.d1q.safetensors` | 6,13 GB | 0,0067 / 0,053 / 0,087 | 1 de 185 (0,5 %) | SYCL: 1 cambio; resto sin probar |
| `gavel-1-flash-mxfp8.d1q.safetensors` | 6,24 GB | 0,0074 / 0,045 / 0,060 | 0 de 185 (0,0 %) | SYCL: 0 cambios; resto sin probar |

## Requisitos de hardware

- VRAM estimada: entre 4,35 GB (`w4a8`, `int4-all`) y 6,24 GB (`mxfp8`) para los pesos; el build recomendado `w8a8` ocupa 6,13 GB. Hay que sumar la torre de visión si se procesan imágenes y el overhead de activaciones y KV, no cuantificado en la model card. El repositorio completo ocupa 54,5 GB.
- GPUs documentadas: SYCL en Intel, HIP en AMD, CUDA en NVIDIA hasta Ada (y Blackwell solo con soporte nativo de algunos formatos, sin probar), Vulkan en Intel, AMD y NVIDIA, Metal en Apple, NPU RK3588 de Rockchip.
- Cabe en GPU de consumo: no se indica explícitamente qué modelos concretos; por tamaño de fichero, 6,13 GB entra en GPUs con 8-12 GB de VRAM, aunque el documento no nombra ninguna tarjeta concreta.
- Despliegue: exclusivamente dentro de Glint Decision Server (`gds`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo throughput, con los valores de la tabla anterior. No se publican latencias por petición.
- CPU: soportada, a 81 tokens/s con `w8a8`, sin evaluar la fidelidad de las respuestas en ese backend.
- Formatos nativos por hardware: int8 en SYCL, HIP, CUDA y Vulkan; int4 en SYCL (y nativo en AMD, no probado), sin instrucciones int4 x int4 en CUDA (se emula con dos productos int8) ni drivers que lo soporten en Vulkan; NVFP4 solo nativo en NVIDIA Blackwell y nunca ejecutado allí.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de la misma categoría; únicamente la comparativa interna entre los seis builds `d1q` del propio repositorio.

## Limitaciones y advertencias

- Solo funciona en Glint: la model card indica explícitamente que "it runs only in Glint", por lo que no es cargable en otros runtimes.
- Los builds `w4a8`, `int4` e `int4-all` están marcados por el autor como "outside our limits": la deriva media frente al modelo float32 es de 0,0137, 0,0211 y 0,0770 respectivamente, y `int4-all` cambia 11 de 185 respuestas (5,9 %).
- NVFP4 no ha sido ejecutado nunca en NVIDIA Blackwell, donde sería nativo.
- Buena parte de las combinaciones formato/hardware están sin probar ("untested"): CPU y el resto de backends solo se han medido con `w8a8`.
- La torre de visión no está cuantizada y contiene los bytes originales, por lo que arrastra el formato y el tamaño del modelo base.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide validar el comportamiento multilingüe o conversaciones de contexto largo.
- No hay datos de sesgos, alucinación ni evaluación de calidad más allá de las 185 respuestas de comparación frente al float32.
- Licencia Apache 2.0, permisiva para uso comercial; las limitaciones de uso derivan de la dependencia del servidor Glint, no del texto de la licencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción por parte de terceros.
- No se documenta el proceso de entrenamiento del modelo base, por lo que no puede auditarse la composición de datos.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/gavel-1-flash-Glint-d1q
- Modelo base: https://huggingface.co/grafanalabs/gavel-1-flash
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
