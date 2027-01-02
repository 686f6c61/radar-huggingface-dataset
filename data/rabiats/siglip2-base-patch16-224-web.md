# RabiatS/siglip2-base-patch16-224-web

## Resumen

`RabiatS/siglip2-base-patch16-224-web` es una copia recortada del modelo SigLIP 2 base (patch 16, resolución 224 px) en formato ONNX, publicada por el usuario RabiatS para su uso desde navegador con Transformers.js. No aporta pesos nuevos: los ficheros provienen del repositorio `onnx-community/siglip2-base-patch16-224-ONNX` (commit `ba1f3b0843f24bc5417d38e19c37b287d719b2f4`) y los pesos son idénticos a los de `google/siglip2-base-patch16-224`, desarrollado por el equipo de Michael Tschannen en Google DeepMind.

El modelo resuelve tareas de clasificación de imágenes zero-shot: se le proporcionan etiquetas textuales y devuelve la probabilidad de que una imagen corresponda a cada una, sin entrenamiento adicional. Su relevancia práctica es que permite ejecutar clasificación visual multilingüe directamente en el cliente (navegador) mediante ONNX y Transformers.js, sin necesidad de backend ni GPU dedicada.

La arquitectura es SigLIP 2, un codificador conjunto imagen-texto de tipo transformer de doble torre con pérdida sigmoide, en variante base con parches de 16x16 píxeles y entrada de 224x224. El repositorio ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer dual (visión + texto) con pérdida sigmoide (SigLIP 2) |
| Parámetros totales | No disponible en la información proporcionada |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo orientado a Transformers.js) |

## Arquitectura y entrenamiento

SigLIP 2 es una familia de modelos de codificación conjunta imagen-texto que sustituye la pérdida contrastiva estándar por una pérdida de tipo sigmoide calculada por pares, lo que permite entrenar con lotes más pequeños y simplifica el ajuste. La variante base-patch16-224 procesa imágenes de 224x224 divididas en parches de 16x16 píxeles, y un codificador de texto separado codifica las etiquetas o descripciones. Para clasificación zero-shot, se calculan las similitudes entre el embedding de la imagen y los embeddings de cada etiqueta y se normalizan.

Los detalles concretos de datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no aparecen en la información proporcionada. El repositorio `RabiatS/siglip2-base-patch16-224-web` no modifica los pesos del modelo original: solo recorta los ficheros ONNX que la demo web de rabiatsadiq.com carga en el navegador.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias.
- Similitud imagen-texto, base para tareas de recuperación o búsqueda visual.
- Capacidad multilingüe heredada de SigLIP 2 (no se detallan idiomas concretos en la información disponible).
- Ejecución en navegador mediante Transformers.js y ONNX.
- No dispone de tool calling ni capacidades de agente.
- No incluye generación de texto, visión generativa ni modo de razonamiento ("thinking").

## Casos de uso

- Clasificación de imágenes en el navegador: una aplicación web puede etiquetar fotos subidas por el usuario sin enviarlas a un servidor, usando las etiquetas como texto de consulta y Transformers.js para la inferencia.
- Moderación de contenido visual en el cliente: filtrar imágenes por categorías predefinidas (por ejemplo, "captura de pantalla", "foto de persona", "paisaje") antes de subirlas a un servicio.
- Etiquetado automático para galerías y archivos personales: clasificar colecciones de imágenes en categorías configurables por el usuario sin entrenamiento.
- Demos educativas interactivas: el caso de uso original de este repositorio es la página rabiatsadiq.com/lab/teachable, que enseña a clasificar por ejemplos desde el navegador.
- Prototipado rápido de filtros de imágenes en aplicaciones de accesibilidad: describir o categorizar imágenes para usuarios con discapacidad visual mediante similitud con etiquetas.
- Búsqueda visual sencilla: comparar una imagen contra un conjunto de textos descriptivos para ordenar resultados por relevancia sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU dentro del navegador es viable gracias al formato ONNX y Transformers.js; el modelo base se ejecuta en equipos de escritorio y portátiles modernos.
- El tamaño del repositorio es de 0,3 GB, por lo que la memoria necesaria para cargar los pesos ONNX es baja (unos cientos de MB, dependiendo del grafo y de la cuantización si se aplica).
- No se proporcionan requisitos de VRAM específicos ni GPU recomendadas en la información disponible.
- Despliegue previsto: Transformers.js en navegador; también puede usarse ONNX Runtime para inferencia en servidor.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| RabiatS/siglip2-base-patch16-224-web | SigLIP 2 base, patch 16, 224 px | ONNX | Apache 2.0 | Hugging Face, 9 descargas, 0 likes |
| google/siglip2-base-patch16-224 | SigLIP 2 base, patch 16, 224 px | Safetensors | Apache 2.0 | Hugging Face (modelo original) |
| onnx-community/siglip2-base-patch16-224-ONNX | SigLIP 2 base, patch 16, 224 px | ONNX | Apache 2.0 | Hugging Face (fuente del recorte) |
| openai/clip-vit-base-patch16 | CLIP ViT-B/16 | Safetensors | MIT | Hugging Face |

Los tres primeros comparten esencialmente los mismos pesos; la diferencia es el conjunto de ficheros y el empaquetado. CLIP ViT-B/16 es la alternativa histórica para clasificación zero-shot, con arquitectura similar pero distinta función de pérdida.

## Limitaciones y advertencias

- Este repositorio es un recorte para un caso de uso concreto (demo web); puede faltar algún fichero necesario si se intenta usar fuera de Transformers.js sin revisar el contenido del repo.
- Al ser un modelo de similitud imagen-texto, el rendimiento depende de la calidad y granularidad de las etiquetas proporcionadas; etiquetas ambiguas producen resultados pobres.
- Riesgo de sesgos heredados de los datos de entrenamiento de SigLIP 2 (no detallados en la información disponible).
- No es un modelo generativo: no puede describir imágenes en texto libre de forma fiable, solo puntuar etiquetas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datos de entrenamiento originales si el uso es crítico.
- La información sobre idiomas y contexto no está disponible; el comportamiento multilingüe debe validarse empíricamente.
- El repositorio tiene muy poca tracción (9 descargas, 0 likes) y no ofrece garantías de mantenimiento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/RabiatS/siglip2-base-patch16-224-web
- Modelo original: https://huggingface.co/google/siglip2-base-patch16-224
- Fuente ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX
- Demo en navegador: https://www.rabiatsadiq.com/lab/teachable/
