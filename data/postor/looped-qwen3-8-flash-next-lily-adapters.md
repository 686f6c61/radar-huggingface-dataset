# postor/Looped-Qwen3.8-Flash-Next-Lily-Adapters

## Resumen

Looped-Qwen3.8-Flash-Next-Lily-Adapters es un paquete de adaptadores (no un modelo independiente ni un checkpoint recien entrenado) publicado por el usuario postor para su motor de inferencia Lily, una derivacion independiente para Apple Silicon. El paquete contiene un adaptador de aproximadamente 281 MB copiado byte a byte desde sliderforthewin/Looped-Qwen3.8-Flash-Next, junto con metadatos de configuracion y un fichero de configuracion de abliteration. Su funcion es habilitar el bucle recurrente (recurrent-depth) y la proyeccion de abliteration sobre un modelo base Qwen3.8 Flash Next cuantizado en q4-xl.

El modelo base (fabiogreter/Qwen3.8-Flash-Next-lily-q4-xl, revision fijada 0f94842e3682b49acace4daeb4cf2e65a6f94f83) pesa unos 106,9 GB y se descarga por separado. El adaptador no sustituye al base: se carga encima mediante el motor Lily. El mismo adaptador sirve para T=2 y T=3 pasadas del bucle sin descargar pesos adicionales, y la configuracion de direccion de abliteration es opcional en inferencia.

La relevancia de esta publicacion es acotada: es material de acompanamiento para un motor experimental en Apple Silicon (requiere GPU M5 o superior, macOS 26 y 128 GB de memoria unificada), no una propuesta de modelo general. El autor no aporta benchmarks de throughput, evaluacion amplia de calidad ni tasa de rechazo para este port, y advierte que los resultados del adaptador upstream no garantizan el comportamiento de esta integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (looped-transformer / recurrent-depth) sobre base Qwen3.8 Flash Next; adaptador de bucle y abliteration |
| Parametros totales | 70.222.976 (adaptador; el modelo base se descarga aparte, ~106,9 GB en q4-xl) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona una prueba de capacidad de 256K no realizada, sin confirmar la ventana efectiva) |
| Tipos de cuantizacion | El base referenciado es q4-xl; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT para el adaptador; el base bajo Qwen Community License 1.0; la configuracion de direccion conserva terminos de su modelo fuente (incluye NVIDIA Open Model Agreement) |
| Formato de pesos | safetensors (model.safetensors, renombrado desde ckpt_final.safetensors) |

## Arquitectura y entrenamiento

El paquete no entrena nada nuevo: contiene un adaptador de bucle recurrente que se aplica sobre el modelo base Qwen3.8 Flash Next cuantizado en q4-xl. El bucle consiste en reutilizar las mismas capas del transformer en varias pasadas (T=2 por defecto, T=3 opcional) sin cargar pesos adicionales, lo que incrementa el computo efectivo manteniendo el mismo conjunto de parametros residentes. El adaptador se copia byte a byte del trabajo de sliderforthewin, con metadatos v3 sin editar.

Junto al adaptador se incluye una configuracion de abliteration (abliteration_config.json) que solo aporta el bloque de direccion leido por el motor; la proyeccion se aplica con lambda 1,5 por defecto y puede desactivarse con LILY_LOOP_ABLITERATION=0. El motor Lily es una derivacion del motor original de Perplexity (pplx-garden/lily) adaptada a Apple Silicon. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, dado que el adaptador no es un entrenamiento nuevo.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8 Flash Next (no evaluados de forma independiente en este port).
- Ejecucion con bucle recurrente configurable (T=2 por defecto, T=3 opcional) sobre los mismos pesos.
- Proyeccion de abliteration opcional (lambda 1,5) para modular el comportamiento de rechazo; desactivable de forma independiente al bucle.
- Inferencia en Apple Silicon mediante el motor Lily (Metal, GPU M5 o superior).
- Soporte de peticiones API cortas verificadas por el autor en T=2.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Experimentacion con transformers recurrentes en Apple Silicon: permite probar el efecto de T=2 frente a T=3 sobre el mismo adaptador sin descargar pesos nuevos, util para investigar el equilibrio entre computo extra y calidad.
- Investigacion sobre abliteration: el paquete incluye una configuracion de direccion separada y un interruptor para activar o desactivar la proyeccion, lo que facilita comparar el comportamiento con y sin ella en un mismo entorno.
- Desarrollo y validacion del motor Lily: sirve como conjunto de activos de referencia para probar el cargador de adaptadores, la contabilidad de cache y las rutas de ejecucion en bucle.
- Reproducibilidad de integraciones: los ficheros provenance.json y SHA256SUMS permiten verificar la procedencia y la integridad de los activos en pipelines de investigacion.
- Pruebas de servicio de corta duracion: el autor valido peticiones API cortas en T=2, por lo que el paquete es adecuado para pruebas de humo de un servicio local en M5 Max con 128 GB.
- Estudio de cuantizacion q4-xl en hardware de Apple: permite observar diferencias numericas entre motores y cuantizaciones (el autor no reclama paridad token a token).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe un benchmark controlado de throughput, una evaluacion amplia de calidad, una evaluacion de tasa de rechazo ni una prueba de capacidad en frio de 256K para este port, y que las puntuaciones del adaptador upstream no establecen resultados para esta integracion.

## Requisitos de hardware

- GPU Apple M5 o superior (familia 10) y macOS 26; el motor se construyo y probo en un M5 Max.
- 128 GB de memoria unificada para la configuracion actualmente ejercitada.
- Modelo base adicional de aproximadamente 106,9 GB (q4-xl), descargado por separado con verificacion de checksum.
- La ruta en bucle exige expertos residentes, `--mtp-drafts 0` y `--max-batch 1`.
- Despliegue mediante el motor Lily (repositorio postor/looped-qwen3.8-lily); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no hay benchmark controlado publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| postor/Looped-Qwen3.8-Flash-Next-Lily-Adapters | 70,2 M (adaptador) + base ~106,9 GB | no disponible | Bucle recurrente + abliteration sobre Qwen3.8 Flash Next, motor Lily en Apple Silicon | MIT (adaptador) / Qwen Community License 1.0 (base) | Hugging Face, 0 descargas |
| sliderforthewin/Looped-Qwen3.8-Flash-Next | no disponible | no disponible | Adaptador de bucle original del que se copia este paquete | no disponible | Hugging Face |
| AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 | no disponible | no disponible | Combinacion de recurrencia y abliteration con pesos FP4 | no disponible | Hugging Face |
| fabiogreter/Qwen3.8-Flash-Next-lily-q4-xl | no disponible | no disponible | Modelo base cuantizado q4-xl para el motor Lily | Qwen Community License 1.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente ni un checkpoint entrenado: es un paquete de adaptadores que requiere el base q4-xl y el motor Lily.
- No es un checkpoint de Transformers ni un adaptador PEFT; no debe cargarse con esas herramientas.
- No se debe sustituir el config.json del modelo base por abliteration_config.json.
- Requiere hardware muy especifico (M5 o superior, macOS 26, 128 GB) y no se ha probado en otras configuraciones.
- Sin benchmark de throughput, calidad, tasa de rechazo ni prueba de capacidad de 256K en frio para este port.
- En la ruta en bucle estan desactivados MTP nativo, puentes DFlash, batching de decodificacion entre sesiones y carga de expertos en streaming.
- No se reclama paridad token a token entre motores o cuantizaciones.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta integracion.
- La licencia del adaptador es MIT, pero el uso comercial del base queda sujeto a la Qwen Community License 1.0 y a los terminos de la configuracion de direccion (NVIDIA Open Model Agreement y terminos Qwen aplicables).
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/postor/Looped-Qwen3.8-Flash-Next-Lily-Adapters
- Repositorio del motor Lily de postor: https://github.com/postor/looped-qwen3.8-lily
- Notas de validacion del motor: https://github.com/postor/looped-qwen3.8-lily/blob/main/docs/looped/VALIDATION.md
- Modelo base Lily q4-xl: https://huggingface.co/fabiogreter/Qwen3.8-Flash-Next-lily-q4-xl
- Motor de Fabio Greter: https://github.com/fabiogreter/lily-qwen3.8-flash-next
- Lily original de Perplexity: https://github.com/perplexityai/pplx-garden/tree/main/lily
- Adaptador de bucle de sliderforthewin: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Implementacion de Jason Titus: https://github.com/jasontitus/loopedqwen-next
- Scaffold de bucle de alesha-pro: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Looped FP4 Abliterated r2 de AikoKiss: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2
- Configuracion de direccion de lesj0610: https://huggingface.co/lesj0610/Qwen3.8-Flash-Next-FP4-Local-Abliterated
- Implementacion de proyeccion de lesj0610: https://github.com/lesj0610/fp4local-abliterated
- Credito de direccion de windowsxp811203: https://huggingface.co/windowsxp811203/Qwen3.8-Flash-Next-Abliterated
