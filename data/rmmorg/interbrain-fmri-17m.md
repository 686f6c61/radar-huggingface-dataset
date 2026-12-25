# rmmorg/InterBrain-fMRI-17M

## Resumen

InterBrain-fMRI-17M es un clasificador binario de estados cerebrales desarrollado por rmmorg que distingue entre dos condiciones a partir de volúmenes de resonancia magnética funcional (fMRI): **ArithTask** (el sujeto realiza operaciones aritméticas) y **Rest** (estado de reposo). El modelo recibe tensores fMRI tridimensionales y combina convoluciones 3D globales con una cabeza LSTM para incorporar información temporal de la actividad cerebral. Con 17 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a investigación en neurociencia y análisis de datos de neuroimagen.

El modelo se entrena sobre el dataset `rmmorg/TensorData-fMRI-ClassTnT`, que según la model card reúne más de 50 horas de actividad cerebral de aproximadamente 200 participantes. Su relevancia radica en que ofrece una línea base ligera y reproducible (licencia MIT) para tareas de decodificación de estados cognitivos a partir de fMRI, un área donde los modelos suelen ser pesados y propietarios. La versión publicada es la 0.0.2 y existe una demo en Hugging Face Spaces para probarlo desde el navegador.

Se trata de un modelo de nicho, no de propósito general: no es un modelo de lenguaje ni un modelo multimodal clásico, sino un clasificador específico de neuroimagen cuyo uso requiere manejar formatos NIfTI (`.nii.gz`) y respetar pasos concretos de preprocesado indicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 3D con cabeza LSTM (CNN 3D + LSTM) |
| Parametros totales | 17M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: tensores fMRI 3D; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion (repositorio de 0,2 GB; entrada en NIfTI `.nii.gz`) |

## Arquitectura y entrenamiento

La arquitectura descrita por el autor combina convoluciones 3D globales sobre el volumen fMRI de entrada con una cabeza LSTM que modela la evolución temporal de la funcionalidad cerebral. El pipeline de entrada exige cargar el fichero NIfTI, extraer el array con `get_fdata()`, reordenar ejes con `np.moveaxis(input_model, -1, 0)` y convertir a tensor float de PyTorch; ese reordenamiento de ejes es obligatorio según la model card.

El entrenamiento se realizó sobre el dataset `rmmorg/TensorData-fMRI-ClassTnT`, con más de 50 horas acumuladas de actividad cerebral de aproximadamente 200 participantes. La model card no detalla el número exacto de tokens ni la composición del dataset (no aplica el concepto de tokens), ni menciona uso de RLHF, DPO u otras técnicas de alineación. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La versión publicada es la 0.0.2.

## Capacidades

- Clasificación binaria de estados cerebrales: **ArithTask** frente a **Rest**.
- Procesamiento de entradas volumétricas 3D de fMRI en formato NIfTI (`.nii.gz`).
- Modelado temporal de la actividad cerebral mediante la cabeza LSTM.
- Extracción de características espaciales globales mediante convoluciones 3D.
- Inferencia ligera (17M de parámetros) apta para entornos con recursos limitados.
- Disponible demo en navegador a través de Hugging Face Spaces.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto: es un clasificador, no un modelo generativo.
- No clasifica estados cerebrales individuales distintos de las dos clases entrenadas.

## Casos de uso

- **Investigación en decodificación cognitiva**: usar el modelo como línea base para clasificar periodos de tarea aritmética frente a reposo en estudios de fMRI, aprovechando su licencia MIT y su tamaño reducido para reproducir experimentos.
- **Etiquetado automático de segmentos en datasets de neuroimagen**: integrar el clasificador en pipelines de preprocesado para marcar automáticamente bloques de reposo y bloques de tarea aritmética antes de análisis posteriores.
- **Validación de pipelines de adquisición**: comprobar en tiempo casi real si un sujeto está ejecutando la tarea aritmética o en reposo durante un experimento, usando la inferencia ligera del modelo.
- **Prototipado educativo y demos interactivas**: emplear el Space público para mostrar a estudiantes cómo un modelo 3D+LSTM distingue estados cerebrales a partir de volúmenes fMRI.
- **Selección de datos para entrenamiento posterior**: filtrar registros de fMRI y quedarse solo con segmentos clasificados con alta confianza como ArithTask o Rest antes de entrenar modelos más grandes.
- **Investigación sobre arquitecturas híbridas CNN 3D + LSTM**: usar el modelo como referencia reproducible para comparar enfoques de modelado espacio-temporal en neuroimagen.
- **Análisis de control de calidad en estudios longitudinales**: detectar desviaciones en la proporción de tiempo en tarea frente a reposo entre sesiones o participantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17M de parámetros en precisión float32 el peso del modelo ocupa del orden de decenas de MB, pero el volumen fMRI de entrada y las activaciones de las convoluciones 3D dominan el consumo de memoria.
- GPU recomendadas: no disponible en la informacion; por tamaño, cualquier GPU con suficiente memoria para el tensor de entrada 3D y las activaciones intermedias debería ser viable.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo con memoria suficiente para el volumen 3D, aunque el autor no publica cifras concretas; también puede ejecutarse en CPU para volúmenes pequeños.
- Opciones de despliegue: no disponible en la informacion; al ser un modelo PyTorch con entrada NIfTI, se integra vía script propio o en un Space de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un clasificador binario específico de fMRI (ArithTask frente a Rest) con arquitectura CNN 3D + LSTM; no se han encontrado en la información disponible alternativas directamente comparables en parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterBrain-fMRI-17M | 17M | no aplica (entrada fMRI 3D) | no disponible | MIT | Hugging Face (rmmorg/InterBrain-fMRI-17M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **No clasifica fMRI de niños**: la model card advierte explícitamente de que el modelo no es capaz de clasificar escáneres de sujetos infantiles.
- **Solo dos clases**: únicamente distingue ArithTask y Rest; no identifica otros estados cerebrales ni estados individuales.
- **Preprocesado obligatorio**: es imprescindible reordenar los ejes con `np.moveaxis(input_model, -1, 0)` antes de la inferencia; omitirlo produce resultados incorrectos.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento (sujetos, escáneres o paradigmas distintos).
- **Sesgos conocidos**: no disponible en la información; el entrenamiento con ~200 participantes puede no generalizar a poblaciones no representadas.
- **Licencia MIT**: permite uso comercial y modificación con atribución; no obstante, el uso clínico o diagnóstico no está validado ni respaldado por la model card.
- **Versionado temprano**: la versión 0.0.2 indica un modelo en fase inicial, con posible inestabilidad en la API o en los resultados.
- **Ausencia de métricas publicadas**: no hay benchmarks ni métricas de precisión, sensibilidad o especificidad en la información disponible, lo que dificulta evaluar su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmmorg/InterBrain-fMRI-17M
- Dataset de entrenamiento: https://huggingface.co/datasets/rmmorg/TensorData-fMRI-ClassTnT
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BIGAI-models/BrainLab
