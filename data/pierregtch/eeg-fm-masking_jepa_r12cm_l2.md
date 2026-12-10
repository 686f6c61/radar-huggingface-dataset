# PierreGtch/eeg-fm-masking_jepa_r12cm_L2

## Resumen

`eeg-fm-masking_jepa_r12cm_L2` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte de un estudio sistemático sobre geometría de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de autoaprendizaje (MAE y JEPA). Este modelo concreto usa JEPA (arquitectura de predicción en espacio de embeddings) con un radio espacial de 12 cm y una longitud temporal de 2 parches.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin etiquetas, de modo que un clasificador lineal o una sonda ridge sobre las características congeladas funcione bien en múltiples tareas downstream (sueño, epilepsia, BMI, emoción, etc.). Con 12,69 M de parámetros es deliberadamente compacto, lo que permite extracción de características en CPU y despliegue sin GPU dedicada.

Es relevante ahora porque el paper asociado (arXiv:2609.33487) concluye que la geometría de enmascaramiento óptima es r = 9 cm, L = 2, y publica toda la familia de modelos para reproducibilidad. Este checkpoint concreto (r = 12 cm) es una variante de ablación, no la recomendada por los autores, pero resulta útil para estudiar el efecto del radio espacial en el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; preentrenamiento JEPA (student encoder + predictor + EMA teacher) |
| Parametros totales | 12.692.096 (encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada arbitraria en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); sin límite de contexto declarado |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32/bf16 según entrenamiento) |
| Idiomas soportados | no aplica (señal EEG, no texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/`…`epoch_09/`) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que tokeniza la señal EEG en parches de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras entre parches). El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado por el student encoder a los embeddings que un teacher EMA produce para los parches enmascarados. A diferencia de otros marcos auto-supervisados, JEPA no incluye regularizador de varianza/covarianza. La máscara se define por un radio espacial r = 12 cm (sobre las posiciones 3D de los electrodos, en metros) y una longitud temporal L = 2 parches, con `pct_unmasked = 0.45`.

El entrenamiento usó el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), lo que permite redistribuir los pesos. Se ejecutó durante 10 épocas en 2 × H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento a 1e-06, weight decay 0,01. El repo publica los checkpoints de fin de época 1 a 9, además del final (época 10). El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D. La entrada debe estar en voltios; el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15, por lo que no hay que estandarizar previamente.

## Capacidades

- Extracción de características de EEG con encoder congelado para transferencia a tareas downstream.
- Clasificación y regresión sobre características contextuales aplanadas mediante sonda ridge.
- Agnóstico al montaje: funciona con cualquier número y disposición de electrodos con posición 3D.
- Manejo de ventanas de longitud variable (segmentación en parches de 1 s con solapamiento).
- Soporte de fine-tuning completo o de sonda lineal sobre el encoder.
- Checkpoints intermedios (épocas 1–9) para estudiar dinámica de entrenamiento.
- Integración con OpenEEGBench mediante `PretrainedBackbone`.
- No soporta tool calling, agentes, texto, visión ni audio: es un modelo unimodal de señal fisiológica.

## Casos de uso

- **Clasificación de estadios de sueño**: usar el encoder congelado sobre ISRUC-Sleep y una sonda ridge para etiquetar épocas de 30 s; el modelo alcanza 0,700 de balanced accuracy en esta tarea, adecuado para prototipos de monitorización domiciliaria.
- **Detección de crisis epilépticas**: extraer características de ventanas EEG de CHB-MIT y entrenar un clasificador binario; el modelo obtiene 0,880 de balanced accuracy, útil como etapa previa a un sistema de alerta.
- **Detección de anomalías en EEG clínico (TUAB)**: usar las características como entrada a un clasificador normal/anormal con 0,806 de balanced accuracy para triaje preliminar de registros.
- **Clasificación de eventos en TUEV**: identificar tipos de eventos EEG con 0,883 de balanced accuracy, aplicable a pipelines de anotación asistida.
- **Investigación en geometría de enmascaramiento**: comparar este checkpoint (r = 12 cm) con la variante recomendada r = 9 cm para estudiar el efecto del radio espacial en la transferibilidad, usando los checkpoints intermedios para analizar la evolución.
- **Detección de depresión a partir de EEG (MDD_Mumtaz2016)**: usar las representaciones congeladas con una sonda ridge para obtener 0,858 de balanced accuracy en un contexto de investigación clínica.
- **Evaluación de interfaces cerebro-máquina**: emplear el encoder como extractor en BCIC2a y BCIC2020-3 para comparar con otros backbones dentro de OpenEEGBench, aunque el rendimiento en estas tareas es bajo (0,397 y 0,265).

## Benchmarks y rendimiento

Resultados downstream con encoder congelado y sonda ridge sobre características contextuales aplanadas (12 datasets × 5 semillas; balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,778 ± 0,017 | 5 |
| bcic2020-3 | balanced acc. | 0,265 ± 0,009 | 5 |
| bcic2a | balanced acc. | 0,397 ± 0,012 | 5 |
| chbmit | balanced acc. | 0,880 ± 0,036 | 5 |
| faced | balanced acc. | 0,286 ± 0,005 | 5 |
| isruc-sleep | balanced acc. | 0,700 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,858 ± 0,008 | 5 |
| physionet | balanced acc. | 0,516 ± 0,006 | 5 |
| seed-v | balanced acc. | 0,305 ± 0,001 | 5 |
| seed-vig | R² | −0,206 ± 0,011 | 5 |
| tuab | balanced acc. | 0,806 ± 0,003 | 5 |
| tuev | balanced acc. | 0,883 ± 0,005 | 5 |

No se han publicado en la información disponible resultados comparativos directos con otros modelos de la familia (r = 9 cm, MAE) ni con otros modelos fundacionales de EEG.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros el encoder ocupa aproximadamente 50 MB en fp32 y unos 25 MB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una RTX 3060 o superior acelera la extracción, pero la inferencia en CPU es viable para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM libre (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench mediante `PretrainedBackbone`; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento usó 2 × H100 con batch 600 por GPU, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Marco | Geometría de máscara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (jepa_r12cm_L2) | 12,69 M | JEPA | r = 12 cm, L = 2 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | JEPA | r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | MAE | r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

La familia completa incluye 58 codificadores con la misma receta; los tres anteriores son los más directamente comparables. No se dispone en la información proporcionada de comparaciones con otros modelos fundacionales de EEG (por ejemplo, otros backbones evaluados en OpenEEGBench).

## Limitaciones y advertencias

- Este checkpoint no es la variante recomendada por los autores; el paper recomienda r = 9 cm, L = 2. Usar r = 12 cm puede degradar el rendimiento en tareas downstream.
- El rendimiento es bajo en varias tareas: BCIC2020-3 (0,265), FACED (0,286) y SEED-V (0,305) están cerca o por debajo del azar en clasificación multiclase; seed-vig tiene R² negativo (−0,206), lo que indica que las características no predicen la variable objetivo en esa tarea.
- Requiere entrada en voltios y posiciones de canal en metros; un preprocesado incorrecto (estandarización previa, unidades en microvoltios, posiciones en milímetros) invalida los resultados.
- Muestreo fijo a 200 Hz con parches de 1 s; señales a otras frecuencias deben remuestrearse.
- El repo solo incluye el encoder; el predictor JEPA y el teacher EMA no se distribuyen, por lo que no es posible reproducir el preentrenamiento completo a partir de estos pesos.
- Riesgo de sobreajuste en datasets pequeños al usar sonda ridge sobre características aplanadas de alta dimensión; se recomienda validación cruzada.
- Sesgos: el corpus REVE puede no representar poblaciones, equipos o protocolos clínicos fuera de los datasets incluidos; el rendimiento en dominios no vistos puede degradarse.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT, pero conviene revisar las licencias de los datos de preentrenamiento (REVE) para usos derivados.
- No es un modelo de texto ni multimodal: no admite prompts, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L2
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección completa (58 modelos): https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/mtbmkrzi
