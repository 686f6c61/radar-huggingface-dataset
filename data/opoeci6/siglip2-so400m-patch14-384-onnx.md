# opoeci6/siglip2-so400m-patch14-384-onnx

## Resumen
Este repositorio contiene una conversion a ONNX del modelo SigLIP 2 `google/siglip2-so400m-patch14-384`, publicada por el usuario opoeci6 para su uso en la aplicacion VBLIS (busqueda local de imagenes basada en VLM). No se trata de un lanzamiento oficial de Google: los pesos son identicos al modelo original en fp32, pero la torre de vision y la torre de texto se han separado en dos grafos ONNX independientes (`vision.onnx` y `text.onnx`) exportados con el exportador dynamo de PyTorch, opset 18 y batch dinamico.

SigLIP 2 es la segunda generacion de la familia SigLIP de Google, un modelo de contraste imagen-texto que sustituye la perdida softmax por una perdida sigmoide por pares. La variante so400m corresponde a una arquitectura ViT con aproximadamente 400 millones de parametros, parches de 14x14 y resolucion de entrada de 384x384, lo que la situa en el rango medio-alto de los encoders vision-lenguaje para clasificacion zero-shot y recuperacion multimodal.

La relevancia de esta conversion es practica: permite ejecutar el modelo con ONNX Runtime en CPU o GPU sin depender de PyTorch, algo util para aplicaciones de escritorio, pipelines de inferencia ligeros y despliegues donde el peso de la libreria de origen es un problema. El repositorio ocupa 4,6 GB e incluye los pesos en fp32 junto con tokenizer, configuracion y manifiesto de exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (ViT para vision + encoder de texto), contraste imagen-texto tipo SigLIP 2 |
| Parametros totales | no disponible (la variante so400m sugiere ~400M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (truncado en el export) |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, fp32) con pesos externos en `.onnx.data` |

## Arquitectura y entrenamiento
El modelo subyacente es SigLIP 2, una arquitectura de dos torres: una torre de vision basada en Vision Transformer con parches de 14x14 y entrada de 384x384 pixeles, y una torre de texto que produce embeddings de 1152 dimensiones. La similitud se calcula como `sigmoid(exp(logit_scale) * cosine + logit_bias)`, siguiendo la formulacion de SigLIP en lugar del softmax clasico de CLIP. La informacion proporcionada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Google, que no se incluye en esta ficha.

La conversion no modifica los pesos: se mantienen los valores fp32 del modelo fuente en la revision `e8e487298228002f3d8a82e0cd5c8ea9c567f57f`. Los cambios son puramente de empaquetado: separacion en dos grafos, exportacion con dynamo, ajuste de `allowzero=0` en todos los nodos `Reshape` (equivalente al original porque ninguna forma contiene un 0 literal) y salida de caracteristicas sin normalizar, que el usuario debe L2-normalizar antes de comparar. El autor reporta una comprobacion de paridad contra PyTorch con similitud coseno minima de 1.00000000 en 12 imagenes y 8 textos, lo que indica una conversion fiel a nivel numerico.

## Capacidades
- Clasificacion de imagenes zero-shot: emparejamiento imagen-texto mediante similitud coseno entre embeddings de 1152 dimensiones.
- Recuperacion imagen-texto y texto-imagen: busqueda semantica de imagenes por descripcion textual y viceversa.
- Generacion de embeddings multimodales: las dos torres producen vectores independientes que pueden indexarse y compararse.
- Procesamiento por lotes con batch dinamico en ambos grafos.
- Ejecucion en CPU o GPU via ONNX Runtime, sin dependencia de PyTorch en tiempo de inferencia.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de representacion, no un modelo generativo.
- Capacidades multilingues: no disponibles (el tokenizer se aplica sobre texto en minusculas y truncado a 64 tokens).

## Casos de uso
- Busqueda local de imagenes por descripcion textual: indexar los embeddings de vision de una fototeca y consultar con embeddings de texto; es el proposito original de VBLIS y el modelo encaja por su ventana de 64 tokens y su salida de 1152 dimensiones.
- Etiquetado automatico de imagenes: comparar cada imagen contra un conjunto de etiquetas candidatas y asignar la de mayor similitud, util para organizar archivos sin metadatos.
- Moderacion de contenido visual: clasificar imagenes contra categorias definidas textualmente, con la ventaja de que las categorias se pueden cambiar sin reentrenar.
- Filtrado zero-shot en pipelines de datos: descartar o priorizar imagenes de un dataset segun criterios textuales antes de un proceso costoso.
- Recomendacion visual: calcular similitud entre la imagen consultada y un catalogo de imagenes ya vectorizadas para sugerir productos o contenidos similares.
- Despliegue en aplicaciones de escritorio o edge: al ejecutarse con ONNX Runtime en CPU, permite integrar busqueda multimodal en herramientas locales sin GPU dedicada.
- Prototipado rapido de clasificadores: sustituir un clasificador entrenado por consultas textuales durante la fase de exploracion de un producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la comprobacion de paridad del autor: similitud coseno minima de 1.00000000 entre ONNX Runtime 1.24.3 (CPU) y PyTorch sobre 12 imagenes y 8 textos. No se aportan cifras de latencia ni de throughput.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos suman aproximadamente 4,5 GB en fp32 (2,83 GB para la torre de texto y 1,71 GB para la de vision), por lo que se necesita ese orden de memoria si se cargan ambos grafos en GPU.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp32; A100, H100 o RTX 4090 ofrecen margen amplio, y una RTX 3060 de 12 GB o similar es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para fp32; no se publican variantes cuantizadas que reduzcan el requisito.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| siglip2-so400m-patch14-384-onnx (este) | no disponible (~400M por nombre) | 64 tokens | Apache 2.0 | ONNX fp32 | Conversion no oficial, dos grafos, salida sin normalizar |
| google/siglip2-so400m-patch14-384 | no disponible (~400M por nombre) | no disponible en esta ficha | Apache 2.0 | safetensors (PyTorch) | Modelo original de Google, referencia de paridad |
| CLIP ViT-L/14 | no disponible en esta ficha | 77 tokens | Licencia de OpenAI (no verificada aqui) | PyTorch | Alternativa clasica de contraste imagen-texto; no se dispone de datos comparativos en la informacion |

No se dispone de resultados de benchmarks que permitan comparar rendimiento entre estas opciones dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Es una conversion no oficial: no cuenta con el respaldo de Google y cualquier incidencia debe reportarse al autor del repositorio, no al modelo original.
- Las salidas son caracteristicas sin normalizar; es obligatorio aplicar normalizacion L2 antes de calcular similitudes, de lo contrario los resultados son incorrectos.
- El texto se trunca a 64 tokens y se pasa a minusculas; descripciones largas o con matices de capitalizacion pueden perder informacion.
- El modelo solo produce embeddings: no genera texto ni razona, por lo que no sirve para tareas generativas.
- No se publican datos sobre sesgos, composicion del dataset ni evaluaciones de robustez; se heredan los del modelo original, no documentados en esta ficha.
- Riesgo de alucinacion en el sentido de falsos positivos en la clasificacion zero-shot: etiquetas semanticamente cercanas pueden confundirse.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar la licencia y los terminos del modelo original en su repositorio.
- El repositorio tiene 26 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula; conviene ejecutar pruebas de paridad propias antes de usarlo en produccion.
- El autor advierte que la exportacion falla si alguna forma de `Reshape` contiene un 0 literal; no afecta al uso, pero es relevante si se intenta reexportar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/opoeci6/siglip2-so400m-patch14-384-onnx
- Modelo original: https://huggingface.co/google/siglip2-so400m-patch14-384
- Proyecto VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
