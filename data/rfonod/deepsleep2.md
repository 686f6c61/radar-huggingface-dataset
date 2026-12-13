# rfonod/deepsleep2

## Resumen

DeepSleep 2.0 es una red neuronal convolucional 1D inspirada en U-Net, con 740.551 parámetros, desarrollada por Robert Fonod y publicada en la revista *AI* (MDPI) en 2022. Su tarea no es la generación de texto ni el razonamiento general, sino la segmentación automática de despertares (arousals) no asociados a apnea en registros completos de polisomnografía (PSG) de 13 canales. El modelo procesa señal biomédica a 200 Hz y devuelve una probabilidad de arousal por cada muestra de entrada (cada 5 ms) en una sola pasada hacia delante.

El modelo se distribuye como checkpoints de PyTorch preentrenados en el repositorio de Hugging Face `rfonod/deepsleep2`, junto con el código de definición de la arquitectura en GitHub. Se entrenó sobre la parte etiquetada del PhysioNet/CinC Challenge 2018, con 994 registros de entre 7 y 8 horas divididos en 60/15/25 % para entrenamiento, validación y test. Es relevante para investigadores en procesamiento de señal biomédica que necesiten un baseline ligero y reproducible para detección de arousals, no para aplicaciones de lenguaje natural.

Se ofrecen cuatro configuraciones de la misma arquitectura que difieren en normalización de entrada y aumentos de datos; la mejor, `model_2`, alcanza un AUPRC bruto de 0,4504 y un AUROC bruto de 0,9012 sobre 249 registros reservados. El modelo es explícitamente de investigación y no constituye un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1D totalmente convolucional de cinco niveles (DeepSleepNet) |
| Parametros totales | 740.551 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de señal PSG de longitud variable, con padding a 2^23 muestras (unas 11,6 horas a 200 Hz) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | en (metadatos de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch `.pth.tar` (un archivo por época, unos 9 MB) |

## Arquitectura y entrenamiento

DeepSleepNet es una U-Net 1D de cinco niveles que recibe 13 canales de PSG en el orden F3-M2, F4-M1, C3-M2, C4-M1, O1-M2, O2-M1, E1-M2, Chin, ABD, Chest, Airflow, SaO₂ y ECG, y produce una probabilidad de arousal por muestra a 200 Hz. La salida es densa a nivel de muestra, lo que permite localizar despertares con resolución de 5 ms en un único forward pass sobre el registro completo.

El entrenamiento usó Adam (tasa de aprendizaje 1e-4, weight decay 1e-5), tamaño de lote 2, hasta 50 épocas con parada temprana (paciencia 7), pérdida de entropía cruzada binaria enmascarada que ignora las regiones sin puntuar y precisión mixta. Los datos provienen de los 994 registros etiquetados del PhysioNet/CinC Challenge 2018, divididos 60/15/25 %. Las cuatro variantes se diferencian en normalización z-score por canal y en aumentos de datos (MagScale, RandShuffle y ruido gaussiano). La variante `model_2` combina normalización z-score con MagScale y RandShuffle, y fue la de mejor rendimiento.

## Capacidades

- Segmentación de arousal a nivel de muestra sobre registros completos de PSG de 13 canales.
- Detección de despertares no asociados a apnea en señal de EEG, EMG, respiratoria y ECG.
- Inferencia en una sola pasada sobre registros de 7-8 horas gracias al padding a 2^23 muestras.
- Reproducción de resultados sobre CPU sin necesidad de descargar el dataset completo (modo `TRAIN_MODE = False` del notebook).
- Cuatro checkpoints alternativos con distintas estrategias de normalización y aumento para comparación experimental.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en detección automática de arousals: el modelo sirve como baseline reproducible y ligero (740.551 parámetros) para comparar nuevas arquitecturas sobre PhysioNet/CinC Challenge 2018.
- Reproducción de resultados publicados: el notebook y los checkpoints permiten replicar la tabla de métricas del paper sin descargar el dataset, útil para validación de pipelines.
- Preetiquetado de registros PSG en estudios clínicos retrospectivos: el modelo genera una probabilidad por muestra que un experto puede revisar y corregir, reduciendo el tiempo de anotación manual.
- Análisis de carga de arousal en cohorts de sueño: al producir una señal densa de probabilidad, permite calcular índices de arousal por hora y estudiar su relación con variables clínicas.
- Desarrollo de pipelines de procesamiento de señal biomédica: sirve como componente de segmentación dentro de sistemas mayores que combinen EEG, ECG y señales respiratorias.
- Docencia y formación en aprendizaje profundo aplicado a señales biomédicas: su tamaño reducido y su licencia MIT facilitan su uso en cursos y talleres.
- Comparación de estrategias de normalización y aumento de datos: las cuatro variantes permiten estudiar el impacto de z-score, MagScale, RandShuffle y ruido gaussiano en un mismo problema.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el 25 % reservado de la carpeta de entrenamiento etiquetada de PhysioNet/CinC Challenge 2018 (249 registros). Métricas brutas oficiales del reto.

| Configuracion | Z-norm | Aumentos | Epoca | AUPRC | AUROC |
|---|---|---|---|---|---|
| model_0 | No | MagScale | 20 | 0,3879 | 0,8789 |
| model_1 | Si | MagScale | 12 | 0,4437 | 0,8944 |
| model_2 | Si | MagScale + RandShuffle | 21 | 0,4504 | 0,9012 |
| model_3 | Si | MagScale + RandShuffle + Gaussian | 18 | 0,4071 | 0,8951 |

## Requisitos de hardware

- VRAM estimada para inferencia: varios GB para una pasada sobre un registro completo (el autor indica "several GB" sin cifra exacta); los checkpoints individuales ocupan unos 9 MB.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el tensor de 2^23 muestras por 13 canales es válida. Una CPU es suficiente para reproducir la tabla de métricas en modo evaluación.
- Cabe en GPU de consumo: sí, siempre que la memoria alcance para el padding completo; no se indica un mínimo concreto.
- Opciones de despliegue: PyTorch nativo con `torch.load` y `DeepSleepNet` del repositorio GitHub; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUPRC | AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSleep 2.0 (model_2) | 740.551 | PSG 13 canales a 200 Hz, padding a 2^23 | 0,4504 | 0,9012 | MIT | Hugging Face y GitHub |
| DeepSleep 2.0 (model_1) | 740.551 | igual | 0,4437 | 0,8944 | MIT | Hugging Face y GitHub |
| DeepSleep 2.0 (model_3) | 740.551 | igual | 0,4071 | 0,8951 | MIT | Hugging Face y GitHub |
| Baseline de Löning et al. (mencionado en ALPEC) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la comparativa con otros segmentadores de arousal queda como no disponible.

## Limitaciones y advertencias

- No es un dispositivo médico; no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Entrenado y evaluado sobre un único dataset (PhysioNet/CinC Challenge 2018); no se ha evaluado su rendimiento en otros montajes de PSG, frecuencias de muestreo, dispositivos o poblaciones.
- La tarea está fuertemente desbalanceada: un AUPRC bruto de 0,45 implica muchos falsos positivos a niveles de recall útiles, por lo que es necesario elegir un umbral de decisión específico para cada aplicación.
- Los canales deben respetar el orden exacto de PhysioNet; alterar el orden o la frecuencia de muestreo invalida las predicciones.
- Una pasada completa sobre un registro requiere varios GB de memoria, lo que limita su uso en entornos con recursos reducidos.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con una única cohorte, puede heredar sesgos demográficos y de adquisición de esa cohorte.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la producción de falsos positivos de arousal.
- Licencia MIT: permite uso comercial, pero la model card restringe el uso previsto a investigación y reproducción del paper.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/rfonod/deepsleep2
- Repositorio GitHub: https://github.com/rfonod/deepsleep2
- Notebook de uso: https://github.com/rfonod/deepsleep2/blob/main/deep_sleep2.ipynb
- Paper (DOI): https://doi.org/10.3390/ai3010010
- Archivo de software en Zenodo: https://doi.org/10.5281/zenodo.13964321
- Dataset PhysioNet/CinC Challenge 2018: https://physionet.org/content/challenge-2018/1.0.0/
- Paper ALPEC (menciona DeepSleep 2.0 como baseline): https://arxiv.org/pdf/2409.13367
