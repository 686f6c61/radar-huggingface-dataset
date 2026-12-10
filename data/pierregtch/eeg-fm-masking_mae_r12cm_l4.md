# PierreGtch/eeg-fm-masking_mae_r12cm_L4

## Resumen

eeg-fm-masking_mae_r12cm_L4 es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE), desarrollado por Pierre Guetschel en el marco del trabajo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales y 2 marcos de entrenamiento (MAE y JEPA). Este modelo concreto emplea un radio espacial de 12 cm y una longitud temporal de 4 parches, con un 45 % de parches sin enmascarar.

El modelo resuelve el problema de obtener representaciones genéricas de señales EEG que puedan transferirse a múltiples tareas downstream (clasificación de patologías, sueño, carga cognitiva, etc.) sin reentrenamiento específico. Es un transformer de 12,69 millones de parámetros que procesa ventanas de 1 segundo a 200 Hz con parches de 200 muestras y solapamiento de 20 muestras, y es agnóstico al montaje: acepta cualquier número y disposición de electrodos siempre que cada canal tenga una posición 3D en metros.

Su relevancia radica en que permite aislar empíricamente el efecto de la geometría de enmascaramiento en el preentrenamiento EEG, un aspecto poco estudiado hasta ahora. Los pesos se distribuyen con licencia CC-BY-4.0 y el código con MIT, lo que facilita su uso comercial y su integración en pipelines de investigación con OpenEEGBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE); el repo contiene solo el codificador |
| Parametros totales | 12.692.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 1 s a 200 Hz (200 muestras por parche, solapamiento de 20 muestras); número de parches configurable vía `n_times` |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); MIT (código) |
| Formato de pesos | safetensors (`model.safetensors` más subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de autoencoder enmascarado: un tokenizador de parches (`feature_encoder.*`) convierte la señal EEG en tokens y un transformer (`model.*`) procesa únicamente los parches visibles; un decodificador ligero, no incluido en el repo, reconstruye la señal cruda de los parches enmascarados durante el preentrenamiento. La geometría de enmascaramiento de este checkpoint es radio espacial de 12 cm, longitud temporal de 4 parches y `pct_unmasked = 0.45`. El codificador es agnóstico al montaje: incorpora las posiciones 3D de los canales (en metros, vía MNE) como información espacial, de modo que funciona con cualquier conjunto de electrodos.

El preentrenamiento utilizó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), con 10 épocas sobre 2 GPU H100, tamaño de lote de 600 por GPU, tasa de aprendizaje de 0,00024 con calentamiento de 3080 pasos y decaimiento final hasta 1e-06, y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10 (el evaluado en el paper); las épocas 1 a 9 están disponibles como subcarpetas. El wrapper aplica escalado por ventana `median_std_clip` con recorte en σ = 15 y multiplica la señal por 1e+06, por lo que los datos deben entregarse en voltios sin estandarizar previamente.

## Capacidades

- Extracción de características (feature extraction) de señales EEG en formato de embeddings contextuales por ventana.
- Codificación agnóstica al montaje: cualquier número y disposición de canales con posición 3D.
- Procesamiento de ventanas de 1 segundo a 200 Hz con solapamiento de 20 muestras.
- Transferencia a tareas downstream mediante sonda ridge sobre características congeladas (clasificación y regresión).
- Compatibilidad con OpenEEGBench para evaluación y fine-tuning estandarizados.
- Checkpoints intermedios (épocas 1 a 9) para estudiar la dinámica de entrenamiento.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales; es exclusivamente un codificador de señales fisiológicas.

## Casos de uso

- Detección de anomalías epilépticas: el modelo alcanza 0,868 de balanced accuracy en chbmit con el codificador congelado y una sonda ridge, por lo que puede integrarse como extractor de características en sistemas de triaje de EEG clínico.
- Clasificación de estados de sueño: con 0,676 en isruc-sleep, sirve como base para pipelines de estadificación automática del sueño a partir de registros nocturnos.
- Detección de trastorno depresivo mayor: 0,830 en mdd_mumtaz2016 lo hace adecuado como extractor en estudios de biomarcadores EEG de depresión.
- Monitorización de carga cognitiva: 0,684 en arithmetic_zyma2019 permite construir clasificadores de esfuerzo mental en interfaces cerebro-computador.
- Detección de eventos en EEG de superficie: 0,930 en tuev lo posiciona como codificador para tareas de reconocimiento de eventos en registros clínicos.
- Investigación comparativa de geometrías de enmascaramiento: al compartir receta con otros 57 checkpoints, permite experimentos controlados sobre el efecto del radio espacial y la longitud temporal en la calidad de las representaciones.
- Preentrenamiento base para fine-tuning en dominios con pocos datos: el codificador congelado más una sonda lineal ofrece una línea base sólida cuando no hay suficientes etiquetas para entrenar desde cero.

## Benchmarks y rendimiento

Resultados del paper con codificador congelado, sonda ridge sobre características aplanadas, 12 conjuntos de datos y 5 semillas (balanced accuracy para clasificación, R² para seed-vig):

| Conjunto de datos | Métrica | Puntuación (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,684 ± 0,015 |
| bcic2020-3 | balanced acc. | 0,260 ± 0,011 |
| bcic2a | balanced acc. | 0,468 ± 0,021 |
| chbmit | balanced acc. | 0,868 ± 0,048 |
| faced | balanced acc. | 0,323 ± 0,003 |
| isruc-sleep | balanced acc. | 0,676 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,830 ± 0,040 |
| physionet | balanced acc. | 0,571 ± 0,008 |
| seed-v | balanced acc. | 0,284 ± 0,003 |
| seed-vig | R² | -0,182 ± 0,003 |
| tuab | balanced acc. | 0,807 ± 0,004 |
| tuev | balanced acc. | 0,930 ± 0,032 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta tabla; el paper recomienda la configuración r = 9 cm y L = 2 por encima de esta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 12,69 M de parámetros, más el overhead de activaciones según la longitud de la ventana y el número de canales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; las H100 se usaron solo para el preentrenamiento (2 × H100, lote de 600 por GPU).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y el wrapper `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench vía `PretrainedBackbone`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r12cm_L4 (este) | 12,69 M | ventana de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | ventana de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | ventana de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |

Los tres comparten arquitectura, tamaño y corpus de preentrenamiento; solo difieren en la geometría de enmascaramiento y, en el caso JEPA, en el marco de aprendizaje autosupervisado. El paper recomienda las variantes r = 9 cm y L = 2 frente a la configuración de este checkpoint. No se dispone de comparativas con modelos EEG externos a esta familia en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint concreto no es la configuración recomendada por los autores; r = 9 cm y L = 2 obtienen mejores resultados en el paper.
- El repo contiene únicamente el codificador; el decodificador MAE no se distribuye, por lo que no es posible reproducir la tarea de reconstrucción sin el código de entrenamiento.
- Resultados débiles en varias tareas: 0,260 en bcic2020-3, 0,284 en seed-v y 0,323 en faced, cercanos a niveles de azar en algunos casos; R² negativo en seed-vig indica que la sonda no supera a la media.
- Requiere que todos los canales tengan posición 3D en metros; canales sin localización no pueden usarse.
- Exige muestreo exacto a 200 Hz y datos en voltios sin estandarizar; un preprocesado incorrecto degrada las representaciones.
- Riesgo de sesgo por el corpus de preentrenamiento (323 grabaciones del subconjunto abierto de REVE), con posible infrarepresentación de poblaciones y montajes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT.
- Sin datos publicados sobre cuantización, latencia ni throughput en producción.
- No es un modelo generativo ni conversacional; no debe emplearse para tareas de texto, agentes o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r12cm_L4
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/4stxb7s2
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
