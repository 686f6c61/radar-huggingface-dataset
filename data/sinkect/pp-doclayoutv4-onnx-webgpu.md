# sinkect/PP-DocLayoutV4-ONNX-WebGPU

## Resumen

PP-DocLayoutV4-ONNX-WebGPU es una conversión del modelo de análisis de maquetación documental PP-DocLayoutV4 de PaddlePaddle, publicada por el usuario sinkect. No es un modelo de lenguaje, sino un modelo de visión para detección de regiones y elementos de maquetación en imágenes de documentos (títulos, párrafos, tablas, figuras, etc.). El objetivo de esta versión concreta es hacer que el modelo oficial funcione con el proveedor de ejecución WebGPU de onnxruntime-web, lo que permite ejecutar el análisis de maquetación directamente en el navegador.

El problema que resuelve es técnico y muy acotado: el ONNX oficial falla al crear una sesión WebGPU porque dos operaciones de cálculo de formas convierten int64 a double, tipo no soportado por WebGPU. Esta versión parchea únicamente esos nodos para operar en float32, sin modificar los pesos, de modo que las salidas son idénticas al modelo oficial. Es relevante para desarrolladores que quieran integrar análisis de maquetación documental en aplicaciones web sin backend.

El repositorio es pequeño (0,1 GB), está licenciado bajo Apache-2.0 (heredada de PP-DocLayoutV4) y se distribuye en formato ONNX. No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para layout documental, derivado de PP-DocLayoutV4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el repo base se etiqueta como quantized) |
| Idiomas soportados | no disponible (el análisis de layout es en gran medida independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx |
| Modelo base | PaddlePaddle/PP-DocLayoutV4_onnx |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un modelo de visión para análisis de maquetación documental (document layout analysis), derivado de PP-DocLayoutV4 de PaddlePaddle, que forma parte del ecosistema PaddleOCR. El repositorio no documenta el número de parámetros, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste fino específicas.

La modificación introducida por el autor es exclusivamente de compatibilidad: dos operaciones de cálculo de formas que en el modelo oficial convierten int64 a double se reescriben en float32 (mediante el script `patch_v4_double.py`), ya que WebGPU no soporta el tipo double. No se alteran los pesos y, según el autor, las salidas son idénticas a las del modelo oficial. Las entradas, salidas y el preprocesamiento son los mismos que en la release oficial (definidos en `inference.yml`).

## Capacidades

- Detección y clasificación de regiones de maquetación en imágenes de documentos (análisis de layout).
- Identificación de elementos como títulos, párrafos, tablas, figuras y otros componentes de página, según el esquema del modelo base PP-DocLayoutV4.
- Ejecución en navegador mediante onnxruntime-web con el proveedor WebGPU.
- Compatibilidad de entradas, salidas y preprocesamiento con el modelo oficial, lo que facilita sustituirlo en pipelines existentes.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Análisis de maquetación en el navegador: procesar PDF o imágenes de documentos escaneados directamente en el cliente con WebGPU, sin enviar los documentos a un servidor, lo que mejora la privacidad y reduce costes de backend.
- Preprocesamiento para pipelines de OCR: detectar regiones de texto, tablas y figuras antes de aplicar OCR, de modo que el OCR se ejecute por bloques y con orden de lectura correcto.
- Extracción estructurada de documentos: localizar tablas y figuras para dirigir su extracción o recorte y su posterior procesamiento.
- Digitalización de archivos en aplicaciones web: integrar el análisis de layout en herramientas de gestión documental que funcionan íntegramente en el navegador.
- Reconstrucción de orden de lectura: usar las regiones detectadas para ordenar el contenido de páginas complejas (informes, artículos, formularios) antes de su conversión a texto.
- Prototipado rápido y demos: al ejecutarse en WebGPU, permite demostraciones interactivas de análisis documental sin infraestructura de servidor.
- Sustitución directa en pipelines existentes de PP-DocLayoutV4: al mantener entradas, salidas y preprocesamiento, puede reemplazar al modelo oficial en entornos onnxruntime-web donde este último falla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente afirma que las salidas son idénticas a las del modelo oficial PP-DocLayoutV4, pero no se aportan métricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB, pero no se detalla el tamaño del modelo ni su consumo en memoria).
- GPU recomendadas: no disponible; al ejecutarse vía WebGPU, depende de la GPU y del navegador del cliente.
- Compatibilidad con GPU de consumo: el objetivo del repositorio es precisamente ejecutarse en navegador con WebGPU, lo que incluye GPU integradas y dedicadas compatibles con dicho proveedor; no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime-web con el proveedor WebGPU (caso principal documentado); también podría ejecutarse con otros runtimes ONNX, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Ejecución en navegador (WebGPU) | Disponibilidad |
|---|---|---|---|---|---|
| sinkect/PP-DocLayoutV4-ONNX-WebGPU | Layout documental | ONNX | apache-2.0 | Sí (parcheado para WebGPU) | Hugging Face |
| PaddlePaddle/PP-DocLayoutV4_onnx | Layout documental | ONNX | no disponible en la información | No (falla al crear sesión WebGPU según el autor) | Hugging Face |
| Otros modelos de layout de PaddleOCR | Layout documental | Paddle / ONNX | no disponible | no disponible | Ecosistema PaddleOCR |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión especializado en layout documental; no es un modelo de lenguaje y no genera texto ni razona.
- No se documentan sesgos conocidos, pero al ser un derivado de PP-DocLayoutV4 hereda las limitaciones del modelo base, que no se detallan en esta información.
- Riesgo de errores en la detección de regiones en documentos con maquetaciones atípicas, baja calidad de imagen o idiomas/escrituras no cubiertos por el entrenamiento original; no se aportan datos al respecto.
- La corrección aplicada afecta únicamente a la compatibilidad con WebGPU; si se usa otro proveedor de ejecución, conviene validar el comportamiento.
- El autor afirma que las salidas son idénticas al modelo oficial, pero no se aportan pruebas ni métricas que lo respalden más allá de la afirmación en la model card.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso; conviene revisar también la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinkect/PP-DocLayoutV4-ONNX-WebGPU
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- Documentación de onnxruntime-web (WebGPU): https://onnxruntime.ai/docs/tutorials/web/
