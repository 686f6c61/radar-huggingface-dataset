# TheStageAI/yolo11-detection

## Resumen

TheStageAI/yolo11-detection es un detector de objetos YOLO11 en su variante nano (yolo11n), exportado a Core ML y empaquetado por TheStage AI para su ejecución en hardware de Apple (macOS e iOS). El modelo original es YOLO11 de Ultralytics, un detector de una sola etapa que recibe una imagen RGB y devuelve cajas delimitadoras con clase y puntuación de confianza sobre las 80 categorías del dataset COCO. El paquete resultante ocupa aproximadamente 6 MB, lo que lo hace apto para inferencia completamente en dispositivo (on-device) sin conexión a red.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un artefacto de despliegue para visión por computador en el ecosistema Apple. Los pesos están cifrados y se distribuyen a través del SDK propietario de TheStage AI, no como ficheros cargables directamente. El propio autor advierte que la detección de objetos no forma parte de la versión actual de su SDK y que el repositorio se publica para demos e integraciones existentes, desaconsejando fijarlo en aplicaciones nuevas sin consultar previamente.

Por tanto, esta ficha describe un modelo de detección de objetos empaquetado, no un LLM: las secciones de arquitectura, entrenamiento y benchmarks se refieren al YOLO11n original de Ultralytics, y los datos específicos del empaquetado Core ML son en su mayoría no disponibles públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de una etapa, CNN con backbone y cabeza de detección; variante nano) |
| Parametros totales | no disponible (el checkpoint yolo11n ronda los 2,6 M de parámetros según Ultralytics; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada: una imagen RGB) |
| Tipos de cuantizacion | no disponible (empaquetado Core ML; el grado de cuantización no se detalla) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (hereda la de YOLO11; uso comercial sin los términos AGPL requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | Core ML cifrado, empaquetado en `subscription/macos_ios/engines.zip`; no cargable directamente, se abre vía SDK |
| Tarea | Detección de objetos |
| Clases | 80 (COCO) |
| Entrada | Una imagen RGB |
| Salida | Cajas delimitadoras, clase y confianza |
| Tamano del paquete | ~6 MB |
| Plataformas | macOS / iOS (Apple Silicon) |
| Modelo base | Ultralytics/YOLO11 (checkpoint yolo11n) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO11n de Ultralytics, un detector de objetos de una sola etapa basado en redes convolucionales. La arquitectura YOLO11 introduce mejoras respecto a versiones anteriores en el diseño del backbone y la cabeza de detección, orientadas a mejorar la relación precisión/coste computacional en variantes pequeñas. La variante nano es la de menor tamaño de la familia y está pensada para despliegue en dispositivos con recursos limitados.

Sobre el entrenamiento del checkpoint original no se aporta información en la documentación disponible: no se detallan el número de tokens (no aplica), la composición exacta del dataset más allá de las 80 clases COCO, ni si hubo etapas de ajuste fino adicionales. Lo que sí es específico de este repositorio es el proceso de exportación a Core ML y el empaquetado cifrado por parte de TheStage AI para su SDK de Apple; el autor no documenta el pipeline de conversión ni las técnicas de optimización aplicadas (cuantización, pruning u otras), por lo que estos detalles figuran como no disponibles.

## Capacidades

- Detección de objetos en imágenes RGB con salida de cajas delimitadoras, clase y confianza.
- Clasificación sobre las 80 categorías del dataset COCO.
- Inferencia completamente en dispositivo (on-device) en macOS e iOS sobre Apple Silicon.
- Ejecución sin conexión a red una vez descargados los motores a través del SDK.
- Integración mediante el SDK de TheStage AI para Apple, con autenticación por token de acceso.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta generación de texto, código, matemáticas, visión generativa, audio ni modo de razonamiento.
- Capacidades multilingües: no aplica.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones iOS: el modelo, de ~6 MB, se ejecuta en el dispositivo y permite procesar fotogramas de cámara sin enviar imágenes a un servidor, lo que reduce latencia y preserva la privacidad.
- Procesamiento por lotes de imágenes en macOS: integrable en herramientas de escritorio para etiquetar, indexar o filtrar imágenes localmente mediante el SDK de TheStage.
- Demos y pruebas de concepto del SDK de TheStage AI: el propio autor indica que los motores se publican para demos e integraciones existentes, por lo que encaja en validaciones técnicas del SDK en Apple Silicon.
- Preprocesado en pipelines de visión: uso como primer filtro para localizar objetos de interés antes de aplicar modelos más pesados o específicos.
- Aplicaciones de accesibilidad: detección de objetos en escenas capturadas por la cámara para describir el entorno al usuario, ejecutándose localmente.
- Automatización de inventario o conteo visual: detección y conteo de objetos de las clases COCO en fotografías tomadas con dispositivos Apple, sin infraestructura de servidor.
- Integraciones existentes que ya dependen del SDK: mantenimiento de funcionalidades de detección en apps ya desplegadas con el SDK de TheStage.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP), latencia ni throughput para este empaquetado Core ML, y no se proporcionan resultados del checkpoint yolo11n original en la documentación consultada.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en el chip (CPU/GPU/Neural Engine) del dispositivo Apple, no en una GPU dedicada con memoria separada.
- Hardware objetivo: dispositivos Apple Silicon (macOS e iOS); el empaquetado está orientado a Apple Silicon según las etiquetas del repositorio.
- GPU dedicadas (A100, H100, RTX 4090): no aplica para este empaquetado Core ML; para el YOLO11n original habría que consultar el repositorio de Ultralytics.
- ¿Cabe en GPU de consumo? El paquete es de ~6 MB, por lo que el requisito de memoria es mínimo; en cualquier Mac o dispositivo iOS moderno con Apple Silicon debería ejecutarse sin problema.
- Opciones de despliegue: exclusivamente a través del SDK de TheStage AI para Apple (`github.com/TheStageAI/AppleSDK`), con token de acceso creado en `app.thestage.ai`. Los motores están cifrados y no están pensados para cargarse directamente; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/yolo11-detection | Detección de objetos (Core ML) | ~6 MB | Imagen RGB | AGPL-3.0 | Pesos cifrados vía SDK TheStage |
| Ultralytics/YOLO11 (yolo11n) | Detección de objetos | ~6 MB (checkpoint nano) | Imagen RGB | AGPL-3.0 | Pesos abiertos en Hugging Face |
| Otros detectores de una etapa de tamaño nano (p. ej. variantes YOLOv8n) | Detección de objetos | Rango similar | Imagen RGB | AGPL-3.0 en la familia Ultralytics | Pesos abiertos |

La diferencia principal frente al YOLO11 original de Ultralytics no está en la capacidad del modelo, sino en el formato y el canal de distribución: este repositorio ofrece un artefacto Core ML cifrado y gestionado por SDK, mientras que el modelo base se distribuye con pesos abiertos. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial sin cumplir los términos AGPL requiere una licencia Enterprise de Ultralytics. Es una restricción relevante para productos propietarios.
- Los pesos están cifrados y solo se abren a través del SDK de TheStage AI; no son cargables directamente ni portables a otros entornos.
- El autor advierte explícitamente que la detección de objetos no forma parte de la versión actual del SDK de Apple y no tiene capítulo de documentación; recomienda no fijar este repositorio en aplicaciones nuevas sin consultar antes (contact@thestage.ai).
- Requiere token de acceso y dependencia del servicio de TheStage AI (`app.thestage.ai`) para inicializar el SDK.
- Es un modelo de detección con 80 clases COCO: no cubre categorías fuera de ese conjunto y no es un modelo de lenguaje ni generativo.
- No se documentan sesgos específicos, tasas de alucinación (no aplica en el sentido de LLM) ni métricas de precisión; el riesgo principal es la detección errónea o la omisión de objetos en escenas difíciles, sin datos publicados para cuantificarlo.
- Es un empaquetado de terceros, no una release oficial de Ultralytics.
- El repositorio tiene un tamaño declarado de 0.0 GB y muy pocas descargas (18), lo que sugiere baja adopción y escaso soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStageAI/yolo11-detection
- Modelo original YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Plataforma TheStage: https://app.thestage.ai
- SDK de TheStage para Apple: https://github.com/TheStageAI/AppleSDK
- SDK de TheStage para Android: https://github.com/TheStageAI/AndroidSDK
- Documentación de TheStage: https://docs.thestage.ai
- Colección de modelos on-device iOS/Android: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStage AI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
