# scrypted/plugin-models

## Resumen

`scrypted/plugin-models` es un repositorio de modelos de detección de objetos publicado por Scrypted, el proyecto de videovigilancia (NVR) de código abierto. No se trata de un modelo de lenguaje generativo, sino de un paquete de pesos preentrenados que el plugin de Scrypted NVR utiliza para tareas de visión por computador: detección de personas, vehículos, animales y otros objetos en flujos de vídeo de cámaras IP.

El repositorio se distribuye con licencia MIT y un tamaño de 4,0 GB, y contiene artefactos en múltiples formatos de despliegue (TFLite, CoreML, ONNX y OpenVINO), lo que permite ejecutar la inferencia en distintos backends de hardware: desde dispositivos Apple con Neural Engine hasta CPUs Intel con aceleración OpenVINO o GPUs mediante ONNX Runtime. Esta diversidad de formatos es su rasgo más distintivo frente a repositorios que solo publican pesos en safetensors o GGUF.

Es relevante para desarrolladores que construyen sistemas de vigilancia local o domótica, porque ofrece un conjunto de detectores optimizados para ejecución en el borde (edge), sin necesidad de infraestructura cloud. La model card es extremadamente escueta y no documenta arquitectura, parámetros, contexto ni idiomas, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de detección de objetos; familia concreta no documentada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuyen artefactos TFLite, CoreML, ONNX y OpenVINO, probablemente con cuantización int8, pero no se especifica) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | MIT |
| Formato de pesos | TFLite, CoreML, ONNX, OpenVINO |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura de los detectores incluidos. Por el contexto (detección de objetos para NVR) y los formatos publicados (TFLite, CoreML, ONNX, OpenVINO), es razonable inferir que se trata de detectores ligeros tipo SSD, YOLO o similares, optimizados para inferencia en tiempo real sobre fotogramas de vídeo, pero el autor no lo confirma en la model card. No se documentan datos de entrenamiento, número de tokens o imágenes, composición del dataset, ni si hubo ajuste fino o destilación.

Tampoco se describe ninguna innovación técnica específica más allá de la exportación multiplataforma a cuatro runtimes distintos, que es en sí misma la principal aportación práctica del repositorio: permite al plugin de Scrypted elegir el backend más adecuado según el hardware del usuario (Neural Engine en Apple, OpenVINO en Intel, ONNX Runtime en GPU/CPU, TFLite en Android o Linux embebido).

## Capacidades

- Detección de objetos en imágenes y fotogramas de vídeo (clases concretas no documentadas; por el uso en NVR se esperan personas, vehículos y animales).
- Inferencia en el borde en cuatro backends: TensorFlow Lite, CoreML, ONNX Runtime y OpenVINO.
- Integración directa con Scrypted NVR para disparar eventos y grabaciones.
- Ejecución local sin dependencia de servicios cloud.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, porque no es un modelo de lenguaje.

## Casos de uso

- Videovigilancia doméstica con detección de personas: el plugin de Scrypted NVR procesa fotogramas de cámaras IP y usa estos detectores para etiquetar eventos, reduciendo falsas alarmas frente a detección por movimiento.
- Automatización del hogar: al detectar un vehículo o una persona en una zona concreta, el detector puede disparar rutinas en Home Assistant u otros sistemas domóticos integrados con Scrypted.
- Despliegue en hardware Apple: gracias al artefacto CoreML, la inferencia se acelera en el Neural Engine de Macs y dispositivos iOS, útil para instalaciones domésticas sin GPU dedicada.
- Servidores Intel sin GPU: el formato OpenVINO permite ejecutar la detección en CPU con aceleración de instrucciones, adecuado para mini-PC y NAS domésticos.
- Pipelines personalizados con ONNX Runtime: un desarrollador puede cargar los pesos ONNX fuera de Scrypted para integrarlos en su propio servicio de análisis de vídeo en Python.
- Aplicaciones móviles o embebidas: el artefacto TFLite facilita la integración en dispositivos Android o Linux de bajos recursos para detección en tiempo real.
- Investigación y prototipado: al ser MIT, se puede reutilizar y modificar libremente para experimentos de detección en el borde con distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de detectores ligeros y con variantes OpenVINO/TFLite, es probable que funcionen en CPU sin GPU, pero no se confirma.
- GPU recomendadas: no disponible; cualquier GPU compatible con ONNX Runtime o CoreML podría servir, pero el autor no especifica modelos.
- Compatibilidad con GPU de consumo: probable en RTX 4090, RTX 3090 o similares vía ONNX Runtime, aunque no está documentado.
- Opciones de despliegue: TensorFlow Lite, CoreML, ONNX Runtime y OpenVINO; el uso previsto es a través del plugin de Scrypted NVR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica la familia concreta de detectores ni permite comparar parámetros o precisión con alternativas como YOLOv8, MobileNet-SSD o EfficientDet.

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, clases detectadas, métricas de precisión ni procedencia de los datos de entrenamiento, lo que dificulta evaluar su calidad.
- Al ser un repositorio agregado de modelos para un plugin, la licencia MIT se aplica al paquete, pero conviene verificar la licencia de cada detector subyacente antes de redistribuirlo.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de objetos; sin benchmarks publicados no se puede estimar su tasa de error.
- No está pensado para tareas de lenguaje, razonamiento ni generación; usarlo fuera de la detección de objetos no es adecuado.
- El tamaño del repo (4,0 GB) implica descargas pesadas y espacio en disco considerable para despliegues embebidos.
- No se especifican sesgos demográficos ni de otro tipo; en vigilancia, los sesgos de detección de personas pueden tener implicaciones éticas y legales que deben evaluarse antes de un despliegue en producción.
- La fecha de actualización indicada (2026-12-12) es posterior a la de creación y podría reflejar metadatos inconsistentes; conviene verificar el estado real del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scrypted/plugin-models
- Documentación de Scrypted NVR: https://docs.scrypted.app
