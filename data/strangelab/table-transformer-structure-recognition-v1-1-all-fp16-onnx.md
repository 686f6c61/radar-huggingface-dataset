# strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx

## Resumen

Table Transformer structure recognition v1.1 All es un modelo de deteccion de objetos especializado en reconocer la estructura interna de tablas: filas, columnas, cabeceras y celdas delimitadas. Lo desarrolla originalmente Microsoft Research, y esta version concreta la publica el usuario strangelab como una exportacion ONNX compacta en FP16 del checkpoint oficial `microsoft/table-transformer-structure-recognition-v1.1-all`. El modelo no genera texto: recibe una imagen de tabla ya recortada y devuelve cajas delimitadoras normalizadas con una etiqueta de clase para cada elemento estructural.

El problema que resuelve es el de la extraccion de tablas en pipelines de digitalizacion de documentos. Una vez detectada y recortada una tabla en una pagina PDF, este modelo identifica donde estan sus filas, columnas y cabeceras, de modo que un postprocesador puede reconstruir la matriz de celdas y cruzarla con la capa de texto del PDF o con el resultado de un motor OCR. Es relevante para proyectos de extraccion documental porque sustituye a heuristicas de lineas y proyecciones por un detector entrenado, y porque esta variante reduce el peso del artefacto de 115,9 MB a 58,3 MB sin cambiar las predicciones.

La arquitectura es un transformer de deteccion (DETR) adaptado a tablas, con backbone ResNet y un decodificador de consultas de objetos. Esta exportacion concreta es un grafo ONNX de un solo fichero que almacena los tensores grandes en FP16 y los convierte a FP32 durante la inferencia, pensado para ejecutarse en CPU con onnxruntime. No es un modelo de lenguaje: no tiene ventana de contexto, no admite prompts y no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos tipo DETR (Table Transformer), backbone ResNet y decodificador de consultas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrada con lado largo configurable, 1000 px en la evaluacion publicada |
| Tipos de cuantizacion | FP16 en almacenamiento de pesos con cast a FP32 en inferencia (exportacion ONNX); el checkpoint base de Microsoft esta en FP32 |
| Idiomas soportados | no aplica (procesa imagenes de tablas; el idioma depende del OCR o de la capa de texto que se le acople) |
| Licencia | MIT |
| Formato de pesos | ONNX de un solo fichero (`model.onnx`, 58,3 MB) mas `config.json` |

## Arquitectura y entrenamiento

El modelo base es un Table Transformer de Microsoft, una adaptacion de DETR al analisis de documentos. El backbone convolucional extrae caracteristicas de la imagen y un decodificador transformer con un conjunto fijo de consultas predice, para cada consulta, una etiqueta de clase y una caja delimitadora normalizada en coordenadas de centro y tamano. Las clases cubren elementos estructurales de tabla como fila, columna, cabecera de columna, cabecera de fila, celda delimitada y celda fusionada, ademas de la clase "sin objeto". La version v1.1 All se entreno sobre el conjunto de datos de estructura de tablas de PubTables-1M, el corpus publicado por el propio equipo de Microsoft.

Esta ficha corresponde a una exportacion, no a un reentrenamiento. El autor toma el checkpoint oficial, lo convierte a ONNX y almacena los tensores de pesos grandes en FP16, casteandolos a FP32 en tiempo de ejecucion para conservar la numerica del modelo original. El resultado es un grafo de 58,3 MB frente a los 115,9 MB de la exportacion FP32 publica de KavayaM Technologies. No se documenta en la informacion disponible ningun ajuste fino, destilacion ni cambio en los datos de entrenamiento respecto al modelo de Microsoft.

## Capacidades

- Deteccion de filas y columnas en imagenes de tablas recortadas, con cajas delimitadoras normalizadas.
- Deteccion de cabeceras de columna y de fila, lo que permite separar la fila de titulos del cuerpo de datos.
- Deteccion de celdas delimitadas y de celdas fusionadas, util para reconstruir la rejilla completa.
- Salida con logits por clase y cajas por consulta, mas umbral de confianza configurable y clase "sin objeto" para descartar predicciones vacias.
- Ejecucion en CPU mediante onnxruntime con el proveedor `CPUExecutionProvider`; el grafo tambien puede cargarse con otros proveedores de onnxruntime.
- Integracion con el postprocesador oficial de Microsoft para reconstruir la matriz de celdas a partir de las cajas detectadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de estructura.
- No procesa lenguaje natural ni tiene capacidades multilingues propias; el texto de las celdas debe venir de la capa de texto del PDF o de un OCR externo.

## Casos de uso

- Digitalizacion de facturas y albaranes: se recorta la tabla de lineas de cada documento, el modelo detecta filas, columnas y cabeceras, y el postprocesador cruza esas cajas con la capa de texto del PDF para producir una tabla estructurada exportable a CSV o JSON. Es adecuado porque la evaluacion publicada muestra una reconstruccion de celdas identica a la del checkpoint original de Microsoft.
- Extraccion de tablas financieras de informes anuales: en documentos con decenas de tablas por PDF, el modelo se aplica tabla a tabla tras un paso de deteccion, y su coste de 144 ms de mediana por tabla en CPU permite procesar lotes grandes en servidores sin GPU.
- Pipelines de ingestion documental en produccion: al ser un unico fichero ONNX de 58,3 MB con licencia MIT, se puede empaquetar dentro de un contenedor ligero y ejecutar en el mismo servicio que el OCR, reduciendo dependencias de PyTorch y el tamano de la imagen.
- Procesamiento en el borde o en entornos sin GPU: al ejecutarse con onnxruntime en CPU, encaja en estaciones de trabajo modestas o en servicios serverless con limites de memoria ajustados, donde cargar un checkpoint PyTorch completo seria costoso.
- Normalizacion de tablas cientificas y tecnicas: la deteccion de cabeceras de fila y columna permite reconstruir tablas con encabezados en ambos ejes, habituales en articulos y documentacion tecnica, antes de volcar los datos a una base de datos.
- Extraccion de tablas en sistemas de gestion documental con requisitos de trazabilidad: al mantener predicciones identicas al modelo de Microsoft, se puede auditar el resultado contra la implementacion de referencia y documentar que la cuantizacion no altera la salida.
- Preprocesado para motores de busqueda documental: convertir tablas en texto estructurado indexable, de modo que las busquedas recuperen valores concretos de celdas en lugar de paginas completas.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre 37 recortes de tablas digitales del conjunto ICDAR-2013.c, comparando este grafo compacto, la exportacion ONNX FP32 publica y el checkpoint PyTorch de Microsoft.

| Metrica | Este modelo (FP16 ONNX) | ONNX FP32 publico | PyTorch de Microsoft |
|---|---|---|---|
| Celdas reconstruidas identicas en los 37 recortes | Si | Si | Si (referencia) |
| Celdas numericas anotadas en la coordenada correcta | 1827 de 2020 | 1827 de 2020 | 1827 de 2020 |
| Mediana de tiempo de inferencia en CPU (lado largo 1000 px, extension de 24 documentos) | 144 ms | 142 ms | no disponible |
| Tamano del artefacto | 58,3 MB | 115,9 MB | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar de deteccion (mAP, precision y recall por clase) para esta exportacion concreta. Las cifras anteriores miden concordancia con el modelo original y latencia, no calidad absoluta frente a otros detectores.

## Requisitos de hardware

- VRAM: no requiere GPU; el grafo esta pensado para `CPUExecutionProvider`. En GPU, el consumo de memoria es bajo por el tamano del modelo (decenas de MB de pesos mas activaciones de una imagen), pero no se publican cifras.
- GPU recomendadas: no disponibles; cualquier GPU compatible con onnxruntime (CUDA o TensorRT) puede ejecutar el grafo, aunque el caso de uso declarado es CPU.
- Cabe en cualquier equipo consumer: el fichero de 58,3 MB se carga en memoria RAM sin problema en portatiles y en contenedores con poca memoria.
- Opciones de despliegue: onnxruntime (Python, C++, C# y otros bindings), con `CPUExecutionProvider` como configuracion documentada. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia: mediana de 144 ms por recorte de tabla en CPU con lado largo de 1000 px, frente a 142 ms del export FP32 publico, segun la evaluacion del autor. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx | Detector de estructura de tabla | no disponible | Imagen de tabla recortada | MIT | ONNX FP16, 58,3 MB | Esta ficha; predicciones identicas al modelo de Microsoft segun el autor |
| kavayam/table-transformer-structure-recognition-v1.1-all-onnx | Detector de estructura de tabla | no disponible | Imagen de tabla recortada | no disponible en la informacion | ONNX FP32, 115,9 MB | Exportacion publica de referencia; misma salida, el doble de tamano |
| microsoft/table-transformer-structure-recognition-v1.1-all | Detector de estructura de tabla | no disponible | Imagen de tabla recortada | MIT | PyTorch (safetensors/bin) | Checkpoint original; requiere PyTorch y es la referencia de calidad |
| microsoft/table-transformer-detection | Detector de tablas | no disponible | Imagen de pagina completa | MIT | PyTorch | Tarea distinta: localiza tablas en la pagina, no su estructura interna; se usa como paso previo |

## Limitaciones y advertencias

- Solo procesa tablas ya recortadas: no localiza tablas dentro de una pagina completa. Para un PDF completo hace falta un paso previo de deteccion o de recorte.
- No extrae el texto de las celdas: la reconstruccion del contenido depende de la capa de texto del PDF o de un OCR externo, y los errores de ese paso no los corrige el modelo.
- La evaluacion publicada se limita a 37 recortes de ICDAR-2013.c y a una extension de 24 documentos; es una muestra pequena y no cubre dominios como formularios manuscritos, tablas rotadas o escaneos de baja calidad.
- El autor no publica mAP ni metricas de precision y recall por clase para esta exportacion, solo concordancia con el modelo original y latencia.
- La cuantizacion FP16 con cast a FP32 preserva la numerica en la evaluacion realizada, pero no se documenta una comparacion exhaustiva en todos los dominios de entrada.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si puede producir cajas espurias o fusionar filas y columnas en tablas con lineas tenues, bordes ausentes o celdas muy irregulares.
- No se documentan sesgos demograficos ni linguisticos porque el modelo no procesa lenguaje; el sesgo relevante es de dominio, ligado a la distribucion de PubTables-1M.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene conservar el aviso de copyright del autor original y del exportador.
- Para produccion, el umbral de confianza de 0,5 que aparece en el ejemplo de la model card es un valor de partida, no un valor calibrado para todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx
- Modelo base de Microsoft: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Exportacion ONNX FP32 de referencia: https://huggingface.co/kavayam/table-transformer-structure-recognition-v1.1-all-onnx
- Codigo de postprocesado de Microsoft: https://github.com/microsoft/table-transformer
- Conjunto de evaluacion ICDAR-2013.c: https://huggingface.co/datasets/bsmock/ICDAR-2013.c
