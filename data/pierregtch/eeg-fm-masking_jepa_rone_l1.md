# PierreGtch/eeg-fm-masking_jepa_rone_L1

## Resumen

eeg-fm-masking_jepa_rone_L1 es un codificador de electroencefalografía (EEG) preentrenado por PierreGtch, publicado como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de un conjunto de 58 codificadores entrenados con una receta idéntica en la que únicamente varía la geometría de enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 marcos de aprendizaje autosupervisado). Este checkpoint concreto corresponde al marco JEPA con radio espacial de un canal y longitud temporal de un parche.

El modelo resuelve el problema de obtener representaciones genéricas de señales EEG sin necesidad de etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de patologías, sueño, estados cognitivos, etc.). Con 12,69 millones de parámetros y una ventana de entrada basada en parches de 1 segundo a 200 Hz, es un modelo compacto pensado para evaluación mediante OpenEEGBench con una sonda ridge sobre las características contextuales.

Su relevancia actual radica en que el paper concluye que la geometría de enmascaramiento óptima es r = 9 cm y L = 2, por lo que este checkpoint (r = un canal, L = 1 parche) debe considerarse una variante de ablación más que la configuración recomendada. Aun así, sus resultados downstream son reproducibles y sus pesos están liberados bajo CC-BY-4.0, lo que permite redistribución y uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser + transformer); marco de preentrenamiento JEPA con predictor y profesor EMA |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; la entrada se corta en parches de 1 s (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (encoder únicamente; sin predictor JEPA ni profesor EMA) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) con un transformer (`model.*`). El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado a los embeddings que un profesor EMA produce para los parches enmascarados, sin regularizador de varianza/covarianza. En este checkpoint, el enmascaramiento usa radio espacial de un solo canal, longitud temporal de un parche y `pct_unmasked` = 0.45. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

Los datos de preentrenamiento son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El entrenamiento duró 10 épocas en 2 × H100, con batch de 600 por GPU, learning rate de 0.00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0.01. El repositorio incluye los checkpoints de fin de época 1 a 9 en `epoch_01/` … `epoch_09/`, con los mismos nombres de tensores que el checkpoint final (época 10).

## Capacidades

- Extracción de características de señales EEG: genera embeddings contextuales por parche y por ventana a partir de entradas a 200 Hz en voltios.
- Independencia de montaje: funciona con cualquier número y disposición de electrodos, siempre que se proporcionen posiciones 3D.
- Evaluación con sonda congelada: las características están pensadas para clasificación/regresión ridge sobre la representación aplanada.
- Fine-tuning downstream: integrable como backbone en OpenEEGBench mediante `PretrainedBackbone`.
- Escalado interno de la señal: aplica factor 1e+06 y normalización `median_std_clip` (clip en σ = 15) por ventana; no requiere estandarización previa.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señales biomédicas.
- Capacidades multilingües: no aplica.

## Casos de uso

- Clasificación de patologías EEG con sonda congelada: usar las características contextuales y una regresión ridge para tareas como detección de anomalías en tuab (0.792 de balanced accuracy) o tuev (0.911), sin reentrenar el codificador.
- Detección de crisis epilépticas: el rendimiento en chbmit (0.920 ± 0.020) lo hace adecuado como extractor base en pipelines de monitorización continua, combinado con un clasificador ligero.
- Clasificación de estadios de sueño: con 0.655 ± 0.004 en isruc-sleep, sirve como bloque de características en sistemas de puntuación automática de sueño a partir de registros multicanal.
- Investigación en interfaces cerebro-computador: evaluación sobre bcic2a (0.416) y bcic2020-3 (0.268) como línea base reproducible para comparar geometrías de enmascaramiento y estrategias de adaptación.
- Detección de depresión a partir de EEG: el resultado en mdd_mumtaz2016 (0.833 ± 0.004) permite usarlo como extractor en estudios clínicos exploratorios con validación cruzada por sujeto.
- Estudios de carga cognitiva: con 0.655 ± 0.006 en arithmetic_zyma2019, útil para prototipos de estimación de esfuerzo mental en entornos controlados.
- Reproducibilidad de ablaciones: al incluir checkpoints de épocas 1 a 9, permite analizar la evolución del rendimiento durante el preentrenamiento y comparar geometrías de enmascaramiento bajo una receta idéntica.

## Benchmarks y rendimiento

Resultados downstream con codificador congelado y sonda ridge sobre características contextuales aplanadas (OpenEEGBench, 12 conjuntos de datos × 5 semillas; balanced accuracy en clasificación y R² en `seed-vig`):

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0.655 ± 0.006 | 5 |
| bcic2020-3 | balanced acc. | 0.268 ± 0.015 | 5 |
| bcic2a | balanced acc. | 0.416 ± 0.007 | 5 |
| chbmit | balanced acc. | 0.920 ± 0.020 | 5 |
| faced | balanced acc. | 0.251 ± 0.010 | 5 |
| isruc-sleep | balanced acc. | 0.655 ± 0.004 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0.833 ± 0.004 | 5 |
| physionet | balanced acc. | 0.504 ± 0.005 | 5 |
| seed-v | balanced acc. | 0.311 ± 0.001 | 5 |
| seed-vig | R² | -0.311 ± 0.010 | 5 |
| tuab | balanced acc. | 0.792 ± 0.016 | 5 |
| tuev | balanced acc. | 0.911 ± 0.003 | 5 |

No se han publicado en la información disponible comparaciones numéricas con otros modelos en estos mismos conjuntos de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros, los pesos en fp32 ocupan aproximadamente 51 MB y en fp16 unos 25 MB, más el estado de activaciones según el número de canales y la longitud de la ventana.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para fine-tuning con batches grandes se recomiendan A100 o H100, que es lo usado en el preentrenamiento (2 × H100, batch 600 por GPU).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo mediante el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench vía `PretrainedBackbone`. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rone_L1 (este) | 12,69 M | parches de 1 s a 200 Hz, agnóstico al montaje | JEPA, r = un canal, L = 1 parche | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz, agnóstico al montaje | JEPA, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz, agnóstico al montaje | MAE, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

Los 58 codificadores de la colección comparten receta de entrenamiento y solo difieren en la geometría de enmascaramiento y el marco, lo que permite comparaciones controladas. No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por el paper: la geometría óptima es r = 9 cm y L = 2, por lo que su rendimiento es inferior al de las variantes recomendadas en varias tareas (por ejemplo, seed-vig con R² negativo de -0.311).
- Rendimiento bajo en algunas tareas: faced (0.251), bcic2020-3 (0.268) y seed-v (0.311) quedan cerca o por debajo de niveles triviales de balanced accuracy, lo que desaconseja su uso directo en producción para esas tareas sin fine-tuning.
- El repositorio contiene solo el codificador; el predictor JEPA y el profesor EMA no se incluyen, de modo que no es posible reanudar el preentrenamiento tal cual desde estos pesos.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios y posiciones de canal en metros; el wrapper aplica el escalado, por lo que estandarizar los datos previamente degrada los resultados.
- Sesgos conocidos: no documentados en la información disponible; el corpus de preentrenamiento (subconjunto abierto de REVE, 323 grabaciones) puede no representar poblaciones, equipos o protocolos clínicos diversos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden producir predicciones erróneas o sobreconfiadas fuera de la distribución de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT. Es necesario citar el paper al reutilizar los pesos.
- Para producción se recomienda validación externa por sujeto y por centro de adquisición, dado que los resultados reportados usan validación con sonda congelada y no despliegue clínico.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L1
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/se0wazkq
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
