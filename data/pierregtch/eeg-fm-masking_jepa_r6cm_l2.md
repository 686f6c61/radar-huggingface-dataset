# PierreGtch/eeg-fm-masking_jepa_r6cm_L2

## Resumen

eeg-fm-masking_jepa_r6cm_L2 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) y publicado junto al artículo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco JEPA (joint-embedding predictive architecture) con radio espacial de 6 cm y longitud temporal de 2 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de forma que un codificador congelado sirva como extractor de características para múltiples tareas downstream (clasificación de patologías, sueño, estados cognitivos, etc.). Con solo 12,69 millones de parámetros, es un modelo compacto pensado para extracción de características y ajuste fino ligero, no para generación de texto ni tareas lingüísticas.

Es relevante ahora porque el artículo concluye que la geometría de enmascaramiento influye de forma medible en el rendimiento downstream y recomienda r = 9 cm y L = 2; este checkpoint (r = 6 cm) es una de las variantes comparadas y no la configuración recomendada. Su licencia CC-BY-4.0 permite redistribuir los pesos, algo poco habitual en modelos EEG fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches EEG y marco JEPA (predictor + profesor EMA durante el entrenamiento; solo se publica el codificador) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras a 200 Hz con solapamiento de 20 muestras); número de parches configurable vía `n_times` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de señales EEG, no lingüístico) |
| Licencia | CC-BY-4.0 para los pesos; código MIT |
| Formato de pesos | safetensors (`model.safetensors` en la raíz y en `epoch_01/` … `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) que convierte la señal EEG en tokens a partir de ventanas de 1 s (200 muestras a 200 Hz con solapamiento de 20 muestras) y un transformer (`model.*`) que produce representaciones contextuales. El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado a los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza ni covarianza. El enmascaramiento usa radio espacial de 6 cm, longitud temporal de 2 parches y `pct_unmasked = 0.45`. Solo se publica el codificador estudiante; el predictor y el profesor EMA no se incluyen.

Los datos de preentrenamiento son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para poder redistribuir los pesos. El entrenamiento duró 10 épocas en 2 GPU H100 con batch de 600 por GPU, tasa de aprendizaje 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y weight decay 0,01. El repositorio incluye además los checkpoints de final de época 1 a 9 en subcarpetas, útiles para estudiar la evolución de las representaciones. La entrada debe estar en voltios y con posiciones de canal en metros (MNE `info["chs"][i]["loc"][:3]`); el wrapper aplica internamente el factor 1e+06 y un escalado `median_std_clip` con recorte en σ = 15, por lo que no hay que estandarizar los datos previamente. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D.

## Capacidades

- Extracción de características de señales EEG en formato de vector contextual por ventana.
- Clasificación downstream mediante sonda ridge sobre características congeladas (validado en OpenEEGBench).
- Ajuste fino supervisado del codificador para tareas EEG específicas.
- Independencia del montaje: funciona con cualquier número y disposición de electrodos con posición 3D.
- Manejo de ventanas de longitud variable mediante el parámetro `n_times`.
- Selección de checkpoint intermedio (épocas 1 a 9) para experimentos de dinámica de entrenamiento.
- No soporta tool calling, agentes, generación de texto, visión ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de crisis epilépticas: con características congeladas y una sonda ridge se alcanza 0,891 de exactitud balanceada en chbmit, suficiente para un primer filtro de alerta en revisiones de EEG ambulatorio.
- Clasificación de anomalías en EEG clínico: 0,806 de exactitud balanceada en tuab permite priorizar registros anómalos en un flujo de triaje hospitalario antes de la lectura del neurólogo.
- Monitorización de sueño: 0,690 de exactitud balanceada en isruc-sleep con el codificador congelado sirve como base para estadiaje automático con poco etiquetado.
- Detección de depresión a partir de EEG en reposo: 0,864 en mdd_mumtaz2016 lo hace útil como extractor en estudios de biomarcadores psiquiátricos.
- Investigación en interfaces cerebro-computador: 0,475 en bcic2a y 0,271 en bcic2020-3 indican que sirve como punto de partida para ajuste fino, no como solución final en decodificación motora.
- Análisis de carga cognitiva: 0,647 en arithmetic_zyma2019 permite prototipar estimadores de esfuerzo mental en entornos controlados.
- Extracción de embeddings para búsqueda o agrupamiento de registros EEG: los vectores contextuales permiten clustering no supervisado de grabaciones por similitud de patrón.
- Comparación metodológica: al compartir receta con otros 57 codificadores, sirve para aislar el efecto de la geometría de enmascaramiento en experimentos reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas. Exactitud balanceada para clasificación y R² para seed-vig.

| Dataset | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | exactitud balanceada | 0,647 ± 0,048 | 5 |
| bcic2020-3 | exactitud balanceada | 0,271 ± 0,014 | 5 |
| bcic2a | exactitud balanceada | 0,475 ± 0,010 | 5 |
| chbmit | exactitud balanceada | 0,891 ± 0,015 | 5 |
| faced | exactitud balanceada | 0,281 ± 0,006 | 5 |
| isruc-sleep | exactitud balanceada | 0,690 ± 0,002 | 5 |
| mdd_mumtaz2016 | exactitud balanceada | 0,864 ± 0,009 | 5 |
| physionet | exactitud balanceada | 0,539 ± 0,010 | 5 |
| seed-v | exactitud balanceada | 0,300 ± 0,003 | 5 |
| seed-vig | R² | -0,267 ± 0,018 | 5 |
| tuab | exactitud balanceada | 0,806 ± 0,019 | 5 |
| tuev | exactitud balanceada | 0,904 ± 0,002 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 12,69 M de parámetros en fp32 (unos 51 MB de pesos) más el coste de activaciones, que depende de `n_times` y del número de canales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó 2 × H100 con batch de 600 por GPU.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia de un solo registro.
- Opciones de despliegue: PyTorch nativo con el wrapper `ContextualEncoderBenchmarkWrapper` del repositorio `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L2 (este) | 12,69 M | parches de 1 s a 200 Hz, longitud configurable | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | idéntico | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | idéntico | MAE | CC-BY-4.0 | Hugging Face |

Las tres variantes comparten arquitectura, tamaño, datos y esquema de entrenamiento; solo difieren en la geometría de enmascaramiento y el marco. El artículo recomienda r = 9 cm y L = 2, por lo que las dos variantes con r = 9 cm son las preferidas por los autores. No se dispone de comparación con otros modelos EEG fundacionales de terceros en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por el artículo: los autores aconsejan r = 9 cm, L = 2.
- Rendimiento bajo en varias tareas: bcic2020-3 (0,271), faced (0,281) y seed-v (0,300) están cerca del azar en clasificación multiclase; seed-vig presenta R² negativo (-0,267), lo que indica que la sonda lineal no supera a predecir la media.
- Solo se publica el codificador; el predictor y el profesor EMA del marco JEPA no están incluidos, lo que impide reproducir el preentrenamiento desde estos pesos.
- Requiere entrada muy específica: 200 Hz, unidades en voltios, posiciones de canal en metros y sin estandarización previa. Un preprocesado incorrecto degrada las representaciones sin aviso.
- Entrenado sobre el subconjunto abierto de REVE (323 grabaciones), con cobertura limitada de montajes, poblaciones y patologías; puede generalizar mal a equipos o cohortes fuera de esa distribución.
- Riesgo de sesgo por la composición del corpus de preentrenamiento (poblaciones, edades y patologías sobrerrepresentadas), no cuantificado en la información disponible.
- No es un modelo generativo: no produce texto ni informes clínicos, solo embeddings.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código del repositorio es MIT. Verificar el cumplimiento de atribución en productos derivados.
- No apto por sí solo para uso clínico diagnóstico; los resultados son de sonda lineal sobre codificador congelado y requieren validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L2
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada JEPA r = 9 cm: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE r = 9 cm: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/6ikegvah
