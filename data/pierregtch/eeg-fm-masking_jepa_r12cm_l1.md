# PierreGtch/eeg-fm-masking_jepa_r12cm_L1

## Resumen

eeg-fm-masking_jepa_r12cm_L1 es un codificador de electroencefalografía (EEG) preentrenado mediante aprendizaje autosupervisado, publicado por PierreGtch como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo pertenece a una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de entrenamiento (MAE y JEPA). Este checkpoint concreto corresponde a un radio espacial de 12 cm y una longitud temporal de 1 parche bajo el marco JEPA.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin necesidad de grandes volúmenes de datos etiquetados, un recurso escaso y caro en neurociencia y neurología clínica. Con 12,69 millones de parámetros, es un modelo compacto que se usa como extractor de características congeladas y se evalúa mediante sondas ridge sobre 12 conjuntos de datos de OpenEEGBench.

Su relevancia actual radica en que forma parte de un estudio comparativo reproducible que aísla el efecto de la geometría de enmascaramiento, algo poco habitual en la literatura de modelos fundacionales de EEG. El artículo asociado recomienda la configuración r = 9 cm, L = 2, por lo que este checkpoint de r = 12 cm, L = 1 debe considerarse una variante de ablación más que la configuración óptima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y predictor JEPA (joint-embedding predictive architecture); pesos publicados solo del codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor explícito; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors y subcarpetas epoch_01 a epoch_09) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que tokeniza la señal EEG en parches de 1 segundo (200 muestras a 200 Hz con solapamiento de 20 muestras) y los procesa de forma contextual. Sobre esta base se aplica un marco JEPA: un predictor transforma las representaciones del contexto en las embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. El repositorio incluye únicamente el codificador (tokenizador `feature_encoder.*` y transformer `model.*`); el predictor JEPA y el profesor EMA no se distribuyen.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), con un esquema de 10 épocas sobre 2 GPU H100, tamaño de lote de 600 por GPU, tasa de aprendizaje de 0,00024 con calentamiento de 3080 pasos y decaimiento final hasta 1e-06, y weight decay de 0,01. La máscara de este checkpoint tiene radio espacial de 12 cm, longitud temporal de 1 parche y `pct_unmasked` de 0,45. Se publican los checkpoints de final de época 1 a 9 en subcarpetas, además del de la época 10 en la raíz.

El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`). La entrada debe estar en voltios y a 200 Hz; el wrapper aplica internamente el factor 1e+06 y un escalado `median_std_clip` con recorte en σ = 15, por lo que no debe estandarizarse la señal previamente.

## Capacidades

- Extracción de características contextuales de señales EEG multicanal con montaje arbitrario.
- Clasificación downstream mediante sonda ridge sobre características congeladas (decodificación de tareas cognitivas, patología, sueño).
- Regresión sobre señales EEG (por ejemplo, estimación de edad o vigilancia en el conjunto seed-vig).
- Detección de anomalías y patrones clínicos en EEG (convulsiones en chbmit, anormalidades en tuab, eventos en tuev).
- Adaptación por fine-tuning a nuevos conjuntos de datos mediante OpenEEGBench.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un codificador de señales, no un modelo generativo.
- No incluye modo de razonamiento, visión ni audio.

## Casos de uso

- Monitorización de crisis epilépticas: el codificador congelado alcanza 0,886 de balanced accuracy en chbmit, por lo que puede integrarse en un pipeline de detección de convulsiones con una sonda ligera entrenada sobre las características extraídas.
- Detección de anormalidades en EEG clínico: con 0,798 en tuab, sirve como extractor en sistemas de triaje que prioricen registros sospechosos para revisión médica.
- Clasificación de estados de sueño: 0,661 en isruc-sleep permite usarlo como base para estadificación automática, combinado con un clasificador específico por paciente.
- Investigación en neurociencia cognitiva: la tarea aritmética de zyma2019 alcanza 0,706, lo que facilita estudios de carga cognitiva sin entrenar redes desde cero.
- Detección de depresión a partir de EEG: 0,847 en mdd_mumtaz2016 lo hace adecuado como extractor en estudios de biomarcadores psiquiátricos.
- Evaluación comparativa de geometrías de enmascaramiento: al compartir receta con otros 57 checkpoints, permite reproducir experimentos de ablación sobre el efecto del radio espacial y la longitud temporal de la máscara.
- Preentrenamiento como inicialización para fine-tuning en dominios con pocos datos etiquetados, gracias a su tamaño reducido y a la API de OpenEEGBench.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado con sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Conjunto de datos | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,706 ± 0,028 | 5 |
| bcic2020-3 | balanced acc. | 0,272 ± 0,007 | 5 |
| bcic2a | balanced acc. | 0,378 ± 0,013 | 5 |
| chbmit | balanced acc. | 0,886 ± 0,037 | 5 |
| faced | balanced acc. | 0,260 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,661 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,847 ± 0,002 | 5 |
| physionet | balanced acc. | 0,474 ± 0,006 | 5 |
| seed-v | balanced acc. | 0,305 ± 0,001 | 5 |
| seed-vig | R² | -0,397 ± 0,191 | 5 |
| tuab | balanced acc. | 0,798 ± 0,003 | 5 |
| tuev | balanced acc. | 0,865 ± 0,005 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha; el artículo asociado contiene la comparación completa entre las 58 variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original (12,69 M de parámetros, repo de 0,5 GB incluyendo checkpoints intermedios); en la práctica, el cuello de botella es la memoria de las activaciones según el número de canales y la duración de la ventana.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB es suficiente; el entrenamiento original usó 2 × H100 con lote de 600 por GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con safetensors y PyTorch mediante `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Marco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r12cm_L1 (este) | 12,69 M | JEPA | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | JEPA | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | MAE | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten receta de entrenamiento y corpus (subconjunto abierto de REVE), y solo difieren en la geometría de enmascaramiento y el marco. El artículo recomienda la configuración r = 9 cm, L = 2 en ambos marcos. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por el artículo: la geometría r = 12 cm, L = 1 se incluye como parte del barrido de ablación, y los autores recomiendan r = 9 cm, L = 2.
- El rendimiento es muy desigual entre tareas: 0,272 en bcic2020-3, 0,260 en faced y 0,305 en seed-v indican una transferencia pobre en varios dominios, cerca o por debajo del azar en algunos casos.
- El R² negativo en seed-vig (-0,397) indica que las características no capturan bien la variable de vigilancia en ese conjunto.
- Solo se distribuye el codificador; el predictor JEPA y el profesor EMA no están incluidos, por lo que no es posible reanudar el preentrenamiento tal cual desde estos pesos.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios y posiciones de canal en metros. Un preprocesado incorrecto invalida las representaciones.
- Sesgos conocidos: no documentados en la información disponible; el corpus REVE y los conjuntos de evaluación condicionan la generalización a poblaciones y equipos no representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretar características en dominios alejados de los datos de entrenamiento.
- Licencia CC-BY-4.0 para los pesos y MIT para el código: permite uso comercial con atribución, pero conviene verificar las condiciones del corpus REVE subyacente.
- Para producción clínica se requiere validación externa: los resultados son de sonda ridge sobre codificador congelado, no de un sistema diagnóstico validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L1
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Modelo recomendado MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/khnj6and
