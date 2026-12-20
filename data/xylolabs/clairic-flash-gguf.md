# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la version cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B parametros derivado de un fine-tune de Qwen/Qwen3.5-9B orientado a extraccion estructurada de informacion a partir de imagenes y texto. Xylolabs publica esta conversion con el codificador de vision incluido (sidecar `mmproj`) para su uso directo en llama.cpp, con soporte de salida estructurada mediante esquemas JSON.

El modelo resuelve el caso de uso de pipelines de extraccion de datos donde la salida debe ajustarse a un esquema estricto (facturas, formularios, tickets, documentos escaneados) y la inferencia debe ejecutarse en hardware modesto. Su relevancia actual radica en que combina vision, salida estructurada y cuantizaciones agresivas (hasta IQ1_S de 2,45 GB) con metricas de divergencia KL publicadas frente al BF16 de referencia, lo que permite elegir el punto de equilibrio entre precision y huella de memoria.

La ficha cubre la variante GGUF de Xylolabs; los datos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen/Qwen3.5-9B, multimodal image-text-to-text) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar `mmproj-clairic-flash-Q8_0.gguf` para el codificador de vision e `clairic-flash.imatrix.gguf` (8,8 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cloudflare/clairic-flash: no se especifica si es un transformer denso, hibrido ni el tipo de atencion. Lo que si se indica es que se trata de un fine-tune de Qwen/Qwen3.5-9B especializado en extraccion estructurada, con capacidad multimodal (pipeline `image-text-to-text`), y que la variante publicada por Xylolabs es una conversion a GGUF con cuantizacion, manteniendo el codificador de vision en un fichero `mmproj` separado.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modo de razonamiento controlable mediante `enable_thinking` en los kwargs de la plantilla de chat, lo que sugiere que el modelo base incorpora etiquetas think, pero no se detalla su entrenamiento. La cuantizacion emplea imatrix (fichero sidecar de 8,8 MB) y se evalua con divergencia KL y acuerdo top-1 frente al BF16 en WikiText-2 y texto held-out.

## Capacidades

- Generacion de texto conversacional y extraccion de informacion estructurada a partir de texto e imagenes.
- Entrada multimodal image-text-to-text: procesa imagenes junto con instrucciones de texto mediante el codificador de vision (`mmproj`).
- Salida estructurada: soporte de esquemas JSON via `response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli.
- Modo de razonamiento controlable: la plantilla de chat acepta `enable_thinking` (etiquetas think) para activar o desactivar el razonamiento.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (version e4b620af1 o superior).
- Soporte de plantilla Jinja (`--jinja`) para chat templates.
- Capacidades de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Extraccion de campos de facturas y tickets: el modelo recibe la imagen del documento y un esquema JSON con los campos requeridos (importe, fecha, NIF, lineas) y devuelve la salida validada contra el esquema, evitando post-procesado con expresiones regulares.
- Digitalizacion de formularios escaneados: uso de `--json-schema` en llama-cli o `response_format` en llama-server para convertir formularios en registros estructurados listos para insertar en base de datos.
- Procesamiento por lotes en servidor con memoria limitada: las cuantizaciones IQ3/IQ2 (3-4,5 GB) permiten ejecutar el modelo en GPUs consumer o hosts con poca VRAM, a costa de mayor divergencia KL (por ejemplo, IQ2_M con KL medio 0,2785 y top-1 76,54%).
- Asistente conversacional con vision en local: despliegue con llama-server y `-c 32768` para conversaciones multi-turno que incluyen imagenes, desactivando el razonamiento con `enable_thinking: false` para reducir latencia.
- Pipeline de clasificacion y etiquetado de imagenes con salida controlada: el modelo puede devolver etiquetas y metadatos en JSON estricto, integrable en flujos de enriquecimiento de datos.
- Prototipado y evaluacion de calidad de cuantizaciones: los datos de KL y top-1 por cuantizacion permiten seleccionar el tamano optimo segun el presupuesto de memoria y el umbral de precision exigido en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente al BF16) sobre WikiText-2 (80 x 512) y texto held-out (40 x 512), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | KL WikiText-2 | KL held-out | KL medio | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0039 | 0,0014 | 0,0026 | 98,21% |
| Q6_K | 7,37 GB | 0,0060 | 0,0029 | 0,0045 | 97,31% |
| Q5_K_M | 6,50 GB | 0,0110 | 0,0064 | 0,0087 | 96,22% |
| Q4_K_M | 5,69 GB | 0,0169 | 0,0143 | 0,0156 | 94,59% |
| IQ4_NL | 5,42 GB | 0,0383 | 0,0324 | 0,0353 | 92,10% |
| Q4_K_S | 5,37 GB | 0,0256 | 0,0246 | 0,0251 | 93,06% |
| IQ4_XS | 5,27 GB | 0,0310 | 0,0281 | 0,0296 | 92,54% |
| Q3_K_M | 4,69 GB | 0,0822 | 0,0852 | 0,0837 | 87,26% |
| IQ3_M | 4,48 GB | 0,1017 | 0,0822 | 0,0919 | 87,32% |
| IQ3_S | 4,37 GB | 0,1525 | 0,1121 | 0,1323 | 84,81% |
| Q2_K | 3,93 GB | 0,1057 | 0,0994 | 0,1025 | 86,09% |
| IQ3_XXS | 3,79 GB | 0,1306 | 0,1629 | 0,1468 | 83,23% |
| IQ2_M | 3,41 GB | 0,2422 | 0,3148 | 0,2785 | 76,54% |
| IQ2_S | 3,21 GB | 0,3343 | 0,4198 | 0,3771 | 72,76% |
| IQ2_XS | 3,06 GB | 0,3364 | 0,4835 | 0,4100 | 71,87% |
| IQ2_XXS | 2,86 GB | 0,4538 | 0,7032 | 0,5785 | 66,81% |
| IQ1_M | 2,60 GB | 0,8224 | 1,2905 | 1,0564 | 54,56% |
| IQ1_S | 2,45 GB | 1,2041 | 2,0191 | 1,6116 | 46,27% |

Las cuantizaciones marcadas con asterisco en la model card (por debajo de 4,5 bits por peso) estan destinadas a hosts con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2,5 GB (IQ1_S, 2,45 GB de pesos) y 9,5 GB (Q8_0, 9,53 GB), mas el codificador de vision `mmproj` en Q8_0 y el contexto KV cache (el ejemplo usa `-c 32768`).
- GPU recomendadas: no se especifican; por tamano, Q4_K_M (5,69 GB) o Q5_K_M (6,50 GB) caben en GPUs consumer de 8-12 GB; Q8_0 requiere 12 GB o mas.
- Cabe en GPU consumer: si, desde cuantizaciones de 3-6 GB en GPUs de 8 GB o superiores; las variantes IQ3/IQ2 permiten GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con `--jinja`, `-ngl 99` y `--mmproj`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es un fine-tune de Qwen/Qwen3.5-9B; no hay resultados de benchmarks de tareas que permitan comparar rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clairic Flash GGUF (Xylolabs) | ~9B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Cloudflare/clairic-flash (base) | ~9B | no disponible | Apache 2.0 (segun la variante GGUF) | Hugging Face |
| Qwen/Qwen3.5-9B (modelo origen) | ~9B | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_*, Q2_K, IQ2_*, IQ1_*) degradan notablemente la fidelidad: IQ1_S alcanza un KL medio de 1,6116 y un top-1 de 46,27%, lo que las hace inadecuadas para tareas sensibles a la precision.
- El modo de razonamiento (etiquetas think) puede incrementar la latencia; el ejemplo de la model card lo desactiva con `enable_thinking: false`.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento en tareas de extraccion estructurada mas alla de las metricas de cuantizacion.
- La salida estructurada depende de que el cliente pase correctamente el esquema (`response_format` o `--json-schema`); sin esquema, no hay garantia de formato.
- Requiere llama.cpp e4b620af1 o superior; versiones anteriores pueden no soportar el chat template o el modo de vision.
- La licencia Apache 2.0 se aplica a la conversion y cuantizacion; no se detallan restricciones adicionales del modelo base en la informacion disponible.
- No se ha verificado el rendimiento en produccion ni la latencia con contexto de 32768 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/BENCHMARKS.md
- Datos por tamano: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/accuracy-by-size.csv
- Grafica KL medio: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/LICENSE
