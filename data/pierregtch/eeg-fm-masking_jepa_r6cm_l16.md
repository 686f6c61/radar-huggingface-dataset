# PierreGtch/eeg-fm-masking_jepa_r6cm_L16

## Resumen

eeg-fm-masking_jepa_r6cm_L16 es un codificador de electroencefalografía (EEG) preentrenado por PierreGtch, publicado como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este checkpoint concreto emplea el marco JEPA (joint-embedding predictive architecture) con un radio espacial de 6 cm y una longitud temporal de 16 parches.

El modelo resuelve el problema de obtener representaciones genéricas de señales EEG sin necesidad de etiquetas, de modo que puedan reutilizarse en múltiples tareas downstream (clasificación de patologías, decodificación de estados cognitivos, detección de eventos) mediante una sonda ligera o un ajuste fino. Con solo 12,69 millones de parámetros en el codificador, está diseñado para ser ligero y desplegable en entornos con recursos limitados, a diferencia de los modelos fundacionales multimodales de gran escala.

Es relevante ahora porque el paper asociado (arXiv:2609.33487) aporta evidencia empírica sobre qué geometría de enmascaramiento funciona mejor para EEG, un aspecto poco explorado frente a los estudios centrados únicamente en arquitectura o volumen de datos. El autor recomienda explícitamente los checkpoints con r = 9 cm y L = 2, por lo que este modelo debe considerarse una variante de ablation más que la configuración óptima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; marco JEPA (predictor + profesor EMA) |
| Parametros totales | 12.692.096 (codificador; el predictor y el profesor EMA no se distribuyen) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; entrada en parches de 1 s (200 muestras) con solapamiento de 20 muestras, sin límite explícito documentado |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors, más epoch_01 a epoch_09) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que opera sobre parches temporales de 1 segundo (200 muestras a 200 Hz, con 20 muestras de solapamiento) enriquecidos con la posición 3D de cada electrodo en metros. Esta incorporación de coordenadas espaciales hace que el modelo sea agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición tridimensional. La arquitectura sigue el paradigma JEPA: un predictor mapea el contexto codificado a los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. La geometría de la máscara de este checkpoint es r = 6 cm y L = 16 parches, con un parámetro pct_unmasked de 0,45.

El preentrenamiento utilizó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), lo que permite redistribuir los pesos. El régimen fue de 10 épocas sobre 2 GPU H100, con batch de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10, y el repositorio incluye además las épocas 1 a 9 para estudiar la evolución del aprendizaje. La entrada exige señal en voltios y el wrapper aplica internamente un factor de 1e+06 y un escalado por ventana median_std_clip con recorte en σ = 15, por lo que no debe estandarizarse previamente.

## Capacidades

- Extracción de características de señales EEG: genera embeddings contextuales por parche temporal a partir de ventanas multicanal.
- Independencia de montaje: funciona con cualquier conjunto y número de canales si se proporcionan sus coordenadas 3D.
- Aprendizaje autosupervisado: no requiere etiquetas para producir representaciones, lo que facilita el transfer a tareas con pocos datos.
- Soporte para evaluación con OpenEEGBench: integración directa como PretrainedBackbone con sonda ridge congelada.
- Ajuste fino downstream: el codificador puede adaptarse a tareas de clasificación o regresión con una cabeza específica.
- Checkpoints intermedios: épocas 1 a 9 disponibles para análisis de dinámica de entrenamiento o selección por validación.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señales biomédicas.

## Casos de uso

- Detección de crisis epilépticas: el modelo alcanza 0,909 de balanced accuracy en chbmit con una sonda ridge congelada, por lo que puede integrarse en pipelines de monitorización continua con muy poco coste de adaptación.
- Clasificación de estados de sueño: con 0,634 en isruc-sleep, sirve como extractor de características para sistemas de estadificación del sueño que necesiten un codificador ligero y agnóstico al montaje.
- Detección de anomalías en EEG clínico: los 0,799 en tuab y 0,902 en tuev lo hacen útil como base para cribado de encefalopatías y eventos paroxísticos.
- Decodificación de estados cognitivos: los 0,653 en arithmetic_zyma2019 permiten construir clasificadores de carga mental o tareas cognitivas en interfaces cerebro-computador.
- Investigación en biomarcadores de depresión: los 0,853 en mdd_mumtaz2016 lo posicionan como candidato para estudios de identificación de marcadores EEG de trastorno depresivo mayor.
- Extracción de características para pipelines de investigación: al ser un codificador congelado de 12,69 M de parámetros, puede ejecutarse en CPU o GPU modesta para precalcular embeddings de grandes cohortes y entrenar sondas ligeras.
- Ablation y estudio metodológico: al formar parte de una familia de 58 modelos con receta idéntica, permite aislar el efecto de la geometría de enmascaramiento en comparaciones controladas.

## Benchmarks y rendimiento

Resultados del paper con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,653 ± 0,030 | 5 |
| bcic2020-3 | balanced acc. | 0,260 ± 0,036 | 5 |
| bcic2a | balanced acc. | 0,406 ± 0,010 | 5 |
| chbmit | balanced acc. | 0,909 ± 0,012 | 5 |
| faced | balanced acc. | 0,256 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,634 ± 0,005 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,853 ± 0,012 | 5 |
| physionet | balanced acc. | 0,519 ± 0,004 | 5 |
| seed-v | balanced acc. | 0,297 ± 0,001 | 5 |
| seed-vig | R² | -0,200 ± 0,008 | 5 |
| tuab | balanced acc. | 0,799 ± 0,003 | 5 |
| tuev | balanced acc. | 0,902 ± 0,003 | 5 |

No se dispone de comparación numérica directa con los checkpoints recomendados (r = 9 cm, L = 2) en la información proporcionada; el autor indica que el paper recomienda esa configuración frente a la de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original (12,69 M de parámetros, aproximadamente 50 MB de pesos en fp32); el repo completo ocupa 0,5 GB por incluir los checkpoints de las épocas 1 a 9.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en 2 × H100, pero la inferencia es viable en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo e incluso en CPU para extracción de características por lotes.
- Opciones de despliegue: carga directa con safetensors y PyTorch; integración con OpenEEGBench mediante PretrainedBackbone; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L16 (este) | 12,69 M | parches de 1 s, sin límite documentado | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s, sin límite documentado | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s, sin límite documentado | MAE | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten arquitectura, tamaño y corpus de preentrenamiento; las diferencias son la geometría de enmascaramiento y el marco autosupervisado. El autor recomienda los checkpoints con r = 9 cm y L = 2. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para comparar numéricamente.

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por el paper: el autor aconseja r = 9 cm y L = 2, por lo que su uso en producción debería justificarse frente a esas variantes.
- Los resultados en varios conjuntos son bajos (bcic2020-3 con 0,260, faced con 0,256, seed-v con 0,297) y seed-vig presenta R² negativo (-0,200), lo que indica que las características no capturan bien esa tarea de regresión.
- El repositorio solo incluye el codificador; el predictor JEPA y el profesor EMA no se distribuyen, de modo que no es posible reanudar el preentrenamiento tal cual desde estos pesos.
- Requiere señal a 200 Hz, en voltios y con posiciones de canal en metros; un preprocesado distinto (remuestreo, estandarización previa) degradará los resultados.
- El modelo es agnóstico al montaje, pero necesita coordenadas 3D válidas para cada canal; canales sin posición no pueden procesarse correctamente.
- Riesgo de sesgo por el corpus de preentrenamiento: solo 323 grabaciones del subconjunto abierto de REVE, lo que limita la diversidad de poblaciones, dispositivos y patologías representadas.
- No es un modelo generativo ni conversacional: no admite tool calling, agentes ni instrucciones en lenguaje natural.
- Licencia CC-BY-4.0 para los pesos: permite uso comercial con atribución; el código del repositorio GitHub está bajo MIT.
- No se han documentado evaluaciones de robustez ante ruido, artefactos o cambios de montaje fuera de los conjuntos de OpenEEGBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/r1kj23po
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
