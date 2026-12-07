# Shiftedx/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato MLX por el usuario Shiftedx para su ejecucion en hardware Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de entrada imagen-texto, orientado a generacion de texto, razonamiento, codigo y comprension visual. Esta version cuantizada reduce el peso del checkpoint a 32,2 GB, lo que permite ejecutarlo en equipos con memoria unificada de 64 GiB como un Mac Studio o MacBook Pro con chip M4 Max.

La relevancia de esta ficha radica en que no se trata de un modelo original, sino de un artefacto de conversion con decisiones tecnicas concretas: cuantizacion affine de 4 bits con tamano de grupo 64 para los pesos de lenguaje, tablas PLE n-gram tambien en grupo 64, routers en 8 bits y torre de vision en precision original. El autor incluye un benchmark propio (Shiftedx Bench v0.5.1) con resultados por lane, lo que permite evaluar el impacto de la cuantizacion y de los ajustes de muestreo en tareas de calidad, contexto largo, tool calling, agentes y vision.

El modelo esta publicado con licencia Apache 2.0 y se distribuye unicamente en formato MLX safetensors, por lo que su uso queda restringido al ecosistema MLX (Apple) y no es directamente compatible con vLLM, llama.cpp o TGI. La informacion disponible no detalla la composicion del dataset de entrenamiento ni los resultados de benchmarks estandar como MMLU o HumanEval, por lo que la evaluacion debe apoyarse en los datos del benchmark del autor y en las especificaciones tecnicas del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de vision y tablas PLE n-gram |
| Parametros totales | 55.964.637.075 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (el nombre comercial indica 35B-A3B, pero no se detalla el reparto activo en la informacion) |
| Longitud de contexto | 131.072 tokens probados de forma efectiva; presupuesto de servidor de 133.120 tokens; contexto nativo no confirmado en la informacion |
| Tipos de cuantizacion | 4-bit affine con group size 64 (pesos de lenguaje); routers elegibles en 8-bit affine; torre de vision en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (repo de 32,2 GB), mas parche de procesador nativo Qwen4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal imagen-texto, segun el pipeline_tag `image-text-to-text` y la arquitectura declarada `qwen4_moe`. La version aqui descrita es una conversion a MLX realizada por Shiftedx a partir del espejo BF16 de Unsloth, verificando que los 33 shards de origen coincidian con el release oficial de Qwen mediante hashes. La conversion comprobo 1.475 nombres y formas de parametros en tiempo de ejecucion y aplico cuantizacion affine de 4 bits con grupo 64 a los pesos de lenguaje, manteniendo la torre de vision en su precision original y cuantizando los routers elegibles a 8 bits. Las tablas PLE n-gram usan tambien grupo 64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. El checkpoint fuente incluye pesos MTP (multi-token prediction) nativos, pero esta version cuantizada es un paquete autoregresivo y no los incorpora. El autor probo la conversion con MLX 0.32.5, Transformers 5.26.0 y una revision concreta de MLX-VLM (bb22412), e incluye un parche para el servidor compatible con OpenAI que reenvia los tokens de chat codificados por segmentos del procesador oficial de Qwen4 y habilita las llamadas a herramientas en formato XML de Qwen.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento configurable (`reasoning_effort`), incluyendo nivel alto.
- Razonamiento de multiples pasos y soporte de agentes, con resultados completos (2/2) en la lane agentic del benchmark del autor.
- Tool calling y function calling en formato XML nativo de Qwen, con 6/6 en la lane de tool calling tanto en modo greedy como con ajustes recomendados.
- Comprension de imagenes y texto (image-text-to-text) mediante torre de vision en precision original.
- Procesamiento de contexto largo, con pruebas efectivas hasta 131.072 tokens de prompt.
- Codificacion de mensajes de chat por segmentos mediante el procesador nativo de Qwen4, con `preserve_thinking` habilitado.
- Salida estructurada en JSON cuando se combina con esquemas nativos y ajustes de muestreo recomendados.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente local en Mac con memoria unificada: el modelo cabe en 32,2 GB de pesos y puede ejecutarse en un M4 Max de 64 GiB mediante MLX-VLM, lo que permite disponer de un asistente multimodal sin conexion a servicios en la nube.
- Automatizacion de tool calling en flujos internos: el modelo obtiene 6/6 en la lane de tool calling con el parche de procesador nativo, por lo que es adecuado para orquestar APIs y funciones en entornos controlados.
- Agentes de multiples pasos: los resultados 2/2 en la lane agentic indican que puede encadenar razonamiento y acciones cuando se configura con `reasoning_effort=high` y esquemas JSON nativos.
- Analisis de documentos largos y conversaciones extensas: con contexto efectivo probado de 131.072 tokens, puede resumir o consultar contratos, informes o hilos de correo de gran extension, aunque los centinelas de recuperacion fallaron en 65.536 y 131.072 tokens en la rerun.
- Procesamiento de imagenes con texto: al conservar la torre de vision en precision original, puede describir capturas, extraer informacion de graficos o responder preguntas sobre imagenes en un pipeline local.
- Generacion de codigo y razonamiento tecnico en local: util para prototipado y revision de codigo en equipos de desarrollo que trabajan con hardware Apple y prefieren no enviar datos a la nube.
- Evaluacion y benchmarking reproducible: el autor publica casos, manifiestos y parches, lo que permite reproducir el Shiftedx Bench en otras configuraciones y comparar el efecto de la cuantizacion.

## Benchmarks y rendimiento

El autor publica resultados del Shiftedx Bench v0.5.1 sobre un Apple M4 Max con 64 GiB de memoria unificada, con decodificacion autoregresiva, KV cache desactivada y ejecucion de una sola peticion. Se muestran dos configuraciones: decodificacion greedy original y ajustes recomendados de Qwen con esquemas JSON nativos.

| Lane | Greedy original | Ajustes recomendados + JSON | Tiempo medio (greedy) | Memoria pico activa |
|---|---:|---:|---:|---:|
| Quality | 4/10 (40,0 %) | 7/10 | 1,00 s | no disponible |
| Long context | 6/15 (40,0 %) | 9/15 | 24,52 s | no disponible |
| Tool calling | 6/6 (100,0 %) | 6/6 | 1,00 s | no disponible |
| Agentic | 2/2 (100,0 %) | 2/2 | 4,37 s | no disponible |
| Vision | 0/4 (0,0 %) | 4/4 | 0,95 s | no disponible |

Datos adicionales del benchmark: tiempo total de peticiones medido de 396,27 s; longitudes de contexto representadas de 4.096, 16.384, 65.536 y 131.072 tokens de prompt; el caso de 260.096 tokens no se ejecuto por quedar fuera del lightweight quant gate. Los fallos de JSON estricto incluyeron salida con vallas Markdown en 9 casos de contexto largo, 3 de calidad y 4 de vision, contabilizados como fallos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 32,2 GB; se recomienda al menos 48-64 GiB de memoria unificada para cargar pesos, cache KV y margen de trabajo. El autor lo probo en un M4 Max de 64 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Max, M3 Max, M2 Ultra o superiores). No es compatible de forma nativa con CUDA; el formato MLX esta pensado para Apple.
- Cabe en consumer GPU: si, en equipos Apple con 64 GiB o mas de memoria unificada. No se dispone de datos para GPUs NVIDIA de consumo con este formato.
- Opciones de despliegue: MLX 0.32.5 con MLX-VLM revision bb22412 y el parche `qwen4-native-processor.patch`; servidor compatible con OpenAI mediante `python -m mlx_vlm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: el benchmark reporta tiempo medio por lane (1,00 s en calidad y tool calling, 4,37 s en agentic, 24,52 s en contexto largo) y un total de 396,27 s para las 37 pruebas, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | 55,96 B (checkpoint cuantizado) | 131.072 tokens probados | MLX safetensors 4-bit | Apache 2.0 | Conversion comunitaria para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | safetensors BF16 | Apache 2.0 | Modelo original de Alibaba Qwen; incluye pesos MTP nativos |
| unsloth/Qwen4-35B-A3B | no disponible en la informacion | no disponible | safetensors BF16 | Apache 2.0 | Espejo BF16 usado como fuente de la conversion |

No se dispone de datos de rendimiento comparables de los modelos base en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El artefacto es una cuantizacion comunitaria de 4 bits; puede degradar la precision respecto al BF16 original, especialmente en tareas de vision y contexto largo (0/4 en vision con greedy, 4/4 solo con ajustes recomendados y esquemas JSON).
- Los centinelas de recuperacion fallaron a 65.536 y 131.072 tokens en la rerun con ajustes recomendados, lo que sugiere limitaciones practicas en recuperacion de informacion en contextos muy largos.
- Se observaron fallos de JSON estricto con salida envuelta en vallas Markdown en 16 casos (9 de contexto largo, 3 de calidad y 4 de vision), contabilizados como fallos.
- El modelo solo se distribuye en formato MLX; no es directamente usable con vLLM, llama.cpp, Ollama o TGI, lo que limita su despliegue a hardware Apple.
- Requiere aplicar un parche al servidor MLX-VLM para el procesador nativo y las llamadas a herramientas XML; sin el, el comportamiento de tool calling puede no ser correcto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; se aplican los riesgos generales de los modelos de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado; conviene validar el modelo en el caso de uso concreto antes de produccion.
- El checkpoint cuantizado no incluye los pesos MTP nativos del modelo fuente, por lo que no se puede usar decodificacion especulativa con ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Espejo BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Revision del release de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Revision del modelo probado: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit/tree/9bdfb2b7165f91b6e407a2bf07dacd8ed8834c64
- Commit de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Dataset del benchmark: https://huggingface.co/datasets/Shiftedx/shiftedx-bench/tree/9a43027a84dc4a4a283220f58314b5768245ec58
