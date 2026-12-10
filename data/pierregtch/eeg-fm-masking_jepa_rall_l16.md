# PierreGtch/eeg-fm-masking_jepa_rall_L16

## Resumen

`eeg-fm-masking_jepa_rall_L16` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (usuario `PierreGtch`) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado.

El modelo emplea una arquitectura JEPA (joint-embedding predictive architecture): un predictor transforma las representaciones del contexto en los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. El codificador tiene 12,69 millones de parámetros y procesa señales a 200 Hz cortadas en parches de 1 segundo (200 muestras con solapamiento de 20 muestras), siendo agnóstico al montaje siempre que cada canal tenga una posición 3D en metros.

Su relevancia radica en que acompaña a un artículo que analiza empíricamente qué geometría de enmascaramiento funciona mejor para EEG, y en que sus pesos se liberan bajo CC-BY-4.0 al haberse entrenado solo con el subconjunto de licencia abierta del corpus REVE (323 registros). No obstante, la propia model card recomienda para uso práctico las variantes `r = 9 cm, L = 2`, no este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y marco JEPA (predictor + profesor EMA); el repo solo incluye el codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s a 200 Hz; longitud temporal de máscara L = 16 parches; contexto máximo no especificado |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/` … `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador es un transformer que opera sobre parches temporales de la señal EEG. Un tokenizador (`feature_encoder.*`) convierte cada parche de 200 muestras en un embedding y el transformer (`model.*`) produce representaciones contextuales. En el preentrenamiento JEPA, un predictor mapea los embeddings del contexto visible a los embeddings que un profesor EMA calcula para los parches enmascarados; a diferencia de otros enfoques autosupervisados, no se emplea regularizador de varianza/covarianza. La geometría de máscara de este checkpoint concreto es radio espacial `r = all` (todos los canales) y longitud temporal `L = 16` parches, con `pct_unmasked = 0.45`.

El entrenamiento usó el subconjunto de licencia abierta del corpus REVE (323 grabaciones) durante 10 épocas en 2 GPU H100, con batch de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 se distribuyen en subcarpetas. El repo contiene únicamente el codificador estudiantil (tokenizador + transformer), no el predictor JEPA ni el profesor EMA.

## Capacidades

- Extracción de características (feature extraction) de señales EEG: produce embeddings contextuales por ventana listos para sondas lineales o fine-tuning.
- Agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`).
- Procesamiento a 200 Hz con parches de 1 segundo y solapamiento de 20 muestras.
- Escalado interno de entrada: multiplica por 1e+06 (asumiendo voltios) y aplica `median_std_clip` por ventana con recorte en σ = 15; no requiere estandarización previa.
- Aprendizaje autosupervisado sin etiquetas: útil como inicialización para tareas downstream con pocos datos etiquetados.
- No soporta tool calling, agentes, generación de texto, visión ni audio; no es un modelo de lenguaje.

## Casos de uso

- Clasificación de estados cognitivos o tareas mentales: con el codificador congelado y una regresión ridge sobre las características contextuales se obtienen resultados directos en datasets como arithmetic_zyma2019 (0,696 de balanced accuracy), tal como reporta la model card.
- Detección de anomalías epileptiformes: el modelo alcanza 0,889 de balanced accuracy en chbmit con sonda ridge, lo que lo hace adecuado para prefiltrar segmentos sospechosos en pipelines de revisión de EEG clínico.
- Monitorización de sueño: con 0,594 de balanced accuracy en isruc-sleep, puede usarse como extractor de características para un clasificador de fases del sueño entrenado con pocas etiquetas.
- Detección de depresión a partir de EEG: 0,771 de balanced accuracy en mdd_mumtaz2016 con sonda lineal, útil en estudios de biomarcadores con cohorts pequeñas.
- Investigación en modelos fundacionales de EEG: al ser uno de 58 checkpoints con receta idéntica y variaciones controladas de máscara, sirve para ablaciones reproducibles sobre geometría de enmascaramiento.
- Prototipado rápido con recursos limitados: sus 12,69 M de parámetros permiten inferencia en GPU de consumo e incluso CPU para lotes pequeños, facilitando experimentos académicos sin clúster.
- Evaluación comparativa en OpenEEGBench: se integra mediante `PretrainedBackbone` para reproducir los resultados publicados en 12 datasets con 5 semillas.

## Benchmarks y rendimiento

Resultados de la model card con codificador congelado y sonda ridge (12 datasets, 5 semillas; balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Métrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,696 ± 0,011 |
| bcic2020-3 | balanced acc. | 0,287 ± 0,005 |
| bcic2a | balanced acc. | 0,295 ± 0,010 |
| chbmit | balanced acc. | 0,889 ± 0,012 |
| faced | balanced acc. | 0,163 ± 0,004 |
| isruc-sleep | balanced acc. | 0,594 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,771 ± 0,002 |
| physionet | balanced acc. | 0,338 ± 0,014 |
| seed-v | balanced acc. | 0,283 ± 0,000 |
| seed-vig | R² | -0,764 ± 0,007 |
| tuab | balanced acc. | 0,745 ± 0,017 |
| tuev | balanced acc. | 0,925 ± 0,007 |

No se han publicado en la información disponible comparaciones numéricas directas con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los 12,69 M de parámetros en precisión completa (unos 51 MB de pesos), más el coste de activaciones según la longitud de la ventana y el número de canales.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se hizo en 2 × H100, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y probablemente en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con el paquete `eeg-fm-masking` (`ContextualEncoderBenchmarkWrapper`) y `open_eeg_bench` para evaluación; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rall_L16 | 12,69 M | parches de 1 s a 200 Hz, máscara r=all, L=16 | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz, máscara r=9 cm, L=2 | JEPA | CC-BY-4.0 | Hugging Face (recomendado por el autor) |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz, máscara r=9 cm, L=2 | MAE | CC-BY-4.0 | Hugging Face (recomendado por el autor) |

No se dispone en la información proporcionada de comparaciones numéricas de rendimiento entre estos checkpoints ni con modelos fundacionales de EEG de otros autores.

## Limitaciones y advertencias

- Este checkpoint concreto no es el recomendado por los autores: la model card indica que la mejor geometría es r = 9 cm, L = 2, por lo que su uso en producción debería considerar las variantes correspondientes.
- El repo solo contiene el codificador; el predictor JEPA y el profesor EMA no se distribuyen, lo que impide reanudar el preentrenamiento tal cual.
- Resultados downstream débiles en varios datasets con sonda lineal: bcic2020-3 (0,287), bcic2a (0,295), seed-v (0,283) y faced (0,163) están cerca o por debajo del azar equilibrado; seed-vig presenta R² negativo (-0,764), lo que indica que las características no explican la varianza en esa tarea.
- Requiere entrada en voltios, a 200 Hz y con posiciones de canal en metros; un preprocesado distinto degradará las representaciones.
- Riesgo de sesgo por el corpus de entrenamiento: solo 323 grabaciones del subconjunto abierto de REVE, con possible infrarrepresentación de poblaciones, montajes o patologías no presentes en esos datos.
- No es un modelo generativo ni de texto: no admite prompts, tool calling ni razonamiento multi-paso; cualquier uso clínico requiere validación externa y no debe interpretarse como dispositivo médico.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos originales de REVE y citar el artículo correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rall_L16
- Artículo (arXiv): https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código en GitHub: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado JEPA (r=9 cm, L=2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Checkpoint recomendado MAE (r=9 cm, L=2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/em0csd3m
