# TheStageAI/LFM2.5-VL-450M

## Resumen

TheStageAI/LFM2.5-VL-450M es un modelo de visión y lenguaje (VLM) de 450 millones de parámetros, empaquetado por TheStage AI a partir del modelo original LiquidAI/LFM2.5-VL-450M de Liquid AI. El modelo recibe una o varias imágenes junto con un prompt de texto y devuelve una respuesta en texto: descripciones, respuesta a preguntas visuales, OCR y extracción de campos de recibos o documentos.

La aportación de TheStage AI no es el entrenamiento del modelo, sino su compresión y empaquetado para ejecución en dispositivo (on-device) en Apple Silicon (Neural Engine, vía Core ML) y en teléfonos Snapdragon (Hexagon NPU). El paquete se distribuye cifrado y solo puede cargarse a través de los SDK de TheStage para Apple, Android y Flutter, lo que lo hace relevante para desarrolladores que necesitan inferencia de visión completamente local en móvil sin depender de la nube.

El contexto es de 4096 tokens en Android, con los tokens de imagen y de texto compartiendo la misma ventana, y se recomienda pasar entre 2 y 4 imágenes por llamada. El modelo base está bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de visión y lenguaje (VLM) de tipo transformer, empaquetado para Core ML (Apple) y Hexagon NPU (Android); `model_type` en Android: `lfm2-vl` |
| Parametros totales | 450M |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en Android; tokens de imagen y texto comparten ventana |
| Tipos de cuantizacion | No especificados por nombre; el paquete Android ocupa 0,41 GB en disco y el repo completo 12,3 GB (incluye builds por chip) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, `license: other`) |
| Formato de pesos | Paquetes Core ML `.thestage` cifrados (Apple) y builds `hexrt` para Hexagon NPU (Android); no son pesos estándar safetensors/GGUF cargables directamente |

## Arquitectura y entrenamiento

El modelo es un VLM de 450 millones de parámetros derivado de LiquidAI/LFM2.5-VL-450M. La arquitectura subyacente corresponde a la familia LFM2.5 de Liquid AI, orientada a modelos compactos, y en el empaquetado de TheStage AI se identifica en Android con `model_type` `lfm2-vl`. No se dispone en la información proporcionada de detalles sobre el número de capas, la dimensión de atención ni la composición del dataset de entrenamiento del modelo original.

El proceso de TheStage AI consiste en compresión y reempaquetado del modelo base para dos backends de aceleración: Core ML con ejecución en Neural Engine para macOS/iOS (revisión `v1.6`, con archivos precompilados por chip) y Hexagon NPU para Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5, con un build por chip (`qualcomm_sm8550` a `qualcomm_sm8850`). No se documentan en la información disponible detalles sobre RLHF, DPO u otras técnicas de alineación del modelo original.

## Capacidades

- Generación de texto a partir de imágenes y prompt (image-text-to-text).
- Descripción y captioning de imágenes.
- Respuesta a preguntas visuales (VQA).
- OCR y extracción de campos estructurados de recibos y documentos.
- Procesamiento de múltiples imágenes por llamada (se recomiendan 2 a 4).
- Streaming de la respuesta en texto.
- Inferencia completamente en dispositivo, sin conexión a la nube una vez descargado el paquete.
- Ejecución en Apple Silicon (macOS/iOS, Neural Engine) y en Snapdragon (Android, Hexagon NPU).
- Integración mediante SDK de TheStage para Swift, Kotlin y Flutter.

## Casos de uso

- Digitalización de recibos en una app móvil: el modelo extrae campos como importe, fecha o comerciante a partir de la foto del recibo, ejecutándose en el Neural Engine o en la Hexagon NPU sin enviar datos sensibles a un servidor.
- OCR en documentos de identidad o formularios: al procesar la imagen localmente, se evita el envío de documentos personales a terceros, lo que simplifica el cumplimiento de normativas de privacidad.
- Accesibilidad para personas con discapacidad visual: la app captura una foto y el modelo genera una descripción en una frase (caso de uso mostrado en el ejemplo del SDK), con la ventaja de funcionar sin conexión.
- Asistente de compras o inventario: el usuario fotografía un producto o una estantería y formula preguntas sobre lo que aparece; el límite de 4096 tokens y las 2 a 4 imágenes por llamada encajan con consultas puntuales.
- Etiquetado automático de fotos en la galería del dispositivo: generación de captions repetibles con temperatura 0, tal como muestra el ejemplo de uso del SDK de Apple.
- Verificación de documentos en campo (por ejemplo, en logística o seguros): el modelo responde preguntas sobre una foto de un albarán o etiqueta directamente en el móvil, sin necesidad de cobertura de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon: ejecución en Neural Engine mediante Core ML (revisión `v1.6`), con archivos precompilados por chip para macOS e iOS.
- Inferencia en Android: ejecución en Hexagon NPU de Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5; el build Android ocupa 0,41 GB en disco.
- No se especifica VRAM ni memoria unificada mínima en la información disponible.
- No cabe plantear despliegue en GPU de escritorio convencional (A100, H100, RTX 4090): el paquete está orientado exclusivamente a NPU de móvil y Apple Silicon.
- Opciones de despliegue: SDK de TheStage para Apple (Swift), Android (Kotlin) y Flutter; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los motores cifrados no están pensados para cargarse directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TheStageAI/LFM2.5-VL-450M | 450M | 4096 tokens (Android) | LFM Open License v1.0 | Paquete cifrado vía SDK de TheStage (Apple/Android) |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | LFM Open License v1.0 | Pesos del modelo original en Hugging Face |
| Otros VLM on-device de tamano similar | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el modelo original de Liquid AI, del que este paquete es una versión cuantizada y empaquetada para NPU; la diferencia principal es el formato de despliegue (Core ML/Hexagon frente a pesos estándar) y el acceso restringido mediante token y SDK.

## Limitaciones y advertencias

- Los motores están cifrados y no pueden cargarse directamente: requieren un token de acceso de app.thestage.ai y los SDK de TheStage, lo que introduce dependencia de un proveedor externo.
- El paquete no es una release oficial de Liquid AI; es producido por TheStage AI.
- Contexto limitado a 4096 tokens en Android, compartido entre imagen y texto, lo que restringe el número de imágenes y la longitud de las respuestas.
- Tamaño de 450M parámetros: capacidad de razonamiento y conocimiento limitada en comparación con VLMs de mayor escala; no se dispone de benchmarks que cuantifiquen su precisión en OCR o VQA.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento en castellano sin verificación previa.
- Riesgo de alucinación en descripciones y extracción de campos de documentos, especialmente con imágenes de baja calidad.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de un uso comercial, ya que no es una licencia permisiva estándar.
- El repositorio ocupa 12,3 GB porque incluye builds por chip; el despliegue real debe seleccionar el build correspondiente al dispositivo.
- No se especifican requisitos de memoria ni latencias, por lo que el rendimiento real debe medirse en el dispositivo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/LFM2.5-VL-450M
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-VL-450M/blob/main/LICENSE
- Plataforma TheStage: https://app.thestage.ai
- TheStage Apple SDK: https://github.com/TheStageAI/AppleSDK
- TheStage Android SDK: https://github.com/TheStageAI/AndroidSDK
- Documentación: https://docs.thestage.ai
- Colección de modelos on-device: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStageAI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
