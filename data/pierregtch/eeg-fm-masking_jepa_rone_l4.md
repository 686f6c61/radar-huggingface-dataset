# PierreGtch/eeg-fm-masking_jepa_rone_L4

## Resumen

`eeg-fm-masking_jepa_rone_L4` es un codificador de electroencefalografía (EEG) preentrenado mediante aprendizaje autosupervisado, desarrollado por Pierre Guetschel (PierreGtch) en el marco del paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de entrenamiento (MAE y JEPA).

Este checkpoint concreto usa el marco JEPA (joint-embedding predictive architecture): un predictor proyecta el contexto del codificador hacia los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. La geometría de máscara es de un canal (r = one channel) y 4 parches temporales (L = 4), con un 45 % de parches sin enmascarar.

El modelo es relevante porque permite evaluar de forma controlada cómo afecta la geometría de enmascaramiento al rendimiento en tareas EEG downstream, y porque publica pesos redistribuibles (CC-BY-4.0) entrenados sobre un subconjunto abierto del corpus REVE. Con 12,69 M de parámetros en el codificador, es un modelo ligero pensado para extracción de características congeladas y ajuste fino posterior, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser + transformer); preentrenamiento JEPA con profesor EMA y predictor |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada segmentada en parches de 1 s (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (`model.safetensors` en raiz y en `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador consta de un tokenizador de parches (`feature_encoder.*`) que convierte la senal EEG en tokens, seguido de un transformer (`model.*`). El preentrenamiento es JEPA: el estudiante recibe el contexto visible y un predictor mapea sus representaciones a las del profesor EMA sobre los parches enmascarados; no se usa regularizador de varianza/covarianza. El repositorio publica unicamente el codificador estudiante (los tensores exactos evaluados en el paper); el predictor JEPA y el profesor EMA no se incluyen.

Los datos de preentrenamiento son el subconjunto con licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribucion de los pesos. El esquema es de 10 epocas en 2 GPU H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, weight decay 0,01. Se publican checkpoints intermedios de las epocas 1 a 9. La entrada requiere 200 Hz, unidades en voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con clip en sigma = 15) y posiciones de canal en metros; el modelo es agnostico al montaje siempre que cada canal tenga posicion 3D.

## Capacidades

- Extraccion de caracteristicas contextuales de senal EEG multicanal con montaje arbitrario.
- Aprendizaje autosupervisado sin etiquetas para representaciones transferibles a tareas downstream.
- Clasificacion y regresion con sonda ridge sobre caracteristicas congeladas (evaluado en 12 datasets de OpenEEGBench).
- Adaptacion por ajuste fino a tareas EEG especificas (aritmetica mental, BCI, deteccion de crisis, sueno, depresion, etc.).
- Robustez a distinto numero y conjunto de canales, siempre que exista posicion 3D por canal.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Deteccion de crisis epilepticas: sobre `chbmit` el codificador congelado alcanza 0,879 de balanced accuracy, por lo que puede usarse como extractor en un pipeline de cribado con sonda ligera.
- Clasificacion de eventos en EEG clinico (`tuev`, 0,915 de balanced accuracy): extraccion de caracteristicas y clasificador ridge para segmentacion de eventos.
- Cribado de depresion a partir de EEG (`mdd_mumtaz2016`, 0,832): uso como backbone congelado en estudios de biomarcadores.
- Monitorizacion de sueno (`isruc-sleep`, 0,666): representaciones para estadiaje con anotaciones parciales.
- Deteccion de anomalias en EEG de superficie (`tuab`, 0,804): base para sistemas de alerta en entornos de registro prolongado.
- Investigacion en interfaces cerebro-computador (`bcic2a`, 0,423; `bcic2020-3`, 0,271): punto de partida reproducible para comparar geometrias de enmascaramiento y estrategias de ajuste.
- Estudios metodologicos de aprendizaje autosupervisado: los 58 checkpoints con receta identica permiten aislar el efecto de la geometria de mascara sobre el rendimiento.

## Benchmarks y rendimiento

Evaluacion en OpenEEGBench con codificador congelado y sonda ridge sobre caracteristicas contextuales aplanadas (12 datasets, 5 semillas). Balanced accuracy para clasificacion, R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,692 ± 0,012 | 5 |
| bcic2020-3 | balanced acc. | 0,271 ± 0,009 | 5 |
| bcic2a | balanced acc. | 0,423 ± 0,005 | 5 |
| chbmit | balanced acc. | 0,879 ± 0,016 | 5 |
| faced | balanced acc. | 0,262 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,666 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,832 ± 0,006 | 5 |
| physionet | balanced acc. | 0,503 ± 0,011 | 5 |
| seed-v | balanced acc. | 0,316 ± 0,001 | 5 |
| seed-vig | R² | -0,362 ± 0,010 | 5 |
| tuab | balanced acc. | 0,804 ± 0,015 | 5 |
| tuev | balanced acc. | 0,915 ± 0,005 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 12,69 M de parametros el codificador ocupa aproximadamente 50 MB en fp32 y unos 25 MB en fp16, mas el coste de activaciones segun la longitud de la ventana EEG.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento original uso 2 x H100, pero la inferencia y el ajuste fino caben en GPU de consumo.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo mediante el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integracion con OpenEEGBench mediante `PretrainedBackbone`. No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rone_L4 (este) | 12,69 M | Parches de 1 s a 200 Hz | JEPA, r = un canal, L = 4 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz | JEPA, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz | MAE, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

Los 58 modelos de la coleccion comparten receta de entrenamiento y solo difieren en la geometria de mascara y el marco (MAE o JEPA), lo que permite comparaciones controladas. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de EEG: no procesa texto, imagen ni audio; no debe evaluarse con metricas de NLP.
- El repositorio contiene solo el codificador; el predictor JEPA y el profesor EMA no se publican, por lo que no es posible reproducir el preentrenamiento completo desde estos pesos.
- Rendimiento desigual entre tareas: `seed-vig` presenta R² negativo (-0,362) y `faced` (0,262) y `bcic2020-3` (0,271) quedan cerca del azar; no es adecuado como solucion universal.
- Requisitos de entrada estrictos: 200 Hz, voltios, posiciones de canal en metros y escalado interno; estandarizar los datos previamente degrada el resultado.
- Entrenado sobre un subconjunto abierto de REVE (323 grabaciones), lo que puede limitar la generalizacion a montajes, poblaciones o equipos no representados.
- Riesgo de sesgo por la composicion del corpus de preentrenamiento; no se documentan analisis de sesgo por edad, sexo o patologia.
- Licencia CC-BY-4.0 permite uso comercial con atribucion; el codigo es MIT. Verificar la atribucion al paper en publicaciones derivadas.
- No se documentan cuantizaciones ni optimizaciones de despliegue; el uso en produccion requiere integrar el wrapper y gestionar el preprocesado de senal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L4
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/km089re9
- Modelo recomendado por el paper (MAE): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado por el paper (JEPA): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
