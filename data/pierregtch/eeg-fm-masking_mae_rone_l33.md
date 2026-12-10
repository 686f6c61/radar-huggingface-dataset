# PierreGtch/eeg-fm-masking_mae_rone_L33

## Resumen

eeg-fm-masking_mae_rone_L33 es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE), desarrollado por Pierre Guetschel en el marco del paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de un conjunto de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de entrenamiento (MAE y JEPA). Este modelo concreto corresponde a la celda con radio espacial de un solo canal y longitud temporal de 33 parches.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin necesidad de etiquetas, algo relevante porque los datasets de EEG suelen ser pequeños y costosos de anotar. Con solo 12,69 millones de parámetros en el codificador, está pensado para extracción de características congeladas y ajuste fino ligero (ridge probe) sobre tareas downstream del benchmark OpenEEGBench, como clasificación de estados cognitivos, detección de crisis epilépticas o estadificación del sueño.

Su interés actual es metodológico: al compartir receta con otros 57 modelos, permite aislar el efecto de la geometría de enmascaramiento sobre el rendimiento downstream. El propio autor recomienda, según los resultados del paper, la configuración r = 9 cm y L = 2 frente a esta variante, por lo que este checkpoint debe interpretarse como una pieza de un estudio comparativo más que como el modelo de referencia del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE); se publica solo el codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la señal se corta en parches de 1 s (200 muestras, solapamiento de 20 muestras) a 200 Hz |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión original) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors en la raíz y en epoch_01/ a epoch_09/) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: un tokenizador de parches (`feature_encoder.*`) convierte la señal EEG en tokens y un transformer (`model.*`) procesa únicamente los parches no enmascarados; un decodificador ligero, no incluido en el repositorio, reconstruye la señal cruda de los parches enmascarados durante el preentrenamiento. La geometría de enmascaramiento de esta variante usa un radio espacial de un solo canal y una longitud temporal de 33 parches, con un parámetro `pct_unmasked` de 0,45. El repositorio contiene únicamente el codificador, que es exactamente el conjunto de tensores cargado en la evaluación downstream del paper.

El entrenamiento se realizó sobre el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), lo que permite redistribuir los pesos. El régimen fue de 10 épocas en 2 × H100, con batch size de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos y valor final de 1e-06) y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10, la evaluada en el paper; las épocas 1 a 9 están disponibles en subcarpetas. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros, y aplica internamente un factor de escala de 1e+06 con normalización `median_std_clip` (clip en σ = 15) por ventana.

## Capacidades

- Extracción de características de señales EEG a 200 Hz con ventanas de 1 s y solapamiento de 20 muestras.
- Codificación contextual de múltiples canales con independencia del montaje, usando posiciones 3D de electrodos en metros.
- Representaciones útiles para clasificación y regresión downstream mediante sonda ridge sobre características aplanadas.
- Evaluación estandarizada en OpenEEGBench con 12 datasets y 5 semillas.
- Checkpoints intermedios (épocas 1 a 9) para estudiar la dinámica de entrenamiento.
- No soporta tool calling, function calling, agentes, generación de texto, visión ni audio.
- No dispone de capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Detección de crisis epilépticas: con un codificador congelado y una sonda ridge se alcanza un balanced accuracy de 0,852 ± 0,038 en chbmit, suficiente para prototipos de triaje sobre registros EEG continuos.
- Clasificación de tareas aritméticas cognitivas: 0,721 ± 0,012 de balanced accuracy en arithmetic_zyma2019, útil en investigación de carga cognitiva con interfaces cerebro-computador.
- Estadificación del sueño: 0,674 ± 0,004 en isruc-sleep con extracción de características congeladas, adecuado para pipelines de bajo coste computacional en estudios de sueño.
- Detección de estados de reposo y tareas motoras: 0,561 ± 0,004 en physionet y 0,416 ± 0,005 en bcic2a, aprovechable como línea base en decodificación motora.
- Investigación en depresión: 0,816 ± 0,022 en mdd_mumtaz2016, como extractor de características para estudios clínicos exploratorios.
- Detección de anomalías en EEG clínico: 0,793 ± 0,013 en tuab y 0,911 ± 0,022 en tuev, útil para precribado automático de registros anómalos.
- Estudio comparativo de geometrías de enmascaramiento: al compartir receta con 57 modelos del mismo proyecto, permite aislar el efecto de la geometría sobre el rendimiento downstream en un mismo pipeline.

## Benchmarks y rendimiento

Evaluación con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas (balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0.721 ± 0.012 | 5 |
| bcic2020-3 | balanced acc. | 0.270 ± 0.018 | 5 |
| bcic2a | balanced acc. | 0.416 ± 0.005 | 5 |
| chbmit | balanced acc. | 0.852 ± 0.038 | 5 |
| faced | balanced acc. | 0.288 ± 0.005 | 5 |
| isruc-sleep | balanced acc. | 0.674 ± 0.004 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0.816 ± 0.022 | 5 |
| physionet | balanced acc. | 0.561 ± 0.004 | 5 |
| seed-v | balanced acc. | 0.295 ± 0.001 | 5 |
| seed-vig | R² | -0.152 ± 0.006 | 5 |
| tuab | balanced acc. | 0.793 ± 0.013 | 5 |
| tuev | balanced acc. | 0.911 ± 0.022 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original para el codificador de 12,69 M de parámetros; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento downstream | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_rone_L33 (este) | 12,69 M | parches de 1 s a 200 Hz | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | Recomendado por el paper como mejor configuración; cifras no disponibles en esta ficha | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | Recomendado por el paper como mejor configuración en marco JEPA; cifras no disponibles en esta ficha | CC-BY-4.0 | Hugging Face |

No se dispone de datos de otros modelos EEG comparables en la información proporcionada.

## Limitaciones y advertencias

- Esta variante no es la recomendada por los autores: el paper aconseja r = 9 cm y L = 2, por lo que su uso como modelo de referencia del proyecto no está justificado por los resultados.
- El rendimiento es bajo en varios datasets: seed-v (0,295), faced (0,288) y bcic2020-3 (0,270) quedan cerca del azar en clasificación balanceada, y seed-vig presenta R² negativo (-0,152), lo que indica que las características no explican la varianza objetivo en esa tarea.
- El repositorio contiene solo el codificador; el decodificador MAE no se distribuye, de modo que no es posible reproducir el preentrenamiento completo con estos pesos.
- Requiere estrictamente señales a 200 Hz en voltios y posiciones de canal en metros; no se debe estandarizar la entrada antes de pasarla al wrapper.
- El modelo es agnóstico al montaje, pero exige posición 3D para cada canal; canales sin localización no pueden procesarse.
- No procesa texto ni lenguaje natural: no tiene capacidades multilingües ni de generación.
- Licencia CC-BY-4.0 para los pesos: permite uso comercial con atribución, pero conviene revisar los términos del corpus REVE subyacente y citar el paper.
- No se han publicado análisis de sesgos demográficos ni de robustez ante artefactos (movimiento, ruido muscular) en la información disponible.
- El número de descargas (11) y de likes (0) es muy bajo, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rone_L33
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/wl8bkq9x
