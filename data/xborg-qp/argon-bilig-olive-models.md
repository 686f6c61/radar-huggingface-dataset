# xborg-qp/argon-bilig-olive-models

## Resumen

Argon-Bilig Olive Models es un par de modelos ONNX de vision por computador publicados por el usuario xborg-qp para la clasificación de enfermedades del olivo (variedad Gemlik). El primero es un YOLOv8s-seg que segmenta hojas y lesiones; el segundo es un EfficientNet-B0 que clasifica la hoja en tres clases: sana, ácaro del olivo (*Aceria oleae*) y repilo o peca (*Spilocaea oleagina*).

No es un modelo de lenguaje: es un artefacto de inferencia (0,1 GB en total, sin licencia ni idioma especificados) que actúa como fuente de descarga automática de la aplicación de soporte a la decisión Argon-Bilig, la cual lo obtiene si no encuentra los archivos en `models/onnx/`. Su relevancia radica en publicar de forma abierta y reproducible una tubería de dos etapas orientada a agricultura, con contratos de entrada/salida explícitos y métricas de validación publicadas.

El sistema está versionado como v1.0.0 y se distribuye bajo la librería `onnxruntime`. No incluye pesos de otro tipo ni configuración de inferencia más allá de los propios grafos ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: YOLOv8s-seg (segmentación de instancias) + EfficientNet-B0 (clasificación de imagen) |
| Parametros totales | no disponible (el repo pesa 0,1 GB; YOLOv8s-seg 46 MB y EfficientNet-B0 16 MB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; solo pesos ONNX en precisión no especificada |
| Idiomas soportados | no aplica; el model card está en turco y las etiquetas de clase son en inglés |
| Licencia | no disponible (el autor remite al `models/onnx/README.md` del repositorio de GitHub) |
| Formato de pesos | ONNX (`yolov8_zeytin_seg.onnx`, `efficientnet_classifier.onnx`) |

Contratos de entrada y salida:

| Modelo | Entrada | Salida | Clases |
|---|---|---|---|
| YOLOv8s-seg | `images (1, 3, 640, 640)` | `output0 (1, 38, 8400)`, `output1 (1, 32, 160, 160)` | `0=leaf`, `1=lesion` |
| EfficientNet-B0 | `input (batch, 3, 224, 224)`, normalización ImageNet | `logits (batch, 3)` sin Softmax | `0=healthy`, `1=mite`, `2=peacock` |

## Arquitectura y entrenamiento

La tubería es de dos etapas. En la primera, un YOLOv8s-seg detecta y segmenta la hoja (`leaf`) y las lesiones (`lesion`) sobre imágenes de 640×640, devolviendo cajas y máscaras (salidas `output0` y `output1`). En la segunda, un EfficientNet-B0 recibe recortes de 224×224 normalizados con estadísticas de ImageNet y emite logits crudos de tres clases, sin capa Softmax incluida en el grafo.

Del proceso de entrenamiento solo se indica que los modelos forman parte de la aplicación Argon-Bilig y que los detalles de validación están en `validation/results/model_evaluation` del repositorio de GitHub. No se documenta el número de imágenes de entrenamiento, la composición del dataset, el uso de aumento de datos, ni si hubo ajuste fino, destilación o entrenamiento con arquitecturas preentrenadas en ImageNet/COCO. El paquete de conversión se etiqueta con `olive`, lo que apunta a un uso de la herramienta Olive de Microsoft para la preparación de los grafos ONNX, sin más detalle sobre configuraciones de optimización o cuantización aplicadas.

No se dispone de datos sobre innovaciones técnicas adicionales: ni decodificación especulativa, ni atención lineal, ni mecanismos de razonamiento. El model card únicamente describe los contratos de E/S y la metodología de evaluación sobre conjuntos de test.

## Capacidades

- Segmentación de instancias con YOLOv8s-seg: identifica hojas y lesiones foliares con cajas y máscaras.
- Clasificación de imagen con EfficientNet-B0: distingue hoja sana, ácaro del olivo (*Aceria oleae*) y repilo (*Spilocaea oleagina*) en tres clases.
- Tubería de dos etapas: los recortes producidos por el segmentador alimentan el clasificador.
- Inferencia portable en ONNX Runtime, con grafos listos para ejecución en CPU o GPU compatible con la librería.
- Integración como fuente de descarga automática de la aplicación Argon-Bilig (versión v1.0.0).
- Sin capacidades de generación de texto, tool calling, agentes, multilingüismo, visión general ni audio: el modelo es estrictamente un clasificador y un segmentador de imágenes.

## Casos de uso

- Ayuda al diagnóstico en campo: el usuario captura una foto de hoja, el YOLOv8s-seg localiza las lesiones y el EfficientNet-B0 clasifica el estado. La salida alimenta un sistema de soporte a la decisión que orienta al agricultor sin prescribir dosis.
- Filtrado previo de imágenes para analítica de parcela: el segmentador recorta la hoja y elimina fondo para alimentar un pipeline de conteo de lesiones por imagen.
- Monitorización de seguimiento temporal: clasificar imágenes semanales de hojas etiquetadas por árbol para observar la evolución de la incidencia en una explotación.
- Investigación agraria: obtener etiquetas automáticas de fracciones de hoja con lesión para construir datasets etiquetados a mayor escala.
- Prototipos de aplicación móvil: el peso total (62 MB entre los dos ONNX) permite ejecutar inferencia en dispositivos con ONNX Runtime y sin conexión permanente.
- Control de calidad en recolección o vivero: preclasificar lotes de hojas para separar muestras sanas y sospechosas antes de una inspección presencial.
- Aplicación de escritorio con descarga de modelos bajo demanda: la propia Argon-Bilig usa este repositorio como espejo cuando los archivos no existen en `models/onnx/`.

## Benchmarks y rendimiento

El model card publica métricas de evaluación sobre conjuntos de test:

| Modelo y tarea | Metrica | Valor |
|---|---|---|
| Clasificador (EfficientNet-B0), 718 recortes de hoja aislada | Accuracy | 0.9694 |
| Clasificador (EfficientNet-B0), 718 recortes de hoja aislada | Macro F1 | 0.9696 |
| Segmentación (YOLOv8s-seg), cajas | mAP50 | 0.9137 |
| Segmentación (YOLOv8s-seg), cajas | mAP50-95 | 0.8187 |
| Segmentación (YOLOv8s-seg), máscaras | mAP50 | 0.8804 |
| Segmentación (YOLOv8s-seg), máscaras | mAP50-95 | 0.5430 |

No se han publicado otros resultados de benchmarks en la información disponible. El informe detallado, con imágenes y desgloses, se encuentra en `https://github.com/xborg-qp/Argon-Bilig/tree/main/validation/results/model_evaluation`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra, pero ambos grafos juntos ocupan 62 MB, por lo que la memoria necesaria es del orden de cientos de MB incluyendo activaciones a 640×640.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o proveedor de ejecución correspondiente); una RTX 3060 o superior es más que suficiente. No se han publicado mediciones en A100, H100 u otras.
- Compatibilidad con GPU de consumo: sí, en cualquier GPU de consumo actual; con el YOLOv8s-seg de 46 MB y el EfficientNet-B0 de 16 MB, el entorno es muy ligero.
- Opciones de despliegue: ONNX Runtime (librería declarada), en CPU o GPU; al ser grafos ONNX, pueden servirse con servidores de inferencia compatibles con este formato. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. Los posibles puntos de referencia (otros sistemas de detección de enfermedades foliares del olivo con YOLOv8 o EfficientNet) no están evaluados con las mismas métricas ni en los mismos datos. Tampoco se dispone de los datos de licencia ni de idioma que permitan una comparación objetiva junto al resto de modelos, por lo que la fila de la tabla se marca como «no disponible».

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argon-Bilig Olive Models (par ONNX) | no disponible (62 MB en disco) | no aplica | Ver tabla de benchmarks | no disponible | Hugging Face (xborg-qp/argon-bilig-olive-models) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un prototipo de soporte a la decisión: el modelo card explícitamente advierte que no emite recomendaciones de fármaco ni de dosis.
- La licencia no está declarada en el repositorio de Hugging Face; el autor remite a `models/onnx/README.md` del proyecto de GitHub. Antes de cualquier uso comercial debe verificarse esa licencia, que no se ha podido consultar.
- El entrenamiento y la evaluación están orientados a la variedad Gemlik y a tres clases (sana, ácaro del olivo, repilo); el rendimiento fuera de esas condiciones, especies botánicas u otras enfermedades foliares no está documentado.
- La segmentación de máscaras es considerablemente inferior a la de cajas (mAP50-95 de 0,5430 frente a 0,8187); el uso sobre máscaras en producción debe validarse en el dominio concreto de captura.
- El clasificador devuelve logits sin Softmax, por lo que la confianza debe aplicarse en el código cliente; no hay umbrales de decisión documentados.
- No hay datos de sesgos de dominio (iluminación, fondo, tipo de cámara) ni de robustez frente a imágenes reales de campo, solo métricas sobre conjuntos de test internos.
- No hay información sobre cuantización ni sobre la precisión numérica de los grafos ONNX; no se puede asumir equivalencia con un hipotético modelo PyTorch original.
- El repositorio no especifica idiomas ni pipeline de Hugging Face; no está pensado para ser cargado con `transformers` ni con `inference API` genérica.

## Enlaces

- Hugging Face: https://huggingface.co/xborg-qp/argon-bilig-olive-models
- Repositorio de la aplicación y del proyecto: https://github.com/xborg-qp/Argon-Bilig
- Informe de evaluación del modelo: https://github.com/xborg-qp/Argon-Bilig/tree/main/validation/results/model_evaluation
- Documento de licencia, datos de entrenamiento y versiones: `models/onnx/README.md` dentro del repositorio de GitHub (enlace concreto no disponible)
