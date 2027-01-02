# pictograph/kestrl-sceneparse-m

## Resumen

KESTRL-SceneParse-M es un modelo de segmentación de instancias para imágenes naturales desarrollado por pictograph sobre la arquitectura KESTRL-seg-M. Toma imágenes de 640x640 píxeles y devuelve máscaras poligonizadas con clase, confianza y caja envolvente para 150 categorías de escenas indoor y outdoor (pared, edificio, cielo, suelo, persona, coche, etc.). Se publica en formato ONNX con precisión FP32 y un repositorio de 0,1 GB, lo que facilita su despliegue en CPU mediante ONNX Runtime o a través del SDK de Pictograph.

El modelo se ha entrenado sobre ADE-20K (22.207 imágenes) durante 14 épocas con batch size 8 y learning rate 0,0004. Su relevancia actual reside en que ofrece un pipeline de segmentación de instancias listo para producción con pesos abiertos y procesamiento previo/posterior resuelto por SDK, a cambio de un rendimiento moderado (28,7 % mAP, 43,4 % mAP@50) y de una licencia personalizada condicionada por la licencia dual de ADE20K.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica, es un modelo de visión) ni los idiomas soportados, ya que la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KESTRL-seg-M (segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantizacion | FP32 (único formato publicado) |
| Idiomas soportados | no disponible (tarea visual) |
| Licencia | custom-license (other); sujeto a la licencia dual de ADE20K |
| Formato de pesos | ONNX (`kestrl-sceneparse-m.onnx`) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es KESTRL-seg-M, un modelo de segmentación de instancias que opera sobre imágenes de 640x640 en precisión FP32. La model card no detalla el backbone, el mecanismo de atención ni la cabeza de predicción, por lo que no se puede confirmar si emplea un transformer, un CNN o una combinación híbrida. La salida se decodifica en instancias con máscaras poligonizadas, caja envolvente, clase y puntuación de confianza, lo que sugiere una cabeza de segmentación con post-procesado poligonal propio.

El entrenamiento se realizó sobre el dataset ADE-20K (22.207 imágenes) con 14 épocas, batch size 8, learning rate 0,0004 y precisión FP32, versión 1.0.0. No se indica si se aplicó RLHF, DPO, aumento de datos o técnicas de decodificación especulativa. El modelo cubre 150 clases, de las cuales la model card muestra las 60 primeras (wall, building, sky, floor, tree, ceiling, road, bed, windowpane, grass, cabinet, sidewalk, person, earth, door, table, mountain, plant, curtain, chair, car, water, painting, sofa, shelf, house, sea, mirror, rug, field, armchair, seat, fence, desk, rock, wardrobe, lamp, bathtub, railing, cushion, base, box, column, signboard, chest_of_drawers, counter, sand, sink, skyscraper, fireplace, refrigerator, grandstand, path, stairs, runway, case, pool_table, pillow, screen_door y stairway).

## Capacidades

- Segmentación de instancias en imágenes naturales con salida de máscaras poligonizadas, clase, confianza y caja envolvente.
- Cobertura de 150 categorías de escenas indoor y outdoor (mobiliario, elementos arquitectónicos, paisaje, personas, vehículos y objetos).
- Procesamiento previo y posterior integrado mediante el SDK de Pictograph, que aplica la normalización y decodificación específicas de la arquitectura.
- Inferencia local con ONNX Runtime en CPU (proveedor `CPUExecutionProvider`) o a través del SDK `pictograph[inference]`.
- Ejecución en navegador, API hospedada o endpoint siempre activo mediante la plataforma Pictograph.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Análisis de escenas en interiorismo y diseño: el modelo identifica pared, suelo, techo, muebles y electrodomésticos con máscaras por instancia, lo que permite inventariar automáticamente el contenido de una fotografía de una habitación.
- Moderación y etiquetado de imágenes en plataformas de contenidos: la detección de clase person, car, sky, building, road o signboard facilita clasificar y filtrar imágenes antes de su publicación.
- Automatización de tareas de robótica móvil indoor: la segmentación de floor, wall, door, table, chair y cabinet a 640x640 sirve como entrada para planificación de navegación y manipulación en entornos domésticos.
- Preprocesado para pipelines de visión por computador: las máscaras poligonizadas y las cajas envolventes se pueden usar como pseudoetiquetas o como paso previo a modelos de detección, reidentificación o estimación de profundidad.
- Análisis de imágenes de paisaje y exteriores: clases como sky, mountain, sea, field, sand, path, grass y tree permiten cuantificar composición y cobertura de terreno en fotografías.
- Evaluación de accesibilidad y señalización urbana: la detección de signboard, sidewalk, stairs, stairway y railing ayuda a auditar espacios públicos a partir de fotografías.
- Prototipado rápido en navegador: los pesos ONNX de 0,1 GB y la integración con el SDK permiten validar la segmentación en un entorno web o en local sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP | 0,2867 (28,7 %) |
| mAP@50 | 0,4339 (43,4 %) |

Dataset de evaluación: ADE-20K (`pictograph/ade-20k`). No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,1 GB en FP32 y la entrada es de 640x640, por lo que la huella es reducida y compatible con CPU.
- GPU recomendadas: no disponibles; el modelo puede ejecutarse en CPU con ONNX Runtime y previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) por su tamaño reducido, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, dado el tamaño del repositorio; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), SDK de Pictograph (`pictograph[inference]`), inferencia en navegador y endpoint hospedado en Pictograph.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el modelo se sitúa en la categoría de segmentación de instancias sobre ADE20K con 150 clases y salida ONNX, pero no se dispone de métricas de alternativas en esta ficha para una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KESTRL-SceneParse-M | no disponible | no aplica (640x640) | mAP 28,7 %; mAP@50 43,4 % | custom-license | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: 28,7 % mAP y 43,4 % mAP@50 sobre ADE-20K, insuficiente para aplicaciones que exijan alta precisión sin validación adicional.
- Licencia personalizada sujeta a la licencia dual de ADE20K: las imágenes de ADE20K son solo para uso no comercial, educativo e investigación; el uso comercial requiere permiso de MIT CSAIL. Las anotaciones, software y web de ADE20K son BSD-3-Clause.
- Riesgo de alucinación y falsos positivos en clases poco representadas o en escenas atípicas, dado el mAP global bajo.
- La model card solo muestra 60 de las 150 clases; las 90 restantes no están documentadas en la información disponible.
- No hay datos sobre sesgos demográficos, geográficos o de iluminación; no se puede garantizar un comportamiento equilibrado en personas o escenas diversas.
- La decodificación es específica de la arquitectura: usar ONNX Runtime directamente requiere implementar el post-procesado, por lo que se recomienda el SDK de Pictograph.
- No se especifican requisitos de hardware, latencia ni throughput oficiales; las estimaciones de despliegue deben validarse en el entorno de destino.
- No apto para tareas de texto, tool calling, agentes ni multilingüismo; es un modelo exclusivamente de segmentación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/kestrl-sceneparse-m
- Modelo en Pictograph: https://pictograph.io/models/pictograph-research/kestrl-sceneparse-m
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Documentación del SDK de Pictograph: https://pictograph.io/docs
- Guía de inferencia local: https://pictograph.io/docs/local-inference
