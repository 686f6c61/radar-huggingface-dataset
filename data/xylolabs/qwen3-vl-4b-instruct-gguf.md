# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de 4.022.468.096 parametros (aproximadamente 4B) con capacidades de vision y lenguaje, disenado para tareas de generacion de texto, razonamiento y comprension de imagenes. Este repositorio ofrece versiones cuantizadas desde Q2_K hasta Q8_0 para su ejecucion en llama.cpp.

La relevancia de esta publicacion radica en que permite desplegar un modelo vision-language de 4B en hardware de consumo y Apple Silicon, con cuantizaciones que van desde 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0), manteniendo una fidelidad medida frente a la referencia BF16. El repositorio incluye metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y texto held-out, lo que facilita la seleccion de la cuantizacion segun el compromiso entre tamano y precision.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y el repositorio acumula 16.506 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-4B-Instruct, multimodal vision-language) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | hasta 32K segun la model card (en configuracion Q8_0 con 24 GB+ de VRAM) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix); proyector multimodal mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal de aproximadamente 4B de parametros que combina un codificador de vision con un modelo de lenguaje para tareas de comprension de imagen y generacion de texto. El repositorio de Xylolabs no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio concreto es el proceso de cuantizacion calibrada con imatrix (importance matrix), que ajusta los pesos cuantizados segun la importancia de cada parametro. La model card reporta metricas de fidelidad frente a la referencia BF16 GGUF: la divergencia KL media y el acuerdo top-1 sobre WikiText-2 y texto held-out. Ademas, se proporciona un proyector multimodal (mmproj) en BF16 y Q8_0 para habilitar la entrada de imagenes con `llama-mtmd-cli`.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun la pipeline text-generation y la etiqueta conversational.
- Comprension de imagenes y entrada multimodal mediante el proyector mmproj (BF16 o Q8_0) con `llama-mtmd-cli`.
- Soporte de cuantizacion para ejecucion en CPU, GPU y Apple Silicon a traves de llama.cpp.
- Capacidades multilingues: no disponibles en los metadatos (el modelo base Qwen3-VL suele ser multilingue, pero no se confirma en la informacion proporcionada).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo en Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) cabe en Macs con memoria unificada y permite mantener conversaciones multi-turno con contexto de hasta 32K, sin depender de la nube.
- Analisis de imagenes en el borde: usando `llama-mtmd-cli` con el proyector mmproj, se pueden procesar capturas de pantalla, documentos escaneados o fotos para extraer texto o describir contenido en equipos con GPU de 24 GB o Apple Silicon.
- Prototipado rapido de aplicaciones vision-language: la cuantizacion Q8_0 (4,28 GB) ofrece un 98,22% de acuerdo top-1 con la referencia BF16, adecuada para validar pipelines multimodales antes de pasar a produccion con el modelo completo.
- Generacion de codigo y asistencia tecnica en entornos con recursos limitados: la cuantizacion Q4_K_M mantiene un 92,48% de acuerdo top-1 y ocupa 2,50 GB, lo que permite integrarla en estaciones de trabajo modestas para autocompletado y explicacion de codigo.
- Despliegue en servidores con multiples instancias: al ser GGUF y compatible con llama.cpp, se pueden levantar varias instancias del modelo Q4_K_M en una GPU de 24 GB para atender peticiones concurrentes de bajo coste.
- Educacion e investigacion: el rango de cuantizaciones desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB) permite estudiar el impacto de la cuantizacion en la calidad del modelo con metricas objetivas de KL y top-1.
- Clasificacion y resumen de documentos con componente visual: el modelo puede recibir imagenes de paginas y generar resumenes o extraer informacion estructurada, aprovechando la ventana de contexto de hasta 32K.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 GGUF (divergencia KL media y acuerdo top-1) sobre WikiText-2 y texto held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,336552 | 76,05% | 0,353277 | 75,66% |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50% | 0,107540 | 86,75% |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82% | 0,036905 | 91,78% |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94% | 0,037601 | 91,64% |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48% | 0,031710 | 92,32% |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50% | 0,012058 | 95,50% |
| Q6_K | 3,31 GB | 0,005376 | 96,76% | 0,005425 | 96,53% |
| Q8_0 | 4,28 GB | 0,001742 | 98,22% | 0,001975 | 98,19% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; hay que sumar el proyector mmproj si se usa entrada multimodal y la memoria del contexto KV.
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000, A100, H100) y en Apple Silicon Macs hasta 32K de contexto usando Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_M y superiores; Q2_K y Q3_K_M pueden caber en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`), `llama-mtmd-cli` para multimodal con `--mmproj`, y cualquier runtime compatible con GGUF (por ejemplo, Ollama o servidores basados en llama.cpp).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4,02B | hasta 32K | Apache 2.0 | GGUF | Cuantizaciones Q2_K a Q8_0 calibradas con imatrix |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4,02B | no disponible en la informacion | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Qwen3-VL-4B-Instruct | 4,02B | hasta 32K | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2_K presenta una fidelidad baja (76,05% de acuerdo top-1 en WikiText-2 y 0,336552 de KL), por lo que no es recomendable para tareas sensibles a la precision.
- El modelo base es de 4B de parametros, por lo que su rendimiento en razonamiento complejo y conocimiento factual sera inferior al de modelos de mayor tamano; no hay benchmarks publicados en la informacion disponible para cuantificarlo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de alucinacion para este repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en los metadatos; conviene verificar el comportamiento multilingue antes de usarlo en produccion con idiomas distintos del ingles o el chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-VL-4B-Instruct.
- El contexto de hasta 32K se indica para Q8_0 en hardware de 24 GB o mas; en cuantizaciones menores o hardware con menos memoria el contexto efectivo puede reducirse.
- El soporte multimodal requiere descargar y pasar el proyector mmproj; sin el, el modelo funciona solo como generador de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
