# SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9

## Resumen

Swift-Qwen4-35B-A3B-XeBit4.9 es una cuantizacion comunitaria del modelo Swift-Qwen4-35B-A3B, publicado por UkisAI como un ajuste posterior del Qwen4-35B-A3B de Alibaba Cloud. La conversión la firma SharkQuant y emplea XeBit4.9, un formato de precisión mixta propietario del runtime xe-serve, disenado especificamente para GPUs Intel Arc Xe2 (arquitectura Battlemage). No se trata de un modelo nuevo entrenado desde cero: no se realizo entrenamiento adicional durante la conversion, solo cuantizacion de los pesos originales en BF16.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (con 35B parametros totales y 3B activos por token, segun la nomenclatura del nombre), e incluye el codificador de vision en BF16, una cabeza de prediccion multi-token (MTP) nativa y una tabla PLE (n-gram lookup) INT8 compartida que debe descargarse por separado. El checkpoint ocupa 21,54 GiB y la tabla PLE 19,37 GiB, sumando 40,91 GiB en disco. Esta pensado para servirse con xe-serve v0.14.1 sobre una unica Arc Pro B70 de 32 GB en Linux.

Su relevancia es acotada pero concreta: es una de las pocas rutas documentadas para ejecutar un modelo MoE multimodal de 35B en hardware Intel Arc consumer/prosumer, con mediciones de rendimiento publicadas (hasta 186,66 tok/s de decodificacion con MTP K=2) y verificacion criptografica de los tensores. La contrapartida es fuerte: no funciona con Transformers ni con cargadores GGUF estandar, y depende por completo del ecosistema xe-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder y MTP nativo |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (segun nombre del modelo; MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (max-seq 32768) |
| Tipos de cuantizacion | XeBit4.9: expertos enrutados INT4 group-16 con rotacion Hadamard block-128; proyecciones densas y compartidas INT8 rotado; vision encoder en BF16; KV cache INT8 o k8v4; PLE en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 shards indexados, 82 ficheros en total), mas tabla PLE externa en binario INT8 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y aproximadamente 3B activos por token. Incorpora un codificador de vision que permite el pipeline image-text-to-text, y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion generando varios tokens por paso. El checkpoint tambien depende de una tabla PLE (n-gram lookup) INT8 externa, servida desde NVMe en el ejemplo del autor, que actua como mecanismo de recuperacion de n-gramas durante la inferencia.

No hubo entrenamiento adicional en esta conversion: el autor indica explicitamente que solo se aplico cuantizacion sobre la revision BF16 de UkisAI (b4be5d49), derivada a su vez de Qwen4-35B-A3B. La innovacion tecnica principal es el formato XeBit4.9, que combina INT4 group-16 con rotacion Hadamard para los expertos enrutados e INT8 rotado para las proyecciones densas y compartidas, manteniendo el encoder de vision en BF16. La conversion se valido verificando 1.785 layouts de tensores (incluida la vision) y muestreando filas frente a la implementacion de referencia en 98 proyecciones empaquetadas y 250 INT8. Se incluyen un manifiesto de pesos con SHA-256 de los 82 safetensors y un fichero SHA256SUMS para los 90 ficheros del checkpoint.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (reasoning_effort, p. ej. "high").
- Capacidades de codigo y matematicas, segun los tests locales mencionados en la model card.
- Vision: pipeline image-text-to-text con encoder BF16 incluido.
- Tool calling / function calling (etiqueta explicita en el modelo).
- Razonamiento multi-paso orientado a agentes, con limites de turnos de herramienta configurables.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Servido via API compatible con OpenAI (/v1/chat/completions) a traves de xe-serve.
- Capacidades multilingues: no disponible (los idiomas no se detallan).

## Casos de uso

- Asistente conversacional local con vision: el modelo puede procesar imagenes y texto en el mismo turno gracias al encoder de vision BF16, util para prototipos de analisis de documentos escaneados o capturas en un puesto de trabajo con una Arc Pro B70.
- Agente de codigo en entorno controlado: con tool calling y modo de razonamiento alto, se puede integrar en un bucle de agente que ejecute herramientas locales; el autor advierte de fijar limites de generacion y de turnos porque algunas peticiones de codigo agotan el presupuesto de 8.192 tokens sin respuesta final.
- Automatizacion de tareas de razonamiento multi-paso: para pipelines que requieran descomposicion de problemas con contexto de hasta 32K tokens, sirviendo el modelo en localhost y consumiendolo desde scripts.
- Despliegue en hardware Intel Arc: escenario principal del modelo, permite ejecutar un MoE de 35B en una sola GPU B70 de 32 GB, algo inviable en muchas GPUs consumer de gama alta por VRAM.
- Evaluacion y benchmarking de runtimes: util para desarrolladores que quieran medir el rendimiento de xe-serve frente a otras soluciones, con cifras de referencia publicadas (prefill de hasta 9.574 tok/s y decodificacion de 121-186 tok/s).
- Prototipado de asistentes con recuperacion de n-gramas: la tabla PLE externa permite experimentar con mecanismos de lookup n-gram en produccion sin reentrenar, aunque requiere gestionar la residencia en NVMe.
- Experimentacion academica con cuantizacion de precision mixta: el formato XeBit4.9 y su validacion tensor a tensor sirven como caso de estudio de cuantizacion post-entrenamiento con rotacion Hadamard.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de servicio en una unica Arc Pro B70 con xe-serve 0.14.1, vision desactivada, PLE en NVMe y muestreo de la model card. Cada escenario se ejecuto una vez. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Escenario | Tokens de prompt | Prefill (tok/s) | Decodificacion (tok/s) |
|---|---:|---:|---:|
| Serie | 73 | 1.263,5 | 131,63 |
| MTP nativo K=2 | 73 | 1.178,5 | 186,66 |
| Serie, KV INT8 | 9.522 | 9.537,4 | 127,10 |
| Serie, KV k8v4 | 9.522 | 9.574,1 | 121,06 |
| Serie, KV INT8 con estado GDN BF16 | 9.522 | 9.556,1 | 128,94 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 21,54 GiB en disco y la tabla PLE 19,37 GiB; la PLE puede residir en NVMe (opcion ngram-residency nvme), por lo que la VRAM necesaria para los pesos es del orden del tamano del checkpoint mas overhead de KV cache y estado. Cabe en una Arc Pro B70 de 32 GB segun el autor.
- GPU recomendadas: Intel Arc Pro B70 32 GB (unica configuracion probada). Arquitectura Xe2 Battlemage requerida por el runtime.
- GPU consumer: no hay datos sobre otras GPUs; el modelo esta empaquetado para xe-serve en Intel Arc, no para CUDA.
- Opciones de despliegue: exclusivamente xe-serve v0.14.1 (con kernels correspondientes). Transformers y cargadores GGUF no soportan los tensores empaquetados.
- Almacenamiento: 40,91 GiB totales (21,54 GiB checkpoint + 19,37 GiB PLE), mas espacio temporal para descargas.
- Latencia y throughput: prefill de 1.263-9.574 tok/s y decodificacion de 121-187 tok/s segun escenario y KV cache (ver tabla de benchmarks).
- Requiere Linux y verificacion de hash de la tabla PLE (SHA-256 037796084f0d...).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-XeBit4.9 (este) | 35B totales / 3B activos | 32K (config. ejemplo) | XeBit4.9 / xe-serve | Apache 2.0 | Hugging Face, requiere runtime xe-serve |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 / Transformers | Apache 2.0 (segun base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors / Transformers | Apache 2.0 (segun base) | Hugging Face |
| SergiioB/Qwen4-35B-A3B-XeBit4.9 (referencia de formato) | 35B totales / 3B activos | no disponible | XeBit4.9 / xe-serve | Apache 2.0 (segun referencia) | Hugging Face |

No se dispone de datos de rendimiento de calidad comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de xe-serve: no es compatible con Transformers, llama.cpp, vLLM ni cargadores GGUF; sin el runtime correcto los pesos son inutilizables.
- Requiere descargar y verificar una tabla PLE externa de 19,37 GiB; sin ella el modelo no funciona segun la configuracion documentada.
- Solo probado en una Arc Pro B70 con Linux; no hay evidencia de funcionamiento en otras GPUs o sistemas.
- Riesgo de agotar el presupuesto de razonamiento: el autor advierte que algunas peticiones de codigo consumieron los 8.192 tokens de reintento sin respuesta final; es necesario fijar limites de generacion y de turnos de herramienta en agentes desatendidos.
- Los benchmarks miden velocidad de servicio, no correccion ni calidad; no hay resultados de MMLU, HumanEval ni similares.
- No se garantiza la recuperacion en el contexto maximo del modelo segun el autor.
- Sesgos conocidos: no disponibles (no se documentan en la model card).
- Riesgo de alucinacion: inherente a los modelos generativos; no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion (Alibaba Cloud como autor original, UkisAI por el post-entrenamiento, SergiioB y xe-serve por el formato y runtime) segun el fichero NOTICE.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente y de baja adopcion, sin validacion independiente conocida.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no esta verificado por el autor de esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Revision BF16 de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Referencia de formato XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9/tree/900aafe5d8e9284bcef4a7a0fb3efd3c565ea266
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Guia de inicio rapido xe-serve v0.14.1: https://github.com/SergiioB/xe-serve/tree/v0.14.1#quick-start
- Herramientas de cuantizacion xe-serve: https://github.com/SergiioB/xe-serve/tree/7673686f5c70dc4375b8d9001a13ad379e3b026d/tools
- Benchmark oficial: https://github.com/SergiioB/xe-serve/issues/143#issuecomment-7677000046
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
