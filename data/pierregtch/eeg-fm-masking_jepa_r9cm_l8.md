# PierreGtch/eeg-fm-masking_jepa_r9cm_L8

## Resumen

eeg-fm-masking_jepa_r9cm_L8 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (usuario PierreGtch) bajo una arquitectura JEPA (joint-embedding predictive architecture). Forma parte de un conjunto de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este checkpoint concreto corresponde a un radio espacial de 9 cm y una longitud temporal de 8 parches.

El modelo resuelve el problema de obtener representaciones genéricas de señales EEG sin etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de patologías, sueño, carga cognitiva, etc.). Con 12,69 millones de parámetros y un tamaño de repositorio de 0,5 GB, es un modelo deliberadamente compacto orientado a feature extraction más que a generación.

Su relevancia actual radica en que acompaña al paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487), que estudia sistemáticamente el efecto de la geometría de enmascaramiento sobre el rendimiento downstream. El propio paper recomienda la configuración r = 9 cm, L = 2, por lo que este checkpoint (L = 8) es una variante de ablation más que la configuración óptima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y marco JEPA (predictor + profesor EMA) |
| Parámetros totales | 12.692.096 (solo encoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (parches de 1 s a 200 Hz, solapamiento de 20 muestras) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (señal EEG, no texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (encoder únicamente) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer que procesa señales EEG divididas en parches de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras). Un tokenizador de parches (`feature_encoder.*`) proyecta cada parche junto con la posición 3D del canal (en metros) a un espacio latente, y el transformer (`model.*`) genera representaciones contextuales. El marco de entrenamiento es JEPA: un predictor mapea el contexto del encoder a los embeddings que produce un profesor EMA para los parches enmascarados, sin regularizador de varianza/covarianza. El repositorio publica únicamente el encoder del estudiante; el predictor y el profesor EMA no se incluyen.

El preentrenamiento usó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), con un esquema de 10 épocas sobre 2 GPU H100, batch size de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. Se publican los checkpoints intermedios de las épocas 1 a 9 en subcarpetas `epoch_01/` a `epoch_09/`; el checkpoint evaluado en el paper es el de fin de época 10, que es el `model.safetensors` de la raíz. El parámetro del enmascarador `pct_unmasked` es 0,45.

## Capacidades

- Extracción de características de señales EEG con cualquier montaje de electrodos, siempre que cada canal tenga una posición 3D en metros.
- Independencia del número y del conjunto de canales (modelo montage-agnostic).
- Entrada a 200 Hz con escalado interno `median_std_clip` (clip en σ = 15) y factor de conversión de unidades de 1e+06; no requiere estandarización previa por parte del usuario.
- Representaciones contextuales aptas para sondas lineales (ridge regression/classification) sobre características aplanadas.
- No incluye cabecera de clasificación ni capacidades generativas, de tool calling, de agentes ni multimodales.
- No soporta texto ni diálogo; los idiomas no aplican.

## Casos de uso

- Clasificación de patologías EEG con sonda ridge: usar el encoder congelado y entrenar una regresión/classificación ridge sobre las características contextuales aplanadas, como en la evaluación de OpenEEGBench; es adecuado por su tamaño reducido y su entrenamiento autosupervisado sobre corpus abiertos.
- Detección de crisis epilépticas: el modelo alcanza 0,897 de balanced accuracy en chbmit con sonda congelada, lo que permite construir un detector sin reentrenar el encoder.
- Monitorización del sueño: con 0,688 de balanced accuracy en isruc-sleep, sirve como extractor para estadificación de fases del sueño en pipelines clínicos o de investigación.
- Detección de anomalías en EEG de superficie (tuab): 0,812 de balanced accuracy permite integrarlo en herramientas de triaje de registros anómalos.
- Clasificación de eventos en tuev (0,918 de balanced accuracy): útil para tareas de etiquetado de eventos EEG en investigación.
- Clasificación de estados cognitivos y tareas aritméticas: 0,728 en arithmetic_zyma2019 y 0,857 en mdd_mumtaz2016 lo hacen apto para estudios de carga cognitiva y de depresión.
- Investigación en geometrías de enmascaramiento: al ser uno de 58 encoders con receta idéntica, permite comparar el efecto de r = 9 cm y L = 8 frente a otras configuraciones en un mismo pipeline.

## Benchmarks y rendimiento

Resultados con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas (balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,728 ± 0,006 | 5 |
| bcic2020-3 | balanced acc. | 0,264 ± 0,008 | 5 |
| bcic2a | balanced acc. | 0,365 ± 0,023 | 5 |
| chbmit | balanced acc. | 0,897 ± 0,089 | 5 |
| faced | balanced acc. | 0,258 ± 0,009 | 5 |
| isruc-sleep | balanced acc. | 0,688 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,857 ± 0,009 | 5 |
| physionet | balanced acc. | 0,456 ± 0,009 | 5 |
| seed-v | balanced acc. | 0,305 ± 0,004 | 5 |
| seed-vig | R² | -0,290 ± 0,011 | 5 |
| tuab | balanced acc. | 0,812 ± 0,005 | 5 |
| tuev | balanced acc. | 0,918 ± 0,021 | 5 |

No se han publicado en la información disponible comparaciones numéricas con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 12,69 millones de parámetros el encoder en fp32 ocupa aproximadamente 50 MB de pesos, más activaciones según la longitud de la señal.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; H100 fue la usada para el entrenamiento (2 unidades), pero la inferencia no requiere ese nivel.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el código oficial se instala con `pip install git+https://github.com/PierreGtch/eeg-fm-masking`; la integración con OpenEEGBench se hace mediante `PretrainedBackbone`. No se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r9cm_L8 (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face (recomendado en el paper) |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face (recomendado en el paper) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una variante de ablation: el paper recomienda r = 9 cm y L = 2, no L = 8, por lo que este checkpoint no es la configuración óptima según los autores.
- Los resultados en varios conjuntos son bajos o cercanos al azar (bcic2020-3 con 0,264, faced con 0,258, seed-v con 0,305) y el R² de seed-vig es negativo (-0,290), lo que indica un ajuste peor que la media en esa tarea.
- El repositorio contiene solo el encoder; no incluye predictor JEPA ni profesor EMA, de modo que no puede reproducirse el preentrenamiento completo a partir de estos pesos.
- Requiere datos de entrada muy específicos: 200 Hz, unidades en voltios, posiciones de canal en metros y sin estandarización previa; un preprocesado incorrecto degrada las representaciones.
- No es un modelo generativo ni conversacional: no admite tool calling, agentes ni texto.
- Riesgo de alucinación no aplica en el sentido habitual, pero las predicciones downstream pueden ser poco fiables en tareas con puntuaciones cercanas al azar.
- Licencia CC-BY-4.0 para los pesos: permite uso comercial con atribución; el código es MIT.
- El modelo se entrenó sobre el subconjunto de licencia abierta de REVE (323 grabaciones), lo que limita la diversidad de datos respecto a corpus clínicos más amplios.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L8
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/l0un9a30
- Variante recomendada JEPA L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
