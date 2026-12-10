# PierreGtch/eeg-fm-masking_mae_r12cm_L8

## Resumen

El modelo `eeg-fm-masking_mae_r12cm_L8` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel, investigador del Donders Institute (Radboud University). Forma parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG, publicado en arXiv:2609.33487. El modelo resuelve el problema de obtener representaciones generales de señales EEG sin necesidad de grandes volúmenes de datos etiquetados, mediante aprendizaje autosupervisado con un autoencoder enmascarado (MAE).

Se trata de un transformer de 12,69 millones de parámetros que procesa ventanas de 1 segundo a 200 Hz, divididas en parches con solapamiento. La innovación principal es su agnosticismo al montaje: acepta cualquier número y disposición de electrodos siempre que cada canal tenga una posición 3D en metros, lo que permite aplicarlo a configuraciones de EEG muy diversas sin reentrenamiento.

El modelo es relevante porque forma parte de un conjunto de 58 codificadores entrenados con una receta idéntica donde solo varía la geometría de enmascaramiento (radio espacial y longitud temporal). Esto permite aislar el efecto de esta decisión de diseño en el rendimiento downstream, algo que hasta ahora no se había estudiado de forma controlada en el dominio del EEG. Los pesos se distribuyen bajo licencia CC-BY-4.0 y el código bajo MIT, lo que facilita su uso comercial y académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 1 segundo (200 muestras a 200 Hz), parches con solapamiento de 20 muestras |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos), MIT (código) |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 200 Hz |
| Radio espacial de enmascaramiento | 12 cm |
| Longitud temporal de enmascaramiento | 8 parches |
| Fraccion de parches no enmascarados | 0,45 |
| Checkpoint publicado | Época 10 de 10 (épocas 1-9 en subcarpetas) |
| Entradas | Señales EEG en voltios con posiciones de canal en metros |

## Arquitectura y entrenamiento

La arquitectura combina un tokenizador de parches (`feature_encoder.*`) que segmenta la señal EEG en ventanas de 1 segundo (200 muestras) con solapamiento de 20 muestras, y un transformer (`model.*`) que procesa los tokens resultantes. El preentrenamiento sigue el paradigma MAE: el codificador ve únicamente los parches no enmascarados (45% del total) y un decodificador ligero reconstruye la señal cruda de los parches enmascarados. El decodificador no se incluye en el repositorio; solo se publican los pesos del codificador, que son los evaluados en el paper.

El entrenamiento utilizó el subconjunto de licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), seleccionado para permitir la redistribución de los pesos. Se ejecutó durante 10 épocas en 2 GPUs H100 con batch de 600 por GPU, tasa de aprendizaje de 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. El modelo aplica internamente un factor de escala de 1e+06 y un escalado por ventana `median_std_clip` con recorte en σ = 15, por lo que los datos no deben estandarizarse previamente.

La geometría de enmascaramiento de este modelo concreto (radio espacial de 12 cm, longitud temporal de 8 parches) es una de las 60 combinaciones posibles del estudio (5 radios × 6 longitudes × 2 frameworks, menos las combinaciones imposibles). El paper concluye que la configuración recomendada es r = 9 cm, L = 2, disponible en los modelos `eeg-fm-masking_mae_r9cm_L2` y `eeg-fm-masking_jepa_r9cm_L2`.

## Capacidades

- Extracción de características de señales EEG: genera representaciones contextuales a partir de ventanas de 1 segundo, utilizables como entrada para clasificadores lineales (ridge) o para fine-tuning.
- Agnososticismo al montaje: acepta cualquier número y conjunto de canales EEG, siempre que cada uno tenga una posición 3D en metros (formato MNE).
- Procesamiento de señales a 200 Hz con unidades en voltios y escalado interno automático.
- Aprendizaje autosupervisado: no requiere etiquetas para generar representaciones útiles.
- Soporte de checkpoints intermedios: épocas 1 a 9 disponibles para análisis de evolución del entrenamiento.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo exclusivamente de representación de señales fisiológicas.
- Integración con OpenEEGBench mediante `PretrainedBackbone` para evaluación y fine-tuning estandarizados.

## Casos de uso

- Clasificación de estados de sueño: el modelo obtiene un balanced accuracy de 0,670 en el dataset isruc-sleep con un probe ridge congelado, lo que lo hace adecuado para sistemas de monitorización del sueño que necesiten extraer características automáticamente de registros polisomnográficos sin ingeniería manual de features.
- Detección de crisis epilépticas: con 0,894 de balanced accuracy en chbmit, puede integrarse en pipelines de vigilancia clínica continua donde el codificador extrae representaciones cada segundo y un clasificador ligero detecta eventos.
- Diagnóstico de depresión mayor: alcanza 0,818 en mdd_mumtaz2016, útil en investigación clínica para construir biomarcadores EEG de trastornos del estado de ánimo a partir de registros en reposo.
- Detección de anomalías en EEG clínico: con 0,803 en tuab (Temple University Abnormal EEG Corpus), sirve como extractor de características en sistemas de triaje que prioricen registros anómalos para revisión por especialistas.
- Investigación en interfaces cerebro-computadora: los resultados en bcic2a (0,450) y bcic2020-3 (0,265) indican un rendimiento moderado, adecuado como punto de partida para fine-tuning en tareas de imaginación motora con datasets pequeños.
- Clasificación de tareas cognitivas: con 0,727 en arithmetic_zyma2019, puede emplearse en estudios de carga cognitiva o neuroergonomía donde se necesite discriminar estados mentales a partir de EEG.
- Evaluación comparativa de geometrías de enmascaramiento: al ser uno de 58 modelos con receta idéntica, permite a investigadores reproducir el estudio y analizar el efecto de la geometría de masking en sus propios datasets.
- Extracción de features para pipelines de aprendizaje automático: el modelo puede congelarse y usarse como extractor en sistemas donde no sea viable entrenar un transformer EEG desde cero por falta de datos o cómputo.

## Benchmarks y rendimiento

Resultados del paper con codificador congelado y probe ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificación, R² para `seed-vig`.

| Dataset | Métrica | Resultado (media ± desv.) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,727 ± 0,012 | 5 |
| bcic2020-3 | balanced acc. | 0,265 ± 0,009 | 5 |
| bcic2a | balanced acc. | 0,450 ± 0,002 | 5 |
| chbmit | balanced acc. | 0,894 ± 0,009 | 5 |
| faced | balanced acc. | 0,313 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,670 ± 0,005 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,818 ± 0,009 | 5 |
| physionet | balanced acc. | 0,571 ± 0,008 | 5 |
| seed-v | balanced acc. | 0,283 ± 0,001 | 5 |
| seed-vig | R² | -0,190 ± 0,004 | 5 |
| tuab | balanced acc. | 0,803 ± 0,004 | 5 |
| tuev | balanced acc. | 0,905 ± 0,029 | 5 |

No se han publicado en la información disponible resultados comparativos directos con otros modelos fundacionales de EEG en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (12,69 M de parámetros, aproximadamente 51 MB en fp32), más el overhead de activaciones para ventanas de 1 segundo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó 2 × H100, pero la inferencia es trivial.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `safetensors`; integración con OpenEEGBench mediante `PretrainedBackbone`; no hay versiones GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; dado el tamaño reducido, se espera latencia de milisegundos por ventana en GPU moderna.
- Almacenamiento: el repositorio completo ocupa 0,5 GB (incluye checkpoints de épocas 1-9).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r12cm_L8 | 12,69 M | Ventana 1 s (200 Hz) | MAE, radio 12 cm, L=8 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la información | Ventana 1 s (200 Hz) | MAE, radio 9 cm, L=2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la información | Ventana 1 s (200 Hz) | JEPA, radio 9 cm, L=2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten receta de entrenamiento y corpus (subconjunto abierto de REVE), diferenciándose únicamente en la geometría de enmascaramiento y el framework (MAE vs. JEPA). El paper recomienda la configuración r = 9 cm, L = 2 sobre la de este modelo (r = 12 cm, L = 8). No se dispone de datos de benchmarks comparativos entre los tres en la información proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente un codificador de EEG: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con métricas de modelos de lenguaje.
- Los resultados en varios datasets son moderados o bajos: bcic2020-3 (0,265), seed-v (0,283) y faced (0,313) están cerca del azar, y seed-vig presenta R² negativo (-0,190), lo que indica que las representaciones no capturan bien la variable objetivo en ese caso.
- Requiere que todos los canales tengan posición 3D en metros; señales sin información de localización de electrodos no pueden procesarse.
- Exige frecuencia de muestreo de 200 Hz y unidades en voltios; los datos no deben estandarizarse previamente porque el wrapper aplica su propio escalado.
- El decodificador MAE no se incluye en el repositorio, por lo que no es posible reentrenar el pipeline completo de reconstrucción solo con estos pesos.
- El modelo fue entrenado con 323 grabaciones del subconjunto abierto de REVE; la cobertura de montajes, patologías y poblaciones puede ser limitada, con riesgo de sesgo hacia los tipos de registro presentes en el corpus.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT. No obstante, la validación clínica es responsabilidad del usuario: el modelo no está certificado como dispositivo médico.
- No hay información publicada sobre cuantizaciones, latencia en producción ni comparativas con otros modelos fundacionales de EEG en los mismos benchmarks.
- El paper recomienda una geometría distinta (r = 9 cm, L = 2); este checkpoint no es el óptimo según los autores.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r12cm_L8
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r=9cm, L=2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r=9cm, L=2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/9p8xmw0q
