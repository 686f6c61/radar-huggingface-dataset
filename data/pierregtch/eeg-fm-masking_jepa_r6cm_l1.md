# PierreGtch/eeg-fm-masking_jepa_r6cm_L1

## Resumen

`eeg-fm-masking_jepa_r6cm_L1` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales, 6 longitudes temporales y 2 marcos de aprendizaje autosupervisado (MAE y JEPA). Este modelo concreto usa JEPA con radio espacial de 6 cm y longitud temporal de 1 parche.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse en tareas downstream (clasificación de patologías, sueño, decodificación cognitiva) mediante sondas lineales o fine-tuning. Con 12,69 M de parámetros, es deliberadamente compacto: el objetivo del trabajo es aislar el efecto de la geometría de enmascaramiento, no maximizar el tamaño.

Es relevante porque publica los pesos intermedios de cada época (1 a 10), permite cualquier montaje de electrodos y sigue un protocolo de evaluación estandarizado (OpenEEGBench) con 12 datasets y 5 semillas, lo que facilita la reproducibilidad. No obstante, el propio autor recomienda la variante r = 9 cm, L = 2, no esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; preentrenamiento JEPA (predictor + profesor EMA) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de EEG segmentada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); longitud total no especificada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (codificador); checkpoints intermedios en `epoch_01/` a `epoch_09/` |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que opera sobre parches temporales de EEG: la señal se muestrea a 200 Hz y se corta en parches de 1 segundo (200 muestras) con 20 muestras de solapamiento. Un tokenizador de parches (`feature_encoder.*`) proyecta cada parche junto con la posición 3D del canal (en metros) a un espacio latente, lo que hace al modelo agnóstico al montaje: admite cualquier número y disposición de electrodos siempre que cada canal tenga coordenadas. El cuerpo transformer (`model.*`) procesa la secuencia resultante.

El preentrenamiento usa JEPA (joint-embedding predictive architecture): un predictor transforma el contexto del codificador en los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. La máscara de este modelo tiene radio espacial de 6 cm y longitud temporal de 1 parche, con `pct_unmasked = 0.45`. Se entrenó durante 10 épocas en 2 GPU H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, weight decay 0,01. Los datos son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El repo publica los checkpoints de fin de época 1 a 9 además del final (época 10).

## Capacidades

- Extracción de características (feature extraction) de señales EEG en crudo, con pipeline declarado `feature-extraction`.
- Representaciones contextuales invariantes al montaje: acepta cualquier conjunto de canales con posición 3D.
- Aprendizaje autosupervisado sin etiquetas; útil como backbone congelado para sondas lineales.
- Evaluación y fine-tuning integrados con OpenEEGBench mediante `PretrainedBackbone`.
- Escalado de entrada incorporado (factor 1e+06 y normalización `median_std_clip` con recorte en σ = 15); no requiere estandarización previa.
- Checkpoints intermedios por época para estudiar dinámicas de entrenamiento o seleccionar el mejor punto.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señales fisiológicas.

## Casos de uso

- Detección de anomalías epileptiformes: con el codificador congelado y una sonda ridge se obtiene 0,902 de balanced accuracy en chbmit, suficiente para un sistema de triaje que priorice segmentos para revisión médica.
- Clasificación de estados de sueño: 0,685 en isruc-sleep con sonda lineal; sirve como extractor en pipelines de polisomnografía que necesiten reducir anotación manual.
- Detección de eventos adversos en EEG (tuev): 0,916 de balanced accuracy, útil para monitorización continua en UCI con un clasificador ligero sobre las características.
- Cribado de depresión a partir de EEG (mdd_mumtaz2016): 0,863 de balanced accuracy como señal preliminar en estudios clínicos, siempre con validación adicional.
- Decodificación cognitiva en investigación (arithmetic_zyma2019): 0,722 de balanced accuracy para estudiar carga mental en interfaces cerebro-computador.
- Análisis de normalidad/anormalidad en tuab: 0,810 de balanced accuracy como extractor en herramientas de control de calidad de registros.
- Estudio metodológico de geometrías de enmascaramiento: al compartir receta con otros 57 encoders, permite ablaciones controladas sobre el efecto de r y L en el rendimiento downstream.
- Prototipado rápido en entornos con pocos recursos: 12,69 M de parámetros y 0,5 GB de repo hacen viable la inferencia en CPU o GPU de gama baja.

## Benchmarks y rendimiento

Resultados publicados por el autor en OpenEEGBench con codificador congelado y sonda ridge (12 datasets × 5 semillas; balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,722 ± 0,037 | 5 |
| bcic2020-3 | balanced acc. | 0,266 ± 0,018 | 5 |
| bcic2a | balanced acc. | 0,464 ± 0,020 | 5 |
| chbmit | balanced acc. | 0,902 ± 0,009 | 5 |
| faced | balanced acc. | 0,272 ± 0,010 | 5 |
| isruc-sleep | balanced acc. | 0,685 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,863 ± 0,001 | 5 |
| physionet | balanced acc. | 0,545 ± 0,012 | 5 |
| seed-v | balanced acc. | 0,300 ± 0,002 | 5 |
| seed-vig | R² | -0,179 ± 0,009 | 5 |
| tuab | balanced acc. | 0,810 ± 0,014 | 5 |
| tuev | balanced acc. | 0,916 ± 0,021 | 5 |

No se han publicado en la informacion disponible comparaciones numéricas directas con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el codificador de 12,69 M de parámetros; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento usó 2 × H100 pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con `safetensors` y el paquete `eeg-fm-masking`; integración con OpenEEGBench para evaluación. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L1 (este) | 12,69 M | parches de 1 s a 200 Hz, montaje libre | ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la informacion | misma receta, r = 9 cm, L = 2 | recomendado por el autor; cifras no proporcionadas | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la informacion | misma receta, marco MAE, r = 9 cm, L = 2 | recomendado por el autor; cifras no proporcionadas | CC-BY-4.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros modelos fundacionales de EEG (por ejemplo, de otras familias) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El autor recomienda explícitamente las variantes r = 9 cm, L = 2; este checkpoint no es la configuración óptima del estudio.
- Rendimiento bajo en varios datasets: bcic2020-3 (0,266), faced (0,272) y seed-v (0,300) quedan cerca del azar en tareas multiclase, y seed-vig presenta R² negativo (-0,179), es decir, peor que predecir la media.
- Entrenado solo con el subconjunto de licencia abierta de REVE (323 grabaciones); puede no cubrir la diversidad de poblaciones, equipos y patologías.
- Requiere datos a 200 Hz exactos y en voltios; un preprocesado distinto (otra frecuencia, otra escala) invalida las representaciones.
- Necesita posiciones 3D de los canales en metros; montajes sin coordenadas no son utilizables.
- No incluye el predictor JEPA ni el profesor EMA: solo se distribuye el codificador, por lo que no se puede reanudar el preentrenamiento tal cual.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos en clasificación clínica; no debe usarse como herramienta diagnóstica sin validación.
- Sesgos demográficos y de adquisición no documentados en la información disponible.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT. Verificar la atribución de los datos REVE subyacentes.
- El número de descargas (12) y likes (0) indica adopción muy temprana; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L1
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/p42catef
- Variante recomendada JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
