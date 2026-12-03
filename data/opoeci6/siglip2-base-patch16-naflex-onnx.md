# opoeci6/siglip2-base-patch16-naflex-onnx

## Resumen

`opoeci6/siglip2-base-patch16-naflex-onnx` es una conversión a ONNX del modelo `google/siglip2-base-patch16-naflex` de Google, publicada por el usuario opoeci6 como parte del proyecto VBLIS (búsqueda local de imágenes basada en VLM). No se trata de un lanzamiento oficial de Google: es un artefacto derivado que conserva los pesos originales en fp32 y reempaqueta la torre de visión y la torre de texto en dos grafos ONNX independientes (`vision.onnx` y `text.onnx`), exportados con el exportador dynamo de PyTorch en opset 18.

El modelo resuelve tareas de clasificación de imágenes zero-shot y búsqueda multimodal imagen-texto mediante similitud coseno en un espacio compartido de 768 dimensiones. SigLIP2 es la evolución del enfoque SigLIP, que sustituye la pérdida softmax por una pérdida sigmoide por par, lo que permite entrenar con batches más grandes y mejora la calidad del alineamiento imagen-texto. La variante "naflex" admite resolución nativa flexible: la imagen se divide en como máximo 256 parches de 16x16 píxeles y las posiciones se interpolan dinámicamente.

Su relevancia práctica radica en la portabilidad: al estar en ONNX, puede ejecutarse con ONNX Runtime en CPU sin dependencia de CUDA ni de PyTorch, lo que facilita el despliegue en aplicaciones de escritorio o entornos con recursos limitados. El repositorio ocupa 1,5 GB y el modelo base tiene alrededor de 375 millones de parámetros (203M en la torre de visión y 172M en la de texto, según las cifras públicas de SigLIP2 base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (torre de visión ViT + torre de texto), variante SigLIP2 con resolución nativa flexible (naflex) |
| Parametros totales | Aproximadamente 375 millones (203M visión + 172M texto, según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto truncado a 64 tokens; imagen limitada a 256 parches de 16x16 |
| Tipos de cuantizacion | Solo fp32 en esta conversión; el modelo base admite cuantización estándar de transformers |
| Idiomas soportados | No disponible (el tokenizador proviene de SigLIP2, multilingüe en la práctica pero no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18) con datos externos en `.onnx.data`; incluye `pos_embedding_grid.npy`, tokenizador SentencePiece y configuraciones JSON |

## Arquitectura y entrenamiento

La arquitectura es un par de transformers: una torre de visión tipo ViT con parches de 16x16 y una torre de texto basada en un encoder transformer. La innovación principal de SigLIP2 frente a CLIP es la pérdida sigmoide por par en lugar de softmax, que desacopla el coste computacional del tamaño de batch y permite entrenar con batches muy grandes. La variante naflex procesa la imagen a resolución nativa: el procesador genera hasta 256 parches y devuelve `spatial_shapes` con las filas y columnas resultantes; los embeddings posicionales se interpolan bilinealmente con antialiasing desde una rejilla base de 16x16x768 almacenada en `pos_embedding_grid.npy`.

En esta conversión concreta, el exportador dynamo de PyTorch genera dos grafos separados con batch dinámico. Los cambios respecto al original son mínimos: los nodos `Reshape` usan `allowzero=0`, los grafos devuelven características sin normalizar (hay que aplicar L2 antes de comparar) y los embeddings posicionales se pasan como entrada en lugar de calcularse internamente. Los pesos, `config.json`, `preprocessor_config.json` y el tokenizador se copian sin modificar. No se dispone de información sobre el dataset de entrenamiento original de SigLIP2 en la documentación proporcionada; se sabe que Google entrenó la familia SigLIP2 con pares imagen-texto a gran escala y con etapas de ajuste, pero los detalles concretos no están disponibles en esta ficha.

## Capacidades

- Clasificación de imágenes zero-shot: compara la similitud coseno entre el embedding de imagen y los embeddings de etiquetas textuales.
- Búsqueda multimodal imagen-texto: indexación de imágenes por descripción textual y recuperación por consulta en lenguaje natural.
- Alineamiento imagen-texto en un espacio compartido de 768 dimensiones.
- Procesamiento de imágenes a resolución nativa flexible (hasta 256 parches), lo que preserva la relación de aspecto original.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Soporte de batch dinámico en ambos grafos.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no un modelo generativo.
- Capacidades multilingües no declaradas explícitamente; el tokenizador proviene de SigLIP2 y en la práctica acepta texto en varios idiomas, pero el rendimiento fuera del inglés no está documentado.

## Casos de uso

- Búsqueda local de imágenes en escritorio: indexar una fototeca con embeddings de imagen y recuperar resultados por consulta textual, aprovechando la inferencia en CPU de ONNX Runtime y el espacio compartido de 768 dimensiones.
- Clasificación automática de imágenes en pipelines sin GPU: etiquetar lotes de imágenes contra un conjunto de categorías definidas como texto, útil en servidores sin acelerador.
- Moderación de contenido visual: comparar embeddings de imágenes contra descripciones de contenido no permitido para un primer filtrado barato antes de revisión humana.
- Organización de archivos multimedia: agrupar imágenes por similitud semántica o por descripciones generadas, con resolución nativa que evita recortes que distorsionen el contenido.
- Prototipado de aplicaciones de visión en entornos embebidos o de escritorio: al no requerir CUDA ni PyTorch, se integra en aplicaciones Electron, Python o C# con ONNX Runtime.
- Evaluación comparativa de modelos de alineamiento imagen-texto: servir como referencia SigLIP2 en fp32 para medir la degradación de variantes cuantizadas o de otros exportadores.
- Filtrado previo en pipelines de anotación: preseleccionar imágenes candidatas por similitud textual antes de pasarlas a un modelo generativo más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una comprobación de paridad (parity check) entre ONNX Runtime 1.24.3 en CPU y el modelo PyTorch sobre 12 imágenes generadas y 8 textos, sin detallar métricas numéricas de rendimiento ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración documentada, que usa `CPUExecutionProvider`; en GPU, los dos grafos en fp32 ocupan aproximadamente 1,5 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre si se usa el proveedor CUDA de ONNX Runtime; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Despliegue: ONNX Runtime (CPU o CUDA), integrable en aplicaciones de escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no proporciona tiempos de inferencia; al ejecutarse en CPU con grafos de 370 MB (visión) y 1,1 GB (texto), se espera una latencia del orden de decenas a cientos de milisegundos por imagen, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| opoeci6/siglip2-base-patch16-naflex-onnx | ~375M | 256 parches de 16x16; texto 64 tokens | Apache 2.0 | ONNX fp32 | Conversión no oficial, inferencia en CPU |
| google/siglip2-base-patch16-naflex | ~375M | 256 parches de 16x16; texto 64 tokens | Apache 2.0 | safetensors (PyTorch) | Modelo original de Google, requiere PyTorch |
| google/siglip-base-patch16-224 | ~203M | 224x224 fijo; texto 64 tokens | Apache 2.0 | safetensors | Versión anterior, resolución fija |
| openai/clip-vit-base-patch32 | ~151M | 224x224 fijo; texto 77 tokens | MIT | safetensors | Referencia CLIP clásica, pérdida softmax |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada; no se han publicado métricas en la model card.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Google: es una conversión de terceros y cualquier problema de exportación es responsabilidad del autor del repositorio.
- Los grafos devuelven características sin normalizar; es obligatorio aplicar normalización L2 antes de calcular similitudes, de lo contrario los resultados son incorrectos.
- Los embeddings posicionales deben calcularse fuera del grafo a partir de `pos_embedding_grid.npy` con interpolación bilineal antialiasing; un error en este paso degrada silenciosamente la calidad.
- El texto se trunca a 64 tokens y se pasa a minúsculas; consultas largas o con matices de capitalización pueden perder información.
- La imagen se limita a 256 parches, por lo que detalles finos en imágenes de alta resolución pueden no representarse.
- Riesgo de sesgos heredados del dataset de entrenamiento de SigLIP2 (no documentado en esta ficha) y de alucinación en la correspondencia imagen-texto cuando las etiquetas son ambiguas.
- El rendimiento multilingüe no está declarado ni evaluado; el uso en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia del modelo base y citar adecuadamente a Google.
- Sin datos de benchmarks ni de latencia publicados: no se puede garantizar el rendimiento en producción sin una evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opoeci6/siglip2-base-patch16-naflex-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Proyecto VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
- Script de exportación: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search/blob/main/api/tools/export_onnx.py
- Utilidades numpy para naflex: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search/blob/main/api/tools/naflex_np.py
