# VBoussot/ImpactSeg

## Resumen

ImpactSeg es un modelo de segmentación anatómica corporal multimodal desarrollado por VBoussot, diseñado para segmentar 11 estructuras anatómicas en volúmenes de imagen médica de tres modalidades distintas: tomografía computarizada (CT), resonancia magnética (MR) y tomografía computarizada de haz cónico (CBCT). Un único modelo gestiona las tres modalidades, lo que simplifica los flujos de trabajo clínicos e investigadores que habitualmente requieren pipelines separados por tipo de imagen.

El modelo se construye sobre KonfAI, un framework de deep learning orientado a imagen médica desarrollado por el mismo autor. La arquitectura es una UNet con encoder residual en configuración 2.5D, que procesa parches de tamaño [1, 192, 192] remuestreados a una resolución de 3 mm. El repositorio ocupa 5,0 GB y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque la model card indica que ha sido reemplazado por HCedric/IMPACTSeg (app coarse-3d), aunque la aplicación original sigue funcionando por referencia. Aun así, ImpactSeg mantiene interés como referencia técnica de segmentación multimodal con un consumo de VRAM moderado y tiempos de inferencia de aproximadamente 7 segundos por caso en una GPU de 24 GB. El modelo acumula 327 descargas y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet con encoder residual, configuración 2.5D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería konfai; repo de 5,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es una UNet con encoder residual en configuración 2.5D, que procesa parches de tamaño [1, 192, 192] sobre volúmenes remuestreados a 3 mm de resolución. La configuración 2.5D implica que el modelo trabaja con cortes o pilas delgadas en lugar de volúmenes 3D completos, lo que reduce el consumo de memoria y permite una inferencia eficiente incluso en GPUs de gama media. El modelo produce una segmentación con 11 etiquetas anatómicas y utiliza un único modelo de ensemble.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento. Tampoco se especifican innovaciones técnicas adicionales más allá de la propia arquitectura 2.5D y el soporte multimodal nativo para CT, MR y CBCT en un solo modelo.

## Capacidades

- Segmentación anatómica corporal de 11 estructuras en volúmenes de CT, MR y CBCT con un único modelo.
- Procesamiento multimodal: no requiere modelos separados por modalidad de imagen.
- Inferencia sobre volúmenes completos mediante parches 2.5D de [1, 192, 192] remuestreados a 3 mm.
- Ejecución mediante CLI (`impact-seg-konfai segment body`) o runner genérico de KonfAI.
- Integración con SlicerKonfAI para uso interactivo en el entorno 3D Slicer, con diálogo avanzado para sobrescribir tamaño de parche y batch.
- Ajuste automático del batch size según la VRAM libre disponible en la GPU.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües (no procesa texto).

## Casos de uso

- Segmentación de cuerpo completo en estudios de CT: el modelo procesa volúmenes de cuerpo entero (por ejemplo, 295 × 259 × 219 a 2 mm) en aproximadamente 7 segundos en una GPU de 24 GB, lo que lo hace adecuado para pipelines de preprocesado en radiología.
- Planificación de radioterapia: la segmentación de 11 estructuras anatómicas permite delimitar órganos de riesgo y volúmenes diana de forma automatizada, reduciendo el tiempo de contorneado manual.
- Investigación multimodal con CBCT: al soportar CBCT junto con CT y MR, el modelo sirve para estudios que combinan imágenes de planificación y de tratamiento en un mismo pipeline sin cambiar de modelo.
- Preprocesado para pipelines de registro y análisis: la segmentación corporal puede usarse como paso previo para recortar regiones de interés, normalizar intensidades o alimentar modelos posteriores de registro y detección.
- Análisis retrospectivo de cohorts: con un consumo de RAM de sistema de aproximadamente 1,6 GB y tiempos de inferencia de segundos por caso, el modelo permite procesar grandes volúmenes de estudios en lotes sobre una sola GPU.
- Integración en estaciones de trabajo clínicas con 3D Slicer: mediante SlicerKonfAI, el personal investigador puede ejecutar la segmentación de forma interactiva y ajustar el tamaño de parche o el batch según la GPU disponible.
- Docencia y prototipado en imagen médica: la licencia Apache 2.0 y la instalación vía PyPI (`pip install impact_seg_konfai`) facilitan su uso en entornos académicos y pruebas de concepto.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (Dice, IoU, etc.) sobre datasets públicos. Solo se documentan métricas de rendimiento de inferencia medidas en una NVIDIA RTX PRO 5000 (24 GB) con un CT de cuerpo completo (295 × 259 × 219, 2 mm):

| VRAM libre | Batch (auto) | VRAM pico | Tiempo / caso |
|---|---|---|---|
| 8 GB | 160 | ~7 GB | no disponible |
| 16 GB | 320 | ~14 GB | no disponible |
| 24 GB | 512 | ~10 GB | ~7 s |

No se han publicado resultados de benchmarks de calidad de segmentación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 7 GB y 14 GB de pico según la VRAM libre; el batch se ajusta automáticamente.
- GPU recomendadas: NVIDIA RTX PRO 5000 (24 GB) como referencia de benchmark; cualquier GPU con 8 GB o más de VRAM libre puede ejecutar el modelo.
- Cabe en GPUs de consumo: sí, con 8 GB de VRAM libre el modelo funciona con batch automático de 160.
- RAM de sistema: aproximadamente 1,6 GB para segmentación corporal con un solo modelo.
- Opciones de despliegue: CLI `impact-seg-konfai`, runner genérico `konfai-apps infer VBoussot/ImpactSeg:body`, e interfaz interactiva SlicerKonfAI sobre 3D Slicer.
- Latencia: aproximadamente 7 segundos por caso de cuerpo completo en 24 GB; la inferencia está limitada por cómputo y es en gran medida independiente del batch.
- Throughput: no disponible de forma explícita; puede estimarse a partir del tiempo por caso y del tamaño de batch.

## Comparativa con modelos similares

| Modelo | Modalidades | Estructuras | Licencia | Estado |
|---|---|---|---|---|
| ImpactSeg (VBoussot) | CT, MR, CBCT | 11 | Apache 2.0 | Reemplazado por HCedric/IMPACTSeg |
| HCedric/IMPACTSeg | no disponible | no disponible | no disponible | Activo (app coarse-3d) |
| TotalSegmentator | CT, MR | más de 100 | no disponible | No disponible en la información |

La comparativa con TotalSegmentator se incluye como referencia de categoría (segmentación anatómica multimodal), pero no se dispone de datos verificados en la información proporcionada para comparar parámetros, contexto o rendimiento. No se dispone de información sobre otros modelos comparables.

## Limitaciones y advertencias

- El modelo ha sido reemplazado oficialmente por HCedric/IMPACTSeg (app coarse-3d); la aplicación original sigue funcionando por referencia pero ya no aparece listada.
- No se han publicado métricas de calidad de segmentación (Dice, IoU) en la información disponible, lo que impide evaluar su precisión frente a alternativas.
- El modelo está diseñado exclusivamente para imagen médica; no procesa texto, no soporta tool calling ni agentes.
- La resolución de trabajo es de 3 mm, lo que puede ser insuficiente para estructuras pequeñas o análisis que requieran alta resolución.
- No se detalla el dataset de entrenamiento ni su composición, por lo que se desconoce el posible sesgo demográfico o de adquisición (fabricante, protocolo, población).
- No se especifican los 11 nombres de las estructuras segmentadas en la model card.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda validación local antes de uso clínico, dado que no se documentan métricas de rendimiento diagnóstico.
- El rendimiento de inferencia se ha medido en una única GPU (RTX PRO 5000); en otras GPUs los tiempos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VBoussot/ImpactSeg
- Modelo sucesor: https://huggingface.co/HCedric/IMPACTSeg
- Paper: https://arxiv.org/abs/2510.21358
- KonfAI (GitHub): https://github.com/vboussot/KonfAI
- Paquete PyPI: https://pypi.org/project/impact_seg_konfai/
- SlicerKonfAI (GitHub): https://github.com/vboussot/SlicerKonfAI
