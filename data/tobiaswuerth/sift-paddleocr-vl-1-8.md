# tobiaswuerth/sift-paddleocr-vl-1.8

## Resumen
`sift-paddleocr-vl-1.8` es un empaquetado en ONNX de PaddleOCR-VL-1.8, un modelo de vision-language orientado a lectura de documentos, publicado por el usuario `tobiaswuerth`. No es un entrenamiento nuevo: el autor toma los pesos de PaddlePaddle/PaddleOCR-VL-1.8 (revision `7ce6ff8e4aac449e61f6086641912161b09216ae`) y reescribe la aritmetica del modelo como grafos ONNX, separando la parte de vision del decodificador.

La finalidad del paquete es servir como motor de lectura del buscador local `sift`, que convierte imagenes de tablas, graficos y formulas en Markdown y LaTeX, procesando varias regiones en paralelo. Se distribuye en dos variantes: `graphs.cpu/` con pesos en 32 bits y `graphs.gpu/` con pesos en 16 bits, junto con `tokenizer.json`, `package.json` y un `reference.json` de verificacion.

Es relevante para desarrolladores que quieran ejecutar OCR multimodal en local sin depender de PyTorch, usando ONNX Runtime y verificando la integridad de cada carga mediante el nombre-hash del paquete (`5d3af948e157eabb06377e8df063a0ed935c3996d314b441ed272d9ba922b1dd`). El repositorio ocupa 5,4 GB y se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo vision-language base, exportado a grafos ONNX separados de vision y decodificador) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 32 bits (grafos CPU) y en 16 bits (grafos GPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `graphs.cpu/` y `graphs.gpu/`) |

## Arquitectura y entrenamiento
El paquete no entrena pesos nuevos; el autor indica explicitamente que "the weights were not trained further". El packer de `sift` lee los pesos del archivo publicado y escribe la aritmetica del modelo como grafos ONNX: la parte de vision por un lado y el decodificador como un unico paso sobre muchas regiones, con el estado de cada region entrando y saliendo del grafo (`seat`, `fold`, `stack` y `blank`). Los grafos de GPU convierten los pesos a 16 bits.

El paquete se organiza con `package.json` (receta con el tipo `reading`, tamanos del modelo y de las imagenes), `tokenizer.json` (tokenizer tal cual se publico) y `reference.json`, que contiene el texto que los grafos de 32 bits producen para una imagen de prueba y sirve de comprobacion en cada carga. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Conversion de imagenes de tablas, graficos y formulas a Markdown y LaTeX.
- Procesamiento de multiples regiones en paralelo en un mismo paso del decodificador.
- Tokenizacion incluida (`tokenizer.json`) para uso directo en pipelines ONNX Runtime.
- Verificacion de integridad criptografica del paquete mediante hash de contenidos y `reference.json`.
- Ejecucion en CPU (pesos 32 bits) y en GPU (pesos 16 bits).
- Capacidades adicionales de tool calling, agentes, razonamiento o multilingues: no disponibles en la informacion.

## Casos de uso
- Digitalizacion de tablas financieras: el modelo genera Markdown estructurado a partir de capturas o escaneos de tablas, apto para alimentar hojas de calculo o bases de datos; la salida en Markdown reduce el postprocesado.
- Extraccion de formulas academicas: convierte ecuaciones de papers en LaTeX reutilizable, lo que permite indexarlas o renderizarlas en webs tecnicas.
- Lectura de graficos en informes: transforma imagenes de graficos en descripciones textuales estructuradas que un buscador local puede indexar, como hace `sift` al empaquetar este modelo.
- Motor de OCR embebido en aplicaciones de escritorio: al estar en ONNX y ofrecer grafos CPU, puede integrarse en herramientas locales sin dependencias de PyTorch ni conexion a la nube.
- Indexacion de archivo documental: procesar lotes de imagenes de documentos con la variante GPU en 16 bits para mayor rendimiento y almacenar el texto extraido en un indice de busqueda.
- Verificacion de pipelines OCR en entornos regulados: el `reference.json` permite comparar la salida esperada de una imagen de prueba en cada carga, detectando pesos corruptos o cambios de runtime.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio ocupa 5,4 GB, repartido entre los grafos CPU (32 bits) y GPU (16 bits); el tamano en memoria de inferencia exacto no esta disponible.
- Variante `graphs.cpu/`: ejecutable en CPU mediante ONNX Runtime, sin GPU dedicada.
- Variante `graphs.gpu/`: pensada para GPU con pesos en 16 bits; modelos de GPU concretos no especificados.
- Opciones de despliegue: ONNX Runtime con los grafos incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Contexto | Rendimiento | Notas |
|---|---|---|---|---|---|
| sift-paddleocr-vl-1.8 | ONNX (CPU 32 bits / GPU 16 bits) | Apache-2.0 | No disponible | No disponible | Empaquetado verificado con hash y `reference.json` |
| PaddlePaddle/PaddleOCR-VL-1.8 | Formato original del publicador (no disponible) | Apache-2.0 | No disponible | No disponible | Modelo base, sin modificaciones de pesos |
| Alternativas de OCR multimodal | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion |

## Limitaciones y advertencias
- Es un empaquetado de terceros: el autor declara no estar afiliado ni respaldado por el publicador del modelo base.
- Los pesos no se han reentrenado; la calidad depende por completo de PaddleOCR-VL-1.8.
- El repositorio original carece de ficheros `LICENSE` y `NOTICE`; aqui se incluyen para cumplir Apache-2.0, pero conviene revisar los terminos del modelo base.
- Riesgo de alucinacion en la transcripcion de imagenes de baja calidad: no hay datos publicados sobre tasas de error.
- Idiomas soportados no disponibles; la model card no detalla cobertura linguistica.
- Sin datos de benchmarks ni de rendimiento; se recomienda validar contra `reference.json` y con muestras propias antes de produccion.
- El paquete esta disenado para el buscador `sift`; su uso fuera de ese contexto requiere respetar la estructura de `package.json` y los grafos.

## Enlaces
- https://huggingface.co/tobiaswuerth/sift-paddleocr-vl-1.8
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- https://github.com/tobiaswuerth/sift
