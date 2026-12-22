# rmmorg/InterBrain-fMRI-17M

## Resumen

InterBrain-fMRI-17M es un clasificador binario de estados cerebrales desarrollado por el usuario rmmorg y publicado en Hugging Face. A partir de tensores tridimensionales de resonancia magnetica funcional (fMRI), el modelo distingue entre dos condiciones: **ArithTask** (la persona realiza tareas aritmeticas) y **Rest** (estado de reposo). No es un modelo de lenguaje ni un modelo generativo: es un clasificador especializado en neuroimagen.

El modelo emplea convoluciones 3D globales sobre el volumen de fMRI y una cabeza LSTM para capturar la dependencia temporal de la actividad cerebral. Fue entrenado con mas de 21 horas de actividad cerebral registrada, segun indica su model card, y se distribuye con licencia MIT en un repositorio de aproximadamente 0,1 GB.

Su relevancia es acotada pero clara para el nicho de neuroimagen y decodificacion de estados cognitivos: ofrece un pipeline reproducible (carga de ficheros NIfTI con nibabel, reordenacion de ejes y clasificacion) para experimentos de analisis de estados cerebrales con datos de fMRI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con convoluciones 3D globales y cabeza LSTM para modelado temporal |
| Parametros totales | 17M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada volumetrica 3D + secuencia temporal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; clasificador de senales) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se especifica en la informacion proporcionada) |

## Arquitectura y entrenamiento

La arquitectura combina convoluciones 3D globales, que operan sobre el volumen completo de fMRI, con una cabeza LSTM que analiza la evolucion temporal de la funcionalidad cerebral. El modelo recibe tensores de fMRI tridimensionales y produce una clasificacion binaria entre ArithTask y Rest.

El entrenamiento se realizo sobre el dataset `rmmorg/TensorData-fMRI-ClassTnT`, con un total de mas de 21 horas de actividad cerebral. No se detallan en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino como RLHF o DPO (poco habituales en clasificadores de neuroimagen). Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de estados cerebrales a partir de fMRI: ArithTask frente a Rest.
- Procesamiento de entrada volumetrica 3D de fMRI (ficheros NIfTI `.nii.gz`).
- Modelado temporal de la actividad cerebral mediante cabeza LSTM.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo de pensamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Clasificacion de estados cognitivos en estudios de neurociencia: el modelo permite etiquetar automaticamente segmentos de fMRI como tarea aritmetica o reposo, acelerando el preprocesado de experimentos.
- Deteccion de actividad cognitiva en tiempo casi real: integrado en un pipeline que cargue volumenes NIfTI y los reordene con `np.moveaxis`, puede clasificar ventanas de fMRI durante una sesion de escaneo.
- Analisis retrospectivo de datasets de fMRI: util para anotar grandes volumenes de datos ya adquiridos y filtrar segmentos de reposo frente a segmentos de tarea.
- Validacion de paradigmas experimentales: comprobar si los bloques etiquetados como tarea aritmetica en un estudio se corresponden con la actividad cerebral esperada.
- Investigacion en interfaces cerebro-computadora (BCI): como componente de clasificacion de bajo coste computacional (17M de parametros) en prototipos de deteccion de estados cognitivos.
- Docencia y replicacion de pipelines de neuroimagen: el modelo y su codigo de carga (nibabel, reordenacion de ejes, conversion a tensor float) sirven como ejemplo reproducible de clasificacion con fMRI.
- Filtrado de calidad en estudios longitudinales: descartar segmentos de reposo contaminados por actividad de tarea aritmetica antes de analisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 17M de parametros, el modelo es muy ligero y cabe con holgura en cualquier GPU consumer (estimacion orientativa inferior a 1 GB en precision float32, sin contar el volumen de fMRI de entrada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para inferencia puntual.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un modelo de 17M con arquitectura CNN+LSTM, es desplegable con PyTorch estandar, TorchScript o exportacion a ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un clasificador especializado de fMRI con un dominio muy especifico (clasificacion binaria ArithTask/Rest) y no se han identificado alternativas equivalentes en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterBrain-fMRI-17M | 17M | no aplica | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo clasifica dos clases (ArithTask y Rest); no es capaz de clasificar estados cerebrales individuales ni otras condiciones.
- No se han publicado metricas de rendimiento (accuracy, F1, AUC) en la informacion disponible, por lo que no es posible evaluar su fiabilidad cuantitativa.
- Sesgos conocidos: no disponibles; al entrenarse con mas de 21 horas de actividad cerebral de un dataset concreto, puede no generalizar a otras poblaciones, equipos de fMRI o paradigmas experimentales.
- Riesgo de alucinacion: no aplica en el sentido habitual (no es generativo), pero si existe riesgo de clasificacion erronea en segmentos ambiguos.
- Limitaciones de contexto o idioma: no aplica; la entrada es un volumen de fMRI, no texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia.
- Caveat importante para produccion: el autor exige reordenar los ejes del volumen con `np.moveaxis(input_model, -1, 0)` antes de la inferencia; omitir este paso produce resultados incorrectos. Ademas, el modelo no debe usarse con fines clinicos ni diagnosticos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/rmmorg/InterBrain-fMRI-17M
- Dataset de entrenamiento: https://huggingface.co/datasets/rmmorg/TensorData-fMRI-ClassTnT
- Imagen de ejemplo en la model card: https://cdn-uploads.huggingface.co/production/uploads/68c2f588df3676c2ab9d0573/boP6HdRwMz2ke3BdYKsnq.png
