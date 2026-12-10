# PierreGtch/eeg-fm-masking_jepa_rone_L16

## Resumen

`eeg-fm-masking_jepa_rone_L16` es un codificador de electroencefalografía (EEG) preentrenado de forma auto-supervisada, desarrollado por Pierre Guetschel (PierreGtch) en el marco del paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje (MAE y JEPA). Este checkpoint concreto corresponde al marco JEPA con radio espacial de un canal y longitud temporal de 16 parches.

El modelo no es un generador de texto ni un LLM: es un extractor de características para señales EEG. Recibe ventanas multicanal con posiciones 3D de electrodos y produce embeddings contextuales que se usan como entrada congelada para sondas lineales (ridge) o para fine-tuning en tareas downstream de OpenEEGBench. Con 12,69 millones de parámetros y un encoder transformer sobre parches de 1 segundo, está pensado para investigación en neurotecnología y decodificación cerebral, no para despliegue conversacional.

Su relevancia actual radica en que permite estudiar empíricamente cómo afecta la geometría de enmascaramiento al rendimiento de los foundation models de EEG, un área donde las arquitecturas se están estandarizando rápidamente. La licencia CC-BY-4.0 sobre los pesos y el uso de un subconjunto de datos con licencia abierta (323 grabaciones de REVE) facilitan la redistribución y la reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder sobre parches de EEG (patch tokeniser + transformer); preentrenamiento JEPA con predictor y teacher EMA |
| Parámetros totales | 12.692.096 (12,69 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | parches de 1 s (200 muestras a 200 Hz, solapamiento de 20 muestras); longitud temporal de máscara L = 16 parches; ventana total dependiente de `n_times` |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (señal EEG, no texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/` … `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA (joint-embedding predictive architecture) aplicada a EEG. Un tokenizador de parches convierte la señal en fragmentos de 1 segundo (200 muestras a 200 Hz con solapamiento de 20 muestras); el encoder transformer procesa los parches no enmascarados y un predictor proyecta las representaciones de contexto hacia los embeddings que un teacher EMA genera para los parches enmascarados. A diferencia de MAE, no se reconstruye la señal original ni se aplica regularizador de varianza/covarianza. La geometría de enmascaramiento de este checkpoint es radio espacial r = un canal y longitud temporal L = 16 parches, con `pct_unmasked = 0.45`.

El preentrenamiento usa el subconjunto con licencia abierta del corpus REVE (323 grabaciones), durante 10 épocas en 2 GPU H100 con batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. El repositorio incluye solo el encoder (tokenizador `feature_encoder.*` y transformer `model.*`); el predictor JEPA y el teacher EMA no se publican. Se incluyen checkpoints intermedios de las épocas 1 a 9, lo que permite estudiar la dinámica de entrenamiento.

## Capacidades

- Extracción de características de señales EEG multicanal con independencia de montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.
- Generación de embeddings contextuales por ventana temporal, aptos para sondas lineales (ridge) o fine-tuning supervisado.
- Preentrenamiento auto-supervisado que no requiere etiquetas para la fase de representación.
- Entrada escalada internamente: el wrapper aplica factor 1e+06 y normalización `median_std_clip` con clip en σ = 15, por lo que no debe estandarizarse la señal previamente.
- Soporte de evaluación integrada con OpenEEGBench mediante `PretrainedBackbone`.
- No soporta tool calling, function calling, agentes, generación de texto, visión, audio ni capacidades multilingües: es un modelo unimodal de señal fisiológica.

## Casos de uso

- Clasificación de estados cognitivos: usar el encoder congelado y una sonda ridge sobre las características contextuales para tareas como aritmética mental (dataset arithmetic_zyma2019), donde el modelo alcanza 0,752 de balanced accuracy.
- Detección de anomalías epilépticas: aplicar el encoder a registros CHB-MIT y entrenar un clasificador ligero para identificar segmentos con actividad ictal (0,841 de balanced accuracy con sonda ridge).
- Monitorización del sueño: extraer embeddings de registros ISRUC-Sleep y clasificar fases del sueño con un cabezal supervisado pequeño, aprovechando la ventana de 1 s por parche.
- Detección de depresión a partir de EEG en reposo: usar las representaciones congeladas sobre el dataset mdd_mumtaz2016 (0,841 de balanced accuracy) como base para estudios clínicos exploratorios.
- Investigación en geometrías de enmascaramiento: comparar este checkpoint con los otros 57 de la familia para aislar el efecto del radio espacial y la longitud temporal en el rendimiento downstream.
- Preentrenamiento como inicialización para fine-tuning en dominios con pocos datos etiquetados: cargar los pesos del encoder y ajustar con un cabezal específico cuando el dataset objetivo tiene cientos, no miles, de ensayos.
- Extracción de características en pipelines de neurotecnología en tiempo casi real: al ser un modelo de 12,69 M de parámetros, la inferencia por ventana de 1 s es ligera y puede integrarse en sistemas de adquisición con GPU de gama media.

## Benchmarks y rendimiento

Resultados publicados en la model card con encoder congelado y sonda ridge sobre características contextuales aplanadas (12 datasets × 5 semillas; balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,752 ± 0,012 | 5 |
| bcic2020-3 | balanced acc. | 0,272 ± 0,011 | 5 |
| bcic2a | balanced acc. | 0,381 ± 0,017 | 5 |
| chbmit | balanced acc. | 0,841 ± 0,067 | 5 |
| faced | balanced acc. | 0,254 ± 0,004 | 5 |
| isruc-sleep | balanced acc. | 0,676 ± 0,004 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,841 ± 0,005 | 5 |
| physionet | balanced acc. | 0,474 ± 0,006 | 5 |
| seed-v | balanced acc. | 0,306 ± 0,002 | 5 |
| seed-vig | R² | -0,310 ± 0,011 | 5 |
| tuab | balanced acc. | 0,802 ± 0,011 | 5 |
| tuev | balanced acc. | 0,938 ± 0,022 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha; el paper de referencia incluye la comparación entre las 58 configuraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento para el encoder de 12,69 M de parámetros; el tamaño total del repo es de 0,5 GB incluyendo checkpoints intermedios.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento original usó 2 × H100, pero la inferencia y el fine-tuning de sondas caben en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX 3060 o superior, e incluso en GPUs integradas para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench vía `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que están orientados a LLMs.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por ventana en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rone_L16 (este) | 12,69 M | parches de 1 s, L = 16 | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en esta ficha (misma familia) | parches de 1 s, L = 2 | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en esta ficha (misma familia) | parches de 1 s, L = 2 | JEPA | CC-BY-4.0 | Hugging Face |

Las alternativas directas son los otros 57 checkpoints de la misma colección, entrenados con receta idéntica y variando solo la geometría de enmascaramiento; el paper recomienda r = 9 cm y L = 2. No se dispone en la información proporcionada de comparación con foundation models de EEG de otros autores (por ejemplo, arquitecturas basadas en transformers con enmascaramiento continuo), por lo que esa comparativa queda como no disponible.

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: no produce texto, código ni respuestas; solo embeddings de señal EEG.
- El repositorio contiene únicamente el encoder; el predictor JEPA y el teacher EMA no se distribuyen, lo que impide reproducir el preentrenamiento completo a partir de estos pesos.
- Los resultados downstream son dispares: tareas como `seed-vig` (R² = -0,310) o `faced` (0,254) muestran rendimiento pobre con sonda ridge congelada, lo que sugiere que la transferencia lineal no es universal.
- Requisitos de entrada estrictos: 200 Hz de muestreo, unidades en voltios, posiciones de canal en metros y escalado interno; preprocesar la señal de forma distinta degrada el rendimiento sin aviso.
- El modelo es agnóstico al montaje, pero necesita posición 3D para cada canal; canales sin localización válida no pueden procesarse.
- Riesgo de sobreajuste en datasets pequeños al hacer fine-tuning completo, dado el tamaño moderado del encoder y la variabilidad entre sujetos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el código es MIT y los datos de preentrenamiento provienen de un subconjunto con licencia abierta de REVE; conviene verificar las condiciones de los datasets downstream.
- No hay información publicada sobre sesgos demográficos, de género o de patología en el corpus de preentrenamiento; la generalización clínica no está validada.
- El checkpoint evaluado es el de la época 10; los intermedios existen pero no se han evaluado en el paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/e76drwsj
- Checkpoint recomendado por el paper (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado por el paper (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
