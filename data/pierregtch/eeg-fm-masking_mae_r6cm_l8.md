# PierreGtch/eeg-fm-masking_mae_r6cm_L8

## Resumen

`eeg-fm-masking_mae_r6cm_L8` es un codificador de electroencefalografía (EEG) preentrenado mediante autoaprendizaje supervisado con un esquema de masked autoencoder (MAE). Lo desarrolla Pierre Guetschel como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG, publicado en el paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). El modelo forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de entrenamiento (MAE y JEPA).

La relevancia de este checkpoint concreto, con radio espacial de 6 cm y longitud temporal de 8 parches, es que sirve como punto de comparación dentro del estudio: el paper recomienda sin embargo r = 9 cm y L = 2, disponibles en checkpoints hermanos. El modelo no es un generador de texto ni un LLM: es un extractor de características para señales EEG, pensado para evaluación con encoder congelado y sondas lineales (ridge) sobre el benchmark OpenEEGBench.

Con 12,69 millones de parámetros en el codificador, el modelo es deliberadamente compacto y agnóstico al montaje de electrodos: acepta cualquier número y disposición de canales siempre que cada uno tenga una posición 3D en metros. Los pesos se distribuyen bajo licencia CC-BY-4.0, lo que permite su redistribución y uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con tokenizador de parches (masked autoencoder, MAE) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; entrada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de señales EEG, no lingüístico) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (codificador únicamente; el decodificador MAE no se incluye) |

## Arquitectura y entrenamiento

El modelo es un masked autoencoder: un tokenizador de parches convierte la señal EEG en representaciones, el codificador transformer procesa únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches enmascarados. En este repositorio solo se publican los pesos del codificador (tokenizador `feature_encoder.*` y transformer `model.*`), que son exactamente los tensores cargados en la evaluación downstream del paper. La máscara se define por un radio espacial de 6 cm sobre las posiciones de los electrodos y una longitud temporal de 8 parches, con un parámetro `pct_unmasked` de 0,45.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 registros), lo que permite redistribuir los pesos. El schedule es de 10 épocas sobre 2 × H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 están disponibles en subcarpetas `epoch_01/` a `epoch_09/` con los mismos nombres de claves y el mismo `config.json`. La entrada exige una frecuencia de muestreo de 200 Hz, unidades en voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15) y posiciones de canal en metros.

## Capacidades

- Extracción de características contextuales de señales EEG multicanal, agnóstica al montaje de electrodos.
- Clasificación downstream mediante sonda ridge sobre características congeladas (evaluada en 12 datasets de OpenEEGBench).
- Regresión sobre características EEG (por ejemplo, estimación de edad de vigilancia en `seed-vig`).
- Adaptación por fine-tuning con el wrapper `ContextualEncoderBenchmarkWrapper` y la librería OpenEEGBench.
- Manejo de ventanas de longitud variable en número de canales y de muestras, siempre que cada canal tenga posición 3D.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: es un codificador de señales, no un modelo de lenguaje.

## Casos de uso

- Detección de eventos epilépticos: con un balanced accuracy de 0,826 en `chbmit` usando el encoder congelado, puede integrarse como extractor de características en un pipeline de cribado de crisis epilépticas sobre registros EEG continuos.
- Clasificación de estados de sueño: el 0,663 en `isruc-sleep` permite usar el modelo como base para segmentación automática de fases del sueño en estudios de polisomnografía.
- Detección de anomalías en EEG de superficie: el 0,902 en `tuev` lo hace adecuado como extractor en sistemas de monitorización de eventos paroxísticos.
- Cribado de depresión mayor: el 0,822 en `mdd_mumtaz2016` sugiere utilidad como componente de investigación en biomarcadores EEG de trastornos del estado de ánimo.
- Investigación en interfaces cerebro-computador: el modelo sirve como inicialización para fine-tuning en tareas de imaginación motora, si bien los resultados base en `bcic2a` (0,434) y `bcic2020-3` (0,277) son modestos y requieren ajuste.
- Estudio comparativo de geometrías de enmascaramiento: los 58 checkpoints de la colección permiten a investigadores reproducir el análisis del paper sobre qué geometría de máscara conviene para cada tarea.
- Extracción de embeddings para análisis exploratorio: al ser agnóstico al montaje y compacto (12,69 M de parámetros), puede desplegarse en entornos con recursos limitados para generar representaciones de señales EEG en pipelines de investigación.

## Benchmarks y rendimiento

Resultados downstream con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas (balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,748 ± 0,006 | 5 |
| bcic2020-3 | balanced acc. | 0,277 ± 0,010 | 5 |
| bcic2a | balanced acc. | 0,434 ± 0,016 | 5 |
| chbmit | balanced acc. | 0,826 ± 0,086 | 5 |
| faced | balanced acc. | 0,310 ± 0,007 | 5 |
| isruc-sleep | balanced acc. | 0,663 ± 0,009 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,822 ± 0,005 | 5 |
| physionet | balanced acc. | 0,569 ± 0,006 | 5 |
| seed-v | balanced acc. | 0,289 ± 0,002 | 5 |
| seed-vig | R² | -0,156 ± 0,008 | 5 |
| tuab | balanced acc. | 0,805 ± 0,005 | 5 |
| tuev | balanced acc. | 0,902 ± 0,002 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos fundacionales de EEG en estos mismos datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 12,69 M de parámetros del codificador; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; el entrenamiento original usó 2 × H100.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch mediante el wrapper `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench vía `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r6cm_L8 (este) | 12,69 M | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face (recomendado en el paper) |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face (recomendado en el paper) |

No se dispone en la información proporcionada de comparativas con otros modelos fundacionales de EEG de terceros (por ejemplo, LaBraM o BIOT); indica "no disponible".

## Limitaciones y advertencias

- El checkpoint publicado no incluye el decodificador MAE; solo sirve como codificador de características, no para reconstrucción directa.
- Los resultados en varias tareas son bajos para uso directo en producción: `bcic2020-3` (0,277), `seed-v` (0,289) y `faced` (0,310) están cerca o por debajo de un clasificador trivial en problemas balanceados; `seed-vig` presenta R² negativo (-0,156), lo que indica peor ajuste que la media.
- La varianza en `chbmit` es alta (± 0,086), lo que sugiere sensibilidad al particionado o a la semilla.
- Requiere estrictamente 200 Hz de muestreo, unidades en voltios y posiciones de canal en metros; no aplicar estandarización previa, ya que el wrapper la realiza internamente.
- El modelo es agnóstico al montaje, pero necesita posición 3D para cada canal; canales sin localización no pueden procesarse.
- No es un modelo lingüístico: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código asociado es MIT.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de sobreinterpretar características en dominios EEG distintos a los del corpus REVE.
- Sesgos conocidos: no documentados en la información disponible; el corpus de preentrenamiento es un subconjunto de 323 registros de REVE, por lo que la cobertura poblacional y de equipos puede ser limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r6cm_L8
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/5jxbqr35
