# opoeci6/siglip2-base-patch16-224-onnx

## Resumen

SigLIP2 base patch16-224 es un modelo de vision-lenguaje de tipo contraste (dual encoder) desarrollado originalmente por Google, disenado para tareas de clasificacion de imagenes zero-shot, retrieval imagen-texto y similitud semantica entre ambas modalidades. Esta ficha concreta, publicada por el usuario opoeci6, es una conversion no oficial a formato ONNX del modelo original `google/siglip2-base-patch16-224`, pensada para su integracion en la aplicacion VBLIS (busqueda local de imagenes basada en VLM).

La conversion separa el modelo en dos grafos ONNX independientes (torre de vision y torre de texto), mantiene los pesos originales en fp32 sin alteracion y anade un manifiesto `vblis_onnx.json` con los parametros de exportacion y los hashes SHA-256 de cada fichero. El resultado es un paquete de 1,5 GB que puede ejecutarse con ONNX Runtime en CPU o GPU sin dependencia de PyTorch en tiempo de inferencia.

Su relevancia practica radica en que permite desplegar un modelo de clasificacion zero-shot de imagenes en entornos donde PyTorch no esta disponible o donde se prefiere un runtime ligero y portable, manteniendo una paridad numerica practicamente exacta con el modelo original (cosine similarity de 1.00000000 en la comprobacion publicada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder transformer (torre de vision ViT + torre de texto), SigLIP2 |
| Parametros totales | no disponible (repo de 1,5 GB en fp32; desglose por torre no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (truncado fijo en la exportacion) |
| Tipos de cuantizacion | no disponible (exportacion unicamente en fp32) |
| Idiomas soportados | no disponible (el texto se procesa en minusculas; el modelo base es multilingue segun Google, pero no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, fp32, batch dinamico); pesos en `vision.onnx.data` y `text.onnx.data` |

## Arquitectura y entrenamiento

El modelo subyacente es SigLIP2, la segunda generacion de la familia SigLIP (Sigmoid Loss for Language-Image Pre-training) de Google. Se trata de un par de codificadores transformer: una torre de vision tipo ViT con parches de 16x16 y resolucion de entrada 224x224, y una torre de texto que comparte espacio de embedding de 768 dimensiones. A diferencia de CLIP, que usa una perdida softmax sobre el lote, SigLIP emplea una perdida sigmoide por pares, lo que permite entrenar con lotes mas grandes y mejora la calidad del alineamiento imagen-texto. La version 2 incorpora mejoras en el entrenamiento y en la calidad de los embeddings respecto a la primera generacion.

Esta conversion concreta no modifica los pesos ni el entrenamiento: se limita a exportar los dos subgrafos con el exportador dynamo de PyTorch (`torch.onnx.export(..., dynamo=True)`) a opset 18, en fp32 y con batch dinamico. Los unicos cambios tecnicos son la separacion en dos grafos (`vision.onnx` y `text.onnx`), el ajuste de `allowzero=0` en los nodos `Reshape` (sin efecto numerico, ya que ninguna forma contiene un 0 literal) y la exposicion de caracteristicas sin normalizar, que el usuario debe normalizar L2 antes de comparar. Los ficheros de configuracion, preprocesador y tokenizer se copian sin cambios del modelo original. La puntuacion SigLIP se calcula como `sigmoid(exp(logit_scale) * cosine + logit_bias)`, con `logit_scale` y `logit_bias` almacenados en `vblis_onnx.json`.

## Capacidades

- Clasificacion de imagenes zero-shot: asignar etiquetas arbitrarias a una imagen comparando su embedding con embeddings de texto.
- Retrieval imagen-texto y texto-imagen: busqueda semantica bidireccional mediante similitud coseno en un espacio comun de 768 dimensiones.
- Similitud imagen-texto: puntuacion calibrada mediante la funcion sigmoide de SigLIP.
- Procesamiento por lotes con batch dinamico en ambos grafos.
- Inferencia sin PyTorch: ejecutable con ONNX Runtime en CPU o GPU.
- Capacidad multilingue: no confirmada en esta ficha; el modelo base de Google se describe como multilingue, pero la conversion trunca el texto a 64 tokens y lo pasa a minusculas.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni modo thinking: es un modelo de embedding, no generativo.

## Casos de uso

- Busqueda local de imagenes por descripcion textual: indexar un directorio de fotos calculando embeddings con `vision.onnx` y consultar con frases en lenguaje natural mediante `text.onnx` y similitud coseno. Es el escenario para el que se creo la conversion (app VBLIS).
- Etiquetado automatico de imagenes: clasificar un lote de imagenes contra un conjunto de etiquetas candidatas definidas por el usuario, sin entrenamiento adicional, util para organizar bibliotecas fotograficas o catalogos.
- Moderacion de contenido visual: comparar imagenes entrantes contra descripciones textuales de categorias prohibidas y umbralizar la puntuacion sigmoide.
- Filtrado y deduplicacion de datasets visuales: calcular embeddings de un corpus de imagenes y agrupar o eliminar duplicados por similitud en el espacio de 768 dimensiones.
- Despliegue en entornos sin PyTorch: integrar el modelo en servicios ligeros, contenedores minimos o dispositivos edge donde ONNX Runtime sustituye a PyTorch por peso y portabilidad.
- Verificacion de coincidencia imagen-texto en pipelines de datos: comprobar que una imagen y su pie de foto o metadatos son coherentes antes de publicarlos o entrenar con ellos.
- Prototipado rapido de sistemas de recomendacion visual: usar los embeddings como caracteristicas para un motor de similitud entre productos o contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la comprobacion de paridad: con ONNX Runtime 1.24.3 en CPU frente al modelo PyTorch, sobre 12 imagenes generadas y 8 textos, la similitud coseno minima es 1.00000000 tanto para imagenes como para textos, lo que confirma que la conversion reproduce fielmente el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en fp32, la torre de vision ocupa aproximadamente 372 MB (`vision.onnx.data`) y la de texto aproximadamente 1,13 GB (`text.onnx.data`); en total en torno a 1,5 GB de pesos, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para ejecucion en fp32; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), con soporte de batch dinamico. No se proporcionan pesos GGUF ni versiones para llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La comprobacion de paridad se realizo en CPU con ONNX Runtime 1.24.3, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| opoeci6/siglip2-base-patch16-224-onnx (esta ficha) | no disponible (repo 1,5 GB fp32) | 64 tokens | ONNX fp32 | Apache 2.0 | Conversion no oficial, sin PyTorch en inferencia |
| google/siglip2-base-patch16-224 | no disponible | 64 tokens | safetensors (PyTorch) | Apache 2.0 | Modelo original; requiere PyTorch |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | safetensors, ONNX | MIT | Referencia clasica de dual encoder; menor resolucion de parche |
| SigLIP 1 base patch16-224 | no disponible | 64 tokens | safetensors | Apache 2.0 | Generacion anterior; SigLIP2 mejora el alineamiento |

La comparativa se limita a modelos de la misma categoria (dual encoder imagen-texto). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de Google; el autor lo indica explicitamente. Para produccion critica, conviene validar contra el modelo original.
- Ventana de texto muy corta: 64 tokens con truncado fijo; las descripciones largas se recortan y pueden perder informacion relevante.
- Texto en minusculas: el pipeline de la conversion pasa el texto a minusculas, lo que puede afectar a la tokenizacion de nombres propios o siglas.
- Caracteristicas sin normalizar: los grafos devuelven embeddings sin normalizar; es obligatorio aplicar normalizacion L2 antes de calcular similitudes, o los resultados seran incorrectos.
- Solo fp32: no se ofrecen versiones cuantizadas (int8, fp16) en este repositorio, lo que limita la optimizacion en hardware con poca memoria.
- No es generativo: no puede usarse para captioning, VQA generativo ni tareas de razonamiento; solo produce embeddings.
- Riesgo de sesgo: heredado del dataset de entrenamiento de SigLIP2 de Google; no se detalla en esta ficha la composicion ni los sesgos conocidos.
- Idiomas: no se confirma el soporte multilingue en esta conversion; el modelo base de Google se describe como multilingue, pero la ficha no lo verifica.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribuir al modelo original de Google.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/opoeci6/siglip2-base-patch16-224-onnx
- Modelo original de Google: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio VBLIS (herramienta de exportacion): https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
