# PierreGtch/eeg-fm-masking_jepa_r12cm_L33

## Resumen

eeg-fm-masking_jepa_r12cm_L33 es un codificador de electroencefalografía (EEG) preentrenado por PierreGtch, publicado como parte del estudio *What masking geometry works best for EEG foundation models?*. Se trata de uno de los 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 marcos de aprendizaje autosupervisado). Este modelo concreto combina un marco JEPA (joint-embedding predictive architecture) con un radio espacial de 12 cm y una longitud temporal de 33 parches.

El modelo no es un generador de texto: es un extractor de características (feature extraction) para señales EEG. Con 12,69 millones de parámetros y una arquitectura transformer sobre parches, transforma ventanas de EEG multicanal en representaciones contextuales que después se usan con sondas ligeras (ridge) o se afinan para tareas de clasificación y regresión. Su relevancia radica en que forma parte de un barrido sistemático que permite aislar el efecto de la geometría de enmascaramiento sobre el rendimiento downstream, algo poco habitual en la literatura de modelos fundacionales de EEG.

Está entrenado sobre el subconjunto con licencia abierta del corpus REVE (323 registros) y se distribuye con licencia CC-BY-4.0, lo que permite redistribuir los pesos. El paper recomienda sin embargo otras celdas del barrido (r = 9 cm, L = 2) por encima de esta configuración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser + transformer), marco JEPA con predictor y profesor EMA |
| Parámetros totales | 12.692.096 (12,69 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; la entrada se corta en parches de 1 s (200 muestras a 200 Hz, solapamiento de 20 muestras) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No aplica (señal EEG, no texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA: un codificador transformer procesa los parches de EEG no enmascarados y un predictor proyecta esas representaciones de contexto hacia los embeddings que un profesor EMA genera para los parches enmascarados. A diferencia de otros marcos autosupervisados, no emplea regularizador de varianza/covarianza. El tokenizador convierte la señal en parches de 1 s (200 muestras a 200 Hz, con solapamiento de 20 muestras) y el modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros.

El enmascaramiento de esta celda usa un radio espacial de 12 cm y una longitud temporal de 33 parches, con `pct_unmasked = 0.45`. El entrenamiento se realizó durante 10 épocas sobre dos H100, con batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. Los datos provienen del subconjunto con licencia abierta del corpus REVE (323 registros), elegido para poder redistribuir los pesos. El repositorio incluye además los checkpoints de fin de época 1 a 9 en subcarpetas `epoch_01/` a `epoch_09/`.

## Capacidades

- Extracción de características contextuales de EEG multicanal, independiente del montaje (cualquier número y disposición de canales con posición 3D).
- Aprendizaje autosupervisado tipo JEPA: representaciones útiles para sondas lineales (ridge) con el codificador congelado.
- Clasificación downstream de tareas EEG: aritmética mental, imaginación motora, detección de crisis epilépticas, reconocimiento facial, sueño, depresión, edad biológica, entre otras.
- Regresión sobre señales EEG (por ejemplo, edad en `seed-vig`).
- Adaptación por fine-tuning: el wrapper `ContextualEncoderBenchmarkWrapper` permite cargar los pesos y añadir una cabeza de clasificación específica.
- Integración con OpenEEGBench mediante `PretrainedBackbone`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de representación de señales.

## Casos de uso

- Detección de crisis epilépticas: con el codificador congelado y una sonda ridge se obtiene balanced accuracy de 0,866 en chbmit, lo que permite construir un clasificador de cribado sin reentrenar el backbone.
- Clasificación de estados de sueño: el modelo alcanza 0,720 en isruc-sleep, adecuado para pipelines de puntuación automática de hipnogramas a partir de EEG de noche completa.
- Detección de anomalías en tuev: con 0,933 de balanced accuracy, sirve como extractor en sistemas de monitorización de eventos EEG en entornos clínicos.
- Cribado de depresión: 0,813 en mdd_mumtaz2016, útil para prototipos de apoyo al diagnóstico a partir de registros EEG en reposo.
- Estimación de edad cerebral: la tarea de regresión `seed-vig` permite usar las representaciones como biomarcador de envejecimiento; conviene validar localmente porque el R² publicado es negativo (−0,159).
- Investigación comparativa de geometrías de enmascaramiento: al compartir receta con otros 57 codificadores, permite aislar el efecto de r y L en experimentos controlados sobre nuevos datasets.
- Extracción de embeddings para búsqueda y agrupamiento de registros EEG: el pipeline de feature-extraction facilita indexar ventanas de señal y agruparlas por similitud.
- Preentrenamiento como inicialización en datasets pequeños: fine-tuning del codificador cuando hay pocos datos etiquetados, aprovechando las representaciones autosupervisadas.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificación y R² para `seed-vig`.

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,661 ± 0,064 | 5 |
| bcic2020-3 | balanced acc. | 0,259 ± 0,015 | 5 |
| bcic2a | balanced acc. | 0,450 ± 0,008 | 5 |
| chbmit | balanced acc. | 0,866 ± 0,035 | 5 |
| faced | balanced acc. | 0,289 ± 0,007 | 5 |
| isruc-sleep | balanced acc. | 0,720 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,813 ± 0,024 | 5 |
| physionet | balanced acc. | 0,552 ± 0,008 | 5 |
| seed-v | balanced acc. | 0,298 ± 0,001 | 5 |
| seed-vig | R² | −0,159 ± 0,012 | 5 |
| tuab | balanced acc. | 0,812 ± 0,001 | 5 |
| tuev | balanced acc. | 0,933 ± 0,030 | 5 |

No se han publicado en la información disponible comparaciones numéricas frente a otros modelos en esta ficha; el paper original contiene la comparativa completa entre las 58 celdas del barrido.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros en fp32 los pesos ocupan unos 51 MB, y en fp16 unos 25 MB. El consumo real depende del tamaño del lote y de la longitud de la ventana de EEG.
- GPU recomendadas: cualquier GPU moderna es suficiente; H100 o A100 solo son necesarias para entrenamiento o fine-tuning a gran escala (el entrenamiento original usó 2 × H100 con batch de 600 por GPU).
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 4070, e incluso GPUs de gama baja con suficiente memoria para el lote.
- Despliegue: PyTorch nativo con el paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay variantes GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r12cm_L33 (este) | 12,69 M | Parches de 1 s, agnóstico al montaje | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | No disponible | Parches de 1 s, agnóstico al montaje | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | No disponible | Parches de 1 s, agnóstico al montaje | JEPA | CC-BY-4.0 | Hugging Face |

Las dos alternativas pertenecen a la misma colección de 58 codificadores y comparten receta de entrenamiento; el paper recomienda la configuración r = 9 cm, L = 2 por encima de esta celda. No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- El R² en `seed-vig` es negativo (−0,159), lo que indica que las representaciones no capturan bien esa tarea de regresión; no debe usarse como biomarcador sin validación adicional.
- Rendimiento bajo en varias tareas de clasificación: bcic2020-3 (0,259), faced (0,289) y seed-v (0,298) están cerca del azar en problemas multiclase, por lo que no es adecuado como solución única en esos dominios.
- El paper no recomienda esta celda: la configuración óptima según los autores es r = 9 cm, L = 2, disponible en otros repositorios de la colección.
- Requisitos de entrada estrictos: muestreo a 200 Hz, unidades en voltios y posiciones de canal en metros; no debe estandarizarse la señal antes de pasarla al wrapper, que aplica su propio escalado `median_std_clip`.
- El repositorio solo contiene el codificador; el predictor JEPA y el profesor EMA no se distribuyen, de modo que no es posible reanudar el preentrenamiento tal cual.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre 323 registros del corpus REVE, la cobertura de montajes, patologías y poblaciones puede ser limitada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las representaciones pueden producir predicciones erróneas en dominios alejados de los datos de entrenamiento.
- Licencia CC-BY-4.0 para los pesos y MIT para el código: permite uso comercial con atribución; conviene revisar las condiciones de los datasets downstream.
- Uso clínico: el modelo es una herramienta de investigación; no está validado como dispositivo médico ni para diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L33
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/m9jztpss
- Modelo recomendado por el paper (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado por el paper (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
