# PierreGtch/eeg-fm-masking_mae_rone_L16

## Resumen

eeg-fm-masking_mae_rone_L16 es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) por Pierre Guetschel, publicado en el contexto del paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de entrenamiento (MAE y JEPA). Este checkpoint concreto corresponde a un radio espacial de un solo canal y una longitud temporal de 16 parches.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin etiquetas, de modo que un cabezal ligero (ridge, regresión logística) sobre las características congeladas pueda resolver tareas downstream de clasificación y regresión. Con 12,69 millones de parámetros en el codificador y un contexto de 1 segundo por parche a 200 Hz, es un modelo pequeño y rápido, pensado para experimentación controlada sobre qué estrategia de enmascaramiento funciona mejor, más que para despliegue de producción.

Es relevante ahora porque sistematiza una pregunta abierta en los modelos fundacionales de EEG: qué geometría de enmascaramiento (espacial y temporal) produce mejores representaciones. El propio paper recomienda r = 9 cm y L = 2, por lo que este checkpoint (r = un canal, L = 16) sirve como punto de comparación dentro del barrido, no como el modelo recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con tokenizador de parches (MAE, autoencoder enmascarado) |
| Parametros totales | 12.692.096 (solo encoder; el decodificador MAE no se distribuye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1 s por parche (200 muestras a 200 Hz, solapamiento de 20 muestras); ventana total dependiente del uso |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (encoder únicamente) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: un tokenizador de parches convierte la señal EEG en tokens (parches de 1 s, 200 muestras, con solapamiento de 20), un transformer codifica únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches enmascarados. En este checkpoint la geometría de enmascaramiento es un radio espacial de un solo canal y una longitud temporal de 16 parches, con `pct_unmasked = 0.45`. El repositorio distribuye solo el encoder (tensores `feature_encoder.*` y `model.*`), que es exactamente lo evaluado en el paper; el decodificador no se incluye. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

El entrenamiento usa el subconjunto de licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), 10 épocas en 2 × H100, batch size de 600 por GPU, learning rate de 0,00024 con warm-up de 3080 pasos y decaimiento a 1e-06, y weight decay de 0,01. Se publican además los checkpoints de fin de época 1 a 9 en subcarpetas `epoch_01/` a `epoch_09/`, útiles para estudiar la evolución de las representaciones. La entrada debe estar en voltios, a 200 Hz, con posiciones de canal en metros; el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15, por lo que no hay que estandarizar los datos previamente.

## Capacidades

- Extracción de características de señales EEG multicanal con montaje arbitrario (siempre que haya posiciones 3D por canal).
- Aprendizaje autosupervisado: representaciones transferibles sin etiquetas para tareas downstream.
- Clasificación y regresión sobre características congeladas mediante sondas lineales (ridge).
- Evaluación estandarizada con OpenEEGBench a través de `PretrainedBackbone`.
- Fine-tuning del encoder para tareas específicas de EEG.
- Acceso a checkpoints intermedios (épocas 1 a 9) para análisis de dinámica de entrenamiento.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales: es un encoder de señales, no un modelo generativo de lenguaje.

## Casos de uso

- Detección de crisis epilépticas: con características congeladas y una sonda ridge se alcanza 0,895 de balanced accuracy en chbmit, lo que permite prototipar un clasificador de segmentos EEG sin entrenar el encoder desde cero.
- Monitorización del sueño: en isruc-sleep obtiene 0,641 de balanced accuracy; el modelo puede usarse como extractor de características para estadificación automática de fases del sueño.
- Detección de anomalías en EEG clínico: en tuab logra 0,800 de balanced accuracy, adecuado para cribado de registros anormales en pipelines de triaje.
- Clasificación de eventos en tuev: 0,940 de balanced accuracy, útil para reconocer tipos de eventos en registros de vigilancia prolongada.
- Investigación en interfaces cerebro-computador: en bcic2a obtiene 0,429 de balanced accuracy, sirviendo como línea base reproducible para comparar estrategias de enmascaramiento o arquitecturas.
- Estudio de geometrías de enmascaramiento: al ser uno de 58 checkpoints con receta idéntica, permite aislar el efecto de r y L sobre el rendimiento downstream en 12 conjuntos de datos.
- Evaluación de biomarcadores de depresión: en mdd_mumtaz2016 alcanza 0,825 de balanced accuracy, útil para experimentos de clasificación de trastornos del estado de ánimo a partir de EEG.
- Análisis de carga cognitiva: en arithmetic_zyma2019 obtiene 0,710 de balanced accuracy, aplicable a estudios de esfuerzo mental.

## Benchmarks y rendimiento

Resultados del paper con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos × 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,710 ± 0,026 | 5 |
| bcic2020-3 | balanced acc. | 0,265 ± 0,015 | 5 |
| bcic2a | balanced acc. | 0,429 ± 0,014 | 5 |
| chbmit | balanced acc. | 0,895 ± 0,023 | 5 |
| faced | balanced acc. | 0,296 ± 0,003 | 5 |
| isruc-sleep | balanced acc. | 0,641 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,825 ± 0,009 | 5 |
| physionet | balanced acc. | 0,571 ± 0,004 | 5 |
| seed-v | balanced acc. | 0,285 ± 0,002 | 5 |
| seed-vig | R² | -0,143 ± 0,010 | 5 |
| tuab | balanced acc. | 0,800 ± 0,004 | 5 |
| tuev | balanced acc. | 0,940 ± 0,026 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (12,69 M de parámetros, unos 51 MB de pesos); en fp16 unos 25 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original usó 2 × H100, pero la inferencia y las sondas lineales caben en GPUs de consumo.
- Cabe en cualquier GPU de consumo (RTX 3060, 4060, 4090, etc.) e incluso en CPU para evaluación con sondas ligeras.
- Opciones de despliegue: PyTorch con el paquete `eeg-fm-masking` y el wrapper `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp u Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| eeg-fm-masking_mae_rone_L16 | 12,69 M | parches de 1 s a 200 Hz | Ver tabla de benchmarks | CC-BY-4.0 |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la información | misma receta, r = 9 cm, L = 2 | recomendado por el paper | CC-BY-4.0 |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la información | misma receta, marco JEPA | recomendado por el paper | CC-BY-4.0 |

La información disponible no incluye resultados numéricos de los checkpoints recomendados ni de otros modelos fundacionales de EEG, por lo que no es posible una comparación cuantitativa completa.

## Limitaciones y advertencias

- Este checkpoint no es el recomendado por el paper: la recomendación es r = 9 cm y L = 2; aquí se usa r = un canal y L = 16, lo que puede rendir peor en tareas downstream.
- El rendimiento es muy desigual: seed-v (0,285), faced (0,296) y bcic2020-3 (0,265) están cerca del azar, y seed-vig presenta R² negativo (-0,143), lo que indica que el modelo no captura bien esa tarea.
- Solo se distribuye el encoder; el decodificador MAE no está incluido, por lo que no se puede usar para reconstrucción directa sin reentrenar.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios y posiciones de canal en metros; no estandarizar previamente los datos.
- Entrenado sobre un subconjunto de 323 grabaciones del corpus REVE, lo que limita la diversidad de montajes, patologías y poblaciones frente a modelos entrenados con corpus mayores.
- Riesgo de sesgo por la composición del corpus de preentrenamiento (poblaciones, equipos y protocolos concretos), no cuantificado en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rone_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en W&B: https://wandb.ai/pierregtch/chan-inv-clf/runs/46gmjq13
