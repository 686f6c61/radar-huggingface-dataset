# zhouxzh/scrfd-mobilefacenet-ascend310b-om

## Resumen

El modelo identificado como `zhouxzh/scrfd-mobilefacenet-ascend310b-om` es un artefacto de despliegue publicado en Hugging Face por el usuario zhouxzh. Por la nomenclatura del identificador, se trata de una conversión del detector facial SCRFD (Sample and Computation Redistribution for Face Detection) con backbone MobileFaceNet, compilado al formato `.om` (offline model) que utiliza el compilador CANN de Huawei para ejecutarse sobre aceleradores Ascend, en concreto el SoC Ascend 310B.

El problema que resuelve es el de disponer de un detector de caras optimizado y precompilado para hardware de inferencia de borde de Huawei (Ascend 310B), de forma que un desarrollador pueda desplegarlo sin pasar por el proceso de conversión y compilación con ATC. No es un modelo de lenguaje ni un modelo generativo: es un componente de visión por computador de tipo detector de objetos de una sola etapa, orientado a caras.

La información publicada es extremadamente escasa. La model card únicamente declara la licencia Apache 2.0 y no incluye descripción, métricas, instrucciones de uso ni detalles de entrenamiento. No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-09. Cualquier dato técnico que no aparezca en la información proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCRFD (detector facial de una etapa) con backbone MobileFaceNet, compilado a formato .om para Ascend |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el formato .om implica un grafo compilado y probablemente cuantizado, pero no se especifica el esquema) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | .om (offline model de CANN/Ascend); no se publican safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

SCRFD es un detector facial de una sola etapa que redistribuye la computación entre el backbone y las cabezas de detección para mejorar el equilibrio entre precisión y coste computacional. MobileFaceNet es una red convolucional ligera diseñada originalmente para reconocimiento facial, que aquí actúa como extractor de características. La combinación da lugar a un detector de caras de bajo coste, adecuado para inferencia en dispositivos de borde.

El artefacto publicado no es el modelo original en PyTorch, sino su compilación al formato `.om` mediante el compilador ATC del stack CANN de Huawei, dirigida al Ascend 310B. No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, las técnicas de aumento de datos ni si hubo destilación o ajuste fino. Tampoco se documenta la resolución de entrada esperada, el número de anchors, la estrategia de post-procesado (NMS) ni las capas de salida del grafo compilado.

## Capacidades

- Detección de caras en imágenes: localización de rostros mediante cajas delimitadoras, según la arquitectura SCRFD.
- Inferencia sobre acelerador Ascend 310B mediante el runtime CANN, al estar empaquetado en formato `.om`.
- Ejecución en entornos de borde o servidor con hardware Huawei Ascend, no en GPU convencional ni CPU estándar sin conversión previa.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general más allá de la detección facial.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No se documentan capacidades adicionales como estimación de landmarks, atributos faciales o reconocimiento de identidad; solo la detección propia de SCRFD.

## Casos de uso

- Control de acceso y presencia: el detector puede localizar caras en el flujo de una cámara para activar etapas posteriores de reconocimiento o verificación, aprovechando su bajo coste computacional en Ascend 310B.
- Analítica de aforo y conteo de personas: integrado en un pipeline de vídeo, permite contar rostros por fotograma en entornos con hardware Huawei, sin necesidad de GPU dedicada.
- Preprocesado para reconocimiento facial: las cajas generadas por SCRFD sirven para recortar y alinear rostros antes de pasarlos a un modelo de embeddings faciales.
- Despliegue en cámaras y dispositivos de borde: al estar compilado para Ascend 310B, encaja en equipos con ese SoC donde no se puede ejecutar PyTorch de forma eficiente.
- Moderación y anonimización de imágenes: detección de caras para aplicar desenfoque automático en fotogramas de vídeo o fotografías antes de su publicación.
- Automatización de pipelines de visión en infraestructura Huawei: sirve como bloque precompilado dentro de soluciones que ya utilizan CANN, reduciendo el trabajo de integración y conversión de modelos.
- Pruebas de concepto y evaluación de hardware Ascend: útil para validar el rendimiento de un detector facial ligero en el Ascend 310B antes de invertir en un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Ascend 310B con el stack CANN instalado; el formato `.om` está compilado específicamente para ese acelerador.
- VRAM estimada: no disponible; depende del tamaño del grafo compilado y del esquema de cuantización aplicado por ATC, que no se documenta.
- GPU recomendadas: no aplica; el artefacto no está pensado para GPU NVIDIA ni AMD. Para usar el modelo en GPU habría que recurrir al modelo SCRFD original en PyTorch u ONNX y convertirlo.
- ¿Cabe en GPU de consumo? No en el formato publicado; requiere Ascend. El modelo original de SCRFD-MobileFaceNet es ligero y cabría en GPUs de consumo, pero eso no es lo que se distribuye aquí.
- Opciones de despliegue: runtime CANN de Huawei (por ejemplo, mediante las APIs de inferencia de Ascend), y previsiblemente el entorno MindX o herramientas equivalentes del ecosistema Huawei. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhouxzh/scrfd-mobilefacenet-ascend310b-om | Detector facial, formato .om para Ascend | MobileFaceNet | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| SCRFD original (InsightFace) | Detector facial, PyTorch/ONNX | SCRFD propio (varias variantes) | Resolución de imagen configurable | Licencia del proyecto InsightFace (no disponible en esta ficha) | Repositorio InsightFace |
| RetinaFace | Detector facial de una etapa | ResNet / MobileNet | Resolución de imagen configurable | Licencia del proyecto original (no disponible en esta ficha) | Repositorios públicos |
| YuNet | Detector facial ligero | CNN propia | Resolución de imagen configurable | Licencia del proyecto original (no disponible en esta ficha) | OpenCV / repositorios públicos |

La comparación directa de rendimiento no es posible porque este artefacto no publica métricas. La diferencia principal frente a las alternativas es el formato de despliegue: este paquete está atado al Ascend 310B, mientras que los demás se distribuyen en formatos portables.

## Limitaciones y advertencias

- Información prácticamente inexistente: la model card solo declara la licencia, sin descripción, métricas, instrucciones ni detalles de entrenamiento.
- Sin evidencia de validación: cero descargas y cero likes; no hay señales de uso o revisión por parte de la comunidad.
- Acoplamiento al hardware: el formato `.om` está compilado para Ascend 310B; no es portable a GPU o CPU sin reconvertir el modelo original.
- Riesgo de sesgo: los detectores faciales entrenados con datasets no documentados pueden tener sesgos de rendimiento por tono de piel, género, edad u oclusión; aquí no se puede evaluar porque no se publica el dataset.
- Falsos positivos y negativos: como todo detector, puede fallar en caras pequeñas, giradas, ocluidas o con poca iluminación; no se documentan umbrales ni métricas de precisión.
- Licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo original de SCRFD y de los pesos de partida, lo que puede afectar a la redistribución.
- Fecha de creación anómala (2026-12-09): conviene verificar la procedencia y la integridad del artefacto antes de usarlo en producción.
- Sin soporte de texto ni de lenguaje: no debe evaluarse como un modelo de IA generativa.

## Enlaces

- Hugging Face: https://huggingface.co/zhouxzh/scrfd-mobilefacenet-ascend310b-om
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
