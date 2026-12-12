# Younicorn/jina-clip-v1-ONNX

## Resumen

jina-clip-v1-ONNX es una redistribución en formato ONNX del modelo multimodal jinaai/jina-clip-v1, desarrollado originalmente por Jina AI y republicado por el usuario Younicorn. Se trata de un modelo CLIP que proyecta imágenes y texto a un espacio latente compartido, lo que permite tareas de recuperación cruzada entre modalidades (búsqueda de imágenes por texto y viceversa), clasificación zero-shot y generación de embeddings multimodales.

El valor anadido de esta publicación no está en el modelo en sí, sino en el empaquetado: ofrece los grafos ONNX del encoder visual y del encoder de texto en cinco precisiones distintas (fp16, fp8, int16, q8f16 y yd-q4sf16), con pesos externos adjuntos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de conversión. Esto facilita el despliegue en entornos heterogéneos, desde GPUs de consumo hasta CPU, WebGPU y NPU.

La relevancia actual es práctica: permite integrar un CLIP multilingüe (el modelo base de Jina soporta texto en varios idiomas, incluido el castellano) en aplicaciones de búsqueda multimodal con un coste de VRAM que va desde los 585 MB de la variante de 4,5 bits hasta los 1.235 MB de fp16, medidos sobre una RTX 4070 Ti. El repositorio ocupa 1,4 GB en total por incluir todas las precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (encoder visual + encoder de texto, transformer de doble torre); grafos exportados a ONNX |
| Parametros totales | no disponible (el modelo base jinaai/jina-clip-v1 no declara el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos 8 bits, computo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponible en la model card de esta republicacion; el modelo base de Jina esta orientado a uso multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es jinaai/jina-clip-v1, un CLIP de doble torre que alinea representaciones de imagen y texto mediante un objetivo contrastivo. Esta republicacion no entrena nada: exporta los grafos del modelo base a ONNX en varias precisiones y los publica junto con sus pesos externos. Los grafos float32 de referencia no se publican; las variantes cuantizadas se construyen a partir de ellos y las que perdian calidad fueron descartadas segun indica el autor.

Las precisiones disponibles difieren en el esquema de cuantizacion: fp16 usa pesos y computo en float16; fp8 emplea pesos y activaciones FP8 E4M3 (W8A8); int16 combina activaciones int16 con pesos int8 (A16W8), orientado a NPU; q8f16 mantiene pesos de 8 bits con computo float16; y yd-q4sf16 es un esquema propietario del autor ("Youni Dynamic") de 4,5 bits de media con computo float16. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio latente compartido.
- Recuperacion cruzada texto-imagen e imagen-texto (zero-shot retrieval).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Extraccion de caracteristicas visuales y textuales para pipelines de similitud.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Seleccion de precision segun el hardware objetivo (GPU, CPU, NPU, navegador).
- No es un modelo generativo de texto: no produce lenguaje, solo representaciones vectoriales.

## Casos de uso

- Busqueda de imagenes por descripcion textual: se indexan los embeddings de un catalogo de imagenes con el grafo visual y se consulta con el embedding del texto de busqueda; la variante q8f16 (839 MB de VRAM) es adecuada para servidores modestos.
- Moderacion y etiquetado automatico de contenido visual: clasificacion zero-shot contra un conjunto de categorias definidas como prompts, sin reentrenamiento, usando fp16 cuando se prioriza la precision (top1 92,80 % en cifar10).
- Sistemas de recomendacion visual: calculo de similitud entre imagenes de producto y descripciones o consultas de usuario en tiempo real, aprovechando el throughput medido de hasta 295 items/s en yd-q4sf16 sobre una RTX 4070 Ti.
- Despliegue en navegador: la variante q8f16 soporta wasm y WebGPU, lo que permite busqueda multimodal local en el cliente sin enviar imagenes al servidor.
- Procesamiento en dispositivos con NPU: la variante int16 (A16W8) esta pensada para aceleradores de inference en el borde, con calidad casi identica a fp16 (top1 92,40 % en cifar10).
- Deduplicacion y organizacion de fototecas: generacion de embeddings de imagen para agrupar o detectar duplicados por similitud coseno, con la variante de menor huella (yd-q4sf16, 585 MB de VRAM) si el volumen es alto.
- Filtrado semantico en pipelines de datos: seleccion de imagenes que casan con criterios textuales antes de un entrenamiento o anotacion, integrable en cualquier programa ONNX Runtime.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo indicacion. La calidad se expresa como top1 en clasificacion zero-shot.

| Precision | Tamano | Calidad (cifar10 / stl10, top1) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 446 MB | 92,80 % / 97,40 % | 293,6 items/s | 1.235 MB |
| fp8 | 225 MB | 92,20 % / 97,00 % | no disponible | no disponible |
| int16 | 298 MB | 92,40 % / 97,40 % | no disponible | no disponible |
| q8f16 | 260 MB | 92,60 % / 97,40 % | 278,5 items/s | 839 MB |
| yd-q4sf16 | 140 MB | 91,00 % / 97,00 % | 295,0 items/s | 585 MB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares por parte del autor.

## Requisitos de hardware

- VRAM de inferencia: entre 585 MB (yd-q4sf16) y 1.235 MB (fp16) medidos en la RTX 4070 Ti; fp8, int16 y q8f16 no tienen cifra de VRAM publicada salvo q8f16 (839 MB).
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor valida sobre RTX 4070 Ti. Para fp8 se requiere hardware FP8 (CUDA o TensorRT con soporte correspondiente).
- GPU de consumo: si, cabe holgadamente en cualquier GPU consumer moderna; el modelo completo en fp16 ocupa menos de 1,3 GB de VRAM.
- CPU: las variantes q8f16 y yd-q4sf16 incluyen rutas CPU y wasm; int16 esta orientada a NPU.
- Despliegue: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js), WebGPU para navegador, TensorRT para fp8.
- Throughput: 278,5 a 295,0 items/s en las variantes con medicion; la diferencia entre precisiones es pequena, por lo que la eleccion puede basarse en VRAM y calidad mas que en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jina-clip-v1-ONNX (esta ficha) | no disponible | no disponible | ONNX multi-precision | apache-2.0 | Republicacion cuantizada del modelo de Jina |
| jinaai/jina-clip-v1 | no disponible | no disponible | safetensors (formato original) | apache-2.0 | Modelo base; requiere conversion a ONNX para despliegue ligero |
| CLIP de OpenAI (familia) | no disponible | 77 tokens de texto (tipico en CLIP) | PyTorch / ONNX | MIT | Referencia historica de la arquitectura; menos orientado a multilingue |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada; la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo embeddings. No debe evaluarse con benchmarks de generacion.
- La model card no detalla sesgos del modelo base ni del proceso de cuantizacion; se desconoce el impacto de cada precision en dominios distintos de cifar10 y stl10.
- La variante yd-q4sf16 pierde calidad de forma apreciable frente a fp16 (91,00 % frente a 92,80 % en cifar10); para tareas sensibles conviene validar con datos propios.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir la conversion o auditar la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y lo mantiene un usuario individual, no Jina AI; no hay garantia de mantenimiento ni de soporte.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base jinaai/jina-clip-v1, ya que esta republicacion hereda su licencia.
- No se declaran idiomas soportados en esta model card; el comportamiento multilingue depende del modelo base y no esta verificado aqui.
- El tamano del repositorio (1,4 GB) incluye todas las precisiones; descargar solo los ficheros de la variante necesaria para ahorrar espacio y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/jina-clip-v1-ONNX
- Modelo base: https://huggingface.co/jinaai/jina-clip-v1
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
