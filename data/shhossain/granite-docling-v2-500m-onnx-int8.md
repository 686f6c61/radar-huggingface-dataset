# shhossain/granite-docling-v2-500m-onnx-int8

## Resumen

`shhossain/granite-docling-v2-500m-onnx-int8` es una conversion no oficial a ONNX con cuantizacion de pesos a 8 bits del modelo `ibm-granite/granite-docling-v2-500m` de IBM. El modelo original es un modelo vision-lenguaje especializado en conversion de documentos a DocLang, un formato de marcado estructurado que representa tablas, parrafos, listas y otros elementos de maquetacion. Esta version permite ejecutar la inferencia en CPU con ONNX Runtime sin necesidad de PyTorch.

La relevancia de esta conversion radica en su eficiencia: reduce el tamano de 2,5 GB (fp32) a 693 MB, y ademas mejora el throughput en CPU de 14,9 a 21,6 tokens por segundo en una CPU x86 de 8 nucleos, segun los datos del autor. Esto la hace adecuada para pipelines de procesamiento documental en entornos sin GPU o con recursos limitados.

El modelo base tiene 500 millones de parametros y una arquitectura vision-lenguaje con un conector de imagenes que genera tokens visuales y caracteristicas DeepStack para el decodificador. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) con decodificador transformer y conector de imagenes (DeepStack) |
| Parametros totales | 500 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MatMulNBits, block 64, accuracy_level=4; embedding int8 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (vision.onnx, embed.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-docling-v2-500m` es un modelo vision-lenguaje disenado para conversion de documentos a DocLang. La arquitectura consta de tres componentes principales que se ejecutan secuencialmente en esta conversion ONNX: un codificador de vision (`vision.onnx`) que transforma teselas de imagen en tokens visuales y caracteristicas DeepStack; un modulo de embedding (`embed.onnx`) que convierte IDs de tokens en representaciones densas; y un decodificador de texto (`decoder.onnx`) con cache KV explicita que devuelve los logits de la ultima posicion. Las caracteristicas DeepStack se inyectan en el decodificador como una entrada densa de forma `(K, 1, seq, 1024)`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La conversion a ONNX mantiene los ficheros de procesador y tokenizer del modelo original. La cuantizacion int8 utiliza `MatMulNBits` con block 64 y `accuracy_level=4`, y la tabla de embeddings se cuantiza a int8 por fila. Las imagenes utilizan la ruta de conector grueso (coarse connector path).

## Capacidades

- Conversion de documentos a DocLang: el modelo procesa imagenes de paginas (PNG, PDF via pypdfium2) y genera marcado DocLang con etiquetas especiales para tablas, parrafos y otros elementos estructurales.
- Procesamiento de tablas: soporta el prompt `<doclang> [<table>]` para extraer y estructurar tablas densas, con resultados medidos de 377 filas correctas en 24 paginas de tablas densas.
- Entrada multimodal: acepta imagenes de paginas completas o recortes, con soporte para multiples paginas de PDF mediante el parametro `--page`.
- Generacion de texto estructurado: produce DocLang como formato de salida, que requiere decodificacion con `skip_special_tokens=False` porque las etiquetas DocLang son tokens especiales.
- Ejecucion en CPU: disenado para funcionar con ONNX Runtime sin PyTorch, lo que facilita el despliegue en entornos sin GPU.
- Procesamiento por lotes de documentos: el script `generate.py` permite procesar una pagina o un documento PDF completo con seleccion de pagina y prompt.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo convierte imagenes de documentos comerciales a DocLang estructurado, extrayendo tablas de lineas de detalle y campos clave. Su tamano reducido (693 MB) permite ejecutarlo en servidores CPU sin GPU dedicada.
- Extraccion de tablas de informes financieros: con el prompt `<doclang> [<table>]`, el modelo identifica y estructura tablas densas en paginas de informes anuales o balances, con una tasa de acierto medida de 377 filas correctas en 24 paginas.
- Procesamiento de PDF escaneados en pipelines ETL: integrado con pypdfium2 para rasterizar paginas y ONNX Runtime para inferencia, el modelo puede formar parte de un pipeline de ingestion documental que alimente bases de datos o sistemas de busqueda.
- Conversion de documentacion tecnica a formato estructurado: manuales, especificaciones y guias en PDF se transforman a DocLang para su posterior renderizado a HTML, Markdown o XML, facilitando la migracion de contenido legacy.
- Archivado y preservacion digital: el modelo permite generar representaciones estructuradas de documentos historicos o administrativos en entornos con recursos limitados, gracias a su bajo consumo de memoria y su ejecucion en CPU.
- Automatizacion de back-office en PYMEs: el modelo puede desplegarse en un servidor de 8 nucleos para procesar lotes de documentos (facturas, nominas, contratos) sin necesidad de infraestructura GPU, reduciendo costes operativos.
- Preprocesamiento para RAG documental: la salida DocLang estructurada facilita la fragmentacion y el troceado semantico de documentos antes de indexarlos en un sistema de recuperacion aumentada, mejorando la calidad de los chunks.

## Benchmarks y rendimiento

Datos proporcionados por el autor de la conversion, comparando con un export ONNX fp32 (que produce los mismos tokens que el modelo Transformers original). Decodificacion greedy con `<doclang> [<table>]` sobre 24 paginas de tablas densas:

| Metrica | fp32 | int8 (este modelo) |
|---|---|---|
| Tamano | 2,5 GB | 693 MB |
| Filas de tabla correctas | 375 | 377 |
| Tokens/s en CPU x86 de 8 nucleos | 14,9 | 21,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica para ejecucion en CPU; para GPU, el modelo int8 ocupa aproximadamente 693 MB de pesos, mas overhead de activaciones y cache KV (no cuantificado en la informacion disponible).
- GPU recomendadas: no disponible; el modelo esta disenado explicitamente para CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-3 GB de memoria libre (estimacion conservadora basada en el tamano de pesos), aunque no se proporcionan datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPU), con los ficheros `vision.onnx`, `embed.onnx` y `decoder.onnx`; requiere `onnxruntime`, `transformers`, `pillow` y `pypdfium2`.
- Latencia y throughput: 21,6 tokens/s en CPU x86 de 8 nucleos con decodificacion greedy; no se proporcionan datos de latencia por pagina ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-500m-onnx-int8 (este) | 500 M | no disponible | ONNX int8 | Apache 2.0 | Conversion no oficial, CPU-only, 693 MB |
| ibm-granite/granite-docling-v2-500m (original) | 500 M | no disponible | PyTorch (safetensors) | Apache 2.0 | Modelo base, requiere PyTorch, 2,5 GB en fp32 |
| Export ONNX fp32 (referencia del autor) | 500 M | no disponible | ONNX fp32 | Apache 2.0 | Mismos tokens que el original, 2,5 GB, 14,9 tok/s |

No se dispone de informacion sobre otros modelos comparables de conversion documento-a-estructura en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: el autor indica explicitamente que no esta afiliado a IBM; para uso en produccion se recomienda validar la equivalencia con el modelo original en el dominio concreto de aplicacion.
- Idiomas soportados: no disponibles; se desconoce si el modelo base tiene limitaciones en documentos en castellano o en otros idiomas distintos del ingles.
- Riesgo de alucinacion: como modelo generativo, puede producir etiquetas DocLang incorrectas o inventar estructuras en documentos con maquetacion compleja o baja calidad de imagen; se recomienda validacion posterior.
- Contexto: no se dispone de la longitud de contexto del modelo base, lo que impide estimar el tamano maximo de pagina o documento procesable en una sola pasada.
- Dependencia de la ruta de conector grueso: las imagenes utilizan la ruta de conector grueso (coarse connector path), lo que puede reducir la precision en imagenes de alta resolucion o con detalles finos en comparacion con rutas mas finas.
- Decodificacion especial: es obligatorio usar `skip_special_tokens=False` para preservar las etiquetas DocLang; un uso incorrecto produce salidas truncadas o ilegibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la conversion no ofrece garantias sobre la calidad o idoneidad del modelo cuantizado.
- Sin datos de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval u otras metricas generales, solo la evaluacion especifica de tablas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shhossain/granite-docling-v2-500m-onnx-int8
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- ONNX Runtime: https://onnxruntime.ai
- Repositorio Docling (proyecto relacionado): no disponible en la informacion proporcionada
- Paper o blog del modelo original: no disponible en la informacion proporcionada
