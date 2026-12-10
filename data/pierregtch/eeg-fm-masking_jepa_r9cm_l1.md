# PierreGtch/eeg-fm-masking_jepa_r9cm_L1

## Resumen

`eeg-fm-masking_jepa_r9cm_L1` es un codificador de electroencefalografía (EEG) preentrenado por PierreGtch, publicado como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco JEPA (joint-embedding predictive architecture) con radio espacial de 9 cm y longitud temporal de 1 parche.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin etiquetas, un dominio donde los datos anotados son escasos y costosos. Con solo 12,69 millones de parámetros, está diseñado como extractor de características congeladas para evaluación downstream mediante sondas lineales, y es agnóstico al montaje de electrodos: acepta cualquier número y disposición de canales siempre que cada uno tenga una posición 3D.

Es relevante ahora porque acompaña a un artículo que responde a una pregunta metodológica concreta (qué geometría de enmascaramiento funciona mejor) y porque publica pesos redistribuibles bajo CC-BY-4.0, algo poco habitual en modelos fundacionales de EEG. El artículo recomienda sin embargo la variante con L = 2, no esta con L = 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; preentrenamiento JEPA (predictor + profesor EMA) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras, solapamiento de 20 muestras); longitud total no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (modelo de senal EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); MIT (codigo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El codificador es un transformer que opera sobre parches temporales de la señal EEG. La señal se muestrea a 200 Hz y se corta en parches de 1 segundo (200 muestras) con un solapamiento de 20 muestras. Cada parche se tokeniza junto con la información de posición 3D de los canales, lo que permite al modelo generalizar entre montajes distintos. El repositorio contiene únicamente el codificador (tokenizador `feature_encoder.*` y transformer `model.*`); el predictor JEPA y el profesor EMA no se distribuyen, ya que la evaluación del artículo se hizo con el codificador estudiante.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para poder redistribuir los pesos. El esquema es de 10 épocas sobre 2 GPU H100, con tamaño de lote de 600 por GPU, tasa de aprendizaje 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de pesos 0,01. En el marco JEPA, un predictor proyecta el contexto del codificador hacia los embeddings que produce un profesor EMA para los parches enmascarados, sin regularizador de varianza/covarianza. Los parámetros de enmascaramiento de este modelo son radio espacial de 9 cm, longitud temporal de 1 parche y `pct_unmasked` de 0,45. Se incluyen los puntos de control intermedios de las épocas 1 a 9 en subcarpetas.

## Capacidades

- Extracción de características de señales EEG en formato de ventana, con salida de embeddings contextuales por parche.
- Independencia de montaje: acepta cualquier número y conjunto de canales, siempre que cada canal tenga coordenadas 3D en metros.
- Escalado interno de la señal: el wrapper aplica factor 1e+06 y escalado `median_std_clip` por ventana (recorte en σ = 15), por lo que no hay que estandarizar los datos previamente.
- Soporte de evaluación congelada con sondas lineales (ridge) sobre características aplanadas.
- Compatibilidad con el framework OpenEEGBench mediante `PretrainedBackbone`.
- Puntos de control intermedios para estudiar la evolución del entrenamiento.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un codificador de señal.

## Casos de uso

- Clasificación de estados cognitivos en investigación: congelar el codificador y entrenar una sonda ridge sobre las características contextuales permite reproducir tareas como `arithmetic_zyma2019` (0,752 de exactitud balanceada) sin reentrenar el modelo completo.
- Detección de crisis epilépticas: el rendimiento en `chbmit` (0,891) lo hace adecuado como extractor en pipelines de monitorización continua, combinado con un clasificador ligero.
- Análisis del sueño: la puntuación de 0,682 en `isruc-sleep` permite usarlo como base para estadificación automática de fases del sueño.
- Detección de anomalías en EEG clínico: los resultados en `tuab` (0,804) y `tuev` (0,902) lo sitúan como candidato para cribado de EEG anormal y clasificación de eventos.
- Investigación en depresión: la puntuación de 0,816 en `mdd_mumtaz2016` lo hace útil como extractor en estudios de biomarcadores de trastorno depresivo mayor.
- Estudio metodológico de geometrías de enmascaramiento: al ser uno de 58 modelos con receta idéntica, permite aislar el efecto de la geometría de la máscara en el rendimiento downstream.
- Prototipado rápido en entornos con recursos limitados: sus 12,69 M de parámetros permiten inferencia en CPU o GPU de consumo para extracción de características.

## Benchmarks y rendimiento

Evaluación con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos × 5 semillas. Exactitud balanceada para clasificación, R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | exactitud balanceada | 0,752 ± 0,008 |
| bcic2020-3 | exactitud balanceada | 0,287 ± 0,006 |
| bcic2a | exactitud balanceada | 0,439 ± 0,008 |
| chbmit | exactitud balanceada | 0,891 ± 0,013 |
| faced | exactitud balanceada | 0,288 ± 0,002 |
| isruc-sleep | exactitud balanceada | 0,682 ± 0,003 |
| mdd_mumtaz2016 | exactitud balanceada | 0,816 ± 0,046 |
| physionet | exactitud balanceada | 0,536 ± 0,003 |
| seed-v | exactitud balanceada | 0,309 ± 0,002 |
| seed-vig | R² | -0,307 ± 0,006 |
| tuab | exactitud balanceada | 0,804 ± 0,004 |
| tuev | exactitud balanceada | 0,902 ± 0,029 |

No se proporcionan resultados comparativos frente a otros modelos en la información disponible, más allá de la recomendación del artículo de usar la variante con L = 2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original, dado el tamaño de 12,69 M de parámetros y el repositorio de 0,5 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se hizo con 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para extracción por lotes.
- Opciones de despliegue: PyTorch nativo con el wrapper del repositorio, o integración mediante OpenEEGBench (`PretrainedBackbone`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Marco | Licencia | Notas |
|---|---|---|---|---|
| eeg-fm-masking_jepa_r9cm_L1 (este) | 12,69 M | JEPA, r = 9 cm, L = 1 | CC-BY-4.0 | Variante evaluada en el artículo; el artículo no la recomienda |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | JEPA, r = 9 cm, L = 2 | CC-BY-4.0 | Recomendado por el artículo |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | MAE, r = 9 cm, L = 2 | CC-BY-4.0 | Recomendado por el artículo |

No se dispone de datos de rendimiento de las variantes alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- El artículo recomienda la configuración r = 9 cm, L = 2; este modelo usa L = 1 y no es la variante óptima según los autores.
- Rendimiento muy bajo en varias tareas: `bcic2020-3` (0,287), `faced` (0,288) y `seed-v` (0,309) están cerca del azar para clasificación binaria o multiclase equilibrada.
- R² negativo en `seed-vig` (-0,307): el modelo no captura la variabilidad de la señal en esa tarea.
- Requiere señal a 200 Hz exactos y unidades en voltios con posiciones de canal en metros; un preprocesado incorrecto invalida los resultados.
- No se distribuyen el predictor JEPA ni el profesor EMA, solo el codificador estudiante.
- El modelo no genera texto ni admite instrucciones: es un extractor de características, no un modelo conversacional.
- Sesgos conocidos: no documentados en la información disponible; el corpus de preentrenamiento es un subconjunto de REVE de 323 grabaciones, lo que puede limitar la generalización a poblaciones o equipos no representados.
- Riesgo de sobreajuste en tareas con pocos datos al usar sondas lineales, dado el tamaño moderado del codificador.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT. Verificar los términos de los datos de preentrenamiento si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L1
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/biy1de7c
