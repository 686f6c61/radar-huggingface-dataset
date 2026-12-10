# PierreGtch/eeg-fm-masking_mae_r12cm_L33

## Resumen

`eeg-fm-masking_mae_r12cm_L33` es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) por Pierre Guetschel (usuario PierreGtch). Forma parte de un estudio sistemático de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de trabajo. Este modelo concreto corresponde a la celda con radio espacial de 12 cm y longitud temporal de 33 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de sueño, detección de anomalías, decodificación de potenciales, etc.). Con 12,69 millones de parámetros, es un modelo compacto que cabe holgadamente en cualquier GPU de consumo y está pensado para evaluación vía OpenEEGBench.

Es relevante ahora porque el paper asociado (arXiv:2609.33487) investiga qué geometría de enmascaramiento funciona mejor para modelos fundacionales de EEG, un área emergente con pocos estudios controlados. Este checkpoint es una de las celdas intermedias del grid y el propio autor recomienda otras configuraciones (r = 9 cm, L = 2) como las de mejor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors de precisión original) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (codificador únicamente; decodificador MAE no incluido) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: un tokenizador de parches (`feature_encoder.*`) convierte la señal EEG en tokens y un transformer (`model.*`) procesa los parches no enmascarados; un decodificador ligero (no distribuido en el repo) reconstruye la señal cruda de los parches enmascarados durante el preentrenamiento. La geometría de enmascaramiento es el eje del estudio: radio espacial r = 12 cm y longitud temporal L = 33 parches, con un parámetro `pct_unmasked` de 0,45. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

El preentrenamiento usó el subconjunto con licencia abierta del corpus REVE (323 grabaciones), con 10 épocas en 2 GPU H100, tamaño de lote de 600 por GPU, tasa de aprendizaje 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de peso 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 están en subcarpetas `epoch_01/` a `epoch_09/`. La entrada debe estar en voltios a 200 Hz; el wrapper aplica internamente un factor de 1e+06 y un escalado `median_std_clip` con recorte en σ = 15, por lo que no hay que estandarizar los datos previamente.

## Capacidades

- Extracción de características de señales EEG multicanal con montaje arbitrario (cualquier número y disposición de electrodos con posición 3D).
- Representaciones contextuales a partir de parches de 1 s con solapamiento, adecuadas para tareas de clasificación y regresión downstream.
- Evaluación con codificador congelado y sonda ridge sobre características aplanadas, integrada en OpenEEGBench.
- Ajuste fino opcional sobre tareas específicas mediante la clase `PretrainedBackbone`.
- Manejo de datos en unidades físicas (voltios) y escalado interno, lo que simplifica el preprocesado.
- No soporta tool calling, agentes, generación de texto, visión ni audio; es un modelo puramente de representación de señales fisiológicas.
- Multilingüismo: no aplica.

## Casos de uso

- Clasificación de estados de sueño: congelar el codificador y entrenar una sonda ridge sobre las características para las etapas de sueño del dataset isruc-sleep, donde el modelo alcanza 0,704 de exactitud balanceada. Útil para pipelines de polisomnografía automatizada.
- Detección de crisis epilépticas: usar las representaciones como entrada a un clasificador sobre chbmit (0,806 de exactitud balanceada) para sistemas de alerta en monitorización de larga duración.
- Detección de anomalías en EEG clínico: aplicar el codificador a registros de tuab (0,806) como etapa de cribado previo a la revisión por especialistas.
- Decodificación cognitiva en interfaces cerebro-computador: extraer características de bcic2a y bcic2020-3 para experimentos de imaginación motora, aunque con rendimiento moderado (0,441 y 0,283) que exige ajuste fino.
- Investigación en biomarcadores de depresión: emplear las representaciones sobre mdd_mumtaz2016 (0,842) como base para estudios comparativos de biomarcadores electrofisiológicos.
- Clasificación de eventos en tuev (0,924) para segmentación y etiquetado automático de registros EEG en entornos de investigación.
- Punto de partida para experimentos de geometría de enmascaramiento: comparar este checkpoint con las otras 57 variantes del mismo grid para estudiar el efecto del radio espacial y la longitud temporal en el rendimiento downstream.

## Benchmarks y rendimiento

Resultados del paper con codificador congelado y sonda ridge (12 datasets, 5 semillas; exactitud balanceada en clasificación, R² en seed-vig):

| Dataset | Metrica | Puntuacion (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,733 ± 0,003 |
| bcic2020-3 | balanced acc. | 0,283 ± 0,019 |
| bcic2a | balanced acc. | 0,441 ± 0,009 |
| chbmit | balanced acc. | 0,806 ± 0,042 |
| faced | balanced acc. | 0,321 ± 0,004 |
| isruc-sleep | balanced acc. | 0,704 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,842 ± 0,015 |
| physionet | balanced acc. | 0,581 ± 0,004 |
| seed-v | balanced acc. | 0,288 ± 0,002 |
| seed-vig | R² | -0,196 ± 0,027 |
| tuab | balanced acc. | 0,806 ± 0,016 |
| tuev | balanced acc. | 0,924 ± 0,027 |

No se han publicado en la información disponible comparaciones numéricas directas con otros modelos fundacionales de EEG.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (12,69 M de parámetros, aproximadamente 50 MB de pesos); el repo ocupa 0,5 GB incluyendo los checkpoints intermedios.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó 2 × H100, pero la inferencia y el ajuste de sondas caben en GPU de consumo.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; integración con OpenEEGBench mediante `PretrainedBackbone`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 12,69 M de parámetros, la latencia por ventana de 1 s es previsiblemente de milisegundos en GPU moderna, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r12cm_L33 (este) | 12,69 M | Parches de 1 s a 200 Hz, montaje arbitrario | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | Igual receta, geometría r = 9 cm, L = 2 | Recomendado por el paper como mejor configuración | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | Igual receta, marco JEPA, r = 9 cm, L = 2 | Recomendado por el paper como mejor configuración | CC-BY-4.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de otros autores (por ejemplo, arquitecturas basadas en transformers de gran escala); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El repo contiene únicamente el codificador; el decodificador MAE no se distribuye, por lo que no es posible reproducir la tarea de reconstrucción directamente.
- El modelo está entrenado solo con el subconjunto de licencia abierta de REVE (323 grabaciones), lo que puede limitar la generalización frente a modelos entrenados con corpus mayores.
- Rendimiento bajo en varias tareas: bcic2020-3 (0,283), seed-v (0,288) y faced (0,321) están cerca del azar, y seed-vig presenta R² negativo (-0,196), lo que indica que las representaciones no capturan bien esa variable.
- La entrada debe cumplir estrictamente los requisitos: 200 Hz, unidades en voltios y posiciones de canal en metros; cualquier desviación puede degradar los resultados.
- El propio autor recomienda otras configuraciones (r = 9 cm, L = 2) como las de mejor rendimiento, por lo que este checkpoint no es la opción óptima dentro del grid.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar el paper y el modelo; el código está bajo MIT.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de extrapolación incorrecta si se aplica a poblaciones, montajes o tareas fuera de la distribución de entrenamiento.
- No hay información sobre sesgos demográficos o de adquisición en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r12cm_L33
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/7aipvvk5
