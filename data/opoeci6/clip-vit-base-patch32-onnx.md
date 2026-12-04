# opoeci6/clip-vit-base-patch32-onnx

## Resumen

`opoeci6/clip-vit-base-patch32-onnx` es una conversión a ONNX del modelo `openai/clip-vit-base-patch32`, el CLIP original de OpenAI con backbone ViT-B/32. No es un modelo nuevo ni un reentrenamiento: los pesos son los mismos valores fp32 del modelo fuente, revisión `3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268`. La conversión la firma el usuario opoeci6 dentro del proyecto VBLIS (búsqueda de imágenes local basada en VLM) y se distribuye bajo licencia MIT.

El interés práctico está en la separación de las dos torres en grafos independientes (`vision.onnx` y `text.onnx`) y en el uso del exportador dynamo de PyTorch con opset 18 y batch dinámico. Esto permite ejecutar el modelo con ONNX Runtime sin dependencia de PyTorch, lo que reduce el peso del entorno de despliegue y facilita la inferencia en CPU. El CLIP ViT-B/32 es un modelo de alineación imagen-texto con 512 dimensiones de embedding, contexto textual fijo de 77 tokens y entradas de imagen de 224x224 píxeles.

La relevancia es acotada: se trata de un artefacto de infraestructura para zero-shot image classification y búsqueda semántica de imágenes, no de un modelo generativo. Su utilidad depende del pipeline que lo rodea (indexado de embeddings, comparación por similitud coseno). El repo ocupa 0,6 GB y acumula 23 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer dual (torre de visión ViT-B/32 + torre de texto), exportado a dos grafos ONNX |
| Parámetros totales | no disponible (el modelo base CLIP ViT-B/32 ronda los 151 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (fijo, truncado con `padding="max_length"`) |
| Tipos de cuantización | no disponible (los pesos se distribuyen en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2021 OpenAI; la conversión mantiene la misma licencia) |
| Formato de pesos | ONNX (opset 18) con pesos externos en `vision.onnx.data` y `text.onnx.data`; fp32 |
| Dimensión del embedding | 512 (features sin normalizar; requieren L2-normalización antes de comparar) |
| Resolución de entrada | 224x224, 3 canales, float32 |
| Batch | dinámico en ambos grafos |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es CLIP en su configuración ViT-B/32: una torre de visión basada en Vision Transformer con parches de 32x32 y una torre de texto transformer, ambas proyectadas a un espacio común de 512 dimensiones mediante un objetivo contrastivo imagen-texto. El entrenamiento es el del modelo original de OpenAI; esta conversión no introduce ningún reentrenamiento ni ajuste fino, y la model card lo declara explícitamente.

La innovación técnica de esta versión es puramente de empaquetado. Se usó el exportador dynamo de PyTorch (`torch.onnx.export(..., dynamo=True)`) con opset 18 y batch dinámico. Cada nodo `Reshape` se fuerza a `allowzero=0` en lugar de `allowzero=1`; el resultado es idéntico porque ninguna forma de reshape contiene un 0 literal, y el export falla si lo hubiera. Los grafos devuelven features sin normalizar, por lo que el consumidor debe aplicar normalización L2 antes de calcular similitud coseno. La paridad se verificó con ONNX Runtime 1.24.3 en CPU frente al modelo PyTorch sobre 12 imágenes generadas y 8 textos, con similitud coseno mínima de 1.00000000 en ambos casos.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Búsqueda semántica de imágenes por consulta en lenguaje natural (el caso de uso del proyecto VBLIS).
- Extracción de embeddings de imagen (512 dimensiones) y de texto (512 dimensiones) por separado.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch en el entorno de inferencia.
- Batch dinámico en ambos grafos, lo que permite procesar lotes de tamaño variable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión generativa, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda de imágenes local: indexar un directorio de fotos calculando `image_features` con `vision.onnx` y responder a consultas de texto codificadas con `text.onnx`, ordenando por similitud coseno. Es exactamente el escenario para el que se creó esta conversión dentro de VBLIS.
- Clasificación zero-shot en producción sin etiquetas: definir un conjunto de etiquetas textuales, codificarlas una vez con la torre de texto y clasificar imágenes nuevas comparando contra esos embeddings. Útil cuando no hay datos etiquetados y no se quiere entrenar un clasificador.
- Moderación de contenido visual: comparar embeddings de imágenes entrantes contra un conjunto de prompts que describan categorías prohibidas, con umbral de similitud coseno calibrado por el equipo.
- Filtrado y deduplicación de datasets de imágenes: calcular embeddings de un corpus y agrupar por cercanía para detectar duplicados o imágenes semánticamente redundantes antes de entrenar otros modelos.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU y sin PyTorch, encaja en contenedores ligeros, dispositivos edge o servicios con presupuesto de memoria reducido.
- Enrutamiento multimodal en pipelines: usar el embedding de imagen como señal para decidir qué modelo o rama procesa cada entrada, aprovechando que la inferencia es barata y determinista.
- Prototipado de sistemas de recomendación visual: construir un índice vectorial de 512 dimensiones con las features de imagen y recuperar vecinos cercanos a partir de una consulta textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la comprobación de paridad: similitud coseno mínima de 1.00000000 entre la salida ONNX y la de PyTorch sobre 12 imágenes y 8 textos, medida con ONNX Runtime 1.24.3 en CPU. No se aportan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos fp32 y un repo de 0,6 GB, la inferencia en GPU requiere del orden de 1-2 GB de memoria, pero es una estimación, no un dato publicado.
- GPU recomendadas: no especificadas por el autor. Al ser un modelo pequeño, cualquier GPU con soporte de ONNX Runtime CUDA debería bastar; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo moderna, aunque el autor solo documenta ejecución en CPU (`CPUExecutionProvider`).
- Despliegue: ONNX Runtime (CPU o CUDA). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| opoeci6/clip-vit-base-patch32-onnx | no disponible (~151 M en el base) | 77 tokens | 512 | MIT | ONNX fp32 |
| openai/clip-vit-base-patch32 | ~151 M (no confirmado en la información) | 77 tokens | 512 | MIT | PyTorch (safetensors/bin) |
| openai/clip-vit-large-patch14 | no disponible | 77 tokens | 768 | MIT | PyTorch |

La comparación relevante es contra el modelo original de OpenAI: mismos pesos, misma licencia y mismas salidas (paridad verificada), con la diferencia de que esta versión elimina la dependencia de PyTorch y separa las torres en dos grafos. Frente a variantes de mayor tamaño como ViT-L/14, esta versión prioriza ligereza y velocidad de despliegue sobre calidad de embedding. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial de OpenAI; es una conversión de terceros. Para uso crítico conviene validar la paridad en el propio entorno.
- Los grafos devuelven features sin normalizar; si se omite la normalización L2, la similitud coseno y el ranking de resultados serán incorrectos.
- El contexto de texto está limitado a 77 tokens y el texto se pasa a minúsculas antes de tokenizar; prompts más largos se truncan y pueden perder información semántica.
- CLIP ViT-B/32 tiene un rendimiento limitado en clasificación fine-grained y en textos con matices; es un modelo de 2021 y ha sido superado por alternativas más recientes en tareas de retrieval.
- Riesgo de sesgo: al heredar los pesos de OpenAI CLIP, arrastra los sesgos demográficos y culturales del dataset de entrenamiento original, no documentados en esta ficha.
- Riesgo de alucinación en sentido estricto: no aplica, porque el modelo no genera texto; el riesgo equivalente es asignar alta similitud a pares imagen-texto incorrectos.
- Idiomas soportados: no disponibles; el comportamiento multilingüe no está documentado y no debería asumirse.
- Licencia MIT permite uso comercial, pero se mantiene la atribución a OpenAI y las condiciones del modelo original.
- Solo se documenta ejecución en CPU; el rendimiento en GPU no está verificado por el autor.
- El repo depende de pesos externos (`.onnx.data`); hay que descargar el snapshot completo, no solo los ficheros `.onnx`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opoeci6/clip-vit-base-patch32-onnx
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
