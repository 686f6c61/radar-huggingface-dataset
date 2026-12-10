# PierreGtch/eeg-fm-masking_mae_r6cm_L1

## Resumen

`eeg-fm-masking_mae_r6cm_L1` es un codificador (*encoder*) de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) por Pierre Guetschel (PierreGtch). Forma parte de un estudio sistemático sobre geometría de enmascaramiento en modelos fundacionales de EEG, recogido en el artículo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). El modelo pertenece a una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de entrenamiento.

Este checkpoint concreto emplea un radio espacial de 6 cm y una longitud temporal de 1 parche, con un 45 % de parches visibles (`pct_unmasked = 0.45`). El codificador tiene 12,69 millones de parámetros y procesa señales a 200 Hz segmentadas en parches de 1 segundo con solapamiento de 20 muestras. Es un modelo agnóstico al montaje: acepta cualquier número y disposición de canales siempre que cada uno tenga una posición 3D en metros.

Su relevancia radica en que permite evaluar de forma aislada el efecto de la geometría de enmascaramiento sobre la calidad de las representaciones EEG, algo poco explorado hasta ahora. El artículo recomienda, no obstante, la configuración r = 9 cm y L = 2, disponible en los checkpoints `eeg-fm-masking_mae_r9cm_L2` y `eeg-fm-masking_jepa_r9cm_L2`. Este modelo se distribuye únicamente como extractor de características congeladas, sin cabecera de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20); longitud máxima no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de autoencoder enmascarado: un tokenizador convierte la señal EEG en parches de 1 segundo (200 muestras a 200 Hz, con 20 muestras de solapamiento) que incorporan información de posición espacial de los canales en metros. El codificador transformer procesa únicamente los parches no enmascarados, y un decodificador ligero (no incluido en el repositorio) reconstruye la señal cruda de los parches ocultos. La máscara se define geométricamente: radio espacial de 6 cm alrededor de un electrodo y longitud temporal de 1 parche, dejando visible el 45 % de los parches.

El preentrenamiento utiliza el subconjunto de licencia abierta del corpus REVE (323 registros), elegido para permitir la redistribución de los pesos. El entrenamiento consta de 10 épocas en 2 GPU H100, con tamaño de lote de 600 por GPU, tasa de aprendizaje de 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de peso de 0,01. El repositorio incluye los checkpoints de fin de época 1 a 9 en subcarpetas, además del checkpoint final de la época 10 en la raíz.

## Capacidades

- Extracción de características de señales EEG en formato de vector contextual por ventana.
- Procesamiento agnóstico al montaje: admite cualquier número y conjunto de canales con posición 3D.
- Normalización interna de la señal (multiplicación por 1e+06 y escalado `median_std_clip` con recorte en σ = 15); no requiere estandarización previa.
- Aprendizaje autosupervisado que produce representaciones útiles para clasificación y regresión con una sonda ridge congelada.
- Soporte de evaluación y ajuste fino mediante OpenEEGBench (`PretrainedBackbone`).
- No incluye cabecera de clasificación, tool calling, generación de texto ni capacidades multimodales.
- No dispone de modo de razonamiento ni capacidades multilingües (no aplica).

## Casos de uso

- Clasificación de estados cognitivos y tareas mentales: con el codificador congelado y una sonda ridge se obtienen precisiones equilibradas de 0,685 en `arithmetic_zyma2019` y 0,464 en `bcic2a`, adecuadas para experimentos de decodificación rápida sin reentrenamiento.
- Detección de anomalías epilépticas: el modelo alcanza 0,771 de precisión equilibrada en `chbmit`, por lo que puede servir como extractor en pipelines de cribado de crisis.
- Clasificación de estados de sueño: con 0,658 de precisión equilibrada en `isruc-sleep`, es útil para segmentación automática de fases del sueño a partir de registros de EEG.
- Detección de anomalías en EEG clínico: 0,809 en `tuab` y 0,921 en `tuev` lo hacen apropiado como base para sistemas de apoyo al diagnóstico de encefalopatías y eventos paroxísticos.
- Investigación en biomarcadores de depresión: 0,815 de precisión equilibrada en `mdd_mumtaz2016` permite emplearlo como extractor en estudios de trastorno depresivo mayor.
- Estudio comparativo de geometrías de enmascaramiento: al compartir receta con otros 57 checkpoints, sirve para ablaciones controladas sobre el efecto del radio espacial y la longitud temporal de la máscara.
- Extracción de características en pipelines de OpenEEGBench: se integra como `PretrainedBackbone` para evaluar de forma estandarizada 12 conjuntos de datos con 5 semillas.
- Análisis de señales con montajes no estándar: al aceptar cualquier conjunto de canales con posición 3D, es aplicable a configuraciones de electrodos personalizadas o de alta densidad.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos × 5 semillas. Precisión equilibrada para clasificación y R² para `seed-vig`.

| Conjunto de datos | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | precisión equilibrada | 0,685 ± 0,018 | 5 |
| bcic2020-3 | precisión equilibrada | 0,273 ± 0,016 | 5 |
| bcic2a | precisión equilibrada | 0,464 ± 0,004 | 5 |
| chbmit | precisión equilibrada | 0,771 ± 0,089 | 5 |
| faced | precisión equilibrada | 0,320 ± 0,005 | 5 |
| isruc-sleep | precisión equilibrada | 0,658 ± 0,002 | 5 |
| mdd_mumtaz2016 | precisión equilibrada | 0,815 ± 0,016 | 5 |
| physionet | precisión equilibrada | 0,585 ± 0,004 | 5 |
| seed-v | precisión equilibrada | 0,286 ± 0,002 | 5 |
| seed-vig | R² | -0,098 ± 0,009 | 5 |
| tuab | precisión equilibrada | 0,809 ± 0,004 | 5 |
| tuev | precisión equilibrada | 0,921 ± 0,031 | 5 |

No se han publicado comparaciones numéricas directas con otros modelos en la información disponible, más allá de la recomendación del artículo de usar la configuración r = 9 cm, L = 2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (12,69 M de parámetros, ~51 MB en fp32); el repositorio completo ocupa 0,5 GB por los checkpoints intermedios.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento original usó 2 × H100, pero la inferencia cabe en GPUs de consumo.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con `safetensors` y el paquete `eeg-fm-masking`; integración con OpenEEGBench como `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eeg-fm-masking_mae_r6cm_L1` (este) | 12,69 M | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_mae_r9cm_L2` | no disponible | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_jepa_r9cm_L2` | no disponible | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |

Los dos checkpoints alternativos pertenecen a la misma familia de 58 modelos y emplean la geometría de enmascaramiento recomendada por el artículo (r = 9 cm, L = 2). No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuye el codificador; el decodificador MAE no está incluido, por lo que no puede usarse para reconstrucción de señal.
- Requiere señales a exactamente 200 Hz y en voltios; el wrapper aplica su propio escalado, por lo que estandarizar los datos previamente degrada los resultados.
- Necesita posiciones 3D de los canales en metros (MNE `info["chs"][i]["loc"][:3]`); sin ellas el modelo no puede procesar la entrada.
- El artículo recomienda la configuración r = 9 cm, L = 2; este checkpoint (r = 6 cm, L = 1) no es la variante óptima según los autores.
- Rendimiento bajo en algunos conjuntos: 0,273 en `bcic2020-3`, 0,286 en `seed-v` y R² negativo (-0,098) en `seed-vig`, lo que indica representaciones poco útiles para esas tareas.
- Elevada varianza en `chbmit` (± 0,089) y `tuev` (± 0,031), a tener en cuenta en producción.
- Entrenado sobre un subconjunto de 323 registros del corpus REVE; puede generalizar mal a montajes, poblaciones o equipos no representados.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código está bajo MIT.
- No es un modelo generativo ni conversacional; no admite tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación no aplica; el riesgo principal es la extrapolación incorrecta a dominios EEG distintos de los de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r6cm_L1
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/du0xq3k8
