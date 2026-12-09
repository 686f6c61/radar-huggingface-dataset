# shhossain/granite-docling-v2-500m-onnx-int8

## Resumen

Granite-docling-v2-500m-onnx-int8 es una conversion no oficial del modelo IBM granite-docling-v2-500m a formato ONNX con pesos cuantizados a 8 bits, publicada por el usuario shhossain. El modelo original es un modelo vision-lenguaje de 500 millones de parametros disenado especificamente para conversion de documentos: recibe una imagen de pagina (o un PDF rasterizado) y genera una representacion estructurada en DocLang, un formato de marcado que codifica texto, tablas y layout. Esta version ONNX permite ejecutar el modelo en CPU con ONNX Runtime sin necesidad de PyTorch en tiempo de inferencia.

El interes de esta ficha radica en que reduce el peso del modelo de 2,5 GB (fp32) a 693 MB (int8) y mejora el throughput en CPU de 14,9 a 21,6 tokens por segundo, manteniendo una calidad de extraccion de tablas ligeramente superior a la referencia fp32 en la evaluacion publicada (377 filas correctas frente a 375). Es una opcion practica para pipelines de procesamiento documental en entornos sin GPU.

La conversion conserva el procesador y el tokenizer del modelo original, de modo que `AutoProcessor.from_pretrained` funciona directamente sobre este repositorio. La licencia es Apache 2.0, heredada del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (encoder de vision + decoder de texto con DeepStack) |
| Parametros totales | 500 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MatMulNBits asimetrico, block size 64, accuracy_level=4); tabla de embeddings int8 con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (vision.onnx, embed.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo base granite-docling-v2-500m es un modelo image-text-to-text con un encoder de vision que procesa tiles de imagen de 512x512 y un decoder de texto autorregresivo. La arquitectura incluye un mecanismo DeepStack que inyecta caracteristicas visuales en las capas del decoder: las features de vision se anaden a los estados ocultos despues de cada capa del decoder para las K primeras capas, lo que permite al modelo integrar informacion visual a multiples niveles de profundidad. El decoder usa atencion con KV cache explicito (4 cabezas KV, dimension de cabeza 64, dimension oculta 1024).

La conversion a ONNX se realizo con `torch.onnx.export` (exportador TorchScript, opset 17) sobre tres wrappers de la implementacion de Transformers. La atencion, los embeddings rotatorios, las adiciones DeepStack y los factores de escala del modelo se escriben explicitamente en el grafo, de modo que el resultado es ONNX puro. La cuantizacion int8 se aplica a todas las capas lineales del encoder de vision y del decoder mediante MatMulNBits asimetrico con block size 64. La ruta de imagen utilizada es la del conector grueso (coarse connector), la ruta por defecto de Transformers; el enrutador de densidad y la ruta fina no se exportaron.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Esos datos corresponden al modelo base de IBM y no se detallan en esta conversion.

## Capacidades

- Conversion de documentos a DocLang: transforma imagenes de paginas en marcado estructurado con texto, tablas y layout.
- Extraccion de tablas: el prompt `<doclang> [<table>]` activa la extraccion de tablas densas, con evaluacion especifica sobre 24 paginas de tablas financieras.
- Procesamiento de PDF: el script de ejemplo acepta PDFs y permite seleccionar pagina con `--page`.
- Generacion de texto autoregresiva con decodificacion greedy.
- Soporte de KV cache explicito dentro de ONNX Runtime con I/O binding.
- Capacidad de ejecucion en CPU sin PyTorch (solo onnxruntime, transformers, pillow y pypdfium2).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de cada pagina y genera DocLang con las lineas de texto y las tablas de importes, lo que permite extraer datos estructurados sin OCR separado ni postprocesado manual.
- Extraccion de tablas financieras: con el prompt `<doclang> [<table>]` el modelo reconstruye filas y celdas de tablas densas; la evaluacion publicada sobre 24 paginas de 7 layouts distintos respalda su uso en informes trimestrales y estados contables.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime sobre 8 vCPU a 21,6 tokens/s y 35,5 segundos por pagina, encaja en pipelines batch nocturnos donde no hay aceleradores disponibles.
- Archivado y busqueda documental: la salida DocLang estructurada permite indexar contenido de PDFs escaneados en motores de busqueda o bases de datos documentales.
- Conversion de documentacion tecnica con tablas de especificaciones: manuales, fichas de producto y hojas de datos donde las tablas son el contenido principal y deben preservarse con fidelidad de cifras.
- Despliegue en contenedores ligeros: con 693 MB de pesos y dependencias minimas, el modelo cabe en imagenes Docker pequenas para servicios de conversion documental en el borde o en entornos con restricciones de memoria.
- Preprocesado para RAG sobre documentos corporativos: la salida estructurada en DocLang sirve como paso previo a la fragmentacion y vectorizacion de contenido documental.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, prompt `<doclang> [<table>]`, sobre 24 paginas de tablas financieras densas de 7 layouts distintos, comparadas con la exportacion ONNX fp32 y con valores de referencia verificados manualmente para cada fila de tabla. Medido con ONNX Runtime 1.32.0 en 8 vCPU de un Intel Xeon en la nube a 2,2 GHz.

| Modelo | Filas coincidentes con referencia | Paginas identicas a fp32 | Tokens/s | Segundos por pagina |
|---|---|---|---|---|
| fp32 ONNX (referencia) | 375 | n/a | 14,9 | 46,6 |
| 4-bit, redondeo simple (no publicado) | 350 | 1 de 24 | 19,0 | 36,5 |
| int8 (este modelo) | 377 | 17 de 24 | 21,6 | 35,5 |

Las paginas que no son identicas a fp32 difieren en detalles de texto menor, como una palabra en una etiqueta o un caracter en un numero de referencia, no en las cifras. La variante 4-bit con redondeo simple fue mas rapida pero invento una cifra, desplazo celdas y elimino una tabla, por lo que no se publico. Solo se probo el prompt de tablas; otros prompts deberian comportarse como el modelo original pero no se midieron.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el modelo esta pensado para ONNX Runtime en CPU. En GPU, el peso de 693 MB permite inferencia con muy poca memoria, aunque no se documentan requisitos de VRAM especificos.
- GPU recomendadas: no disponibles; la conversion esta orientada a CPU. Cualquier GPU con soporte de ONNX Runtime CUDA podria ejecutarlo, pero no se han publicado mediciones.
- Cabe en CPU consumer: si, con 693 MB de pesos y 8 vCPU se obtienen 21,6 tokens/s y 35,5 segundos por pagina.
- Opciones de despliegue: ONNX Runtime (con I/O binding para el KV cache), script `generate.py` incluido, integracion via `AutoProcessor.from_pretrained` para el procesador y tokenizer.
- Dependencias: onnxruntime, transformers, pillow, pypdfium2.
- Latencia y throughput: 35,5 segundos por pagina en 8 vCPU Intel Xeon a 2,2 GHz con ONNX Runtime 1.32.0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| granite-docling-v2-500m-onnx-int8 (este) | 500 M | ONNX int8 | no disponible | Apache 2.0 | Conversion documental a DocLang en CPU |
| granite-docling-v2-500m (base IBM) | 500 M | safetensors (PyTorch) | no disponible | Apache 2.0 | Conversion documental a DocLang, requiere PyTorch |
| fp32 ONNX (referencia de la evaluacion) | 500 M | ONNX fp32 | no disponible | Apache 2.0 | Misma tarea, 2,5 GB, 14,9 tokens/s |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de conversion documental (por ejemplo, variantes de Docling o modelos OCR especializados) ni de sus especificaciones, por lo que no se incluyen.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por IBM; las capacidades y limites son los del modelo original.
- Solo se exporto la ruta del conector grueso; el enrutador de densidad y la ruta fina no estan incluidos, por lo que el comportamiento puede diferir del modelo original en documentos con layout complejo.
- Solo se evaluo el prompt de tablas; el rendimiento con otros prompts no se midio.
- 7 de 24 paginas no son identicas a fp32: las diferencias son detalles de texto menor, pero implican que la salida no es determinista respecto a la referencia en todos los casos.
- La cuantizacion 4-bit con redondeo simple mostro fallos graves (cifras inventadas, celdas desplazadas, tablas eliminadas); no se recomienda reducir mas la precision sin validacion.
- Riesgo de alucinacion en cifras y referencias: aunque la evaluacion sobre tablas financieras es favorable, no hay garantia de fidelidad en todos los documentos; se recomienda verificacion en produccion.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion a IBM.
- El modelo esta pensado para CPU; no hay mediciones de latencia en GPU ni de despliegue con vLLM, llama.cpp, Ollama o TGI (formatos no soportados por esta conversion ONNX).
- Fecha de creacion del repositorio: 2026-12-09; descargas y likes registrados: 0, lo que indica escasa validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/shhossain/granite-docling-v2-500m-onnx-int8
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- ONNX Runtime: https://onnxruntime.ai
