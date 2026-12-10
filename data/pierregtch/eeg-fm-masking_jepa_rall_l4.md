# PierreGtch/eeg-fm-masking_jepa_rall_L4

## Resumen

`eeg-fm-masking_jepa_rall_L4` es un codificador de electroencefalografía (EEG) preentrenado de forma auto-supervisada, desarrollado por Pierre Guetschel (PierreGtch) en el marco del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia controlada de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje. Este checkpoint concreto corresponde al marco JEPA con radio espacial "todos los canales" y longitud temporal de 4 parches.

El modelo resuelve la extracción de representaciones latentes a partir de señales EEG en crudo, con independencia del montaje de electrodos, para su uso como backbone congelado en tareas downstream (clasificación de patologías, sueño, carga cognitiva, etc.). Con 12,69 millones de parámetros, está pensado para ser ligero y reutilizable en pipelines de investigación clínica y neurotecnología.

Su relevancia actual es metodológica: el paper no propone un único modelo, sino un barrido sistemático que aísla el efecto de la geometría de masking sobre el rendimiento downstream. Este checkpoint es un punto de comparación más dentro de ese estudio, no el recomendado por los autores (que señalan r = 9 cm, L = 2 como mejor configuración).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser + encoder); preentrenamiento JEPA con predictor y profesor EMA (no incluidos en el repo) |
| Parametros totales | 12.692.096 (12,69 M, solo encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor nominal; entrada segmentada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras; `n_times` configurable |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión original) |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors`, encoder únicamente) |

## Arquitectura y entrenamiento

El encoder tokeniza la señal EEG en parches de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras) y los procesa con un transformer. El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto del encoder a los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. En este checkpoint el enmascaramiento es espacialmente total (todos los canales) y temporalmente de 4 parches, con `pct_unmasked = 0.45`. El repo publica únicamente el encoder estudiante, que es exactamente el conjunto de tensores evaluado en el paper; el predictor JEPA y el profesor EMA no se distribuyen.

Los datos de preentrenamiento son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El entrenamiento consta de 10 épocas en 2 GPU H100, batch de 600 por GPU, learning rate de 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. Se publican además los checkpoints de final de época 1 a 9 en subcarpetas `epoch_01/` a `epoch_09/`. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

## Capacidades

- Extracción de características (feature extraction) de señales EEG en crudo, con salida de embeddings contextuales por parche.
- Independencia de montaje: funciona con cualquier número y disposición de electrodos, siempre que se proporcionen coordenadas 3D.
- Entrada a 200 Hz con escalado interno (factor 1e+06 y `median_std_clip` con σ = 15); no requiere estandarización previa.
- Uso como backbone congelado con sondas lineales (ridge) para clasificación y regresión downstream.
- Evaluación y fine-tuning integrados con OpenEEGBench mediante `PretrainedBackbone`.
- Checkpoints intermedios por época para estudiar la dinámica de entrenamiento.
- No soporta texto, visión, audio, tool calling ni razonamiento multi-paso: es un modelo unimodal de señales biomédicas.

## Casos de uso

- Detección de crisis epilépticas: con el encoder congelado y una sonda ridge se obtuvo 0,900 de balanced accuracy en chbmit; sirve como extractor en sistemas de monitorización continua con cualquier montaje de electrodos.
- Clasificación de estados de sueño: 0,592 de balanced accuracy en isruc-sleep; adecuado para pipelines de polisomnografía que necesiten un backbone ligero y agnóstico al montaje.
- Detección de anomalías en EEG clínico (tuab): 0,734 de balanced accuracy, útil como primera etapa de triaje en revisiones neurológicas.
- Clasificación de eventos en tuev: 0,876 de balanced accuracy, aplicable a la anotación automática de registros EEG de eventos paroxísticos.
- Investigación en depresión (mdd_mumtaz2016): 0,711 de balanced accuracy como extractor de características para estudios de biomarcadores.
- Estudios de carga cognitiva (arithmetic_zyma2019): 0,662 de balanced accuracy, útil en experimentos de neuroergonomía.
- Reproducibilidad metodológica: los 58 checkpoints de la familia permiten aislar el efecto de la geometría de masking en comparaciones controladas, un caso de uso central para grupos de investigación en EEG foundation models.

## Benchmarks y rendimiento

Resultados del paper con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets y 5 semillas (balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,662 ± 0,004 |
| bcic2020-3 | balanced acc. | 0,264 ± 0,009 |
| bcic2a | balanced acc. | 0,311 ± 0,013 |
| chbmit | balanced acc. | 0,900 ± 0,020 |
| faced | balanced acc. | 0,200 ± 0,005 |
| isruc-sleep | balanced acc. | 0,592 ± 0,004 |
| mdd_mumtaz2016 | balanced acc. | 0,711 ± 0,003 |
| physionet | balanced acc. | 0,413 ± 0,006 |
| seed-v | balanced acc. | 0,287 ± 0,001 |
| seed-vig | R² | −0,816 ± 0,025 |
| tuab | balanced acc. | 0,734 ± 0,002 |
| tuev | balanced acc. | 0,876 ± 0,030 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de la familia ni frente a alternativas externas; el paper remite a la comparación global entre los 58 encoders.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros el encoder ocupa aproximadamente 50 MB en fp32 y unos 25 MB en fp16. El repo completo pesa 0,5 GB por incluir los 9 checkpoints intermedios.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original usó 2 × H100, pero la inferencia y el ajuste de sondas lineales caben en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente con varios GB de VRAM; incluso es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench vía `PretrainedBackbone`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rall_L4 (este) | 12,69 M | parches de 1 s, `n_times` configurable | JEPA, r = all, L = 4 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s | JEPA, r = 9 cm, L = 2 (recomendado por los autores) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s | MAE, r = 9 cm, L = 2 (recomendado por los autores) | CC-BY-4.0 | Hugging Face |

La comparación relevante es interna a la familia de 58 encoders, ya que comparten arquitectura, datos y presupuesto de entrenamiento y solo difieren en la geometría de masking y el marco (JEPA frente a MAE). No se dispone de datos de benchmarks de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- No es el checkpoint recomendado por los autores: el paper señala r = 9 cm y L = 2 como mejor configuración; este modelo es una variante de ablación.
- El repo solo contiene el encoder; el predictor JEPA y el profesor EMA no se distribuyen, por lo que no es posible reanudar el preentrenamiento tal cual.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios y posiciones de canal en metros; incumplirlos degrada las representaciones sin aviso.
- Rendimiento muy desigual entre tareas: balanced accuracy de 0,200 en faced y 0,264 en bcic2020-3, y R² negativo de −0,816 en seed-vig, lo que indica que el encoder congelado no captura bien esas tareas.
- Riesgo de sesgo por los datos: el corpus REVE es una selección de licencia abierta de 323 grabaciones, con posible infrarrepresentación de poblaciones, montajes y equipos.
- No validado para uso clínico: los resultados son de investigación con sondas lineales y no sustituyen a un sistema diagnóstico regulado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar el paper y el modelo; el código asociado es MIT.
- Modelo unimodal de EEG: no procesa texto, imagen ni audio, y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rall_L4
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/08rlsatl
