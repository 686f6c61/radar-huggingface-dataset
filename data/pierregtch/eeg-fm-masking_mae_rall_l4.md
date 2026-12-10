# PierreGtch/eeg-fm-masking_mae_rall_L4

## Resumen

eeg-fm-masking_mae_rall_L4 es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) y publicado por Pierre Guetschel en el Hub de Hugging Face. Forma parte de un estudio sistemático —*What masking geometry works best for EEG foundation models?* (arXiv:2609.33487)— en el que se entrenaron 58 codificadores con una receta idéntica variando únicamente la geometría de enmascaramiento: 5 radios espaciales × 6 longitudes temporales × 2 marcos de aprendizaje autosupervisado. Este checkpoint concreto corresponde a la celda de radio espacial «all» (todas las canales) y longitud temporal L = 4 parches.

El modelo no genera texto ni imágenes: es un extractor de características para señales EEG. Su función es convertir ventanas multicanal de EEG en representaciones latentes útiles para tareas downstream (clasificación de patologías, sueño, estados cognitivos, etc.) mediante una sonda ligera o fine-tuning. Es relevante porque ofrece un codificador compacto (12,69 millones de parámetros) entrenado sobre el subconjunto de licencia abierta del corpus REVE y evaluado de forma estandarizada sobre 12 conjuntos de datos del benchmark OpenEEGBench.

La arquitectura es un transformer con tokenizador de parches, agnóstico al montaje (acepta cualquier número y disposición de electrodos siempre que tengan posición 3D), con entrada a 200 Hz en voltios y ventanas de 1 segundo. Su licencia CC-BY-4.0 permite redistribución y uso comercial con atribución, algo poco habitual en modelos de EEG.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (encoder MAE); decoder no incluido en el repo |
| Parámetros totales | 12.692.096 (12,69 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada de 1 s a 200 Hz (200 muestras) por parche, con solapamiento de 20 muestras; número de parches configurable vía `n_times` |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de señales EEG, no lingüístico) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: el encoder procesa únicamente los parches no enmascarados y un decoder ligero reconstruye la señal cruda de los parches ocultos durante el preentrenamiento. En este checkpoint la máscara cubre todas las canales (radio espacial «all») y 4 parches en el tiempo, con un parámetro `pct_unmasked` de 0,45. El repositorio publica solo el encoder (tokenizador `feature_encoder.*` y transformer `model.*`), que es exactamente lo evaluado en el paper; el decoder no se distribuye.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), lo que permite redistribuir los pesos. El schedule comprende 10 épocas sobre 2 × H100, batch size de 600 por GPU, learning rate de 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. Se incluyen checkpoints intermedios de las épocas 1 a 9. La entrada exige 200 Hz, unidades en voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15) y posiciones de canal en metros; el modelo es agnóstico al montaje.

## Capacidades

- Extracción de características de EEG multicanal con ventanas de 1 s a 200 Hz.
- Representaciones contextuales invariantes al montaje: acepta cualquier número y conjunto de electrodos con posición 3D.
- Evaluación con encoder congelado más sonda ridge (regresión y clasificación) sobre características aplanadas.
- Soporte de fine-tuning mediante el wrapper `ContextualEncoderBenchmarkWrapper` y la integración con OpenEEGBench (`PretrainedBackbone`).
- Checkpoints intermedios (épocas 1 a 9) para estudiar la dinámica de entrenamiento o elegir un punto de operación alternativo.
- No soporta tool calling, agentes, generación de texto, visión ni audio; no es un modelo lingüístico.
- Capacidades multilingües: no aplica.

## Casos de uso

- Detección de crisis epilépticas: el rendimiento en `chbmit` (0,887 de balanced accuracy con sonda ridge congelada) lo hace adecuado como extractor para sistemas de alerta temprana en monitorización continua, sin necesidad de reentrenar el encoder.
- Clasificación de etapas de sueño: con 0,644 en `isruc-sleep`, puede integrarse en pipelines de polisomnografía para segmentar automáticamente el sueño a partir de ventanas de 1 s.
- Detección de anomalías en EEG clínico: el 0,899 en `tuev` y el 0,771 en `tuab` permiten usar el encoder como primera etapa de cribado de eventos anómalos en registros largos.
- Investigación en interfaces cerebro-computador: sirve como backbone congelado para experimentos de decodificación motora o cognitiva, con la ventaja de ser agnóstico al montaje y funcionar con pocos datos etiquetados.
- Análisis de estados cognitivos y carga mental: el 0,619 en `arithmetic_zyma2019` lo hace útil para estudios de carga de trabajo en entornos controlados.
- Detección de depresión a partir de EEG: el 0,833 en `mdd_mumtaz2016` lo posiciona como extractor para estudios clínicos de cribado, siempre con validación adicional.
- Reproducibilidad metodológica: al formar parte de una familia de 58 modelos con receta idéntica, permite comparar geometrías de enmascaramiento en experimentos propios sin reentrenar desde cero.

## Benchmarks y rendimiento

Resultados del paper con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos × 5 semillas. Balanced accuracy para clasificación, R² para `seed-vig`.

| Dataset | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,619 ± 0,017 | 5 |
| bcic2020-3 | balanced acc. | 0,281 ± 0,010 | 5 |
| bcic2a | balanced acc. | 0,407 ± 0,003 | 5 |
| chbmit | balanced acc. | 0,887 ± 0,037 | 5 |
| faced | balanced acc. | 0,299 ± 0,005 | 5 |
| isruc-sleep | balanced acc. | 0,644 ± 0,005 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,833 ± 0,007 | 5 |
| physionet | balanced acc. | 0,534 ± 0,006 | 5 |
| seed-v | balanced acc. | 0,273 ± 0,001 | 5 |
| seed-vig | R² | -0,366 ± 0,005 | 5 |
| tuab | balanced acc. | 0,771 ± 0,003 | 5 |
| tuev | balanced acc. | 0,899 ± 0,045 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el encoder de 12,69 M de parámetros; en la práctica el cuello de botella es el tamaño de lote y la longitud de la ventana, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento original usó 2 × H100 con batch de 600 por GPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia de lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el wrapper del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_rall_L4 (este) | 12,69 M | ventanas de 1 s a 200 Hz, agnóstico al montaje | OpenEEGBench, 12 datasets | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | ventanas de 1 s a 200 Hz, agnóstico al montaje | OpenEEGBench (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | ventanas de 1 s a 200 Hz, agnóstico al montaje | OpenEEGBench (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| Otros modelos EEG de la familia (58 en total) | variable | misma receta, distinta geometría de máscara | OpenEEGBench | CC-BY-4.0 | Hugging Face |

La comparación con modelos EEG de terceros (por ejemplo, backbones preentrenados sobre TUEG) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un extractor de características, no un clasificador final: requiere una sonda o fine-tuning para cada tarea.
- El rendimiento es muy desigual entre datasets: 0,899 en `tuev` frente a 0,273 en `seed-v` y un R² negativo de -0,366 en `seed-vig`, lo que indica que la representación no captura bien la vigilancia en ese corpus.
- El paper recomienda la geometría r = 9 cm, L = 2; este checkpoint (r = all, L = 4) no es la configuración óptima según los autores.
- Entrenado sobre el subconjunto abierto de REVE (323 grabaciones), por lo que la cobertura de montajes, patologías y poblaciones es limitada.
- Entrada restringida a 200 Hz y unidades en voltios; no estandarizar los datos antes de pasarlos al wrapper.
- No se documentan sesgos demográficos ni de adquisición; al ser un modelo de señales, los sesgos provienen de la composición del corpus de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones downstream pueden ser erróneas y no deben usarse como diagnóstico clínico sin validación.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT.
- No se publican datos de latencia ni de throughput, lo que dificulta estimar costes de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rall_L4
- Paper: https://arxiv.org/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/ds29fgcl
