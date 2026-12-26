# tysirai/QuiltNet-B-32-ZeroShot-PCam

## Resumen

QuiltNet-B-32-ZeroShot-PCam es un modelo de clasificación multiclase de imágenes histopatológicas desarrollado por TysirAI como reconstrucción (rebuild) del modelo QuiltNet-B-32, un CLIP ViT-B/32 entrenado sobre el conjunto Quilt-1M de pares imagen-texto en histopatología y publicado originalmente por Ikezogwo et al. en NeurIPS 2023 (arXiv:2306.11207). El modelo resuelve la clasificación zero-shot de parches de tejido en el protocolo PCam (PatchCamelyon), distinguiendo entre tejido de ganglio linfático sano y ganglio linfático con tejido tumoral metastásico, sin haber sido entrenado con los datos de ese protocolo.

La relevancia del modelo radica en que encapsula el codificador de imagen, los embeddings de texto de las clases y la escala de logits en un formato ligero (tamaño de repositorio de 0,4 GB) que permite puntuar parches sin necesidad de cargar el codificador de texto. Presenta una interfaz tipada con salidas de logits, probabilidades y etiqueta, orientada a integrarse en pipelines de TysirAI.

La versión v2 del repositorio elimina la copia redundante de los pesos: la primera carga descarga el archivo original de Hugging Face y genera un `model.safetensors` con el mismo SHA-256, mientras que `head.safetensors` contiene los tensores ausentes en el archivo original. Requiere una versión de TysirAI posterior a v0.1.6.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (codificador de imagen con backbone ViT-B/32; clasificación zero-shot mediante similitud con embeddings de texto) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado y el tamaño de pesos no se debe inferir de él) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 224x224 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (etiquetas de clase en inglés: "lymph node", "lymph node containing metastatic tumor tissue") |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida |
| Formato de pesos | `model.safetensors`, `head.safetensors` (descarga desde el archivo original `pytorch_model.bin` de Hugging Face en la primera carga) |

## Arquitectura y entrenamiento

El modelo se basa en CLIP ViT-B/32, un transformer de visión con backbone ViT-B/32 acoplado a un codificador de texto, entrenado sobre el conjunto Quilt-1M (un millón de pares imagen-texto de histopatología). Para la tarea de clasificación zero-shot, el modelo puntúa cada parche frente a un embedding de texto por clase; concretamente, sigue el protocolo `histo/pcam@v1` y no fue entrenado con los datos de ese protocolo.

Los prompts utilizados son las cuatro plantillas del artículo (Tabla 10): "a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}" y "presence of {c} tissue on image", rellenadas con los nombres de clase tomados de `eval/en_classnames.json` de los autores (commit 0ca843fb). Los embeddings de los prompts de cada clase se promedian, siguiendo el clasificador zero-shot de CLIP_benchmark empleado por los autores. Los pesos almacenan el codificador de imagen, los embeddings de texto de las clases y la escala de logits; el codificador de texto no es necesario para puntuar.

El preprocesado de entrada consiste en redimensionado bicúbico y recorte central a 224 píxeles, con normalización según la media y desviación típica de CLIP. La fidelidad respecto al modelo original (transformers CLIPModel, `wisdomik/QuiltNet-B-32` en el commit 8ce77289, con su codificador de texto) es de 1,4e-06 en el conjunto de fidelidad.

## Capacidades

- Clasificación multiclase zero-shot de parches histopatológicos en el protocolo PCam: ganglio linfático sano frente a ganglio linfático con metástasis tumoral.
- Puntuación directa sin codificador de texto: los embeddings de texto de las clases están precomputados en los pesos, lo que reduce la huella de inferencia.
- Interfaz con salidas tipadas: `cls:logits` (Tensor B×C), `cls:probs` (opcional) y `cls:label` (int64, opcional).
- Compatibilidad con la librería TysirAI mediante `tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-PCam@v2")`.
- Entrada de tipo imagen con preprocesado estandarizado (redimensionado bicúbico, recorte central a 224, normalización CLIP).
- No soporta tool calling, generación de texto, agentes, razonamiento multi-paso, visión general ni audio; su única capacidad es la clasificación de imágenes.

## Casos de uso

- Investigación en patología computacional: validación de métodos de clasificación zero-shot en el protocolo PCam sin reentrenamiento, usando los embeddings de clase precomputados para reproducir resultados de referencia.
- Triaje exploratorio de parches en pipelines de investigación: puntuar lotes de parches de ganglio linfático para priorizar revisiones en estudios retrospectivos, aprovechando la salida de probabilidades directa.
- Generación de etiquetas débiles para preentrenamiento: usar las probabilidades del modelo como etiquetas proxy en conjuntos no anotados de histopatología, dado que el modelo no consume el codificador de texto en inferencia.
- Evaluación comparativa de representaciones: emplear el codificador de imagen ViT-B/32 como extractor de características congelado para comparar con otros backbones en tareas de clasificación de tejido.
- Reproducibilidad de benchmarks: integrar el modelo en scripts de evaluación que comparan resultados frente al original `wisdomik/QuiltNet-B-32`, verificando la fidelidad numérica dentro de las tolerancias declaradas (atol 0,001 en logits y 0,0001 en probabilidades).
- Despliegue en entornos de recursos limitados de investigación: el paquete de 0,4 GB y la ausencia del codificador de texto en la ruta de inferencia permiten ejecutar la clasificación en una sola GPU con el preprocesado estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el ayudante de Hugging Face advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él); como referencia orientativa, el repositorio ocupa 0,4 GB.
- GPU recomendadas: no disponibles.
- GPU de consumo: no disponible; el tamaño del repositorio (0,4 GB) sugiere que la huella es pequeña, pero no hay datos oficiales confirmados.
- Opciones de despliegue: librería TysirAI (requiere release posterior a v0.1.6 para la versión v2); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no está en formato GGUF ni se distribuye en esos ecosistemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-PCam | CLIP ViT-B/32 (rebuild con embeddings de clase) | 224×224 | Clasificación zero-shot PCam | MIT (pesos), Apache-2.0 (código) | Hugging Face (407 descargas) |
| wisdomik/QuiltNet-B-32 | CLIP ViT-B/32 | 224×224 | Clasificación zero-shot histopatología | No disponible en la información proporcionada (restringida a investigación según la model card de los autores) | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card de los autores originales indica que el modelo es solo para investigación y que cualquier uso en producción está fuera de alcance; no es apto para diagnóstico clínico.
- Riesgo de alucinación inherente a la clasificación zero-shot: la puntuación depende de los prompts y de los nombres de clase, por lo que puede asignar una de las dos clases con confianza aunque la imagen no corresponda a ninguna.
- La tarea está restringida al protocolo PCam (ganglio linfático sano frente a ganglio linfático con metástasis); el modelo no está diseñado para otras modalidades ni para clasificación multiclase general de patología.
- El preprocesado es fijo (redimensionado bicúbico, recorte central a 224, normalización CLIP); desviarse de él puede alterar las probabilidades.
- Licencia de los datos de entrenamiento desconocida, aunque figura como "unknown" en la metadata del repositorio.
- La versión v2 requiere una release de TysirAI posterior a v0.1.6; las releases anteriores cargan v1.
- El recuento de parámetros no está verificado; no debe usarse para estimar requisitos de memoria ni rendimiento.
- Idiomas soportados no documentados; los prompts y etiquetas están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-PCam
- Paper: https://arxiv.org/abs/2306.11207 (Ikezogwo et al., Quilt-1M: One million image-text pairs for histopathology, NeurIPS 2023 Datasets and Benchmarks)
- Código original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32
