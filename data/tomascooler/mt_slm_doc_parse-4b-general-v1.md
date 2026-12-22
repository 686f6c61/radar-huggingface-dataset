# tomascooler/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo de vision-lenguaje especializado en el parseo de imagenes de paginas de documento a Markdown estructurado, publicado por el usuario tomascooler en Hugging Face. Deriva de `microtensor-archive/mt_slm_doc_parse-4b-general` (denominado MT-Parse-1), que a su vez es un fine-tuning de Qwen/Qwen3.5-4B, y se ha ajustado con LoRA (rango 64, alpha 128) sobre todas las proyecciones del modelo de lenguaje, fusionado posteriormente en los tensores bf16 base.

El modelo resuelve un problema concreto de extraccion documental: dada una imagen de pagina (lado largo de 1.280 px) junto con la indicacion `Page N`, devuelve Markdown conforme al contrato v1 del arena `doc_parse-4b-general-v1`. El contrato exige comentarios `<!-- box: x0,y0,x1,y1 -->` antes de cada bloque, encabezados por nivel, tablas HTML con `th`/`colspan`/`rowspan`, matematicas en LaTeX, graficos representados como titulo mas tabla HTML de valores mostrados, casillas de verificacion, spans `del`/`u`, y cabecera, pie y numero de pagina como comentarios HTML.

Es relevante porque combina deteccion de layout con transcripcion estructurada en un unico modelo de ~4.660 millones de parametros, con prompt de especialista y modo de razonamiento desactivado, lo que facilita el despliegue en pipelines de digitalizacion documental. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es `microtensor-submission`, no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (torre de vision sin cambios respecto al base) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (campo `license: other`, enlace a https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de MT-Parse-1 (`microtensor-archive/mt_slm_doc_parse-4b-general` en el commit `4e73bc94c00a3e783a235b307e83b1b633b6faa6`), que a su vez es un fine-tuning de Qwen/Qwen3.5-4B. La arquitectura y la torre de vision se mantienen sin cambios respecto al modelo base; el ajuste se aplica solo al modelo de lenguaje.

El entrenamiento se realizo con LoRA de rango 64 y alpha 128 sobre todas las proyecciones del modelo de lenguaje, y los adaptadores se fusionaron en los tensores bf16 del modelo base. Los datos provienen del conjunto `microtensor-io/doc-parse-4b-general-v1`, que incluye paginas renderizadas del study-set con su Markdown gold en el contrato v1, ademas de las filas de DocLayNet, ChartNet, PubTables y SynthChartNet. El prompt utilizado es el prompt de especialista del arena, con el modo de razonamiento desactivado. Los scripts de construccion de datos, entrenamiento y fusion estan disponibles en `training/scripts/` del repositorio.

## Capacidades

- Parseo de imagenes de pagina completa a Markdown estructurado segun el contrato v1 del arena.
- Deteccion de bloques con coordenadas de caja delimitadora mediante comentarios `<!-- box: x0,y0,x1,y1 -->`.
- Reconocimiento de encabezados por nivel jerarquico.
- Extraccion de tablas como HTML con celdas `th`, `colspan` y `rowspan`.
- Transcripcion de formulas matematicas en LaTeX.
- Representacion de graficos como titulo mas tabla HTML con los valores mostrados.
- Deteccion de casillas de verificacion y de texto con formato `del` (tachado) y `u` (subrayado).
- Extraccion de cabecera, pie y numero de pagina como comentarios HTML.
- Entrada multimodal imagen-texto con indicacion explicita de numero de pagina (`Page N`).
- Modo de razonamiento desactivado (sin etiquetas think activas) en el prompt de especialista.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de articulos academicos: el modelo convierte cada pagina renderizada en Markdown con encabezados, formulas LaTeX y tablas HTML, lo que permite indexar el contenido en un buscador o en un sistema RAG sin post-procesado manual de layout.
- Extraccion de tablas financieras: gracias al soporte de `th`, `colspan` y `rowspan`, puede transformar tablas complejas de informes en HTML estructurado que se parsea directamente a pandas o a una base de datos.
- Procesamiento de graficos en informes: el contrato exige representar los graficos como titulo mas tabla HTML de valores mostrados, lo que resulta util para extraer series numericas de figuras sin un OCR especifico de graficos.
- Conversion de formularios y documentos escaneados: la deteccion de casillas de verificacion y de texto tachado o subrayado permite reconstruir el estado de formularios y las correcciones sobre documentos impresos.
- Pipeline de ingestion documental con trazabilidad espacial: los comentarios `<!-- box: ... -->` antes de cada bloque permiten mapear cada fragmento de Markdown a su region en la pagina original, util para resaltar resultados de busqueda sobre el PDF.
- Normalizacion de documentos tecnicos con matematicas: la salida en LaTeX facilita la reutilizacion en wikis, documentacion tecnica o cuadernos de calculo sin retipear formulas.
- Extraccion de cabeceras, pies y numeracion: al emitirlos como comentarios HTML, se pueden separar del cuerpo del documento para reconstruir la paginacion o eliminar ruido en la indexacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9,3 GB solo para pesos (4,66 B parametros x 2 bytes), mas la memoria de la torre de vision, el cache KV y las activaciones; en la practica se recomienda reservar del orden de 12-16 GB para una pagina de 1.280 px de lado largo.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,7 GB de pesos; en 4 bits, aproximadamente 2,3 GB de pesos. Los formatos de cuantizacion concretos no estan disponibles en la informacion proporcionada.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion con batching; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bf16 de una o varias paginas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 (RTX 4080, RTX 4090, RTX 5080) y en tarjetas de 8-12 GB si se cuantiza, siempre que la torre de vision y el cache KV quepan en el presupuesto restante.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF; el repositorio solo publica safetensors en bf16, por lo que las rutas GGUF requieren conversion previa. No se detallan recetas de despliegue en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | ~4,66 B | no disponible | Parseo de pagina a Markdown v1 | microtensor-submission | Hugging Face (0 descargas) |
| microtensor-archive/mt_slm_doc_parse-4b-general (MT-Parse-1) | no disponible | no disponible | Parseo de pagina a Markdown v1 (modelo base) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | ~4 B (familia Qwen3.5) | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

La comparativa se limita al linaje del propio modelo, ya que en la informacion proporcionada no constan alternativas de terceros con el mismo contrato de salida. El modelo base MT-Parse-1 y Qwen/Qwen3.5-4B comparten arquitectura y torre de vision con esta variante; la diferencia es el ajuste LoRA sobre el modelo de lenguaje y el prompt de especialista con razonamiento desactivado.

## Limitaciones y advertencias

- Licencia no estandar (`microtensor-submission`, con terminos en https://www.microtensor.cloud/terms): es obligatorio revisar esos terminos antes de cualquier uso comercial o redistribucion.
- El modelo esta disenado para un contrato de salida muy especifico (comentarios de caja, tablas HTML, comentarios de cabecera y pie); fuera de ese contrato su comportamiento no esta documentado.
- El prompt de especialista y el modo de razonamiento desactivado forman parte del ajuste; usar otros prompts puede degradar la adherencia al formato.
- La entrada esta pensada para paginas renderizadas con lado largo de 1.280 px; resoluciones muy distintas no estan cubiertas en la informacion disponible.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni idiomas soportados, por lo que la evaluacion en produccion debe hacerse con un conjunto propio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El repositorio ocupa 18,7 GB, muy por encima del tamano de los pesos bf16, lo que sugiere artefactos adicionales (por ejemplo, datos o checkpoints) que conviene revisar antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomascooler/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/microtensor-archive/mt_slm_doc_parse-4b-general
- Modelo original Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general-v1
- Terminos de licencia: https://www.microtensor.cloud/terms
