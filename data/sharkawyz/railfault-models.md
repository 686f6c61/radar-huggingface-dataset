# Sharkawyz/railfault-models

## Resumen

RailFault AI models es una colección de modelos ONNX publicada por el usuario Sharkawyz (Hugging Face) orientada a la inspección ferroviaria asistida por visión artificial y a la detección de objetos aéreos. No se trata de un modelo de lenguaje, sino de un conjunto de siete artefactos ONNX que cubren tareas de detección de defectos en vía, detección de obstáculos, clasificación de escenas ferroviarias, detección de objetos en vuelo y clasificación del tipo de dron. Los modelos están pensados para ejecutarse en el navegador mediante onnxruntime-web, lo que explica el formato y el tamaño contenido del repositorio (0,2 GB).

El paquete incluye detectores basados en la familia YOLO, un clasificador de escenas de cuatro clases, un subclasificador EfficientNet-B0 para distinguir ala fija de cuadricóptero y un clasificador temporal LSTM que aprovecha el movimiento del objeto rastreado para desambiguar entre dron, ave, avión y helicóptero. Esta combinación sugiere un pipeline de seguridad ferroviaria con componente de vigilancia aérea, probablemente asociado a una demo web.

La relevancia es acotada: se publica sin model card extensa, sin métricas de entrenamiento ni información sobre datasets, y con cero likes y 74 descargas en el momento de la consulta. Resulta útil como referencia de despliegue ONNX en cliente, pero no como modelo de propósito general ni como base para evaluaciones comparativas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: detectores YOLO (defect, detector, airborne), clasificador de escenas (no especificado), EfficientNet-B0 (drone_subclf), LSTM (lstm_temporal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen ya en ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime-web) |

## Arquitectura y entrenamiento

El repositorio agrupa siete ficheros ONNX con funciones diferenciadas. `defect.onnx` es un detector YOLO de una clase para defectos de vía; `detector.onnx` es un YOLO de seis clases para obstáculos; `scene_classifier.onnx` clasifica escenas ferroviarias en cuatro clases; `airborne.onnx` detecta avión, ave, dron y helicóptero; `drone_subclf.onnx` usa EfficientNet-B0 para separar ala fija de cuadricóptero; y `lstm_temporal.onnx` clasifica el objeto rastreado a partir del movimiento en una secuencia. El fichero `config.json` acompaña a los pesos con nombres de clase, umbrales y ajustes de preprocesado.

No se documentan en la información disponible el número de parámetros por modelo, los volúmenes ni la composición de los datasets de entrenamiento, las técnicas de aumento de datos, el régimen de fine-tuning ni si hubo etapas de destilación o cuantización previas a la exportación a ONNX. Tampoco se especifica la variante concreta de YOLO (v5, v8, v11 u otra) ni la resolución de entrada, aunque el uso de onnxruntime-web y el tamaño total del repositorio apuntan a variantes ligeras aptas para inferencia en cliente.

## Capacidades

- Detección de defectos en vía ferroviaria con un detector YOLO de una sola clase.
- Detección de obstáculos en el entorno ferroviario con un detector YOLO de seis clases.
- Clasificación de escenas ferroviarias en cuatro categorías.
- Detección de objetos aéreos: avión, ave, dron y helicóptero.
- Subclasificación del tipo de dron (ala fija frente a cuadricóptero) mediante EfficientNet-B0.
- Clasificación temporal basada en movimiento para desambiguar dron, ave, avión y helicóptero sobre un objeto previamente rastreado.
- Ejecución en navegador mediante onnxruntime-web, sin backend de servidor.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto; no es un modelo lingüístico.
- Capacidades multilingües: no aplica.

## Casos de uso

- Inspección automática de vía: `defect.onnx` se integra en un pipeline de captura de vídeo a bordo o en dron para marcar tramos con posibles defectos y priorizar la revisión manual por parte de los equipos de mantenimiento.
- Detección de obstáculos en el entorno ferroviario: `detector.onnx` permite alertar sobre elementos que invaden la plataforma o la vía en sistemas de vigilancia con cámara fija, con seis clases configurables desde `config.json`.
- Clasificación de escenas para enrutado de modelos: `scene_classifier.onnx` puede actuar como etapa previa que decide qué detector aplicar (vía, estación, túnel, etc.) y así reducir cómputo en despliegues embebidos.
- Vigilancia de espacio aéreo próximo a infraestructura ferroviaria: `airborne.onnx` detecta aeronaves, aves, drones y helicópteros en las inmediaciones de la vía, útil en entornos de aeropuerto o de operación con drones.
- Discriminación de dron frente a fauna: la combinación de `airborne.onnx`, `drone_subclf.onnx` y `lstm_temporal.onnx` permite reducir falsos positivos por aves usando el tipo de dron y la coherencia temporal del movimiento del objeto rastreado.
- Demo web interactiva: el conjunto está diseñado para cargarse con onnxruntime-web, de modo que un equipo puede publicar una demo de inspección ferroviaria que se ejecute íntegramente en el navegador del usuario, sin enviar imágenes a un servidor.
- Prototipado rápido en cliente: sirve como base para validar la viabilidad de un producto de visión antes de invertir en infraestructura de inferencia en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,2 GB, por lo que cada artefacto individual es presumiblemente de pocos cientos de MB como máximo, compatible con memoria de GPU de gama media y con ejecución en CPU.
- GPU recomendadas: no disponible. Al estar orientados a onnxruntime-web, el objetivo declarado es la ejecución en navegador, con aceleración opcional por WebGPU o WebAssembly.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se documentan requisitos concretos.
- Opciones de despliegue: onnxruntime-web (navegador), y por extensión ONNX Runtime en servidor, así como otros runtimes compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailFault AI models (Sharkawyz) | Detección de defectos, obstáculos, escenas y objetos aéreos | no disponible | no aplica | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8 / YOLO11 (Ultralytics) | Detección de objetos genérica | no disponible en la informacion | no aplica | AGPL-3.0 (con licencia comercial alternativa) | Público, múltiples formatos |
| EfficientNet-B0 (Google) | Clasificación de imágenes | no disponible en la informacion | no aplica | Apache-2.0 | Público, múltiples formatos |

La comparación se limita a familias de referencia porque no se dispone de métricas del modelo evaluado; no es posible establecer una comparación cuantitativa de precisión, latencia o coste.

## Limitaciones y advertencias

- Ausencia total de métricas: no se publican mAP, precisión, recall, curvas PR ni matrices de confusión, lo que impide evaluar la calidad real de los detectores.
- Sin información sobre datasets: se desconoce la procedencia de las imágenes, la cobertura geográfica, las condiciones de iluminación y clima, y el equilibrio de clases.
- Riesgo de sesgo por dominio: al no documentarse la composición de los datos, es probable que los modelos funcionen peor fuera del entorno ferroviario concreto con el que se entrenaron.
- Riesgo de alucinación en sentido amplio: los detectores pueden generar falsos positivos en escenas no vistas, especialmente en clases poco representadas como ave o helicóptero.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el código fuente del servicio que integre estos modelos; conviene revisar la compatibilidad con el producto antes de adoptarlos.
- Sin model card detallada ni paper asociado: no hay guía de preprocesado más allá de `config.json`, ni instrucciones de integración documentadas.
- Contexto de idioma: no aplica, pero tampoco se documentan las etiquetas de clase en varios idiomas.
- Madurez: cero likes y 74 descargas, creado y actualizado en un intervalo de menos de una hora, lo que sugiere un proyecto incipiente sin validación externa.
- Para producción se recomienda validar con un conjunto propio antes de cualquier despliegue y considerar alternativas con licencia permisiva si el uso comercial está previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sharkawyz/railfault-models
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
