# tanphongsudo/qwen35-2b-vlm-ocr-exp10b-v4-4777-llmfull-r32-wise065

## Resumen

`tanphongsudo/qwen35-2b-vlm-ocr-exp10b-v4-4777-llmfull-r32-wise065` es un modelo de vision y lenguaje (VLM) de 2.213 millones de parametros obtenido por ajuste fino supervisado del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen. El autor, el usuario de Hugging Face `tanphongsudo`, lo ha publicado como un checkpoint fusionado en precision de 16 bits (`bfloat16`) orientado especificamente a la extraccion estructurada de documentos vietnamitas, con soporte para generacion de JSON guiado por esquema y para induccion de esquemas a partir de documentos.

El modelo resuelve un problema muy concreto: convertir documentos escaneados o fotografias de documentos en vietnamita en datos estructurados (JSON) sin necesidad de pipelines OCR clasicos seguidos de reglas o postprocesado. El ajuste se ha realizado sobre el modelo base multimodal Qwen3.5-2B, que combina un codificador visual con un decodificador de lenguaje, y se distribuye en formato `safetensors` listo para cargarse con la libreria `transformers`.

Se trata de un experimento de investigacion (el nombre incluye `exp10b`, `v4` y una semilla concreta, `seed=2027`) con cero descargas y cero likes en el momento de redactar esta ficha, sin model card detallada sobre datos de entrenamiento, benchmarks ni licencia. Su relevancia es acotada: sirve como referencia para quien trabaje en extraccion de documentos en vietnamita con modelos pequenos desplegables en hardware modesto, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + decodificador de lenguaje), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el checkpoint publicado es `bfloat16` fusionado; no se publican variantes GGUF, AWQ ni GPTQ |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (transformers) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) |
| Tipo de ajuste | fine-tuning supervisado con LoRA (r32, alpha=0.65) fusionado en 16 bits |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un VLM de la familia Qwen3.5 con decodificador de lenguaje de aproximadamente 2 mil millones de parametros y un codificador visual para entrada de imagenes. El checkpoint publicado es el resultado de un ajuste fino con LoRA de rango 32 y alpha 0,65 sobre un conjunto de datos que el autor etiqueta como `exp10b v4 4777 diverse llm_full`, con semilla 2027, y posteriormente fusionado en `bfloat16`. El identificador `wise065` probablemente hace referencia a la estrategia de fusion ponderada (alpha 0,65), aunque el autor no lo documenta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, si hubo etapas de RLHF o DPO, ni sobre innovaciones tecnicas especificas del ajuste. La model card unicamente indica que el objetivo del entrenamiento es la extraccion estructurada de documentos vietnamitas en dos tareas: generacion de JSON guiado por esquema (Part 1) e induccion de esquema a partir del documento (Part 2). El sufijo `16.78MP S0` sugiere un entrenamiento con imagenes de hasta unos 16,78 megapixeles, pero es una interpretacion no confirmada.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-2B.
- Comprension de imagenes y texto combinados (`image-text-to-text`).
- Extraccion de documentos: conversion de documentos vietnamitas a JSON estructurado siguiendo un esquema proporcionado.
- Induccion de esquema: generacion del esquema JSON a partir del propio documento, sin esquema previo.
- OCR implicito: lectura de texto en imagenes de documentos en vietnamita como parte del pipeline multimodal.
- Soporte bilingue vietnamita-ingles segun los metadatos del repositorio.
- Conversacional: el tag `conversational` indica que acepta plantillas de chat multi-turno.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible; no se documentan.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema JSON con campos como numero de factura, fecha, proveedor e importe, y devuelve el JSON rellenado, eliminando la necesidad de un OCR separado y reglas de extraccion.
- Procesamiento de formularios administrativos: dado un formulario escaneado en vietnamita y su esquema de campos, el modelo puede extraer los valores rellenados para integrarlos en un sistema de gestion documental.
- Induccion de esquemas para documentos desconocidos: cuando no existe un esquema previo, el modelo puede generar una propuesta de estructura JSON a partir de un documento de ejemplo, util para construir plantillas de extraccion en nuevos tipos de documentos.
- Enriquecimiento de archivos historicos: conversion de documentos escaneados de baja calidad en registros estructurados consultables, aprovechando la ventana multimodal del modelo para leer directamente la imagen.
- Preprocesado en pipelines de RAG documental: usar el modelo para transformar PDFs escaneados en JSON estructurado antes de indexarlos en una base de datos vectorial, mejorando la calidad de la recuperacion.
- Prototipado rapido en entornos con GPU consumer: al ser un modelo de 2,2 mil millones de parametros en `bfloat16`, puede ejecutarse en GPUs de gama alta para consumo (por ejemplo, RTX 4090 con 24 GB) para validar casos de uso de extraccion antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de ajuste: el checkpoint sirve como referencia reproducible (semilla y configuracion LoRA documentadas) para investigadores que estudien el efecto de la fusion de adaptadores en tareas de extraccion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `bfloat16` ocupa aproximadamente 4,4 GB en disco; en memoria, los pesos requieren unos 4,5 GB, mas el overhead del codificador visual y las activaciones (estimacion orientativa de 6-8 GB en total para inferencia con `transformers`).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para el checkpoint en 16 bits; una RTX 4090 (24 GB) o A100/H100 ofrecen margen amplio para lotes mayores o imagenes de alta resolucion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090). En GPUs con menos VRAM seria necesario cuantizar, pero no se publican variantes cuantizadas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` o clase equivalente de Qwen3.5; vLLM si soporta la arquitectura Qwen3.5-VL en la version instalada; llama.cpp/Ollama solo si se genera previamente una conversion GGUF, que no se distribuye.
- Latencia y throughput: no disponibles; dependen de la resolucion de imagen, la longitud del esquema JSON y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este modelo (qwen35-2b-vlm-ocr exp10b v4) | 2,21 mil millones | no disponible | vi, en | no disponible | Extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2 mil millones | no disponible | multilingue | no disponible en esta ficha | VLM generalista |
| Qwen2.5-VL-3B | ~3 mil millones | no disponible en esta ficha | multilingue | no disponible en esta ficha | VLM generalista con OCR |
| Modelos OCR especializados tipo Donut o TrOCR | variable (decenas a cientos de millones) | limitado | segun entrenamiento | variable | OCR y extraccion de documentos |

La comparacion cuantitativa de rendimiento no es posible porque el autor no publica benchmarks ni resultados de evaluacion. La ventaja principal de este checkpoint frente a alternativas generalistas es su especializacion en vietnamita y en las dos tareas concretas de extraccion; su desventaja es la ausencia de documentacion, licencia y evaluacion publica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con documentos vietnamitas, puede tener sesgos hacia formatos y tipografias de ese corpus.
- Riesgo de alucinacion: alto en tareas de extraccion si el documento presenta ruido, baja resolucion o campos ausentes; el modelo podria inventar valores para completar el esquema JSON.
- Limitaciones de contexto e idioma: solo se declaran vietnamita e ingles; el rendimiento en otros idiomas no esta evaluado. La longitud de contexto no se especifica, lo que impide planificar documentos largos con garantias.
- Restricciones de licencia: la licencia no esta disponible en el repositorio, por lo que no se puede confirmar el uso comercial; debe contactarse con el autor o asumir la licencia del modelo base Qwen3.5-2B, que tampoco se detalla aqui.
- Checkpoint experimental: el nombre incluye `exp10b` y una semilla concreta; no hay garantia de estabilidad ni de calidad fuera del conjunto de validacion del autor.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de validacion independiente.
- Formato unico: solo se distribuye en `bfloat16` fusionado; no hay GGUF ni cuantizaciones, lo que limita el despliegue en hardware modesto.
- Sin datos de entrenamiento ni evaluacion: no es posible auditar la procedencia de los datos ni reproducir los resultados.
- Para produccion se recomienda validar con un conjunto propio de documentos vietnamitas antes de confiar en las extracciones, y aplicar validacion de esquema posterior para detectar JSON malformado o campos inventados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp10b-v4-4777-llmfull-r32-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Qwen en GitHub: https://github.com/QwenLM/Qwen3
- Documentacion de transformers para modelos multimodales: https://huggingface.co/docs/transformers
