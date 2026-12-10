# tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-0425-exp10c-0425

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo, orientado a la extraccion estructurada de documentos en vietnamita mediante vision y OCR. Se presenta como un modelo multimodal de tipo image-text-to-text, con un total de 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y exportado en formato "merged" de 16 bits (bfloat16). El repositorio ocupa 4,4 GB y se distribuye a traves de la libreria transformers.

El modelo aborda dos tareas concretas: por un lado, la extraccion guiada por esquema (Schema-Guided JSON), en la que el modelo recibe una imagen de documento junto con un esquema y devuelve un JSON estructurado conforme a ese esquema; por otro, la induccion de esquema (Schema Induction), en la que el modelo infiere la estructura del documento sin un esquema previo. Esta especializacion lo hace relevante para pipelines de digitalizacion y extraccion de datos de documentos vietnamitas, un nicho poco cubierto por los modelos generalistas.

La ficha se basa unicamente en los metadatos y la model card disponibles. No hay informacion publicada sobre benchmarks, licencia, composicion del dataset de entrenamiento ni detalles de la arquitectura interna mas alla del modelo base. El identificador del modelo incluye referencias a una campana de experimentos ("exp10-0425", "exp10c-0425", "soup4g") y a una resolucion de imagen ("16.78MP"), lo que sugiere un proceso de ajuste iterativo con fusion de pesos (weight soup) y entrenamiento a alta resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en bfloat16; no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (exportacion merged en bfloat16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un modelo base de aproximadamente 2,2 mil millones de parametros con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El ajuste fino se realizo sobre la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base y se exporto como modelo "merged" en bfloat16, es decir, con los pesos del adaptador fusionados en el modelo base para su distribucion directa.

La model card menciona un candidato final de una campana de experimentos ("V4 4777 gentle llm_only r16 final candidate soup4g-exp10-0425-exp10c-0425") con una resolucion de imagen de 16,78 megapixeles (16.78MP) y una etiqueta "S0". El termino "r16" sugiere un rango de adaptador LoRA de 16, y "soup4g" apunta a una fusion de pesos (model soup) a partir de varias ejecuciones. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion estructurada de documentos guiada por esquema: genera JSON conforme a un esquema proporcionado a partir de imagenes de documentos.
- Induccion de esquema: infiere la estructura de un documento sin esquema previo.
- Procesamiento de imagen y texto (image-text-to-text) con soporte para imagenes de alta resolucion (hasta 16,78 MP segun la configuracion del experimento).
- OCR orientado a documentos en vietnamita, con soporte secundario de ingles.
- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Digitalizacion de facturas y recibos en vietnamita: el modelo recibe la imagen del documento y un esquema de campos (importe, fecha, emisor, concepto) y devuelve un JSON estructurado listo para insertar en un sistema contable.
- Extraccion de datos de formularios administrativos: util para organismos o empresas que procesan formularios escaneados en vietnamita, con salida JSON validable contra el esquema definido.
- Procesamiento de documentos de identidad y contratos: al soportar imagenes de alta resolucion, puede manejar documentos densos en texto y devolver los campos clave en formato estructurado.
- Induccion de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento y proponer un JSON de campos, util en fases de exploracion de nuevos tipos documentales.
- Pipeline de ingestion documental en produccion: gracias a la etiqueta endpoints_compatible, puede desplegarse como servicio detras de una API y encadenarse con validadores de JSON y sistemas de almacenamiento.
- Extraccion bilingue vietnamita-ingles: documentos mixtos o empresas con operaciones en ambos idiomas pueden beneficiarse del soporte declarado para vi y en.
- Prototipado rapido de OCR estructurado: con 2,2 mil millones de parametros, el modelo es ligero y adecuado para pruebas en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para los pesos, mas el coste de activaciones y del procesador de vision; en la practica se recomienda al menos 8-12 GB de VRAM para imagenes de alta resolucion.
- GPU recomendadas: NVIDIA RTX 4090, A100 o H100 para mayor throughput; una RTX 3090 o 4080 tambien es suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16; con cuantizacion a 8 bits o 4 bits (si se generan variantes) cabria en GPUs de 6 GB o menos, aunque no se documentan dichas variantes.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con endpoints; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-0425-exp10c-0425 | 2,2 mil millones | No disponible | vi, en | No disponible | OCR y extraccion estructurada de documentos vietnamitas |
| Qwen/Qwen3.5-2B (modelo base) | 2,2 mil millones | No disponible | No disponible | No disponible | Modelo multimodal generalista |
| Otros modelos OCR de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas especificas de OCR estructurado en vietnamita no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de cualquier despliegue en produccion.
- El modelo esta especializado en vietnamita e ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea limitado.
- No hay benchmarks publicados, por lo que no se puede evaluar objetivamente su precision en extraccion de campos frente a alternativas.
- Riesgo de alucinacion en la generacion de JSON: el modelo puede inventar campos o valores no presentes en el documento, por lo que se recomienda validacion posterior contra el esquema y verificacion de campos criticos.
- El identificador del modelo sugiere un candidato experimental de una campana de ajuste ("final candidate", "soup4g"), lo que implica que puede no haber pasado por una validacion exhaustiva ni por un proceso de publicacion estable.
- No se documentan limitaciones de contexto ni resolucion maxima soportada mas alla de la referencia a 16,78 MP en la configuracion del experimento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos que requieran invocacion de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup4g-exp10-0425-exp10c-0425
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
