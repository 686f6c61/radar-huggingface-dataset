# pictograph/pictograph-sceneparse150-m

## Resumen

PG-SceneParse150-M es un modelo de segmentación de instancias desarrollado por Pictograph Research, un fine-tuning del modelo base Roboflow/rf-detr-seg-medium sobre el conjunto de datos ADE-20K (las 150 clases del benchmark SceneParse150). Está pensado para el análisis semántico y de instancias de escenas interiores y exteriores, cubriendo categorías como paredes, suelos, muebles, vegetación, vehículos o elementos arquitectónicos. Se distribuye en formato ONNX con precisión FP32 y una resolución de entrada fija de 432x432 píxeles.

El modelo resuelve el problema de la segmentación de instancias por clase en imágenes de escenas complejas, un paso previo habitual en pipelines de comprensión visual, edición de imágenes, robótica o análisis de entornos. Su relevancia actual radica en que ofrece una arquitectura RF-DETR (detector transformer con cabeza de segmentación) ya entrenada y exportada a ONNX, lo que facilita el despliegue en producción sin necesidad de reentrenar desde cero, y en que cubre las 150 clases canónicas de ADE-20K.

El rendimiento declarado por el autor es de 26,4 % de mAP y 41,4 % de mAP@50 sobre ADE-20K. El modelo tiene un tamaño de repositorio de 0,1 GB, lo que sugiere un modelo de escala media con pesos ligeros. La licencia es personalizada y restringe el uso a fines no comerciales, condicionada por la licencia de las imágenes de ADE-20K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Medium (detector transformer con cabeza de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija de 432x432) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32; no se documentan otras precisiones) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Custom License (uso no comercial únicamente) |
| Formato de pesos | ONNX (`pictograph-sceneparse150-m.onnx`) + `config.json` |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Seg Medium, una arquitectura de detección transformer (DETR) con cabeza de segmentación de instancias. La entrada es una imagen RGB de 432x432 píxeles procesada en formato NCHW float32, y la salida son instancias con máscaras poligonizadas, cajas delimitadoras y puntuaciones de confianza. El repositorio incluye únicamente los pesos ONNX y un `config.json` con los parámetros de preprocesado y postprocesado; el decodificado específico de la arquitectura requiere la SDK de Pictograph o una implementación propia.

El entrenamiento se realizó como fine-tuning del modelo base Roboflow/rf-detr-seg-medium sobre ADE-20K (22.207 imágenes), durante 12 épocas, con un tamaño de lote de 4, una tasa de aprendizaje de 0,0002 y precisión FP32. No se documenta en la información disponible el número total de tokens ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de visión). La versión del modelo es 1.0.0. No se detallan innovaciones técnicas adicionales más allá de la propia arquitectura RF-DETR.

## Capacidades

- Segmentación de instancias por clase en imágenes de escenas interiores y exteriores, con 150 categorías definidas por ADE-20K (pared, edificio, cielo, suelo, árbol, techo, carretera, cama, ventana, hierba, armario, acera, persona, tierra, puerta, mesa, montaña, planta, cortina, silla, coche, agua, cuadro, sofá, estantería, casa, mar, espejo, alfombra, campo, sillón, asiento, valla, escritorio, roca, armario ropero, lámpara, bañera, barandilla, cojín, base, caja, columna, cartel, cómoda, mostrador, arena, fregadero, rascacielos, chimenea, nevera, grada, camino, escaleras, pista, vitrina, mesa de billar, almohada, puerta mosquitera, escalera, entre otras).
- Generación de máscaras poligonizadas por instancia, con caja delimitadora y confianza asociada.
- Ejecución en CPU mediante ONNX Runtime (proveedor CPUExecutionProvider), además de posibilidad de ejecución en GPU si el runtime lo soporta.
- Integración con la SDK de Pictograph para preprocesado y postprocesado automáticos.
- Despliegue como endpoint alojado o en navegador a través de la plataforma Pictograph.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad lingüística.

## Casos de uso

- Análisis de escenas interiores para sistemas de domótica: el modelo identifica y segmenta muebles, paredes, suelos, puertas y ventanas, lo que permite a un sistema domótico razonar sobre la distribución de una habitación y automatizar acciones como iluminación o climatización por zonas.
- Edición y retoque fotográfico asistido: las máscaras poligonizadas por instancia permiten aislar objetos (personas, coches, árboles, muebles) para aplicar selecciones selectivas, reemplazo de fondos o filtros por región sin intervención manual.
- Robótica móvil y navegación: la segmentación de suelo, camino, acera, escaleras y obstáculos (sillas, mesas, coches) proporciona información semántica útil para la planificación de trayectorias en entornos controlados.
- Moderación y etiquetado automático de imágenes: clasificación y segmentación de contenido visual para plataformas que necesitan inventariar objetos presentes en fotografías (vehículos, personas, elementos arquitectónicos) con fines de catalogación.
- Análisis de imágenes de satélite o aéreas de escenas urbanas: detección de edificios, carreteras, aceras, campos, vegetación y agua para estudios de ocupación del suelo o planificación urbana a pequeña escala.
- Preprocesado para pipelines de visión por computador: generación de máscaras de instancias que alimentan modelos posteriores de reconocimiento, reconstrucción 3D o análisis de escenas, aprovechando el formato ONNX para integrarse en servicios existentes.
- Investigación académica en segmentación: al estar entrenado sobre ADE-20K con las 150 clases del benchmark SceneParse150, sirve como baseline reproducible para comparar métodos de segmentación de instancias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto ADE-20K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP | 0,2639 (26,4 %) |
| mAP@50 | 0,4141 (41,4 %) |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se distribuye en FP32 y el repositorio ocupa 0,1 GB, por lo que la huella de pesos es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100). Dado el tamaño reducido del modelo, no se requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales, e incluso puede ejecutarse en CPU mediante ONNX Runtime con CPUExecutionProvider.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), SDK de Pictograph (`pip install "pictograph[inference]"`), endpoint alojado en Pictograph o ejecución en navegador a través de la plataforma.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos sobre ADE-20K que permitan una comparación rigurosa. Como referencia cualitativa:

| Modelo | Arquitectura | Clases | Entrada | Licencia | Formato |
|---|---|---|---|---|---|
| PG-SceneParse150-M | RF-DETR Seg Medium | 150 (ADE-20K) | 432x432 | Custom (no comercial) | ONNX |
| Roboflow/rf-detr-seg-medium (base) | RF-DETR Seg Medium | no disponible | no disponible | Apache 2.0 | no disponible |
| Otros modelos de segmentación sobre ADE-20K | no disponible | 150 | no disponible | no disponible | no disponible |

No se han publicado en la información disponible métricas comparativas con Mask R-CNN, Segment Anything u otros modelos de segmentación sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente no comercial. Las imágenes de ADE-20K están licenciadas por MIT CSAIL solo para investigación y educación no comercial, y el uso comercial requiere permiso expreso de MIT CSAIL. Las anotaciones son BSD-3-Clause (Copyright 2019 MIT CSAIL). El modelo base es Apache 2.0, pero la licencia final del fine-tuning es personalizada.
- Riesgo de alucinación y falsos positivos: como todo modelo de detección y segmentación, puede generar instancias espurias o asignar clases incorrectas, especialmente en escenas con oclusiones, iluminación adversa o categorías poco representadas en ADE-20K.
- Cobertura limitada a 150 clases: cualquier objeto fuera de las categorías de ADE-20K no será segmentado correctamente o se confundirá con una clase cercana.
- Resolución de entrada fija de 432x432: objetos pequeños o detalles finos pueden perderse tras el reescalado, lo que limita su uso en imágenes de alta resolución sin tiling previo.
- Idiomas: no aplica (modelo de visión); no procesa texto.
- Sin datos de cuantización alternativos: solo se distribuyen pesos FP32 en ONNX, lo que puede no ser óptimo para despliegues con requisitos estrictos de latencia o memoria.
- Decodificado dependiente de la SDK: la salida ONNX requiere postprocesado específico de la arquitectura; usar la SDK de Pictograph o replicar el decodificado es imprescindible para obtener máscaras utilizables.
- Sin verificación independiente: las métricas declaradas (mAP 26,4 %, mAP@50 41,4 %) no están verificadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/pictograph-sceneparse150-m
- Página del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pictograph-sceneparse150-m
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentación de la SDK y inferencia local: https://pictograph.io/docs/local-inference
- Documentación general de Pictograph: https://pictograph.io/docs
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
- Paper de referencia (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
