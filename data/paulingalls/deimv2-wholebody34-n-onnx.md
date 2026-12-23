# paulingalls/deimv2-wholebody34-n-onnx

## Resumen

DEIMv2-Wholebody34 N es un detector de objetos en formato ONNX que identifica de forma conjunta cuerpos, cabezas y caras de personas, además de otras 31 clases relacionadas con el cuerpo humano (34 clases en total). El modelo original fue entrenado y etiquetado por PINTO0309 dentro del repositorio PINTO_model_zoo (entrada 472_DEIMv2-Wholebody34), y esta copia publicada por el usuario paulingalls es un reempaquetado sin modificar los pesos, orientado a su despliegue en ONNX Runtime y Core ML.

El modelo emplea la arquitectura DEIMv2 (detector de tipo DETR con inicialización densa) con backbone HGNetv2 en su variante más pequeña ("N") y 680 consultas de objeto sobre una entrada de 640×640 píxeles. Está destilado a partir de DINOv3 de Meta, lo que condiciona su licencia. Su relevancia radica en que un único detector ligero resuelve tres tareas de detección de personas (cuerpo completo, cabeza y cara) con un formato de salida compatible con YOLOv10, lo que simplifica pipelines de análisis de multitudes, privacidad y visión en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DEIMv2 (detector tipo DETR con consultas densas) con backbone HGNetv2-N |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en FP32; exportable a otros formatos) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 y DINOv3 License (dual, con restricciones de uso) |
| Formato de pesos | ONNX (model.onnx), con soporte para Core ML (ML Program) |
| Entrada | float32, 1×3×640×640, RGB en rango 0 a 1, sin padding (estirado) |
| Salida | output0: 1×680×6, filas `x1, y1, x2, y2, score, class` en unidades de 640 píxeles |
| Clases | 34 clases; principales: 0 cuerpo, 7 cabeza, 16 cara |
| Consultas de objeto | 680 |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

DEIMv2 es una evolución de los detectores de la familia DETR (Detection Transformer) que introduce inicialización densa para acelerar la convergencia y mejorar la precisión respecto a los DETR clásicos. El backbone es HGNetv2 en su variante "N" (la más pequeña de la familia), y el cabezal produce 680 consultas de objeto, cada una con coordenadas de caja, puntuación y clase. El modelo está destilado a partir de DINOv3 de Meta, según indica el autor original en la issue 497 del repositorio PINTO_model_zoo.

El reempaquetado realizado por paulingalls no modifica los pesos. Los cambios respecto al archivo original `deimv2_hgnetv2_n_wholebody34_680query_640x640.onnx` (SHA-256 `8b812275dfad44a77c3724accd72b4cbf568aa2554a03759e340dd60f9ce2d71`) son cuatro: desactivar `ceil_mode` en un MaxPool de stride 1 (sin efecto numérico, pero requerido por el formato ML Program de Core ML); cambiar la entrada de BGR 0-255 a RGB 0-1; adoptar el layout de salida de YOLOv10 en unidades de 640 píxeles; y almacenar los nombres de clase como metadatos. La equivalencia del cambio de pooling se verificó sobre 300 fotogramas de vídeo con ONNX Runtime 1.24.4 y el execution provider de Core ML: todas las cajas de cuerpo, cabeza y cara con puntuación ≥ 0.5 coincidieron con el modelo original en CPU (solapamiento > 0.9, diferencia de puntuación < 0.05). El `model.onnx` resultante tiene SHA-256 `901f2b0091e8169632ceb7b7e8781e8ad5681c1adbf649fa278784da410ca0b2`.

## Capacidades

- Detección de personas en tres granularidades simultáneas: cuerpo completo (clase 0), cabeza (clase 7) y cara (clase 16).
- Detección de 31 clases adicionales relacionadas con el cuerpo humano, cuyos nombres están en los metadatos `names` del modelo.
- Salida en formato YOLOv10 (filas de seis valores: coordenadas, puntuación y clase), lo que facilita la integración con pipelines existentes de post-procesado tipo YOLO.
- Ejecución en ONNX Runtime, incluido el execution provider de Core ML con `ModelFormat=MLProgram`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es exclusivamente un modelo de visión por computador para detección de objetos.
- No tiene capacidades multilingües ni de procesamiento de audio.

## Casos de uso

- Análisis de multitudes en vídeo: el modelo detecta cuerpos, cabezas y caras en un único pase sobre fotogramas de 640×640, lo que permite contar personas y estimar densidad en escenas concurridas sin encadenar tres detectores separados.
- Difuminado de caras por privacidad (RGPD): al devolver las cajas de cara (clase 16) directamente, se puede aplicar un desenfoque o pixelado automático antes de almacenar o publicar imágenes y vídeo.
- Control de acceso y presencia en interiores: la detección conjunta de cuerpo y cabeza permite verificar la presencia de personas en umbrales o zonas restringidas incluso cuando la cara no es visible, con un modelo ligero apto para dispositivos de borde.
- Aplicaciones en iOS y macOS mediante Core ML: el reempaquetado está verificado con el execution provider de Core ML en formato ML Program, por lo que puede embeberse en apps nativas de Apple para detección en tiempo real desde la cámara.
- Sistemas de videovigilancia y aforo: la salida en layout YOLOv10 y en unidades de 640 píxeles simplifica el post-procesado (NMS, umbralización) en pipelines ya existentes basados en YOLO, reduciendo el coste de integración.
- Investigación en visión por computador: el modelo sirve como referencia ligera para experimentos de detección whole-body con 34 clases, y su procedencia desde DINOv3 lo hace útil en estudios sobre destilación de detectores.
- Análisis de comportamiento y ergonomía: las cajas de cabeza y cuerpo permiten estimar orientación, altura relativa o posturas básicas en entornos de trabajo o deporte, aunque el modelo no incluye keypoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de validación aportada es la equivalencia numérica del reempaquetado frente al modelo original: sobre 300 fotogramas de vídeo, todas las cajas con puntuación ≥ 0.5 coincidieron con solapamiento > 0.9 y diferencia de puntuación < 0.05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un modelo "N" (el más pequeño de la familia HGNetv2) con entrada de 640×640 y 680 consultas, cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090, A100 o H100, aunque el modelo está claramente orientado a dispositivos de borde.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; también en CPU y en el Neural Engine de Apple vía Core ML.
- Opciones de despliegue: ONNX Runtime (CPU y execution provider de Core ML con `ModelFormat=MLProgram`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput estimados: no disponibles. La validación se realizó con ONNX Runtime 1.24.4 sobre 300 fotogramas de vídeo, pero no se publican cifras de latencia ni FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEIMv2-Wholebody34 N (este) | DEIMv2 / DETR, HGNetv2-N | 34 (cuerpo, cabeza, cara y 31 más) | 640×640 RGB 0-1 | Apache 2.0 + DINOv3 License | ONNX en Hugging Face |
| PINTO_model_zoo 472_DEIMv2-Wholebody34 (original) | DEIMv2 / DETR | 34 | 640×640 | Apache 2.0 | GitHub PINTO_model_zoo |
| Detectores YOLO whole-body (p. ej. YOLOv8-pose) | YOLO | keypoints corporales, no clases whole-body | variable | AGPL/GPL según variante | Ultralytics |
| Detectores faciales dedicados (p. ej. RetinaFace) | CNN | cara | variable | variable | múltiples |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de precisión o velocidad frente a estas alternativas.

## Limitaciones y advertencias

- Licencia dual con restricciones: además de Apache 2.0, el modelo se distribuye bajo la DINOv3 License de Meta, que restringe usos militares, de armas, nucleares y de espionaje. Es obligatorio leer ambas licencias antes de cualquier uso, especialmente comercial.
- El modelo no es una creación del publicador del repositorio: los pesos y el etiquetado pertenecen a PINTO0309, y esta copia no está afiliada ni respaldada por el autor original ni por Meta.
- Riesgo de alucinación en detección: como todo detector, puede producir falsos positivos y falsos negativos, especialmente en escenas con oclusiones, personas parcialmente visibles o condiciones de iluminación adversas; no se han publicado métricas de precisión (mAP) que permitan acotar este riesgo.
- Preprocesado obligatorio: la entrada debe ser RGB en rango 0-1 y estirada a 640×640 sin padding; usar BGR 0-255 o letterboxing producirá resultados incorrectos.
- Dependencia de Core ML: el cambio de `ceil_mode` fue necesario para el formato ML Program; en otros runtimes el comportamiento es equivalente, pero conviene validar en el entorno de despliegue concreto.
- Sin información sobre sesgos: no se han publicado análisis de sesgo por género, tono de piel, edad o etnia, lo que es relevante en aplicaciones de vigilancia o control de acceso.
- Idiomas: no aplica, pero el modelo no procesa texto ni metadatos semánticos más allá de los nombres de clase.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues que permitan evaluar su soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/paulingalls/deimv2-wholebody34-n-onnx
- Modelo original en PINTO_model_zoo: https://github.com/PINTO0309/PINTO_model_zoo/tree/main/472_DEIMv2-Wholebody34
- Issue sobre la destilación desde DINOv3: https://github.com/PINTO0309/PINTO_model_zoo/issues/497
- Licencia DINOv3: https://huggingface.co/paulingalls/deimv2-wholebody34-n-onnx/blob/main/LICENSE-DINOV3.md
