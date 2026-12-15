# ykirchhoff/SBRT-LongiModels

## Resumen

SBRT-LongiModels es un conjunto de pesos preentrenados para segmentación de tumores pulmonares en radioterapia estereotáctica corporal (SBRT), desarrollado por el usuario ykirchhoff y asociado al proyecto SBRT-LongiSeg. No se trata de un modelo de lenguaje, sino de una red neuronal de segmentación 3D longitudinal entrenada para detectar y contornear tumores pulmonares en tomografías computarizadas (CT) de planificación, con capacidad de incorporar información de estudios previos del mismo paciente.

El paquete incluye dos variantes: Prompted LongiSeg, que requiere un clic por tumor sobre el CT de planificación, y Primed LongiSeg, que requiere un contorno GTV (Gross Tumor Volume) inicial. Cada variante se distribuye con cinco modelos de validación cruzada (fold_0 a fold_4) y un modelo entrenado con todos los datos (fold_all) para inferencia rápida. El repositorio ocupa 1,5 GB y se utiliza mediante la librería `longiseg` y el código del proyecto SBRT-LongiSeg.

La relevancia del modelo radica en su enfoque longitudinal: aprovecha CTs de seguimiento del paciente para mejorar la delimitación del tumor en el CT de planificación, un problema clínico real en SBRT pulmonar donde la precisión del contorneo afecta directamente a la planificación dosimétrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación 3D longitudinal (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada 3D de CT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; modelo de imagen médica) |
| Licencia | all-rights-reserved (todos los derechos reservados, sin licencia concedida) |
| Formato de pesos | Pesos de la librería `longiseg` (estructura `nnUNetPlans__3d_fullres`); formatos de fichero concretos no disponibles |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de una red de segmentación 3D longitudinal integrada en la librería `longiseg`, con planes de entrenamiento `nnUNetPlans__3d_fullres`, lo que sugiere una configuración de resolución completa 3D heredada del ecosistema nnU-Net. El modelo está diseñado para procesar CT de planificación junto con información longitudinal del paciente (estudios previos) y producir la segmentación del tumor pulmonar.

Se distribuyen dos esquemas de condicionamiento: uno basado en prompt (un clic por tumor sobre el CT de planificación) y otro basado en priming (contorno GTV inicial). El entrenamiento se realizó con validación cruzada de cinco folds (fold_0 a fold_4) más un modelo fold_all entrenado con todos los datos. No se dispone de información sobre el número de volúmenes de entrenamiento, la composición del dataset, ni sobre técnicas de aumento de datos o funciones de pérdida.

## Capacidades

- Segmentación 3D de tumores pulmonares en CT de planificación para SBRT.
- Contorneo asistido por prompt de un clic por tumor (variante Prompted).
- Contorneo asistido por un contorno GTV inicial (variante Primed).
- Explotación de información longitudinal de estudios previos del mismo paciente.
- Inferencia en dos modos: por defecto (conjunto de cinco folds) y rápido (fold_all).
- No soporta generación de texto, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión general fuera del dominio de imagen médica CT.

## Casos de uso

- Planificación de SBRT pulmonar: el modelo genera el contorno del tumor sobre el CT de planificación a partir de un clic o de un GTV inicial, reduciendo el tiempo de delineación manual del oncólogo radioterápico.
- Contorneo asistido en flujo clínico: integrado mediante la librería `longiseg`, permite al especialista inicializar la segmentación con una interacción mínima (un clic) y revisar el resultado antes de la planificación dosimétrica.
- Seguimiento longitudinal del tumor: al aprovechar CTs previos del mismo paciente, el modelo puede emplearse para comparar la evolución del volumen tumoral entre estudios y apoyar decisiones de replanificación.
- Investigación en segmentación médica longitudinal: los pesos fold_0 a fold_4 permiten reproducir la validación cruzada del artículo asociado y comparar metodologías de segmentación longitudinal.
- Generación de datos etiquetados a escala: el modo rápido (fold_all) facilita la segmentación automática de grandes cohortes retrospectivas para estudios poblacionales o entrenamiento de modelos posteriores.
- Control de calidad de contornos: el modelo puede usarse como referencia automática para detectar discrepancias entre el contorno clínico y la segmentación del modelo en auditorías de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,5 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible. Al tratarse de una red de segmentación 3D con planes `3d_fullres`, es previsible que requiera GPU con memoria suficiente para volúmenes CT 3D completos, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante la librería `longiseg` y el código del proyecto SBRT-LongiSeg; descarga con el comando `sbrt_download -m MODEL -t TYPE`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de segmentación longitudinal de tumores pulmonares.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se concede ningún derecho de uso; cualquier empleo, incluido el comercial o de investigación, requiere autorización expresa del titular.
- El modelo está restringido al dominio de segmentación de tumores pulmonares en CT para SBRT; no es un modelo de propósito general.
- No se dispone de información sobre sesgos, población de entrenamiento ni validación externa, por lo que la generalización a otros centros, equipos de CT o protocolos no está garantizada.
- No se han publicado métricas de rendimiento (Dice, HD95 u otras) en la información disponible, lo que impide evaluar su precisión frente a alternativas.
- El uso clínico requiere validación local y supervisión de un especialista; el modelo no sustituye el juicio clínico.
- La dependencia de la librería `longiseg` y del proyecto SBRT-LongiSeg limita la portabilidad del despliegue.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ykirchhoff/SBRT-LongiModels
- Repositorio del proyecto SBRT-LongiSeg: no disponible en la información proporcionada.
- Artículo asociado ("Interactive longitudinal neural networks accurately detect and contour lung tumours for SBRT"): no disponible en la información proporcionada.
- Fichero LICENSE del repositorio: referenciado en la model card, sin URL directa disponible.
