# orz99/is-it-ai

## Resumen

Is It AI es un detector de imágenes generadas por IA desarrollado por el usuario orz99 (oscaritocyber en GitHub), publicado en Hugging Face bajo el identificador orz99/is-it-ai. Se trata de un ajuste fino de extremo a extremo del modelo DINOv3 ViT-S/16 de Meta (variante timm/vit_small_patch16_dinov3.lvd1689m), con 22,6 millones de parámetros y 11,2 GFLOPs por vista. Su propósito es clasificar una imagen como generada por IA o auténtica, con especial énfasis en la detección de imágenes sintéticas de última generación (GPT Image, Nano Banana, Midjourney, FLUX y similares) y deepfakes.

La relevancia del modelo reside en su despliegue: se distribuye en formato ONNX y está diseñado para ejecutarse íntegramente en el navegador mediante WebGPU, sin subir imágenes a ningún servidor. Esto lo hace adecuado para extensiones de navegador y herramientas de verificación local. El autor reporta una tasa de detección del 99 % sobre 843 imágenes de GPT Image 2.5 nunca vistas en entrenamiento, con un 2,56 % de falsos positivos agregados sobre imágenes reales.

El modelo emplea una estrategia de múltiples vistas (hasta 3 recortes cuadrados redimensionados a 256 px y 4 recortes a resolución nativa) y combina la puntuación media de logits con una prueba espectral de periodicidad de 2 píxeles. La licencia es la DINOv3 License, que restringe el uso a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (DINOv3), ajuste fino completo con cabeza de clasificación de dos capas |
| Parámetros totales | 22.574.849 (22,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de 256×256 px por vista) |
| Tipos de cuantización | ONNX con entradas uint8; pesos safetensors en precisión original; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | DINOv3 License (other), uso no comercial |
| Formato de pesos | ONNX (model.onnx) y safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-S/16, un transformer de visión con parches de 16×16 y aproximadamente 22,6 M de parámetros, ajustado de extremo a extremo. La cabeza de clasificación toma el token de clase de los bloques 3, 6, 9 y 12 junto con la media de los tokens de parche (1920 valores en total) y los pasa por una red de dos capas con 512 unidades. La inferencia calcula la media de los logits de hasta 7 vistas por imagen: hasta 3 recortes cuadrados redimensionados a 256 px y 4 recortes a resolución nativa. Una imagen se marca como IA cuando la media supera el umbral o cuando la prueba espectral de periodicidad de 2 píxeles es suficientemente fuerte.

El entrenamiento utilizó más de 130.000 imágenes reales y 115.809 imágenes generadas por IA con 161 etiquetas de generador distintas. Se aplicaron aumentos de datos en tiempo de ejecución: redimensionado, recorte, recompresión, desenfoque y enfoque. Los datos de entrenamiento incluyen renders de GPT Image 2.5 y 2.6, aunque las colecciones de evaluación de GPT Image provienen de otros publicadores y no se usaron en el entrenamiento. No se documenta el uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación binaria de imágenes como generadas por IA o auténticas, con salida de logit crudo (no probabilidad).
- Detección de imágenes sintéticas de múltiples generadores: GPT Image, Nano Banana, Midjourney, Qwen Image, FLUX, Grok Imagine, HiDream, Krea, MAI, Kling, Seedream, Z-Image y Meta Muse, entre otros.
- Detección de deepfakes e imágenes manipuladas mediante la prueba espectral de periodicidad.
- Robustez ante recompresión JPEG (calidad 60) y redimensionado (lado corto 512 px).
- Ejecución local en navegador mediante ONNX Runtime y WebGPU, sin envío de datos a la nube.
- Inferencia por lotes: la entrada ONNX acepta tensores (n, 256, 256, 3) en uint8 con normalización integrada en el grafo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Verificación de imágenes en redes sociales: una extensión de navegador puede puntuar imágenes en el feed y mostrar una advertencia cuando el logit supere el umbral, aprovechando la inferencia local con WebGPU y la ventana de múltiples vistas para imágenes de distinto tamaño.
- Herramienta de periodismo y verificación de hechos: el modelo sirve como indicio inicial para priorizar qué imágenes requieren revisión humana, con la advertencia explícita de que no constituye evidencia.
- Moderación asistida de contenido en comunidades: integrado en un pipeline previo a la revisión humana, puede marcar imágenes sospechosas de ser sintéticas, aunque el autor desaconseja la moderación automática.
- Investigación en forense de imágenes: el código de entrenamiento y las vistas exactas (views.py, spectral.py) permiten reproducir y extender el análisis, incluyendo la prueba espectral de periodicidad.
- Aplicación de escritorio o móvil sin conexión: al pesar 0,2 GB y ejecutarse con ONNX Runtime, puede empaquetarse en herramientas locales de análisis de imágenes sin depender de servicios en la nube.
- Detección de imágenes generadas en flujos de trabajo de datos: un equipo que recopila datasets puede filtrar candidatos sintéticos antes de la anotación manual, usando el logit como criterio de cribado.
- Evaluación de generadores de imagen: investigadores que comparan la detección de distintos generadores pueden usar el modelo como referencia reproducible sobre sus propias colecciones.

## Benchmarks y rendimiento

Porcentaje de imágenes marcadas como IA, con umbrales fijados de antemano (datos de la model card).

| Imágenes IA nunca vistas en entrenamiento | n | Sin tocar | JPEG q60 | Lado corto 512 |
|---|---:|---:|---:|---:|
| GPT Image 2.5 (bigr.cz) | 300 | 99,7 | 99,3 | 99,3 |
| GPT Image 2.5 (WonderLines) | 400 | 100 | 100 | 100 |
| GPT Image 2.5 (SynthID) | 20 | 90,0 | 90,0 | 90,0 |
| GPT Image 2.5 generado (MNW) | 123 | 96,7 | 96,7 | 94,3 |
| GPT Image 2.5 con inpainting (MNW) | 117 | 76,9 | 29,1 | 34,2 |
| OpenFake Reddit | 387 | 95,3 | 94,3 | 96,9 |
| WasItAIGenerated, originales | 128 | 85,9 | 85,9 | 85,9 |

| Imágenes reales marcadas erróneamente | n | Sin tocar | JPEG q60 | Lado corto 512 |
|---|---:|---:|---:|---:|
| Fotos de móvil | 500 | 0,2 | 0,2 | 0,4 |
| WhatsApp, móviles no vistos | 300 | 0,0 | 0,0 | 0,3 |
| Fotos web | 300 | 1,7 | 3,0 | 2,3 |
| WasItAIGenerated, originales | 240 | 5,0 | 2,5 | 5,4 |
| Reddit | 294 | 7,5 | 4,4 | 11,6 |

Falsos positivos agregados sobre todas las imágenes reales: 2,56 %. En el benchmark frontier WasItAIGenerated (nunca visto en entrenamiento), con muestras pequeñas de 3 a 14 imágenes por generador, se reportan detecciones del 92,9 % para Nano Banana Pro, 96,4 % para Nano Banana 2.1, 100 % para GPT Image 2, Qwen Image 3, FLUX 3, HiDream O1, Krea 2 Turbo, MAI Image 2.5 y Kling Image v3, y valores entre 80 y 83,3 % para Seedream 5 Pro, Z-Image Turbo y Meta Muse. El autor advierte que estas muestras son pequeñas y deben interpretarse como indicio, no como medición. No se ha realizado comparación con otros detectores.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el modelo tiene 22,6 M de parámetros y el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; en servidor, GPU consumer como RTX 3060 o superiores son más que suficientes.
- Cabe en cualquier GPU consumer e incluso en CPU: el autor reporta aproximadamente 1 segundo por imagen en CPU de portátil.
- Opciones de despliegue: ONNX Runtime (Python), ONNX Runtime Web con WebGPU (navegador), y el script inference.py incluido en el repositorio.
- Latencia y throughput: alrededor de 1 s por imagen en CPU de portátil; 11,2 GFLOPs por vista, con hasta 7 vistas por imagen. No se documentan cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros detectores de imágenes generadas por IA en la información proporcionada; el autor indica explícitamente que no ha realizado comparación con otros detectores. Como referencia de la arquitectura base, se puede comparar con el propio DINOv3 ViT-S/16 original, del que deriva:

| Modelo | Parámetros | Tarea | Licencia | Formato |
|---|---|---|---|---|
| Is It AI (orz99) | 22,6 M | Detección de imágenes IA | DINOv3 License (no comercial) | ONNX, safetensors |
| DINOv3 ViT-S/16 (timm) | ~22 M | Embeddings visuales auto-supervisados | DINOv3 License | safetensors |
| Otros detectores de IA | No disponible | Detección de imágenes IA | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es solo un indicio para uso personal, no comercial y de investigación; no debe usarse como evidencia ni para acusar a personas.
- No debe emplearse para moderación automática ni para tomar decisiones sobre personas.
- Falla en muchas imágenes con inpainting o edición parcial: la detección cae al 76,9 % sin recompresión y al 29,1 % tras JPEG q60 en el conjunto MNW.
- "Sin signos de IA" no significa que la imagen sea auténtica.
- Algunos generadores se detectan con menos frecuencia que los listados, y los nuevos pueden pasar desapercibidos.
- Los falsos positivos varían según la fuente: 0 % en WhatsApp con móviles no vistos, pero hasta 7,5 % en imágenes de Reddit y 5 % en WasItAIGenerated.
- La licencia DINOv3 restringe el uso comercial; es imprescindible revisar el archivo LICENSE.md antes de cualquier despliegue en producción.
- El modelo no procesa texto ni soporta instrucciones; es exclusivamente un clasificador de imágenes.
- El score de salida es un logit crudo, no una probabilidad calibrada; los umbrales deben fijarse con detector.json y validarse sobre el dominio de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/is-it-ai
- Repositorio GitHub (extensión de navegador, código de entrenamiento y documentación): https://github.com/oscaritocyber/is-it-ai
- Documentación de datos de entrenamiento: https://github.com/oscaritocyber/is-it-ai/blob/main/docs/DATA.md
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Dataset de benchmark WasItAIGenerated: https://huggingface.co/datasets/wasitaigeneratedcom/frontier-image-video-bench-2026-10
