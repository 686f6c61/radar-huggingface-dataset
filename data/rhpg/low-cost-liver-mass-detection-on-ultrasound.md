# rhpg/low-cost-liver-mass-detection-on-ultrasound

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de 40 checkpoints de nnU-Net publicados como material suplementario del estudio *Low-cost liver mass detection on ultrasound: a deep-learning efficiency study*, firmado por R. Price-Gauger. El objetivo del trabajo es medir la eficiencia de datos y de entrenamiento en la deteccion de masas hepaticas sobre ecografia, un escenario clinico de bajos recursos donde la anotacion es escasa y los equipos de adquisicion son limitados.

La aportacion principal no es un modelo nuevo, sino una bateria controlada de experimentos: eficiencia de entrenamiento (588 imagenes, 1.000 epocas), eficiencia de datos (74, 147, 294 y 588 imagenes, 150 epocas), ablacion de aumento de brillo y ablacion de ruido gaussiano. Cada experimento se entrena con validacion cruzada de 5 folds, lo que da lugar a los 40 checkpoints finales (8 configuraciones x 5 folds).

Es relevante ahora porque ofrece una linea base reproducible y de coste bajo para segmentacion medica con nnU-Net, e incluye un detalle critico de postprocesado (filtro de suelo de ruido al 0,03% del area de la imagen) sin el cual las mascaras crudas no reproducen las metricas de deteccion reportadas. El repositorio pesa 14,8 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 (U-Net con configuracion y entrenador personalizados por experimento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (segmentacion de imagen 2D, entrada monocanal) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pth` en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoints PyTorch de nnU-Net (`checkpoint_final.pth`) con `plans.json` por carpeta de modelo |

## Arquitectura y entrenamiento

La base es nnU-Net v2, el framework de auto-configuracion para segmentacion medica que deriva automaticamente el preprocesado, la topologia de red y el esquema de aumento a partir de las propiedades del dataset. Sobre esa base, el autor define entrenadores personalizados por experimento (`experiments/<experimento>/custom_trainers`), de modo que cada carpeta de checkpoints debe emparejarse con su entrenador correspondiente para reproducir la inferencia.

El entrenamiento se organiza en ocho configuraciones. El experimento 01 (eficiencia de entrenamiento) usa 588 imagenes y 1.000 epocas; los experimentos 02 (eficiencia de datos), 03 (ablacion de aumento de brillo) y 04 (ablacion de ruido gaussiano) usan 150 epocas. Los tamanos de pool son 74, 147, 294 y 588 imagenes antes del particionado en folds, y la validacion es cruzada de 5 folds en todas las configuraciones. No se especifican en la informacion disponible el numero total de tokens ni la composicion detallada del dataset, ni si hubo etapas de refinamiento tipo RLHF (no aplicable en segmentacion). Los checkpoints de hitos intermedios no se incluyen, por lo que el apendice H del estudio no es reproducible solo con este repositorio.

## Capacidades

- Segmentacion binaria de masas hepaticas en imagenes de ecografia abdominal monocanal de 8 bits.
- Deteccion derivada de la segmentacion tras aplicar el filtro de suelo de ruido del estudio (eliminacion de componentes conexas de 8 vecinos menores que `int(0.0003 x area en pixeles)`).
- Inferencia por fold individual o por promedio de logits de los cinco folds (ensemble), evaluado en el experimento 07 para los modelos del experimento 02.
- Analisis de eficiencia de datos: permite comparar curvas de rendimiento frente a volumen de anotacion (74, 147, 294, 588 imagenes).
- Ablaciones controladas de aumento: brillo y ruido gaussiano, utiles para estudiar robustez frente a variaciones de adquisicion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de salida densa.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Triaje de ecografias hepaticas en entornos con recursos limitados: el modelo segmenta masas sobre imagenes 2D y permite priorizar revision radiologica donde no hay especialista disponible, que es precisamente el escenario que motiva el estudio.
- Investigacion sobre eficiencia de anotacion: usar las curvas de 74 a 588 imagenes para estimar cuantas anotaciones adicionales aportan mejora marginal antes de lanzar un etiquetado costoso.
- Linea base reproducible para nuevos metodos de segmentacion: los checkpoints por fold permiten comparar arquitecturas o estrategias de aumento contra un nnU-Net ya entrenado y con particionado fijo.
- Estudio de robustez frente a ruido de adquisicion: la ablacion de ruido gaussiano y la de brillo sirven para cuantificar la degradacion esperada al cambiar de ecografo o de ajustes de ganancia.
- Validacion de pipelines de postprocesado: el filtro de suelo de ruido al 0,03% es un caso concreto para probar herramientas de limpieza de mascaras y su impacto en metricas de deteccion frente a segmentacion.
- Docencia y formacion en imagen medica: el conjunto de experimentos acotados (8 configuraciones, 5 folds) es un material didactico manejable para explicar validacion cruzada, ablaciones y ensembles en segmentacion.
- Auditoria metodologica: revisores o grupos que quieran verificar las cifras del preprint pueden reejecutar la inferencia con los comandos publicados y comparar con las metricas reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de Dice, IoU, sensibilidad ni especificidad; remite al preprint en medRxiv (DOI pendiente en el momento de la publicacion del repositorio) para las metricas del estudio. Tampoco se proporcionan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser nnU-Net 2D sobre imagenes monocanal, la huella es muy inferior a la de un modelo de lenguaje; el cuello de botella es el tamano del repositorio (14,8 GB) y el almacenamiento, no la memoria de GPU.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA y suficiente memoria para la configuracion 2D de nnU-Net deberia bastar; una RTX 4090 o una A100 son holgadas para este tipo de inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el caracter 2D del pipeline, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: `nnUNetv2_predict_from_modelfolder` del propio framework, con `-f 0` para un fold o `-f 0 1 2 3 4` para promediar logits. No se mencionan exportaciones a ONNX, TensorRT, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de segmentacion hepatica ni con variantes de nnU-Net, y no se aportan metricas que permitan situar este conjunto frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier uso esperado de generacion de texto, codigo o razonamiento queda fuera de su alcance.
- Las mascaras crudas de nnU-Net no reproducen las metricas de deteccion reportadas; es obligatorio aplicar el filtro de suelo de ruido del 0,03% del area para obtener resultados comparables.
- La inferencia requiere emparejar cada carpeta de checkpoints con su entrenador personalizado en `nnUNet_extTrainer`; usar el entrenador por defecto invalida la reproducibilidad.
- Para los experimentos 02 a 04 hay que fijar `DATA_EFFICIENCY_EPOCHS=150`; omitirlo cambia el regimen de entrenamiento.
- Los checkpoints de hitos intermedios no estan incluidos, por lo que el apendice H del estudio no se puede reproducir solo con este repositorio.
- La entrada esta restringida a PNG en escala de grises de 8 bits con nomenclatura `<case_id>_0000.png`; otros formatos o canales requieren conversion previa.
- No se documentan sesgos del dataset, composicion demografica, procedencia de los ecografos ni validacion externa, lo que limita las conclusiones sobre generalizacion clinica.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de falsos positivos y falsos negativos en deteccion, con implicaciones clinicas directas si se usa sin supervision facultativa.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se acompanan garantias ni certificaciones regulatorias; el uso clinico real exigiria validacion prospectiva y cumplimiento normativo de producto sanitario.
- El repositorio tiene 0 descargas y 1 like, sin senales de adopcion ni mantenimiento por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rhpg/low-cost-liver-mass-detection-on-ultrasound
- Repositorio GitHub con el codigo del entrenador: https://github.com/roprice/nnunet-liver-ultrasound-efficiency-baselines
- Script de construccion del dataset de predicciones y filtro de ruido: https://github.com/roprice/low-cost-liver-mass-detection-on-ultrasound/blob/main/analysis/predictions_dataset/build_predictions_dataset.py
- Preprint: Price-Gauger, R. (2026). *Low-cost detection of liver masses on ultrasound: a deep-learning efficiency study*. Enviado a medRxiv; DOI pendiente segun la model card.
