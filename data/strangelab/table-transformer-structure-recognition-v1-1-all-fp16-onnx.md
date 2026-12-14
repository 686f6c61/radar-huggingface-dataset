# strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx

## Resumen

Table Transformer Structure Recognition v1.1 All en formato ONNX FP16 es una exportación optimizada del modelo de Microsoft para el reconocimiento de la estructura interna de tablas (filas, columnas y cabeceras) a partir de una imagen recortada de una tabla. El modelo original es un transformer de detección de objetos basado en DETR, adaptado por Microsoft Research al dominio de documentos, y esta versión la publica el usuario strangelab en Hugging Face con el objetivo de reducir el peso del grafo y facilitar el despliegue en CPU.

La aportación principal de esta ficha no es un nuevo modelo, sino una compresión: almacena los tensores de pesos grandes en FP16 y los convierte a FP32 en tiempo de inferencia, reduciendo el grafo ONNX de 115,9 MB a 58,3 MB. Según el autor, la reconstrucción de celdas es idéntica a la del export FP32 público y al checkpoint original de PyTorch en las 37 tablas digitales de ICDAR-2013.c evaluadas, con una latencia mediana en CPU de 144 ms frente a los 142 ms del FP32.

Es relevante para pipelines de extracción de datos de PDF donde el coste de descarga y el tamaño del contenedor importan, y donde no se dispone de GPU. No es un modelo generativo ni multimodal general: es un detector de estructura tabular especializado, pensado para combinarse con una capa de texto PDF u OCR y con el postprocesador de Microsoft para reconstruir la tabla completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos tipo DETR (Table Transformer), exportado a ONNX |
| Parametros totales | no disponible (grafo ONNX de 58,3 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a lado largo configurable, 1.000 px en la evaluacion) |
| Tipos de cuantizacion | FP16 para tensores grandes con cast a FP32 en inferencia; se compara con export FP32 de 115,9 MB |
| Idiomas soportados | no disponible (no procesa texto; depende del OCR o de la capa de texto PDF) |
| Licencia | MIT |
| Formato de pesos | ONNX de archivo unico (`model.onnx`) con `config.json` auxiliar |

## Arquitectura y entrenamiento

El modelo base es `microsoft/table-transformer-structure-recognition-v1.1-all`, un transformer con codificador de imagenes y decodificador de consultas de objetos al estilo DETR, entrenado por Microsoft Research para detectar la estructura de tablas: filas, columnas, cabeceras de columna y cabeceras de fila, ademas de la region global de la tabla. La salida son logits de clase y cajas normalizadas (coordenadas de centro y tamano) sobre el recorte de imagen de entrada.

Esta version concreta no reentrena el modelo: es una reexportacion a ONNX con los tensores grandes almacenados en FP16 y convertidos a FP32 durante la ejecucion, manteniendo la numeracion de clases y el preprocesado (media y desviacion tipica de ImageNet, redimensionado por lado largo) en `config.json`. El autor declara que la reconstruccion de celdas es identica a la del checkpoint PyTorch original y al export FP32 publico de KavayaM Technologies en las 37 tablas de ICDAR-2013.c, siempre que se use la misma capa de texto PDF y el mismo postprocesador de Microsoft. No se documentan en la informacion disponible los detalles del entrenamiento original (numero de tokens, composicion del dataset, RLHF), que corresponden a la model card de Microsoft.

## Capacidades

- Deteccion de estructura tabular en imagenes recortadas: filas, columnas, cabecera de columna, cabecera de fila y region de tabla.
- Salida de cajas normalizadas (centro y tamano) con etiquetas de clase y probabilidades, listas para postprocesar.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Integracion con el postprocesador de Microsoft para reconstruir la rejilla de celdas a partir de las cajas detectadas.
- Combinable con una capa de texto PDF o con un motor OCR para asignar contenido textual a cada celda.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision para deteccion de objetos.
- Capacidades multilingues: no aplica al modelo en si; el idioma dependera del OCR o de la capa de texto que se le acople.

## Casos de uso

- Extraccion de tablas de informes financieros en PDF: se recorta cada tabla, se pasa por este modelo para obtener filas y columnas, y se cruza con la capa de texto del PDF para reconstruir la tabla como CSV o JSON. El modelo es adecuado porque su latencia en CPU (144 ms medianos) permite procesar lotes grandes sin GPU.
- Digitalizacion de facturas y albaranes: deteccion de cabeceras y lineas de detalle para mapear importes y conceptos a un esquema contable. La deteccion de cabecera de fila y columna facilita la asignacion de etiquetas.
- Pipelines de ingesta documental en contenedores ligeros: al ocupar 58,3 MB el grafo ONNX, cabe en imagenes Docker pequenas y en entornos serverless con limites de tamano estrictos, donde un export FP32 de 115,9 MB resulta incomodo.
- Enriquecimiento de buscadores documentales: convertir tablas de PDF escaneados o nativos en estructuras consultables para indexar celdas y permitir busquedas por columna o por valor.
- Automatizacion de extraccion en entornos sin GPU: estaciones de trabajo, portatiles o servidores de bajo coste donde solo hay CPU; el modelo esta pensado y medido precisamente en ese escenario.
- Preprocesado para modelos de lenguaje: generar representaciones estructuradas de tablas que luego se inyectan como contexto en un LLM para tareas de analisis o respuesta a preguntas sobre documentos.
- Control de calidad de digitalizacion: comparar la estructura detectada con la esperada para detectar tablas mal escaneadas o recortes incorrectos antes de un OCR costoso.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Evaluacion sobre 37 recortes de tablas digitales de ICDAR-2013.c con la misma capa de texto PDF y el mismo postprocesador.

| Metrica | Este modelo (FP16 ONNX) | Export FP32 ONNX publico |
|---|---:|---:|
| Descarga del grafo ONNX | 58,3 MB | 115,9 MB |
| Celdas numericas anotadas en coordenadas correctas | 1.827 / 2.020 | 1.827 / 2.020 |
| Latencia mediana en CPU (extension de 24 documentos) | 144 ms | 142 ms |

El autor indica que los tres modelos comparados (este FP16, el FP32 publico y el checkpoint PyTorch de Microsoft) producen celdas reconstruidas identicas en las 37 tablas. La extension de 24 documentos se midio con lado largo de 1.000 px, siguiendo las instrucciones del export ONNX publico. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; en GPU, el grafo de 58,3 MB en FP16 mas activaciones ocupa del orden de unos cientos de MB, aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); el modelo esta optimizado y medido para CPU, por lo que no se documentan requisitos de GPU especificos.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, dado el tamano reducido del grafo; tambien funciona sin GPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), con `onnxruntime` y `huggingface_hub` para descargar el modelo; compatible con cualquier runtime que ejecute ONNX.
- Latencia y throughput estimados: 144 ms medianos por recorte de tabla en CPU (extension de 24 documentos, lado largo 1.000 px); el throughput dependera del numero de nucleos y del tamano de los recortes.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx | Grafo ONNX 58,3 MB (FP16) | Imagen recortada, lado largo configurable (1.000 px en la evaluacion) | 1.827/2.020 celdas correctas; 144 ms en CPU | MIT | Hugging Face |
| kavayam/table-transformer-structure-recognition-v1.1-all-onnx | Grafo ONNX 115,9 MB (FP32) | Igual | 1.827/2.020 celdas correctas; 142 ms en CPU | no disponible en la informacion | Hugging Face |
| microsoft/table-transformer-structure-recognition-v1.1-all | Checkpoint PyTorch original | Igual | Mismas celdas reconstruidas segun el autor; requiere PyTorch | MIT (modelo base) | Hugging Face |

La diferencia practica entre las tres opciones es el tamano del artefacto y el runtime: el FP16 ONNX reduce a la mitad la descarga sin perdida observable en la metrica de celdas, a costa de una latencia marginalmente superior (144 frente a 142 ms) por el cast a FP32 en inferencia.

## Limitaciones y advertencias

- Solo procesa recortes de tabla ya localizados; no detecta tablas dentro de una pagina completa. Hay que recortar o detectar previamente cada tabla.
- Requiere una capa de texto PDF o un OCR externo para asignar contenido a las celdas; el modelo solo devuelve geometria y etiquetas de estructura.
- La evaluacion se limita a 37 tablas digitales de ICDAR-2013.c y a una extension de 24 documentos; no hay datos publicados sobre tablas escaneadas de baja calidad, tablas rotadas o layouts muy irregulares.
- El autor no verifica de forma independiente las metricas declaradas (`verified: false` en el model-index).
- Al ser una reexportacion, hereda los sesgos y errores del checkpoint original de Microsoft; no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir cajas espurias o fusionar filas y columnas en tablas con lineas discontinuas o celdas combinadas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base de Microsoft y del export intermedio de KavayaM Technologies.
- El preprocesado (media, desviacion tipica, redimensionado) debe replicarse exactamente segun `config.json`; desviarse de el degrada la deteccion.
- No soporta texto multilingue por si mismo; el rendimiento linguistico dependera del OCR o de la capa de texto acoplada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx
- Model card con mediciones y limitaciones: https://huggingface.co/strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx/blob/5b2858f63adff5f465fc67169166152216c72a16/README.md
- Modelo base de Microsoft: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Export ONNX FP32 de referencia: https://huggingface.co/kavayam/table-transformer-structure-recognition-v1.1-all-onnx
- Codigo de postprocesado de Microsoft: https://github.com/microsoft/table-transformer
- Dataset ICDAR-2013.c: https://huggingface.co/datasets/bsmock/ICDAR-2013.c
