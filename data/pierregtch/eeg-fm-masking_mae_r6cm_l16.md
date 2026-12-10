# PierreGtch/eeg-fm-masking_mae_r6cm_L16

## Resumen

`eeg-fm-masking_mae_r6cm_L16` es un codificador de electroencefalografía (EEG) preentrenado desarrollado por Pierre Guetschel (PierreGtch) como parte del estudio *What masking geometry works best for EEG foundation models?*. No es un modelo de lenguaje, sino un extractor de características para señales cerebrales: transforma ventanas de EEG en representaciones vectoriales que después se usan con sondas ligeras (regresión ridge) o fine-tuning para tareas clínicas y cognitivas.

Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 marcos de preentrenamiento). Este modelo concreto usa un autoencoder enmascarado (MAE) con radio espacial de 6 cm y longitud temporal de 16 parches. Tiene 12,69 M de parámetros en el codificador y trabaja con EEG a 200 Hz, cortado en parches de 1 segundo.

Su relevancia es metodológica: permite aislar el efecto de la estrategia de enmascaramiento sobre la calidad de las representaciones EEG, un aspecto poco explorado en los modelos fundacionales de neuroimagen. Los pesos se publican bajo CC-BY-4.0, lo que facilita su redistribución y uso comercial, y se integran con el benchmark OpenEEGBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador MAE con tokenizador de parches) |
| Parametros totales | 12.692.096 (codificador; el decodificador MAE no se publica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; entrada en parches de 1 s a 200 Hz con solapamiento de 20 muestras, montaje agnóstico |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de senal EEG, no lingueistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (codificador); checkpoints intermedios en subcarpetas `epoch_01` a `epoch_09` |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado (MAE) adaptado a EEG. El codificador recibe únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches ocultos. La tokenización divide la señal en parches de 1 segundo (200 muestras a 200 Hz) con un solapamiento de 20 muestras, y el enmascaramiento se define por dos parámetros: un radio espacial `r = 6 cm` (qué electrodos cercanos se ocultan conjuntamente) y una longitud temporal `L = 16 parches`. El parámetro `pct_unmasked` es 0,45.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para que los pesos puedan redistribuirse. El régimen es de 10 épocas, 2 × H100, batch de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, weight decay 0,01. El modelo publicado corresponde al final de la época 10; las épocas 1 a 9 se incluyen como checkpoints intermedios. El wrapper aplica internamente un factor de escala de 1e+06 (entrada en voltios) y un `median_std_clip` con recorte en σ = 15 por ventana, por lo que no debe estandarizarse la señal de antemano.

## Capacidades

- Extracción de características de EEG para clasificación y regresión downstream con el codificador congelado.
- Aprendizaje autosupervisado mediante reconstrucción de parches enmascarados (marco MAE).
- Independencia de montaje: acepta cualquier número y conjunto de canales, siempre que cada canal tenga una posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`).
- Representaciones contextuales sobre ventanas de EEG a 200 Hz.
- Checkpoints intermedios (épocas 1 a 9) para estudiar la evolución del preentrenamiento.
- Integración con OpenEEGBench mediante `PretrainedBackbone`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales.

## Casos de uso

- Detección de crisis epilépticas: con el codificador congelado y una sonda ridge se obtiene 0,870 de balanced accuracy en chbmit; puede integrarse en pipelines de monitorización continua para priorizar segmentos sospechosos.
- Clasificación de estados de sueño: 0,667 de balanced accuracy en isruc-sleep, útil para herramientas de análisis de polisomnografía que necesiten un extractor ligero y rápido.
- Detección de anomalías en EEG clínico: 0,780 en tuab, aplicable a sistemas de triaje que descarten registros normales antes de la revisión experta.
- Investigación en biomarcadores de depresión: 0,822 en mdd_mumtaz2016, como base para estudios que correlacionen representaciones EEG con fenotipos clínicos.
- Análisis de carga cognitiva: 0,726 en arithmetic_zyma2019, para experimentos de neuroergonomía que midan esfuerzo mental en tareas aritméticas.
- Clasificación de eventos en EEG intracraneal: 0,884 en tuev, útil en investigación con registros invasivos.
- Estudio metodológico del enmascaramiento: al ser uno de 58 modelos con receta idéntica, sirve para comparar geometrías de enmascaramiento en condiciones controladas.
- Extracción de embeddings para búsqueda o agrupamiento de registros EEG en grandes archivos hospitalarios.

## Benchmarks y rendimiento

Resultados publicados en la model card con codificador congelado y sonda ridge sobre OpenEEGBench (12 conjuntos, 5 semillas; balanced accuracy salvo indicación):

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,726 ± 0,013 |
| bcic2020-3 | balanced acc. | 0,260 ± 0,015 |
| bcic2a | balanced acc. | 0,407 ± 0,027 |
| chbmit | balanced acc. | 0,870 ± 0,059 |
| faced | balanced acc. | 0,281 ± 0,007 |
| isruc-sleep | balanced acc. | 0,667 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,822 ± 0,011 |
| physionet | balanced acc. | 0,541 ± 0,005 |
| seed-v | balanced acc. | 0,263 ± 0,004 |
| seed-vig | R² | -0,542 ± 0,091 |
| tuab | balanced acc. | 0,780 ± 0,004 |
| tuev | balanced acc. | 0,884 ± 0,054 |

No se dispone de comparación numérica con otros modelos en la información proporcionada; el paper recomienda la variante `r = 9 cm, L = 2` como configuración óptima.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 12,69 M de parámetros en fp32 (unos 51 MB de pesos); el consumo real depende del tamaño de lote y de la longitud de la ventana.
- GPU recomendadas: cualquier GPU moderna es suficiente; H100 o A100 solo son necesarias para reentrenar. Una RTX 4090 o incluso una GPU de gama media bastan para extracción de características.
- Cabe holgadamente en GPU de consumo, incluida una RTX 3060 de 12 GB o una RTX 4060 de 8 GB.
- Opciones de despliegue: PyTorch nativo con el paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se han publicado pesos en GGUF ni soporte para llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| `eeg-fm-masking_mae_r6cm_L16` (este) | 12,69 M | EEG 200 Hz, parches 1 s, montaje agnóstico | Ver tabla de benchmarks | CC-BY-4.0 |
| `eeg-fm-masking_mae_r9cm_L2` | no disponible | misma receta, enmascaramiento r = 9 cm, L = 2 | recomendado en el paper | CC-BY-4.0 |
| `eeg-fm-masking_jepa_r9cm_L2` | no disponible | misma receta, marco JEPA | recomendado en el paper | CC-BY-4.0 |
| Otros modelos fundacionales EEG | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica el codificador; el decodificador MAE no se incluye, por lo que no puede usarse para reconstrucción directa sin reentrenar la cabeza.
- El rendimiento es muy desigual entre conjuntos: 0,260 en bcic2020-3, 0,263 en seed-v y R² negativo en seed-vig indican que las representaciones no capturan bien esas tareas.
- Requiere EEG a 200 Hz exactos y posiciones de canal en metros; un preprocesado incorrecto invalida las representaciones.
- No debe estandarizarse la señal antes de la entrada: el wrapper aplica su propia escala y recorte.
- Modelo de extracción de características, no generativo: no produce texto ni responde a instrucciones.
- Sesgos: el corpus REVE puede sobrerrepresentar ciertas poblaciones, montajes y patologías; no se documentan análisis de sesgo.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de falsos positivos/negativos en clasificación clínica; no debe usarse como diagnóstico autónomo.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT.
- Entrenado solo 10 épocas con 323 grabaciones, un régimen reducido frente a modelos fundacionales de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r6cm_L16
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/vlt5ckzw
