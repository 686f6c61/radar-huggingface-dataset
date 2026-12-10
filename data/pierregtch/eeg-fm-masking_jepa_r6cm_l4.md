# PierreGtch/eeg-fm-masking_jepa_r6cm_L4

## Resumen

`eeg-fm-masking_jepa_r6cm_L4` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo pertenece a una familia de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de preentrenamiento (MAE y JEPA). Este checkpoint concreto corresponde a JEPA con radio espacial de 6 cm y longitud temporal de 4 parches.

Se trata de un transformer de 12,69 millones de parámetros que procesa señales EEG a 200 Hz, cortadas en parches de 1 segundo (200 muestras) con solapamiento de 20 muestras. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros. Esto lo hace especialmente versátil frente a otros modelos EEG que exigen montajes fijos.

Su relevancia radica en que forma parte de un estudio que responde a una pregunta metodológica concreta: qué geometría de enmascaramiento funciona mejor para modelos fundacionales de EEG. El paper recomienda r = 9 cm y L = 2, por lo que este checkpoint (r = 6 cm, L = 4) no es el de mejor rendimiento de la familia, pero sí un punto de comparación útil. Los pesos se distribuyen bajo CC-BY-4.0, lo que permite su redistribución y uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; preentrenamiento JEPA (joint-embedding predictive architecture) |
| Parámetros totales | 12.692.096 (solo encoder) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; procesa ventanas de parches de 1 s (200 muestras) con solapamiento de 20 muestras |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (encoder únicamente: `feature_encoder.*` + `model.*`) |

## Arquitectura y entrenamiento

El encoder combina un tokenizador de parches (`feature_encoder.*`) con un transformer (`model.*`). El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado por el encoder a los embeddings que un teacher EMA produce para los parches enmascarados, sin regularizador de varianza/covarianza. La máscara se define por un radio espacial de 6 cm y una longitud temporal de 4 parches, con `pct_unmasked = 0.45`.

El entrenamiento usó el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), lo que permite redistribuir los pesos. La receta: 10 épocas, 2 × H100, batch de 600 por GPU, learning rate 0.00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, weight decay 0.01. El checkpoint publicado corresponde al final de la época 10 (el evaluado en el paper); las épocas 1–9 están en subcarpetas `epoch_01/` … `epoch_09/`. El repo incluye solo el encoder estudiantil; el predictor JEPA y el teacher EMA no se distribuyen.

## Capacidades

- Extracción de características (feature extraction) de señales EEG: es la tarea principal del pipeline declarado.
- Procesamiento agnóstico al montaje: acepta cualquier número y conjunto de canales con posición 3D en metros.
- Manejo de señales a 200 Hz con normalización interna (factor 1e+06 y escalado `median_std_clip` con clip en σ = 15); no requiere estandarización previa.
- Evaluación con encoder congelado y sonda ridge sobre características contextuales aplanadas (clasificación y regresión).
- Ajuste fino mediante OpenEEGBench (`PretrainedBackbone`).
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un modelo específico de EEG.
- Capacidades multilingües: no aplica.

## Casos de uso

- Clasificación de estados de sueño: con el encoder congelado y una sonda ridge se obtiene un balanced accuracy de 0,697 ± 0,003 en el dataset isruc-sleep, suficiente para prototipos de scoring automático de sueño.
- Detección de crisis epilépticas: el modelo alcanza 0,916 ± 0,019 en chbmit, lo que lo hace adecuado como extractor de características en pipelines de monitorización de pacientes.
- Detección de anomalías en EEG clínico: 0,824 ± 0,003 en tuab sugiere utilidad para cribado de EEG anormal frente a normal en entornos de triaje.
- Clasificación de eventos en EEG (tuev): 0,909 ± 0,005 permite integrar el encoder en sistemas de etiquetado automático de eventos epileptiformes.
- Investigación en depresión: 0,847 ± 0,003 en mdd_mumtaz2016 lo hace útil como extractor en estudios de biomarcadores EEG de trastorno depresivo mayor.
- Benchmarking metodológico: sirve como punto de comparación controlado frente a los otros 57 encoders de la familia para estudiar el efecto de la geometría de enmascaramiento.
- Transferencia a nuevos montajes: al ser agnóstico al montaje, puede aplicarse a datos de equipos con configuraciones de canales distintas sin reentrenamiento del tokenizador.

## Benchmarks y rendimiento

Resultados downstream con encoder congelado y sonda ridge sobre características contextuales aplanadas (OpenEEGBench, 12 datasets × 5 semillas; balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,652 ± 0,010 | 5 |
| bcic2020-3 | balanced acc. | 0,271 ± 0,007 | 5 |
| bcic2a | balanced acc. | 0,447 ± 0,018 | 5 |
| chbmit | balanced acc. | 0,916 ± 0,019 | 5 |
| faced | balanced acc. | 0,275 ± 0,013 | 5 |
| isruc-sleep | balanced acc. | 0,697 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,847 ± 0,003 | 5 |
| physionet | balanced acc. | 0,553 ± 0,007 | 5 |
| seed-v | balanced acc. | 0,311 ± 0,003 | 5 |
| seed-vig | R² | −0,231 ± 0,013 | 5 |
| tuab | balanced acc. | 0,824 ± 0,003 | 5 |
| tuev | balanced acc. | 0,909 ± 0,005 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros, los pesos ocupan del orden de 50 MB en fp32 y unos 25 MB en fp16, más activaciones según la longitud de la ventana y el número de canales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento original usó 2 × H100, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2–4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo mediante `ContextualEncoderBenchmarkWrapper` y `open_eeg_bench`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r6cm_L4 (este) | 12,69 M | Parches de 1 s a 200 Hz, agnóstico al montaje | chbmit 0,916; tuev 0,909; tuab 0,824 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | Igual receta, geometría r = 9 cm, L = 2 | Recomendado por el paper (mejor geometría) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | Igual receta, marco MAE, r = 9 cm, L = 2 | Recomendado por el paper (mejor geometría, marco MAE) | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten receta de entrenamiento y corpus; solo difieren en el marco (JEPA vs. MAE) y la geometría de la máscara. El paper concluye que r = 9 cm y L = 2 son la configuración recomendada, por lo que los checkpoints `r9cm_L2` son preferibles frente a este `r6cm_L4` para uso general.

## Limitaciones y advertencias

- Este checkpoint no es el recomendado por el paper: la geometría óptima es r = 9 cm, L = 2; úsese preferentemente `eeg-fm-masking_mae_r9cm_L2` o `eeg-fm-masking_jepa_r9cm_L2`.
- Solo se distribuye el encoder; el predictor JEPA y el teacher EMA no están incluidos, por lo que no es posible reproducir el preentrenamiento completo desde este repo.
- Requiere datos a 200 Hz exactos y posiciones de canal en metros; un preprocesado incorrecto (por ejemplo, estandarizar antes de pasar los datos) degrada el rendimiento, ya que el wrapper aplica su propia normalización.
- Rendimiento bajo en varios datasets: bcic2020-3 (0,271), faced (0,275) y seed-v (0,311) están cerca del azar, y seed-vig presenta R² negativo (−0,231), lo que indica que el modelo no captura bien esa tarea.
- Riesgo de sobreajuste a la distribución del corpus REVE; la generalización a otros equipos, poblaciones o patologías no está garantizada.
- Sesgos demográficos y clínicos potenciales derivados de la composición del corpus de preentrenamiento (no documentada en detalle en la información disponible).
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT. Verificar los términos de los datasets subyacentes si se redistribuyen derivados.
- No es un modelo generativo ni conversacional: no debe emplearse para tareas de texto, tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r6cm_L4
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r9cm, L2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r9cm, L2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/fyxl8ibt
