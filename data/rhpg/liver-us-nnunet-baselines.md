# rhpg/liver-us-nnunet-baselines

## Resumen

Repositorio de checkpoints de nnU-Net para deteccion de masas hepaticas en ecografia (ultrasonido), publicado por rhpg y asociado al estudio *Low-cost liver mass detection on ultrasound: a deep-learning efficiency study*. No es un modelo de lenguaje, sino un conjunto de pesos de segmentacion medica entrenados con la libreria nnU-Net v2, organizados en cuatro experimentos: eficiencia de entrenamiento, eficiencia de datos, ablacion de aumento de brillo y ablacion de ruido gaussiano.

El repositorio contiene 40 checkpoints finales (5 folds por carpeta de experimento) y 140 checkpoints intermedios (milestone) de los experimentos 01 y 02, con un peso total de aproximadamente 66,7 GB. La utilidad principal es la reproducibilidad experimental: permite comparar el rendimiento de la segmentacion con distintos tamanos de conjunto de entrenamiento (74, 147, 294 y 588 imagenes) y distintos regimenes de aumento de datos.

Es relevante ahora por su enfoque en eficiencia de datos y coste bajo en un dominio con escasez de imagenes etiquetadas como es la ecografia hepatica. La licencia CC-BY-4.0 permite reutilizacion con atribucion, y el codigo de entrenamiento e inferencia esta publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 (red de segmentacion convolutional tipo U-Net, configuracion auto-generada por nnU-Net) |
| Parametros totales | no disponible (depende de la configuracion de nnU-Net generada en `plans.json`; no se indica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/segmentacion, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pth` de PyTorch; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (entrada de imagen, no texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch `.pth` (`checkpoint_final.pth`, `checkpoint_epoch<N>.pth`), mas ficheros `plans.json`, `dataset.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Los checkpoints corresponden a nnU-Net v2, un framework de segmentacion medica que autoconfigura la arquitectura (U-Net con conexiones residuales y normalizacion segun las caracteristicas del dataset), el preprocesado, las estrategias de parche y el esquema de aumento de datos. La entrada son imagenes ecograficas en escala de grises de un canal, en PNG de 8 bits y con el nombre `<case_id>_0000.png`. La salida es una mascara de segmentacion binaria de la masa hepatica.

El entrenamiento se organiza en cuatro experimentos con distinto numero de imagenes en el conjunto de entrenamiento (antes de dividir en folds): 588 imagenes para el experimento 01 (eficiencia de entrenamiento, 1.000 epocas), y 74, 147, 294 y 588 imagenes para el experimento 02 (eficiencia de datos, 150 epocas). Los experimentos 03 y 04 realizan ablaciones de aumento de brillo y de ruido gaussiano sobre los pools de 74 y 588 imagenes. Cada carpeta incluye checkpoints finales para los folds 0 a 4. Los checkpoints intermedios (milestone) de los experimentos 01 y 02 se guardaron sin annealing completo de la tasa de aprendizaje. No se documenta en la informacion disponible el numero total de tokens ni, al no ser un modelo de lenguaje, el detalle de composicion del dataset mas alla del numero de imagenes y los folds.

## Capacidades

- Segmentacion de masas hepaticas en imagenes ecograficas de un solo canal en escala de grises.
- Inferencia por fold individual (`-f 0`) o ensemble de los cinco folds promediando logits (`-f 0 1 2 3 4`).
- Evaluacion de eficiencia de datos: modelos entrenados con 74, 147, 294 y 588 imagenes para estudiar el efecto del tamano del conjunto de entrenamiento.
- Evaluacion de eficiencia de entrenamiento: seguimiento a 8 hitos de epoca (25, 50, 75, 100, 150, 300, 500, 750) en el experimento 01.
- Ablaciones controladas de aumento de datos: brillo y ruido gaussiano.
- Reproducibilidad con checksums SHA-256 incluidos en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Comparativa de eficiencia de datos en investigacion: entrenar modelos con 74 frente a 588 imagenes y medir la caida de rendimiento para justificar el coste de anotacion en estudios ecograficos.
- Reproduccion de resultados publicados: ejecutar `nnUNetv2_predict_from_modelfolder` con los checkpoints finales y aplicar el filtro de piso de ruido documentado para replicar las metricas del estudio.
- Punto de partida para transferencia a otros dominios de ecografia: reentrenar o afinar la configuracion de nnU-Net sobre datasets propios de segmentacion de ultrasonido.
- Analisis del efecto de aumentos de datos: usar las ablaciones de brillo y de ruido gaussiano para decidir que aumentos incluir en pipelines de segmentacion medica.
- Seleccion de modelo por coste computacional: comparar checkpoints de 150 epocas frente a 1.000 epocas y elegir el punto de equilibrio latencia/precision.
- Estimacion de sensibilidad a cortes del entrenamiento: los milestone sin annealing permiten estudiar curvas de aprendizaje y la relevancia del decaimiento de learning rate.
- Integracion en pipelines de analisis con validacion de integridad mediante `SHA256SUMS` antes de usar los pesos en produccion o en estudios multicentricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al estudio y al repositorio de GitHub para las metricas de deteccion, y advierte de que las mascaras crudas de nnU-Net no reproducen las metricas reportadas sin aplicar el filtro de piso de ruido (elimina componentes 8-conexos menores que `int(0.0003 x area de la imagen en pixeles)`, 0,03 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la configuracion generada por nnU-Net y del tamano de parche. Con el tamano del repositorio (66,7 GB) y 180 checkpoints, el almacenamiento en disco es el requisito dominante.
- GPU recomendadas: no disponible; por tratarse de nnU-Net v2, es compatible con GPU NVIDIA con PyTorch. No se documentan modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; debe verificarse segun el `plans.json` concreto.
- Opciones de despliegue: `nnUNetv2_predict_from_modelfolder` (nnU-Net v2 nativo), con `-chk checkpoint_final.pth` o `checkpoint_epoch<N>.pth` y `-f` para folds o ensemble. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| rhpg/liver-us-nnunet-baselines | nnU-Net v2 para ecografia hepatica | contra 8-bit PNG un canal | cc-by-4.0 | Hugging Face + GitHub |
| Otros checkpoints nnU-Net de segmentacion medica | nnU-Net (v1/v2) | depende del dataset | variable | no disponible comparativa concreta |
| Segmentadores tipo SAM / MedSAM | segmentacion promptable | imagen + prompt | variable | no disponible comparativa concreta |

No se dispone en la informacion proporcionada de resultados cuantitativos para comparar este repositorio con alternativas concretas de segmentacion hepatica en ecografia; la comparativa se limita a tipo de arquitectura, licencia y forma de distribucion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene ventana de contexto en tokens.
- Las metricas de deteccion reportadas no se reproducen con las mascaras crudas; es obligatorio aplicar el filtro de piso de ruido del 0,03 % del area de la imagen.
- Los checkpoints milestone no tienen annealing completo de la tasa de aprendizaje, por lo que no son comparables en calidad con los finales.
- El entrenamiento esta restringido a ecografia hepatica en escala de grises de 8 bits y de un canal; entradas en color, otras modalidades o distinto formato pueden producir resultados no validos.
- El repositorio pesa unos 67 GB; las descargas parciales deben incluir los ficheros `plans.json`, `dataset.json` y `SHA256SUMS` para usar los checkpoints.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en poblaciones concretas; no hay informacion sobre validacion multicentrica ni sobre variabilidad entre equipos de ultrasonido.
- La licencia CC-BY-4.0 exige atribucion; verificar los terminos de uso clinico y regulatorios antes de aplicar los pesos en entornos asistenciales.
- Uso experimental de investigacion; no se indica que estos pesos esten aprobados como dispositivo medico.

## Enlaces

- Hugging Face: https://huggingface.co/rhpg/liver-us-nnunet-baselines
- Repositorio GitHub y codigo de entrenamiento: https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound
- Filtro de piso de ruido (codigo): https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound/blob/release_v1.0/analysis/predictions_dataset/build_predictions_dataset.py#L168-L178
- Cita Zenodo (Version 1.0): https://doi.org/10.5281/zenodo.25031487
