# Xylolabs/docling-layout-heron-CoreML

## Resumen

`Xylolabs/docling-layout-heron-CoreML` es la conversion a Core ML del modelo de analisis de maquetacion de documentos `docling-project/docling-layout-heron`, publicado por Xylolabs. El modelo original forma parte del ecosistema Docling (IBM) y resuelve la deteccion de regiones en paginas de documento: texto, titulos, tablas, imagenes y otras clases hasta un total de 17, con 11 etiquetadas en DocLayNet.

La version presentada aqui empaqueta los pesos en int8 (44 MB) para ejecutarse en el Neural Engine de Apple Silicon, con un Box AP de 68,7 frente a 68,9 del original en PyTorch FP32 sobre las 4.999 paginas del test split de DocLayNet v1.2. La relevancia practica esta en el consumo: 249 mJ por pagina en Neural Engine frente a 774 mJ de una build FP16 en GPU, con tiempos de 49,0 ms y 46,3 ms por pagina respectivamente en un Mac mini con Apple M4.

Esta orientado a pipelines de extraccion de documentos ejecutados en local sobre hardware Apple, donde se busca reducir consumo energetico sin sacrificar precision de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (detector de objetos end-to-end basado en transformer), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de 640 x 640 px |
| Tipos de cuantizacion | int8 (pesos del paquete Core ML, 44 MB) |
| Idiomas soportados | no disponible (modelo de vision independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML package (`.mlpackage`); el modelo base esta en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

Se trata de un detector RT-DETR v2, es decir, un detector de objetos end-to-end que combina un backbone convolucional con un decoder transformer y elimina la necesidad de post-procesado NMS. En esta version no se ha reentrenado el modelo: Xylolabs parte de `docling-project/docling-layout-heron` (revision `8f39ad3c0b4c`) y lo convierte a Core ML con cuantizacion int8 de los pesos, manteniendo la precision (68,7 frente a 68,9 de Box AP en DocLayNet v1.2).

No se dispone de detalles sobre el dataset de entrenamiento del modelo original (numero de tokens, composicion, tecnicas de ajuste) en la informacion proporcionada. La evaluacion publicada corresponde al test split de DocLayNet v1.2 con 4.999 paginas y las 11 clases etiquetadas en ese conjunto; las condiciones e intervalos del benchmark se documentan en `BENCHMARKS.md`.

## Capacidades

- Deteccion de regiones de maquetacion en paginas de documento: texto, titulos, tablas, imagenes y hasta 17 clases en total, de las cuales 11 estan etiquetadas en DocLayNet.
- Salida estructurada por deteccion: hasta 300 cajas (`boxes`, 1 x 300 x 4 en formato centro x, centro y, ancho, alto relativo a la pagina) y sus puntuaciones por clase (`logits`, 1 x 300 x 17 antes de sigmoid).
- Entrada de imagen RGB de 1 x 3 x 640 x 640 en FP16, redimensionada sin mantener la relacion de aspecto.
- Ejecucion en Neural Engine de Apple Silicon, con `computeUnits = .cpuAndNeuralEngine` en Swift.
- No incluye capacidades de texto, razonamiento, generacion, tool calling ni agentes: es exclusivamente un modelo de vision para deteccion.
- Independencia del idioma del documento: al ser un detector visual, no depende de tokenizacion ni de vocabulario textual.

## Casos de uso

- Digitalizacion de archivos administrativos en escritorios Apple: el modelo localiza tablas, titulos y bloques de texto en cada pagina escaneada y permite enrutar despues esas regiones a OCR o a extractores especificos, con 49 ms por pagina en un M4.
- Procesamiento por lotes de PDFs en Mac mini como servidor local: al consumir 249 mJ por pagina en Neural Engine, es adecuado para procesar miles de paginas al dia con un consumo energetico bajo.
- Preprocesado de pipelines Docling en local: el modelo identifica la estructura de la pagina antes de segmentarla, lo que permite alinear el reconocimiento de tablas y figuras con su posicion real en el documento.
- Extraccion de tablas en informes financieros ocientificos: la deteccion de regiones de tipo tabla permite recortar cada tabla y enviarla a un modelo de reconocimiento de estructura especifico.
- Indexacion de documentos para busqueda o RAG: al separar titulos, texto y figuras se pueden generar fragmentos con metadatos estructurales que mejoran la recuperacion.
- Aplicaciones de accesibilidad y lectura asistida: el modelo localiza el orden visual de los bloques en la pagina para generar descripciones o reflow textuales.
- Demos y prototipos de analisis de maquetacion en macOS/iOS sin infraestructura de servidor: el paquete Core ML se integra directamente en aplicaciones Swift.

## Benchmarks y rendimiento

Evaluacion sobre el test split de DocLayNet v1.2 (4.999 paginas, 11 clases etiquetadas). Velocidad y energia medidas en un Mac mini con Apple M4 y macOS 27.3, una pagina cada vez.

| Build | Ejecucion | Box AP | Tiempo por pagina | Energia por pagina |
|---|---|---:|---:|---:|
| Original, PyTorch FP32 | Servidor CPU | 68.9 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 68.7 | 49.0 ms | 249 mJ |
| Core ML FP16 | GPU | no disponible | 46.3 ms | 774 mJ |

La energia es la estimacion del propio chip para CPU, GPU, Neural Engine y memoria, incluyendo potencia en reposo; no cuenta la carga ni el redimensionado de la pagina. En la GPU este paquete int8 es mas lento y consume mas que en Neural Engine, segun indica la model card.

## Requisitos de hardware

- Hardware de destino: Apple Silicon con macOS 15 o posterior. La model card cita macOS 27.3 en las mediciones de rendimiento.
- Memoria: el paquete ocupa 44 MB con pesos int8; no se publica una estimacion de VRAM o memoria unificada necesaria para la inferencia.
- Aceleradores: Neural Engine, configurando `computeUnits` a `.cpuAndNeuralEngine` en Swift. En GPU el paquete es mas lento y menos eficiente.
- No cabe en GPU NVIDIA: es un paquete Core ML, no dispone de pesos GGUF ni safetensors en este repositorio.
- Despliegue: Core ML (coremltools, `MLModel` o `MLModelConfiguration` en Swift); el codigo de ejemplo `layout.py` usa `coremltools`, `pillow` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son herramientas de LLM.
- Latencia: 49,0 ms por pagina en Neural Engine y 46,3 ms por pagina en GPU FP16 en Mac mini con M4. No se publica throughput agregado en lotes.
- Consumo: 249 mJ por pagina en Neural Engine frente a 774 mJ por pagina en GPU FP16.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Box AP | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/docling-layout-heron-CoreML | RT-DETR v2 (Core ML, int8) | Core ML package | 68.7 (DocLayNet v1.2) | Apache-2.0 | 49.0 ms y 249 mJ por pagina en Neural Engine; 44 MB |
| docling-project/docling-layout-heron | RT-DETR v2 (PyTorch FP32) | PyTorch/safetensors | 68.9 (DocLayNet v1.2) | Apache-2.0 | Modelo base; requiere entorno PyTorch, no especifico de Apple |
| Core ML FP16 (misma familia) | RT-DETR v2 en Core ML FP16 | Core ML package | no disponible | Apache-2.0 | 46.3 ms y 774 mJ por pagina en GPU |
| Otros detectores de maquetacion | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa con alternativas en la informacion |

## Limitaciones y advertencias

- El modelo original se evaluo solo sobre DocLayNet v1.2; no hay datos publicados de generalizacion a esquemas documentales, idiomas o dominios fuera de ese conjunto.
- La deteccion solo cubre las clases para las que fue entrenado: en DocLayNet v1.2 estan etiquetadas 11 de las 17 clases definidas, de modo que algunas clases pueden tener precision no medida.
- La entrada se redimensiona a 640 x 640 sin mantener la relacion de aspecto, lo que puede distorsionar regiones muy pequeñas o documentos con proporciones extremas.
- El paquete esta restringido a Apple Silicon con macOS 15 o posterior; no es portable a Linux con GPU NVIDIA ni a entornos con CUDA.
- Hay que configurar `computeUnits` como `.cpuAndNeuralEngine` en Swift: en GPU el rendimiento empeora y sube el consumo.
- La primera carga tarda unos segundos porque macOS compila el paquete para Neural Engine.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni limites de resolucion mas alla de la entrada fija de 640 x 640.
- La licencia Apache-2.0 permite uso comercial; debe revisarse el archivo `NOTICE` del repositorio para las atribuciones requeridas.
- No es un modelo de lenguaje: no genera texto, no admite tool calling ni funciona como agente multiturno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/docling-layout-heron-CoreML
- Guia de Model Zoo run: https://modelzoo.xylolabs.com/m/docling-layout-heron-coreml/
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- Repositorio de la organizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Avisos de licencia: `NOTICE` (en el repositorio de Hugging Face)
