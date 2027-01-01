# todiadiyatmo/Agnes-3.1-Flash-FP8

## Resumen

Agnes-3.1-Flash-FP8 es una version cuantizada en FP8 del modelo multimodal Agnes-3.1-Flash, desarrollado por Agnes AI sobre la arquitectura Qwen4-35B-A3B. La variante ha sido empaquetada por el usuario todiadiyatmo para su despliegue con vLLM, con el objetivo de reducir el huella de memoria lo suficiente como para servir el modelo en cuatro GPU RTX 3090 de 24 GB conectadas por PCIe, sin NVLink.

El modelo emplea una arquitectura de mezcla de expertos (MoE) de 48 capas, frente a las 40 del Qwen4-35B-A3B original, e incorpora atencion lineal junto con atencion clasica. Solo los expertos enrutados, incluido el cabezal MTP, se han convertido a FP8 con bloques de 128×128; el resto de componentes (atencion, expertos compartidos, routers, vision, embeddings y lm_head) permanecen en BF16. El repositorio ocupa 87,8 GB, de los cuales 41,0 GB corresponden a una tabla de n-gramas que puede descargarse a disco mediante offload.

Su relevancia actual reside en que demuestra que un modelo multimodal MoE de gran tamano puede ejecutarse en hardware consumer de generacion anterior mediante FP8, decodificacion especulativa MTP y una gestion agresiva de la cache KV (incluida la variante HiSparse en RAM del host). Los resultados medidos por el autor alcanzan 97-145 tokens por segundo por peticion con hasta 6 peticiones concurrentes y capacidad de cache KV de hasta 1,6 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion lineal y atencion clasica, 48 capas, con cabezal MTP (multi-token prediction) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado y no debe inferirse de el) |
| Parametros activos | No disponible de forma verificada (la nomenclatura del modelo base sugiere Qwen4-35B-A3B, pero no hay dato oficial en la ficha) |
| Longitud de contexto | Hasta 291.000 tokens verificados en prefill; capacidad de cache KV de 997.220 tokens (perfil `agnes`) y 1.610.757 tokens (perfil `agnes-hisparse`) |
| Tipos de cuantizacion | FP8 (expertos enrutados con bloques 128×128); BF16 en atencion, expertos compartidos, routers, vision, embeddings y lm_head |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca vllm) |

## Arquitectura y entrenamiento

Agnes-3.1-Flash-FP8 hereda la arquitectura Qwen4-35B-A3B, modificada por Agnes AI para usar 48 capas en lugar de 40. Se trata de un modelo MoE multimodal (pipeline image-text-to-text) que combina atencion clasica con atencion lineal, e incluye un cabezal MTP para decodificacion especulativa. El repositorio renombra la configuracion de Agnes a Qwen4 para que vLLM lo cargue con su soporte nativo de Qwen4 en lugar de requerir el plugin de Agnes.

La cuantizacion aplicada convierte unicamente los expertos enrutados (incluido el cabezal MTP) a FP8 con bloques de 128×128, manteniendo el resto de componentes en BF16 sin cambios. Ademas, el modelo conserva una tabla de n-gramas de 41,0 GB en BF16, que puede residir en RAM o descargarse a disco mediante `disk_offload`. Una diferencia importante respecto al modelo original es que esta version no anade el system prompt de identidad y reglas de comportamiento que el chat encoder de Agnes inserta siempre, por lo que las respuestas pueden diferir del original. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Entrada multimodal image-text-to-text (segun el pipeline declarado; el autor indica que la entrada de imagen y video no se ha probado en esta version).
- Razonamiento con modo thinking configurable mediante el parametro `reasoning_effort`, que acepta `low`, `high` y `xhigh`, o `none` para desactivarlo.
- Tool calling y function calling con parser nativo de Qwen4 (`--enable-auto-tool-choice --tool-call-parser qwen4`); validado con 40 de 40 llamadas correctas.
- Decodificacion especulativa mediante MTP con 3 tokens de borrador, lo que acelera la generacion.
- Recuperacion de hechos en contextos largos: 116 de 120 respuestas correctas a 141.000 tokens.
- Gestion de hasta 6 peticiones concurrentes con cache KV en GPU o en RAM del host (HiSparse).

## Casos de uso

- Agentes de programacion con sesiones largas: el perfil `agnes-hisparse` ofrece 1,6 millones de tokens de capacidad KV en RAM del host, suficiente para mantener varias sesiones de codigo activas simultaneamente con tool calling y MTP.
- Atencion al cliente multilingue en ingles y chino: el modelo sostiene conversaciones multi-turno con ventanas de contexto muy amplias y puede invocar herramientas para consultar sistemas internos.
- Analisis de documentos extensos: con prefill medido de 5.763 tokens por segundo a 291.000 tokens, es viable procesar informes o expedientes largos en una sola pasada.
- Pipelines de automatizacion de codigo en CI/CD: el tool calling validado al 100% y la decodificacion especulativa permiten integrar el modelo en bucles de revision y generacion de parches.
- Recuperacion y sintesis de informacion en corpus tecnicos: la tasa de acierto de 116/120 en recuperacion de hechos a 141.000 tokens lo hace adecuado para tareas de QA sobre documentacion extensa.
- Despliegue economico en infraestructura existente: al ejecutarse en cuatro RTX 3090 por PCIe, sirve como alternativa a clusters con A100 u H100 para entornos con presupuesto limitado.
- Extraccion estructurada con razonamiento controlado: el parametro `reasoning_effort` permite ajustar el coste de computo segun la tarea, desactivando el modo thinking en tareas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de inferencia en cuatro RTX 3090 a 225 W por tarjeta, con cache KV en BF16, pool HiSparse de 40 GiB y MTP con 3 tokens de borrador. La decodificacion se expresa en tokens por segundo por peticion.

| Peticiones concurrentes | Prosa | Codigo |
|---:|---:|---:|
| 1 | 145 | 139 |
| 4 | 110 | 124 |
| 6 | 97 | 110 |

| Comprobacion | Resultado |
|---|---|
| Prefill en frio a 57K / 174K / 291K tokens | 7.738 / 6.986 / 5.763 tok/s |
| Llamadas a herramientas | 40 / 40 validas |
| Recuperacion de hechos a 141K tokens | 116 / 120 correctas |

El autor indica que no se ha comparado la calidad frente a los pesos BF16 originales.

## Requisitos de hardware

- VRAM: el repositorio ocupa 87,8 GB (46,8 GB de modelo y 41,0 GB de tabla de n-gramas). El despliegue de referencia utiliza cuatro RTX 3090 de 24 GB, es decir, 96 GB de VRAM estimada.
- GPU recomendadas: cuatro RTX 3090 de 24 GB conectadas por PCIe sin NVLink (configuracion probada). No se han publicado pruebas en A100, H100 u otras GPU.
- GPU consumer: si cabe en cuatro RTX 3090; no cabe en una unica GPU consumer.
- RAM del host: aproximadamente 128 GiB, necesarios para el perfil `agnes-hisparse` con cache KV en RAM.
- Almacenamiento: se recomienda NVMe rapido si se activa `disk_offload` para la tabla de n-gramas.
- Despliegue: vLLM con `--tensor-parallel-size 4 --enable-expert-parallel --max-num-seqs 6`. Se requiere vLLM nightly `c389fd6fa` con parches para RTX 3090 y para HiSparse; vLLM estandar no ha sido probado.
- Latencia y throughput: 97-145 tokens por segundo por peticion segun concurrencia y tipo de contenido; prefill entre 5.763 y 7.738 tokens por segundo.
- Otros motores (llama.cpp, Ollama, TGI): no disponible; el modelo esta empaquetado especificamente para vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-FP8 | No disponible (MoE, 48 capas) | Hasta 291K verificados; 1,6M de capacidad KV | 97-145 tok/s en 4× RTX 3090; 40/40 tool calls | Apache 2.0 | Hugging Face, vLLM |
| Agnes-AI/Agnes-3.1-Flash (original BF16) | No disponible (MoE, 48 capas) | No disponible | No disponible; incluye system prompt de identidad | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | ~35B totales, ~3B activos (segun nomenclatura) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- La calidad no se ha comparado con los pesos BF16 originales; la cuantizacion FP8 puede degradar ligeramente las respuestas.
- La entrada de imagen y video no se ha probado en esta version, pese a declararse el pipeline image-text-to-text.
- El chat encoder de esta version no anade el system prompt de identidad y reglas de comportamiento del modelo original, por lo que las respuestas pueden diferir.
- Solo se han validado el ingles y el chino; no hay soporte documentado para castellano.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real.
- Requiere vLLM nightly con parches especificos para RTX 3090 e HiSparse; vLLM estandar no ha sido probado, lo que complica el mantenimiento en produccion.
- La tabla de n-gramas de 41,0 GB exige RAM abundante o un NVMe rapido si se usa `disk_offload`.
- El parametro `reasoning_effort` solo acepta `low`, `high`, `xhigh` y `none`; `minimal`, `medium` y `max` devuelven HTTP 400.
- Riesgo de alucinacion no cuantificado; la recuperacion de hechos a 141K tokens fue de 116/120, lo que implica un 3,3% de fallos en esa prueba.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo original; el credito corresponde a Agnes AI y al equipo de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/todiadiyatmo/Agnes-3.1-Flash-FP8
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Organizacion Agnes AI: https://huggingface.co/Agnes-AI
- Organizacion Qwen: https://huggingface.co/Qwen
- Receta de despliegue en 4× RTX 3090: https://github.com/todiadiyatmo/rtx-3090-vllm-recipe-qwen4
- Licencia: https://huggingface.co/todiadiyatmo/Agnes-3.1-Flash-FP8/blob/main/LICENSE
