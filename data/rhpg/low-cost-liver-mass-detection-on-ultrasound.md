# rhpg/low-cost-liver-mass-detection-on-ultrasound

## Resumen

Este repositorio de Hugging Face no contiene un modelo de lenguaje, sino un conjunto de 40 checkpoints finales de nnU-Net (5 folds por experimento, 8 experimentos) procedentes del estudio *Low-cost liver mass detection on ultrasound: a deep-learning efficiency study*, publicado por el autor rhpg (Price-Gauger, R., 2026). El objetivo es la deteccion de masas hepaticas en imagenes de ecografia (ultrasonido) mediante segmentacion semantica, evaluando la eficiencia del entrenamiento con distintos tamanos de conjunto de datos (74, 147, 294 y 588 imagenes), ablaciones de aumento de brillo y ruido gaussiano, y estrategias de ensemble.

El interes practico reside en que demuestra que es posible entrenar un segmentador de lesiones hepaticas con recursos economicos y conjuntos de datos pequenos, algo relevante en entornos con acceso limitado a imagenes etiquetadas o a GPU de gama alta. El repositorio ocupa 14,8 GB y se distribuye bajo licencia CC-BY-4.0, lo que permite reutilizacion y adaptacion con atribucion.

No se dispone de informacion sobre arquitectura detallada, parametros, contexto ni idiomas: se trata de un modelo de vision medica, no de un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (framework de segmentacion medica basado en U-Net con preprocesado y entrenamiento automaticos); variante concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada: imagenes PNG en escala de grises de 8 bits) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoints PyTorch de nnU-Net (`checkpoint_final.pth`), 40 archivos en total (8 experimentos x 5 folds) |

## Arquitectura y entrenamiento

El modelo se basa en nnU-Net, un framework de segmentacion medica que configura automaticamente la arquitectura U-Net, el preprocesado, las estrategias de aumento de datos y el esquema de entrenamiento segun las caracteristicas del dataset. No se especifica en la informacion disponible la variante concreta (2D, 3D o cascade), ni el numero de parametros, ni la resolucion de entrada.

El entrenamiento se organiza en 8 experimentos con pools de 74, 147, 294 y 588 imagenes antes de la division en folds, con 1.000 epocas para el experimento de eficiencia de entrenamiento y 150 epocas para los experimentos de eficiencia de datos y ablaciones. Cada experimento incluye checkpoints finales para los folds 0 a 4. Los experimentos cubren: eficiencia de entrenamiento (588 imagenes), eficiencia de datos (74, 147, 294 y 588 imagenes), ablacion de aumento de brillo (74 y 588 imagenes) y ablacion de ruido gaussiano (588 imagenes). No se detalla la composicion del dataset ni si hubo validacion clinica externa.

## Capacidades

- Segmentacion de masas hepaticas en imagenes de ecografia en escala de grises (PNG de 8 bits, un solo canal).
- Prediccion por fold individual o ensemble de los 5 folds promediando logits (`-f 0 1 2 3 4`).
- Postprocesado especifico del estudio: filtro de ruido que elimina componentes conectados de 8 vecinos con area inferior a `int(0.0003 x area de la imagen en pixeles)` (0,03 %).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido.
- Requiere entrada con nomenclatura especifica (`<case_id>_0000.png`) y configuracion del trainer personalizado del repositorio de GitHub.

## Casos de uso

- Triaje asistido en ecografia abdominal: el modelo puede prelocalizar regiones sospechosas de masa hepatica en imagenes de ultrasonido para priorizar la revision del radiologo, reduciendo el tiempo de lectura en estudios de cribado.
- Entornos con recursos limitados: al estar entrenado con pools de tan solo 74 a 588 imagenes, sirve como punto de partida para hospitales o clinicas que no pueden anotar miles de casos y necesitan un segmentador base ajustable.
- Investigacion en eficiencia de datos: los checkpoints de los experimentos 02 permiten reproducir curvas de rendimiento frente a tamano de dataset (74, 147, 294, 588), utiles para disenar protocolos de anotacion.
- Estudio de robustez a ruido: los checkpoints de la ablacion de ruido gaussiano (experimento 04) permiten evaluar la degradacion del modelo ante imagenes con ruido, relevante para ecografos de baja calidad.
- Evaluacion de aumento de datos: los checkpoints de la ablacion de brillo (experimento 03) sirven para analizar el impacto de tecnicas de aumento en la generalizacion con datasets pequenos.
- Integracion en pipelines de investigacion clinica: mediante `nnUNetv2_predict_from_modelfolder` se pueden procesar lotes de imagenes y aplicar el filtro de ruido del estudio para obtener metricas de deteccion comparables a las publicadas.
- Ensemble de folds: promediando los logits de los 5 folds (experimento 07 del estudio) se obtiene una prediccion mas estable para validacion retrospectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (14,8 GB) corresponde a 40 checkpoints, no a un unico modelo.
- GPU recomendadas: no disponible. nnU-Net funciona en GPU NVIDIA con CUDA; el estudio se presenta como "low-cost", por lo que es probable que se haya ejecutado en GPU de gama media o consumer, pero no se confirma.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: inferencia mediante `nnUNetv2_predict_from_modelfolder` del paquete nnU-Net v2, con los trainers personalizados del repositorio de GitHub del estudio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parametros en la informacion proporcionada para establecer una comparativa cuantitativa con otros segmentadores de lesiones hepaticas en ecografia (por ejemplo, variantes de U-Net o modelos de segmentacion medica como MedSAM). La comparativa queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, parametros activos, idiomas).
- Los checkpoints son especificos del estudio y requieren los trainers personalizados del repositorio de GitHub para reproducir los resultados; no funcionan como un modelo nnU-Net estandar sin esa configuracion.
- Las mascaras crudas de nnU-Net no reproducen las metricas de deteccion reportadas: es obligatorio aplicar el filtro de ruido de 0,03 % del area de la imagen.
- Los checkpoints intermedios (milestone) no estan incluidos, por lo que el Apendice H del estudio no puede reproducirse solo con este repositorio.
- No se dispone de informacion sobre sesgos, poblacion de entrenamiento, validacion externa ni riesgo de falsos positivos/negativos en uso clinico.
- Uso clinico: se trata de un modelo de investigacion; no se indica certificacion ni validacion regulatoria. No debe usarse como diagnostico autonomo.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion; no impone restricciones adicionales, pero exige citar la obra.
- La entrada debe ser PNG en escala de grises de 8 bits con nomenclatura `<case_id>_0000.png`; otras modalidades o formatos no estan soportados segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rhpg/low-cost-liver-mass-detection-on-ultrasound
- Repositorio de GitHub con codigo de entrenamiento: https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound
- Script de filtro de ruido (postprocesado): https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound/blob/main/analysis/predictions_dataset/build_predictions_dataset.py#L168-L178
- Cita: Price-Gauger, R. (2026). Low-cost liver mass detection on ultrasound: a deep-learning efficiency study. DOI pendiente de anadir.
