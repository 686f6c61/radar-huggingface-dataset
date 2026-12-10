# PierreGtch/eeg-fm-masking_jepa_r6cm_L33

## Resumen

eeg-fm-masking_jepa_r6cm_L33 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel dentro de una familia de 58 modelos entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento. El modelo forma parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487) y se distribuye como extractor de características con pipeline `feature-extraction`.

Se trata de un modelo JEPA (joint-embedding predictive architecture): un predictor proyecta las representaciones del contexto hacia los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. El codificador tiene 12,69 millones de parámetros y procesa señales a 200 Hz cortadas en parches de 1 segundo (200 muestras con solapamiento de 20 muestras).

Este checkpoint concreto corresponde a la celda de radio espacial r = 6 cm y longitud temporal L = 33 parches, con `pct_unmasked = 0.45`. No es la configuración recomendada por los autores (que aconsejan r = 9 cm, L = 2), sino una de las variantes del barrido experimental. Es relevante como pieza de un estudio sistemático sobre geometría de enmascaramiento en modelos fundacionales de EEG, y como encoder ligero y agnóstico de montaje para tareas downstream de clasificación y regresión sobre señales cerebrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (joint-embedding predictive architecture); codificador transformer con tokenizador de parches |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras, solapamiento de 20); longitud máxima no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de señales EEG, no lingüístico) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 200 Hz |
| Unidades de entrada | voltios (escalado interno factor 1e+06 y `median_std_clip` con σ = 15) |
| Posiciones de canales | metros (MNE `info["chs"][i]["loc"][:3]`) |
| Framework | JEPA |
| Radio espacial de mascara (r) | 6 cm |
| Longitud temporal de mascara (L) | 33 parches |
| `pct_unmasked` | 0.45 |
| Checkpoint publicado | fin de época 10 de 10 (épocas 1-9 en subcarpetas `epoch_01/` … `epoch_09/`) |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que opera sobre parches temporales de 1 segundo de señal EEG, con un tokenizador (`feature_encoder.*`) que proyecta cada parche junto con información de posición 3D de los canales. La arquitectura es agnóstica de montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición tridimensional en metros. El preentrenamiento sigue el esquema JEPA: un predictor mapea las representaciones del contexto a los embeddings producidos por un profesor EMA para los parches enmascarados, sin regularización de varianza/covarianza. Los pesos publicados contienen únicamente el codificador estudiante (tokenizador más transformer), que es exactamente lo evaluado en el paper; el predictor y el profesor EMA no se incluyen.

Los datos de preentrenamiento corresponden al subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El entrenamiento se ejecutó durante 10 épocas en 2 × H100, con batch size de 600 por GPU, learning rate de 0.00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0.01. La innovación metodológica no está en la arquitectura sino en el diseño experimental: 58 encoders con receta idéntica que difieren solo en la geometría de enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 frameworks). La celda r = all, L = 33 no existe porque enmascararía la ventana completa.

## Capacidades

- Extracción de características de señales EEG a 200 Hz con ventanas segmentadas en parches de 1 s.
- Codificación contextual de series temporales multicanal con posiciones 3D de electrodos.
- Agnóstico de montaje: funciona con cualquier número y conjunto de canales con posición 3D.
- Soporte de evaluación frozen encoder + sonda ridge (regresión/clasificación) sobre características contextuales aplanadas.
- Clasificación de tareas EEG diversas: aritmética mental, imaginación motora, detección de convulsiones, sueño, detección de artefactos, estados de reposo.
- Regresión sobre señales EEG (por ejemplo, estimación de edad en `seed-vig`).
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de crisis epilépticas: el modelo obtiene 0.842 de balanced accuracy en `chbmit` con encoder congelado y sonda ridge, por lo que puede usarse como extractor de características en pipelines de monitorización de EEG clínico o ambulatorio.
- Clasificación de estados de sueño: con 0.705 en `isruc-sleep`, sirve como base para sistemas de estadificación automática del sueño a partir de registros polisomnográficos.
- Detección de depresión a partir de EEG: 0.850 en `mdd_mumtaz2016`, útil como componente de herramientas de cribado asistido en investigación clínica.
- Detección de artefactos en EEG: 0.916 en `tuev`, adecuado para módulos de limpieza y control de calidad previos a análisis posteriores.
- Investigación en interfaces cerebro-computador: como encoder congelado para comparar geometrías de enmascaramiento o como inicialización para fine-tuning en tareas de imaginación motora (0.405 en `bcic2a`).
- Estudios de ablación metodológica: al formar parte de una familia de 58 modelos con la misma receta, permite aislar el efecto de la geometría de enmascaramiento en el rendimiento downstream.
- Extracción de embeddings para análisis exploratorio: las características contextuales pueden alimentar clustering, visualización o modelos supervisados ligeros sobre señales EEG heterogéneas.

## Benchmarks y rendimiento

Resultados publicados por el autor en OpenEEGBench con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificación, R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0.662 ± 0.019 | 5 |
| bcic2020-3 | balanced acc. | 0.266 ± 0.015 | 5 |
| bcic2a | balanced acc. | 0.405 ± 0.008 | 5 |
| chbmit | balanced acc. | 0.842 ± 0.050 | 5 |
| faced | balanced acc. | 0.269 ± 0.005 | 5 |
| isruc-sleep | balanced acc. | 0.705 ± 0.003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0.850 ± 0.016 | 5 |
| physionet | balanced acc. | 0.517 ± 0.012 | 5 |
| seed-v | balanced acc. | 0.302 ± 0.002 | 5 |
| seed-vig | R² | -0.280 ± 0.015 | 5 |
| tuab | balanced acc. | 0.789 ± 0.012 | 5 |
| tuev | balanced acc. | 0.916 ± 0.023 | 5 |

No se han publicado en la información disponible comparaciones numéricas directas frente a otros modelos en esta ficha; el paper de referencia contiene el barrido completo de las 58 configuraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamaño del codificador (12,69 M de parámetros, ~50 MB en fp32 y ~25 MB en fp16), más el coste de activaciones según la longitud de la ventana y el número de canales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento original usó 2 × H100, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con suficiente memoria para las activaciones (por ejemplo, RTX 3060, RTX 4090), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch nativo con el wrapper `ContextualEncoderBenchmarkWrapper` del repositorio `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se han publicado variantes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L33 (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en esta ficha | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face (configuración recomendada por los autores) |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en esta ficha | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face (configuración recomendada por los autores) |
| Resto de la familia (58 encoders) | receta idéntica | misma entrada | MAE / JEPA | CC-BY-4.0 | Colección de Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de otros autores (por ejemplo, otros encoders preentrenados sobre corpus EEG); indica "no disponible".

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por los autores: el paper aconseja r = 9 cm y L = 2, por lo que su uso en producción debería justificarse frente a esas variantes.
- Los pesos publicados contienen solo el codificador estudiante; el predictor JEPA y el profesor EMA no se incluyen, lo que impide reanudar el preentrenamiento tal cual.
- El rendimiento es muy desigual entre tareas: 0.916 en `tuev` frente a 0.266 en `bcic2020-3` o 0.269 en `faced`, y R² negativo (-0.280) en `seed-vig`, lo que indica que la regresión sobre esa tarea no funciona con esta configuración.
- Requiere entrada a 200 Hz exactos, en voltios y con posiciones de canal en metros; no debe estandarizarse previamente porque el wrapper aplica su propio escalado.
- La evaluación downstream se hizo con encoder congelado y sonda ridge; el rendimiento con fine-tuning completo no está documentado en la información disponible.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de predicciones poco calibradas fuera de la distribución de entrenamiento (323 grabaciones del subconjunto abierto de REVE).
- Licencia CC-BY-4.0 en los pesos y MIT en el código: permite uso comercial con atribución, pero conviene verificar las condiciones de los datasets de origen.
- Sesgos conocidos: no documentados en la información disponible; la composición del corpus REVE puede introducir sesgos demográficos o de montaje no caracterizados.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L33
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/4jsjobya
