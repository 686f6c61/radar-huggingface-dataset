# visualbruno/dinov3-vith16plus-pretrain-lvd1689m

## Resumen

DINOv3 ViT-H+/16 es un modelo de extracción de características visuales desarrollado por Meta AI, perteneciente a la familia DINOv3 presentada en el paper arXiv:2508.10104. Esta variante concreta, publicada por el usuario visualbruno como derivado del modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, es un Vision Transformer de tipo H+ (H-plus) destilado del ViT-7B original y entrenado sobre el dataset web LVD-1689M. Con 840 millones de parámetros, produce características densas de alta calidad sin necesidad de ajuste fino, lo que la convierte en una columna vertebral versátil para tareas de visión por computador.

El modelo resuelve el problema de obtener representaciones visuales genéricas y transferibles que funcionen bien en clasificación, segmentación, estimación de profundidad, recuperación de imágenes y correspondencias 3D sin reentrenamiento específico. Su relevancia actual radica en que la familia DINOv3 supera al estado del arte especializado en múltiples tareas sin fine-tuning, y esta variante H+ ofrece un equilibrio entre el enorme ViT-7B y las versiones más pequeñas, manteniendo la arquitectura ViT con parches de 16x16.

La ficha describe un modelo de propósito general para visión, no un modelo generativo de texto ni multimodal conversacional. Su salida son tokens (token de clase, tokens de registro y tokens de parche) que se usan como características para clasificadores lineales, k-NN o sondas aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con patch size 16, variante H+ destilada |
| Parametros totales | 840.592.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; acepta imágenes múltiplos de 16 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imágenes, no texto) |
| Licencia | DINOv3 License (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Vision Transformer con tamaño de parche 16. Para una imagen de 224x224 genera 1 token de clase, 4 tokens de registro y 196 tokens de parche, es decir, 201 tokens en total (frente a los 261 de DINOv2 con registros). Acepta imágenes de mayor resolución siempre que sus dimensiones sean múltiplos de 16; en caso contrario, recorta al múltiplo inferior más cercano.

El entrenamiento sigue el método DINOv3 descrito en el paper. Esta variante H+ se obtiene por destilación del ViT-7B entrenado desde cero, y se preentrena sobre el dataset web LVD-1689M, un conjunto curado de 1.689 millones de imágenes extraídas de un pool de 17.000 millones de imágenes web recogidas de publicaciones públicas de Instagram. La familia completa incluye 10 modelos preentrenados en datos web (un ViT-7B desde cero, cinco ViT-S/S+/B/L/H+ destilados y cuatro ConvNeXt-T/S/B/L destilados) y 2 modelos preentrenados en datos satelitales (SAT-493M). La model card no detalla el número exacto de tokens de entrenamiento ni si hubo RLHF/DPO, algo esperable al no ser un modelo generativo.

## Capacidades

- Extracción de características visuales densas a partir de imágenes, devolviendo token de clase, tokens de registro y tokens de parche.
- Clasificación de imágenes sin fine-tuning mediante k-NN o regresión logística sobre el token de clase.
- Clasificación con capa lineal sobre el token de clase y la media de los tokens de parche.
- Recuperación de imágenes mediante vecinos más cercanos.
- Correspondencias de puntos clave geométricas y semánticas en 3D.
- Estimación de profundidad y segmentación semántica con capas lineales.
- Descubrimiento no supervisado de objetos.
- Seguimiento de segmentación en vídeo.
- Clasificación de vídeo con una sonda atencional de 4 capas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües no aplicables; procesa imágenes y las etiquetas de idioma son solo metadatos de la model card.

## Casos de uso

- Recuperación de imágenes en buscadores visuales: los embeddings del token de clase permiten construir índices vectoriales y recuperar imágenes similares por vecinos más cercanos sin reentrenar el modelo.
- Segmentación semántica en pipelines de visión industrial: añadiendo una capa lineal sobre los tokens de parche se obtienen máscaras densas para control de calidad o inspección de defectos.
- Estimación de profundidad monocular: las características densas alimentan una cabeza lineal para generar mapas de profundidad en robótica o conducción asistida.
- Descubrimiento no supervisado de objetos en datasets no etiquetados: útil para preetiquetar grandes volúmenes de imágenes antes de anotación humana.
- Seguimiento de segmentación en vídeo: los tokens de parche mantienen correspondencias temporales que permiten seguir objetos a lo largo de fotogramas con una sonda ligera.
- Correspondencias 3D para reconstrucción: los puntos clave geométricos y semánticos sirven para emparejar vistas en pipelines de fotogrametría o SLAM.
- Clasificación rápida de imágenes con k-NN: para prototipado y evaluación de datasets sin entrenamiento, usando el token de clase como descriptor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 840 millones de parámetros en fp32 se requieren aproximadamente 3,4 GB solo para pesos, más memoria para activaciones; en fp16/bf16 bajaría a unos 1,7 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y alta resolución; RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores con fp16; en GPUs con 8 GB puede requerir cuantización o lotes pequeños.
- Opciones de despliegue: transformers (AutoModel, pipeline), con posible exportación a ONNX o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DINOv3 ViT-H+/16 (este) | 840 M | imágenes múltiplo de 16 px | DINOv3 License | Hugging Face (derivado) |
| DINOv3 ViT-7B (base) | 7 B (aprox.) | imágenes múltiplo de 16 px | DINOv3 License | Hugging Face (facebook) |
| DINOv2 ViT-L/14 | no disponible en la información | imágenes múltiplo de 14 px | licencia DINOv2 | Hugging Face |
| ConvNeXt-L DINOv3 | no disponible en la información | imágenes | DINOv3 License | Hugging Face (facebook) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos geográficos y de renta: la model card reconoce una caída notable de rendimiento en el tramo de renta baja frente al alto, y diferencias relativas entre Europa y África, aunque mejores que DINOv2.
- El fine-tuning tiende a incrementar los sesgos de las características al ajustarse a las etiquetas de entrenamiento; se recomienda usarlo como último recurso.
- No es un modelo generativo ni conversacional: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Restricciones de licencia: la DINOv3 License es distinta de las licencias open source estándar; es necesario revisar sus términos para uso comercial y aceptar el formulario de acceso (gated) en la model card original.
- El acceso al modelo base requiere aceptar términos y proporcionar datos personales según el formulario gated de Meta.
- Resolución de entrada limitada a múltiplos de 16 px; imágenes de otras dimensiones se recortan.
- Este repositorio concreto (visualbruno) tiene 0 descargas y 0 likes, por lo que su mantenimiento y procedencia deben verificarse frente al repositorio oficial de Meta.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/visualbruno/dinov3-vith16plus-pretrain-lvd1689m
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Paper: https://arxiv.org/abs/2508.10104
- Repositorio GitHub: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
