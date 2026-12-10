# PierreGtch/eeg-fm-masking_jepa_rall_L8

## Resumen

eeg-fm-masking_jepa_rall_L8 es un codificador de electroencefalografía (EEG) preentrenado desarrollado por Pierre Guetschel (PierreGtch) en el marco del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco JEPA con radio espacial "all" (todos los canales) y longitud temporal de 8 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse como extractor de características congelado en tareas downstream muy distintas (clasificación de patologías, sueño, estados cognitivos). Con 12,69 millones de parámetros y un tamaño de repo de 0,5 GB, es un modelo compacto pensado para evaluación mediante OpenEEGBench.

Su relevancia radica en que permite aislar el efecto de la geometría de enmascaramiento sobre la calidad de las representaciones, y en que el paper recomienda otras configuraciones (r = 9 cm, L = 2) por encima de esta. Se distribuye con licencia CC-BY-4.0, lo que facilita su reutilización y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches EEG y predictor JEPA (joint-embedding predictive architecture); se publica solo el codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras a 200 Hz, solapamiento de 20 muestras); longitud máxima de ventana no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors y subcarpetas epoch_01 a epoch_09) |

## Arquitectura y entrenamiento

El codificador es un transformer que opera sobre parches temporales de la señal EEG. La señal se muestrea a 200 Hz y se corta en parches de 1 s (200 muestras) con un solapamiento de 20 muestras; cada parche se tokeniza mediante el módulo `feature_encoder.*` y se procesa con el transformer `model.*`. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros (MNE `info["chs"][i]["loc"][:3]`). La entrada se normaliza internamente con factor 1e+06 y escalado por ventana `median_std_clip` con recorte en σ = 15, por lo que no debe estandarizarse previamente.

El preentrenamiento sigue el marco JEPA: un predictor proyecta el contexto del codificador hacia los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. En este modelo el enmascaramiento cubre todos los canales (r = all) con longitud temporal L = 8 parches y `pct_unmasked` = 0,45. Se entrenó sobre el subconjunto con licencia abierta del corpus REVE (323 grabaciones), durante 10 épocas en 2 × H100, batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 están en subcarpetas. El predictor JEPA y el profesor EMA no se incluyen en el repo: solo se distribuye el codificador estudiante.

## Capacidades

- Extracción de características de señales EEG sin etiquetas (pipeline `feature-extraction`).
- Representaciones contextuales utilizables con una sonda ridge congelada para clasificación y regresión.
- Independencia del montaje: funciona con cualquier número y disposición de electrodos con posición 3D.
- Procesamiento de ventanas de 1 s con solapamiento, adecuado para señales continuas de larga duración.
- Soporte de fine-tuning downstream mediante OpenEEGBench (`PretrainedBackbone`).
- Checkpoints intermedios (épocas 1 a 9) para estudiar la evolución del entrenamiento.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señales biomédicas.

## Casos de uso

- Clasificación de patologías EEG con sonda congelada: el codificador genera características contextuales que una regresión ridge clasifica, como en los resultados publicados para tuab (0,754 de balanced accuracy) y chbmit (0,852).
- Detección de eventos epilépticos: la ventana de 1 s con solapamiento permite localizar descargas en señales continuas de monitorización prolongada, con el codificador congelado como extractor.
- Clasificación de estadios del sueño: aplicable a isruc-sleep (0,598 de balanced accuracy en la evaluación publicada), integrando el codificador en un pipeline de análisis nocturno.
- Detección de depresión a partir de EEG: con resultados de 0,737 en mdd_mumtaz2016, sirve como base para cribados experimentales con validación adicional.
- Investigación sobre geometría de enmascaramiento: al ser uno de los 58 modelos de la familia, permite comparar configuraciones manteniendo constante todo lo demás.
- Baseline reproducible para nuevos datasets EEG: el wrapper y OpenEEGBench permiten evaluar rápidamente un dataset propio con sonda ridge antes de invertir en fine-tuning completo.
- Análisis de carga cognitiva y tareas aritméticas: resultados de 0,707 en arithmetic_zyma2019 lo hacen útil como punto de partida en estudios de cognición.

## Benchmarks y rendimiento

Evaluación con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets por 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,707 ± 0,005 | 5 |
| bcic2020-3 | balanced acc. | 0,267 ± 0,010 | 5 |
| bcic2a | balanced acc. | 0,309 ± 0,008 | 5 |
| chbmit | balanced acc. | 0,852 ± 0,034 | 5 |
| faced | balanced acc. | 0,190 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,598 ± 0,005 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,737 ± 0,013 | 5 |
| physionet | balanced acc. | 0,407 ± 0,007 | 5 |
| seed-v | balanced acc. | 0,291 ± 0,002 | 5 |
| seed-vig | R² | -0,805 ± 0,092 | 5 |
| tuab | balanced acc. | 0,754 ± 0,014 | 5 |
| tuev | balanced acc. | 0,847 ± 0,003 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros en fp32 el codificador ocupa unos 50 MB, y en fp16 unos 25 MB, más las activaciones de la ventana de entrada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch con el wrapper `ContextualEncoderBenchmarkWrapper` del repositorio `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Marco | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rall_L8 | 12,69 M | JEPA, r = all, L = 8 | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la informacion | MAE, r = 9 cm, L = 2 | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la informacion | JEPA, r = 9 cm, L = 2 | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |

Los dos modelos con r = 9 cm y L = 2 son las configuraciones recomendadas por el paper frente a este modelo. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Este modelo concreto no es la configuración recomendada por el paper; los autores aconsejan r = 9 cm y L = 2.
- El rendimiento en varios datasets es bajo o negativo: faced (0,190), bcic2020-3 (0,267), seed-v (0,291) y seed-vig (R² = -0,805) indican representaciones poco útiles en esas tareas.
- Solo se distribuye el codificador: el predictor JEPA y el profesor EMA no están incluidos, por lo que no es posible reanudar el preentrenamiento JEPA completo con estos pesos.
- Requisitos de entrada estrictos: muestreo a 200 Hz, unidades en voltios, posiciones de canales en metros y normalización interna; no debe estandarizarse la señal previamente.
- Entrenado únicamente sobre el subconjunto con licencia abierta del corpus REVE (323 grabaciones), lo que limita la diversidad de datos respecto al corpus completo.
- El modelo es agnóstico al montaje, pero exige posición 3D para cada canal; canales sin localización no pueden usarse.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código del repositorio es MIT.
- No es un modelo generativo ni de texto: no debe evaluarse con benchmarks de lenguaje ni esperarse razonamiento simbólico.
- Riesgo de sobreajuste a los datasets de evaluación: los resultados con sonda ridge no garantizan generalización a cohortes clínicas nuevas sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rall_L8
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/1mc641uc
