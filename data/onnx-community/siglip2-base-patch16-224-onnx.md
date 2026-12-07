# onnx-community/siglip2-base-patch16-224-ONNX

## Resumen

SigLIP 2 base patch16-224 en formato ONNX es la conversión a ONNX del modelo `google/siglip2-base-patch16-224`, publicada por la comunidad `onnx-community` para su uso con Transformers.js y, en general, con cualquier runtime compatible con ONNX (ONNX Runtime Web, onnxruntime-node, etc.). Se trata de un modelo de visión-lenguaje de tipo dual encoder (imagen y texto) entrenado con una función de pérdida sigmoidea, sucesor de la familia SigLIP original de Google. El objetivo del repo no es reentrenar el modelo, sino empaquetar los pesos originales en subgrafo ONNX para que puedan ejecutarse en el navegador o en entornos JS/Node sin depender de PyTorch.

El modelo resuelve tareas de alineación imagen-texto: clasificación zero-shot de imágenes, recuperación imagen-texto y texto-imagen, y generación de embeddings multimodales. Su tamaño base (alrededor de 375 millones de parámetros en el encoder de visión, según la arquitectura SigLIP 2 base) y su parche de 16x16 a resolución 224 lo sitúan en un punto de equilibrio entre calidad y coste computacional, lo que lo hace atractivo para aplicaciones web que necesitan búsqueda semántica de imágenes o filtrado visual sin servidor dedicado.

La relevancia actual del repo radica en que permite desplegar SigLIP 2 directamente en el navegador mediante Transformers.js, algo que hasta hace poco requería backend Python. Al estar bajo licencia Apache 2.0 y contar con pesos ONNX ya convertidos, reduce la fricción de integración en productos web y en pipelines de CI que no quieren depender de CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer dual encoder (visión + texto), basado en SigLIP 2 |
| Parámetros totales | no disponible (repo de conversión; el modelo base es SigLIP 2 base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | no disponible en la información proporcionada (el repo contiene pesos ONNX; existen variantes cuantizadas en la familia, pero no se detallan aquí) |
| Idiomas soportados | no disponible (el encoder de texto de SigLIP 2 está entrenado principalmente en inglés, según la documentación de Google, pero no se confirma en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (subcarpeta `onnx`), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es una conversión ONNX del SigLIP 2 base de Google, que a su vez es un dual encoder compuesto por un Vision Transformer (ViT) con parches de 16x16 a 224x224 y un encoder de texto tipo transformer. La innovación principal de la familia SigLIP frente a CLIP es el uso de una pérdida sigmoidea por pares en lugar de softmax contrastivo, lo que permite entrenar con lotes más grandes y mejora la calidad de los embeddings. SigLIP 2 añade mejoras sobre el original, como entrenamiento multi-etapa, destilación y objetivos auxiliares de localización y captioning, según la documentación pública de Google.

En cuanto al entrenamiento, la model card del repo de conversión no proporciona detalles sobre el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica, al no ser un modelo generativo). La información disponible se limita a indicar que se trata de los pesos de `google/siglip2-base-patch16-224` convertidos a ONNX con Optimum, y que el repo separado de ONNX es una solución temporal hasta que WebML gane adopción. No se documentan innovaciones técnicas adicionales en esta conversión.

## Capacidades

- Generación de embeddings de imagen y de texto en un espacio compartido, aptos para similitud coseno.
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Recuperación imagen-texto y texto-imagen (búsqueda semántica visual).
- Ejecución en navegador y en Node.js a través de Transformers.js y ONNX Runtime.
- No es un modelo generativo: no produce texto libre ni respuestas conversacionales.
- No soporta tool calling ni function calling (no aplica).
- No soporta agentes ni razonamiento multi-paso (no aplica).
- Capacidades multilingües: no confirmadas en la información disponible; el encoder de texto de SigLIP 2 se entrena habitualmente en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá del emparejamiento imagen-texto.

## Casos de uso

- Búsqueda visual en aplicaciones web: indexar embeddings de imágenes con el encoder de visión y consultar con texto en el navegador usando Transformers.js, sin backend Python.
- Moderación de contenido visual: calcular similitud entre imágenes subidas por usuarios y prompts de categorías sensibles para un filtrado previo en el cliente.
- Organización automática de galerías: agrupar imágenes por similitud semántica en herramientas de gestión de fotos que se ejecutan localmente en el navegador.
- Clasificación zero-shot en pipelines de etiquetado: asignar etiquetas a imágenes nuevas sin reentrenar, definiendo las clases como prompts de texto.
- Recuperación multimodal en documentación técnica: buscar figuras, diagramas o capturas dentro de un corpus a partir de descripciones textuales.
- Prototipado rápido en entornos JS: validar ideas de producto con embeddings imagen-texto en Node.js antes de invertir en infraestructura GPU.
- Filtrado previo en sistemas de recomendación: descartar imágenes irrelevantes en el cliente antes de enviarlas a un modelo más pesado en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repo de conversión no incluye métricas de rendimiento (ImageNet zero-shot, COCO retrieval, etc.) y no se deben inferir a partir del modelo base sin confirmación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo pesa 10,7 GB e incluye varias variantes ONNX, por lo que el consumo real depende del grafo y la precisión elegidos.
- GPU recomendadas: no disponible; al ser un modelo base de visión, puede ejecutarse en GPUs consumer (RTX 3060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Compatibilidad con GPU consumer: sí, en principio, dado el tamaño base del modelo; no se confirma en la información disponible.
- Opciones de despliegue: Transformers.js (navegador y Node.js), ONNX Runtime (Web, Node, Python), y cualquier runtime que acepte grafos ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| onnx-community/siglip2-base-patch16-224-ONNX | no disponible | no aplica | Apache 2.0 | ONNX | Hugging Face |
| google/siglip2-base-patch16-224 | no disponible | no aplica | Apache 2.0 | PyTorch (safetensors) | Hugging Face |
| CLIP ViT-B/16 (OpenAI) | ~150 M | no aplica | MIT (pesos) | PyTorch | Hugging Face, GitHub |
| SigLIP original base patch16-224 | ~200 M | no aplica | Apache 2.0 | PyTorch | Hugging Face |

La comparativa se limita a la categoría de dual encoders imagen-texto; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni mantiene conversaciones.
- Riesgo de sesgos heredados del dataset de entrenamiento de SigLIP 2 (no documentado en esta conversión).
- La calidad de la recuperación depende de la formulación de los prompts de texto; no hay garantía de robustez multilingüe.
- El repo de ONNX es una solución temporal según el propio autor; puede quedar desactualizado respecto al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de entrenamiento originales.
- El tamaño del repo (10,7 GB) puede ser un problema para despliegues en navegador si no se selecciona una variante cuantizada adecuada.
- No se documentan limitaciones específicas de contexto o idioma en la información disponible.

## Enlaces

- Repo ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Documentación de Optimum: https://huggingface.co/docs/optimum/index
- Transformers.js: https://huggingface.co/docs/transformers.js
