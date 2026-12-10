# PierreGtch/eeg-fm-masking_jepa_r6cm_L8

## Resumen

eeg-fm-masking_jepa_r6cm_L8 es un codificador de electroencefalografía (EEG) preentrenado por PierreGtch, un investigador individual, como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo forma parte de un conjunto de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara (5 radios espaciales × 6 longitudes temporales × 2 marcos de aprendizaje autosupervisado). Esta variante concreta usa el marco JEPA (joint-embedding predictive architecture) con un radio espacial de 6 cm y una longitud temporal de 8 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse en múltiples tareas downstream (clasificación de patologías, sueño, estados cognitivos) mediante una sonda ligera o fine-tuning. Es relevante porque el paper asociado concluye que la geometría de enmascaramiento importa y recomienda r = 9 cm y L = 2, lo que convierte a esta variante en un punto de comparación dentro de un barrido controlado.

Con 12,69 millones de parámetros en el codificador, es un modelo pequeño y ligero, diseñado para extracción de características con un wrapper específico que gestiona el escalado de entrada y la tokenización en parches de 1 segundo a 200 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre parches de EEG con tokenizador de parches (`feature_encoder.*`) y codificador transformer (`model.*`); preentrenamiento JEPA con predictor y profesor EMA (no incluidos en el repo) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens; ventana de entrada en parches de 1 s (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` en raíz y en `epoch_01/` … `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador procesa la señal EEG dividiéndola en parches de 1 segundo (200 muestras a 200 Hz con solapamiento de 20 muestras) que se proyectan mediante un tokenizador de parches y se pasan por un transformer. El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado a los embeddings que produce un profesor EMA para los parches enmascarados, sin regularizador de varianza/covarianza. La máscara tiene radio espacial de 6 cm y longitud temporal de 8 parches, con `pct_unmasked = 0.45`.

El entrenamiento usó el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), 10 épocas, 2 GPUs H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento final a 1e-6, weight decay 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 están en subcarpetas. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros (MNE `info["chs"][i]["loc"][:3]`). La entrada debe estar en voltios y sin estandarizar previamente: el wrapper aplica factor 1e6 y escalado `median_std_clip` con clip en σ = 15.

## Capacidades

- Extracción de características de señales EEG con codificador congelado, apta para sondas lineales (ridge) y fine-tuning.
- Clasificación de patologías y estados a partir de EEG: epilepsia (chbmit, tuab), sueño (isruc-sleep), trastorno depresivo (mdd_mumtaz2016), eventos (tuev), tareas cognitivas (arithmetic_zyma2019, bcic2a, bcic2020-3, physionet, seed-v, faced).
- Regresión de variables continuas (por ejemplo, edad de vigilia en seed-vig, aunque con R² negativo en la evaluación publicada).
- Independencia de montaje: funciona con cualquier conjunto de canales con posición 3D.
- No soporta tool calling, agentes, generación de texto, visión ni audio; es un codificador de señales, no un modelo generativo de lenguaje.
- Capacidades multilingües no aplicables.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Detección de crisis epilépticas en monitorización continua: el codificador congelado más una sonda ridge alcanza 0,922 de balanced accuracy en chbmit, lo que permite integrarlo como extractor de características en un pipeline de alerta temprana sobre registros de larga duración.
- Clasificación de estados de sueño: con 0,686 de balanced accuracy en isruc-sleep, sirve como base para un sistema de estadificación automática que reduzca la revisión manual de polisomnografías.
- Cribado de trastorno depresivo mayor: 0,862 de balanced accuracy en mdd_mumtaz2016 lo hace útil como primer filtro en estudios clínicos que requieran priorizar sujetos para evaluación experta.
- Detección de anomalías en EEG de superficie: 0,816 en tuab (detección de EEG anormal) permite construir un clasificador de derivación que marque registros sospechosos antes de la lectura del neurólogo.
- Investigación en interfaces cerebro-computador: con 0,406 en bcic2a y 0,254 en bcic2020-3, es adecuado como punto de partida para fine-tuning en tareas de imaginación motora, aunque los resultados base son modestos.
- Análisis de carga cognitiva: 0,670 en arithmetic_zyma2019 permite experimentar con estimación de esfuerzo mental en entornos controlados de laboratorio.
- Extracción de embeddings para clustering y análisis exploratorio: al ser agnóstico al montaje y aceptar cualquier número de canales, se puede usar para agrupar registros heterogéneos de distintos equipos y protocolos.
- Reproducción de estudios de geometría de enmascaramiento: las épocas 1 a 9 publicadas permiten analizar la evolución de las representaciones sin reentrenar.

## Benchmarks y rendimiento

Resultados downstream con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos × 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Dataset | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,670 ± 0,018 | 5 |
| bcic2020-3 | balanced acc. | 0,254 ± 0,005 | 5 |
| bcic2a | balanced acc. | 0,406 ± 0,022 | 5 |
| chbmit | balanced acc. | 0,922 ± 0,025 | 5 |
| faced | balanced acc. | 0,249 ± 0,004 | 5 |
| isruc-sleep | balanced acc. | 0,686 ± 0,002 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,862 ± 0,006 | 5 |
| physionet | balanced acc. | 0,502 ± 0,010 | 5 |
| seed-v | balanced acc. | 0,314 ± 0,001 | 5 |
| seed-vig | R² | -0,285 ± 0,011 | 5 |
| tuab | balanced acc. | 0,816 ± 0,012 | 5 |
| tuev | balanced acc. | 0,925 ± 0,018 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en forma de tabla agregada; el paper recomienda la variante r = 9 cm, L = 2 como configuración óptima.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el codificador (12,69 M de parámetros), más el estado de activaciones según la longitud de la ventana de entrada.
- GPU recomendadas: cualquier GPU moderna basta; el entrenamiento se hizo en 2 × H100, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU para ventanas cortas.
- Opciones de despliegue: el paquete oficial `eeg-fm-masking` con `ContextualEncoderBenchmarkWrapper` y `open_eeg_bench`; no se han publicado conversiones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L8 | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la información | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la información | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |

Las dos alternativas pertenecen a la misma colección de 58 codificadores y corresponden a la geometría de enmascaramiento recomendada por el paper (r = 9 cm, L = 2). No se dispone de datos de benchmarks de esas variantes en la información proporcionada para comparar rendimiento directamente.

## Limitaciones y advertencias

- El checkpoint contiene solo el codificador; el predictor JEPA y el profesor EMA no se incluyen, por lo que no se puede reanudar el preentrenamiento tal cual desde este repo.
- El rendimiento es muy desigual entre tareas: 0,249 en faced y 0,254 en bcic2020-3 indican que el codificador congelado apenas supera el azar en algunas tareas; no debe asumirse un rendimiento uniforme.
- El R² negativo en seed-vig (-0,285) indica que la regresión de edad de vigilia con sonda ridge no funciona con estas características.
- La entrada debe cumplir estrictamente los requisitos: 200 Hz, unidades en voltios, sin estandarización previa y posiciones de canal en metros; un preprocesado incorrecto degrada las representaciones.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el código auxiliar es MIT y el corpus de entrenamiento se limita al subconjunto con licencia abierta de REVE.
- No hay información publicada sobre sesgos demográficos o de adquisición; al entrenarse con 323 grabaciones, la cobertura de montajes, poblaciones y equipos es limitada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretar embeddings en tareas fuera de distribución.
- El modelo está pensado para investigación y evaluación con OpenEEGBench; no se han publicado validaciones clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L8
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección de los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/vla22qxd
- Variante recomendada MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
