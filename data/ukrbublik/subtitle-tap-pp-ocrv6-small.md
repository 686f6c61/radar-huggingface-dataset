# ukrbublik/subtitle-tap-pp-ocrv6-small

## Resumen

Subtitle Tap PP-OCRv6 Small es un paquete de runtime publicado por ukrbublik que empaqueta el grafo ONNX y el diccionario del modelo de reconocimiento de texto PaddlePaddle PP-OCRv6 Small (revisión b8f84f0). No se trata de un modelo entrenado desde cero, sino de una redistribución del artefacto upstream de PaddleOCR orientada a su uso en la aplicación Subtitle Tap, probablemente para extracción de subtítulos incrustados en vídeo. Incluye además una conversión del mismo grafo ONNX a MNN para inferencia offline en Android.

El modelo resuelve la tarea de reconocimiento óptico de caracteres (OCR) a nivel de línea de texto: recibe una imagen recortada de una línea de texto y devuelve la secuencia de caracteres correspondiente. La relevancia de este paquete es práctica: ofrece los pesos en un formato portable (ONNX y MNN) con licencia Apache 2.0, lo que facilita su integración en aplicaciones de escritorio y móviles sin depender del stack completo de Paddle.

La información publicada es mínima: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y la model card se limita a describir la procedencia de los ficheros. No se detallan parámetros, longitud de contexto ni composición del dataset de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional y recurrente para reconocimiento de texto (PP-OCRv6 Small rec), exportada a ONNX y MNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | no disponible (el paquete incluye grafo ONNX y conversión MNN; no se especifican variantes cuantizadas) |
| Idiomas soportados | no disponible (el diccionario proviene de `inference.yml` de PP-OCRv6 Small, sin listado explícito) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y MNN |

## Arquitectura y entrenamiento

El paquete redistribuye el grafo del reconocedor PP-OCRv6 Small de PaddlePaddle, un modelo de OCR de línea basado en una red convolucional para extracción de características seguida de una etapa de decodificación de secuencia (la familia PP-OCR emplea típicamente CTC o atención sobre secuencias). El autor no aporta detalles sobre la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset, que corresponden al proyecto upstream PaddleOCR.

La única innovación técnica documentada es la conversión del grafo ONNX a MNN para inferencia offline en Android, lo que permite ejecutar el reconocedor en dispositivos móviles sin conexión. El diccionario se exporta como una lista ordenada de caracteres, un símbolo por línea, tomada del `inference.yml` upstream. No se menciona RLHF, DPO ni ajuste fino adicional por parte del autor de este paquete.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) a nivel de línea, orientado a recortes de subtítulos.
- Extracción de subtítulos incrustados en fotogramas de vídeo, que es el caso de uso que sugiere el nombre del paquete.
- Inferencia offline en Android mediante el grafo MNN.
- Inferencia portable en otros entornos mediante el grafo ONNX.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: dependen del diccionario upstream de PP-OCRv6 Small; no se especifica la lista de idiomas en la información disponible.

## Casos de uso

- Extracción de subtítulos quemados en vídeo: se recortan las regiones de subtítulo de cada fotograma y se pasan al reconocedor para obtener el texto, útil para generar ficheros SRT a partir de material audiovisual.
- Indexación y búsqueda de contenido audiovisual: el texto extraído permite construir índices de búsqueda sobre la transcripción visible en pantalla.
- Aplicaciones Android offline: la conversión MNN permite ejecutar el OCR en el dispositivo sin enviar imágenes a un servidor, lo que reduce latencia y preserva la privacidad.
- Digitalización de capturas y documentos con texto en línea: el modelo reconoce líneas de texto recortadas, adecuado para pipelines de digitalización simples.
- Preprocesado para pipelines de traducción: el texto reconocido de subtítulos puede alimentar un traductor posterior.
- Automatización de accesibilidad: generación de transcripciones a partir de contenido en vídeo para lectores de pantalla o subtitulado automático.
- Integración en herramientas de escritorio con ONNX Runtime: al ser un grafo ONNX ligero, puede desplegarse en aplicaciones de escritorio sin dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de OCR pequeño (variante Small de PP-OCRv6), la huella esperada es reducida, pero no se publican cifras.
- GPU recomendadas: no disponible; el paquete está pensado para inferencia CPU y móvil (MNN), por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0.0 GB) y la variante Small, aunque no se confirma con datos publicados.
- Opciones de despliegue: ONNX Runtime para el grafo ONNX; MNN para Android; el stack PaddleOCR upstream como alternativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Subtitle Tap PP-OCRv6 Small | OCR de línea (rec) | ONNX, MNN | Apache 2.0 | no aplica | Hugging Face, 0 descargas |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | OCR de línea (rec) upstream | ONNX | no disponible en la información | no aplica | Hugging Face (modelo base) |
| PP-OCRv6 (otras variantes de PaddleOCR) | OCR de línea | Paddle, ONNX | Apache 2.0 (proyecto PaddleOCR) | no aplica | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no se documentan parámetros, dataset, idiomas ni métricas, lo que dificulta evaluar su calidad antes de integrarlo.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en la misma fecha, lo que sugiere un paquete recién publicado sin validación comunitaria.
- Al ser una redistribución, los sesgos y errores de reconocimiento son los del modelo upstream PP-OCRv6 Small, no documentados aquí.
- Riesgo de alucinación de caracteres en imágenes de baja calidad, típico de los reconocedores CTC, sin métricas publicadas que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream y del diccionario original.
- No se especifican los idiomas cubiertos por el diccionario, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- El paquete incluye una conversión MNN cuyo proceso de conversión no está documentado; puede haber diferencias de precisión respecto al grafo ONNX original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukrbublik/subtitle-tap-pp-ocrv6-small
- Modelo base upstream: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Revisión upstream referenciada: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx/tree/b8f84f0b80c529de40b4fbb3544b84fa7233a513
- Proyecto PaddleOCR: no disponible en la información proporcionada
- Repositorio MNN: no disponible en la información proporcionada
