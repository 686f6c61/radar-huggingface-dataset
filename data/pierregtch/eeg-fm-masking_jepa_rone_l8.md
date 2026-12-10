# PierreGtch/eeg-fm-masking_jepa_rone_L8

## Resumen

`eeg-fm-masking_jepa_rone_L8` es un codificador de electroencefalografía (EEG) preentrenado, desarrollado por Pierre Guetschel (PierreGtch) en el marco del artículo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco JEPA (joint-embedding predictive architecture) con radio espacial de un canal y longitud temporal de 8 parches.

El modelo resuelve el problema de obtener representaciones genéricas y transferibles de señales EEG sin necesidad de etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de estados mentales, detección de anomalías, sueño, etc.). Con 12,69 millones de parámetros, es deliberadamente compacto y agnóstico al montaje: acepta cualquier número y disposición de electrodos siempre que cada canal tenga una posición 3D.

Su relevancia actual radica en que el paper concluye que la geometría de enmascaramiento óptima es r = 9 cm y L = 2, por lo que este checkpoint (r = un canal, L = 8) sirve sobre todo como punto de comparación dentro del estudio sistemático, no como el modelo recomendado para producción. Los pesos se publican bajo CC-BY-4.0 para permitir su redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches, preentrenamiento JEPA (predictor + profesor EMA) |
| Parámetros totales | 12.692.096 (solo codificador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras, solapamiento de 20 muestras); longitud total en parches no disponible explícitamente |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors`, más subcarpetas `epoch_01/` a `epoch_09/`) |
| Frecuencia de muestreo | 200 Hz (obligatoria) |
| Unidades de entrada | voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15) |
| Posiciones de canales | metros (MNE `info["chs"][i]["loc"][:3]`) |
| Marco de preentrenamiento | JEPA con profesor EMA, sin regularizador de varianza/covarianza |
| Radio espacial de máscara (r) | un canal |
| Longitud temporal de máscara (L) | 8 parches |
| `pct_unmasked` | 0,45 |
| Checkpoint publicado | fin de época 10 de 10 (épocas 1–9 en subcarpetas) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) que segmenta la señal en ventanas de 1 segundo a 200 Hz con solapamiento de 20 muestras, y un transformer (`model.*`) que procesa la secuencia de parches. El preentrenamiento sigue el paradigma JEPA: un predictor mapea el contexto del codificador a los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador explícito de varianza/covarianza. El repositorio publica únicamente el codificador estudiante, que es exactamente lo evaluado en el paper; el predictor y el profesor EMA no se incluyen.

El entrenamiento utilizó el subconjunto de licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. La programación fue de 10 épocas sobre 2 GPU H100, con tamaño de lote de 600 por GPU, tasa de aprendizaje 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de peso 0,01. La innovación metodológica no está en el modelo individual sino en el barrido controlado de geometrías de enmascaramiento, que permite aislar el efecto de r y L sobre la calidad de las representaciones.

## Capacidades

- Extracción de características de señales EEG en crudo a 200 Hz, con salida de embeddings contextuales por parche.
- Aprendizaje autosupervisado: no requiere etiquetas para producir representaciones, lo que facilita el ajuste con pocos datos etiquetados.
- Agnóstico al montaje: admite cualquier número y conjunto de canales, siempre que cada uno tenga coordenadas 3D en metros.
- Transferencia a clasificación y regresión downstream mediante sonda ridge sobre características aplanadas (evaluado en 12 conjuntos de OpenEEGBench).
- Soporte de ajuste fino completo o congelado a través de la integración con OpenEEGBench (`PretrainedBackbone`).
- Checkpoints intermedios por época (1 a 9) para estudiar la dinámica de entrenamiento o seleccionar el punto óptimo para una tarea.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un codificador unimodal de EEG.

## Casos de uso

- Detección de anomalías epilépticas: con el codificador congelado y una sonda ridge se alcanza una precisión balanceada de 0,893 en `chbmit`; serviría como extractor en un pipeline de triaje de registros EEG largos.
- Clasificación de estados de sueño: 0,673 de precisión balanceada en `isruc-sleep`, adecuado para segmentar registros nocturnos con un modelo ligero que no requiere reentrenar desde cero.
- Detección de depresión a partir de EEG: 0,847 en `mdd_mumtaz2016`, útil como base para herramientas de cribado asistido con validación clínica posterior.
- Detección de eventos transitorios anómalos: 0,915 en `tuev`, aplicable a la revisión automatizada de registros con artefactos o patrones paroxísticos.
- Investigación en interfaces cerebro-computador: 0,390 en `bcic2a` y 0,269 en `bcic2020-3`, valores bajos que lo hacen más apropiado como línea base comparativa que como solución final.
- Estudio comparativo de geometrías de enmascaramiento: al compartir receta con otros 57 codificadores, permite aislar el efecto de r y L en experimentos controlados.
- Extracción de características para modelos posteriores: sus embeddings contextuales pueden alimentar clasificadores ligeros o servir de inicialización en arquitecturas mayores con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de OpenEEGBench, 5 semillas. Precisión balanceada para clasificación y R² para `seed-vig`.

| Conjunto | Métrica | Puntuación (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | precisión balanceada | 0,687 ± 0,011 |
| bcic2020-3 | precisión balanceada | 0,269 ± 0,028 |
| bcic2a | precisión balanceada | 0,390 ± 0,004 |
| chbmit | precisión balanceada | 0,893 ± 0,012 |
| faced | precisión balanceada | 0,245 ± 0,006 |
| isruc-sleep | precisión balanceada | 0,673 ± 0,004 |
| mdd_mumtaz2016 | precisión balanceada | 0,847 ± 0,004 |
| physionet | precisión balanceada | 0,485 ± 0,003 |
| seed-v | precisión balanceada | 0,308 ± 0,002 |
| seed-vig | R² | -0,261 ± 0,008 |
| tuab | precisión balanceada | 0,809 ± 0,002 |
| tuev | precisión balanceada | 0,915 ± 0,002 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos conjuntos; la comparación interna con los otros 57 codificadores de la familia está en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión nativa para el codificador de 12,69 M de parámetros; el tamaño del repositorio es de 0,5 GB por los checkpoints intermedios.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó 2 × H100, pero la inferencia y el ajuste con sonda ridge caben en hardware mucho menor.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch mediante `ContextualEncoderBenchmarkWrapper`; integración con OpenEEGBench a través de `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eeg-fm-masking_jepa_rone_L8` (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_mae_r9cm_L2` | misma familia (12,69 M) | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_jepa_r9cm_L2` | misma familia (12,69 M) | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |

Los dos modelos con r = 9 cm y L = 2 son los recomendados por el paper. No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada; el paper y el sitio web del proyecto contienen la comparación completa de los 58 codificadores.

## Limitaciones y advertencias

- Este checkpoint no es el recomendado por el paper: la geometría óptima es r = 9 cm y L = 2, por lo que su uso en producción debería justificarse frente a las variantes recomendadas.
- Requiere estrictamente 200 Hz de frecuencia de muestreo y entrada en voltios; no estandarizar previamente los datos, ya que el wrapper aplica su propio escalado.
- Necesita posiciones 3D de los canales en metros; sin ellas el modelo no puede procesar la entrada.
- El repositorio solo contiene el codificador: el predictor JEPA y el profesor EMA no están incluidos, lo que impide reanudar el preentrenamiento tal cual.
- Riesgo de sobreajuste en tareas con pocos datos si se ajusta el modelo completo; la evaluación publicada usa el codificador congelado con sonda ridge.
- Rendimiento bajo en varias tareas: precisión balanceada de 0,245 en `faced`, 0,269 en `bcic2020-3` y R² negativo de -0,261 en `seed-vig`, lo que indica que las representaciones no capturan bien esas tareas.
- Sesgos: no documentados en la información disponible; el corpus REVE y los conjuntos de evaluación pueden introducir sesgos demográficos y de registro.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de preentrenamiento subyacentes.
- Modelo unimodal de EEG: no procesa texto, imagen ni audio, y no dispone de soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L8
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/394mrb8x
