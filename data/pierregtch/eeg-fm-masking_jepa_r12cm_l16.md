# PierreGtch/eeg-fm-masking_jepa_r12cm_L16

## Resumen

`eeg-fm-masking_jepa_r12cm_L16` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Se trata de uno de los 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco JEPA con radio espacial de 12 cm y longitud temporal de 16 parches.

El modelo es un transformer de 12,69 millones de parámetros que actúa como extractor de características congeladas para señales EEG. No genera texto ni realiza tareas generativas: su función es producir representaciones contextuales de ventanas EEG que después se explotan con sondas ligeras (ridge regression/classification) o se ajustan finamente para tareas downstream como decodificación motora, detección de crisis epilépticas o clasificación de sueño.

Su relevancia radica en que forma parte de un barrido sistemático y controlado que aísla el efecto de la geometría de enmascaramiento en el rendimiento de modelos fundacionales de EEG, un campo donde las decisiones de diseño rara vez se evalúan de forma aislada. Los autores recomiendan, no obstante, la configuración r = 9 cm y L = 2, por lo que este checkpoint debe considerarse una variante de ablation más que la opción por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y aprendizaje autosupervisado JEPA (joint-embedding predictive architecture) |
| Parámetros totales | 12.692.096 (codificador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras; longitud máxima no especificada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` más subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) con un transformer (`model.*`). La señal EEG se muestrea a 200 Hz y se corta en parches de 1 segundo (200 muestras) con un solapamiento de 20 muestras. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`). La entrada se escala internamente con un factor de 1e+06 y un `median_std_clip` por ventana con recorte en σ = 15, por lo que no debe estandarizarse previamente.

El preentrenamiento sigue el marco JEPA: un predictor mapea el contexto codificado hacia los embeddings que un profesor EMA produce para los parches enmascarados, sin regularizador de varianza/covarianza. La geometría de enmascaramiento de esta variante usa radio espacial r = 12 cm, longitud temporal L = 16 parches y `pct_unmasked` = 0.45. El entrenamiento se realizó sobre el subconjunto de licencia abierta del corpus REVE (323 grabaciones), durante 10 épocas en 2 GPU H100, con batch size de 600 por GPU, learning rate 0.00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0.01. El repositorio incluye los checkpoints intermedios de las épocas 1 a 9; el estado publicado en la raíz corresponde al final de la época 10, que es el evaluado en el paper. Solo se distribuye el codificador estudiantil: el predictor JEPA y el profesor EMA no se incluyen.

## Capacidades

- Extracción de características de señales EEG en formato de ventanas con canales posicionados en 3D.
- Representaciones contextuales aptas para sondas lineales (ridge regression/classification) sobre características aplanadas.
- Ajuste fino supervisado para tareas de clasificación EEG (motor imagery, sueño, epilepsia, estados cognitivos, etc.).
- Independencia de montaje: funciona con cualquier número y disposición de electrodos, siempre que exista posición espacial.
- Procesamiento de señales a 200 Hz con parches de 1 s y solapamiento de 20 muestras.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.
- No dispone de modo thinking ni capacidades multilingües (no procesa lenguaje).

## Casos de uso

- Detección de crisis epilépticas: el codificador congelado más una sonda ridge alcanza 0,887 de balanced accuracy en chbmit, por lo que puede integrarse como extractor en pipelines de monitorización continua con revisión humana.
- Clasificación de estadios de sueño: con 0,605 de balanced accuracy en isruc-sleep, sirve como base para sistemas de scoring automático de polisomnografía que luego se ajustan por paciente.
- Decodificación de intención motora en BCI: aunque el rendimiento en bcic2a (0,321) es bajo para uso directo, el modelo es un punto de partida para ajuste fino con datos del sujeto en interfaces cerebro-computador experimentales.
- Investigación en depresión y salud mental: los 0,771 de balanced accuracy en mdd_mumtaz2016 permiten usarlo como extractor en estudios de biomarcadores EEG, siempre con validación externa.
- Detección de anomalías en EEG clínico (tuab, 0,769) para triaje preliminar de registros anómalos antes de la lectura por especialista.
- Clasificación de eventos en tuev (0,921) para segmentación automática de registros EEG en tareas de investigación.
- Ablation y estudio metodológico: al formar parte de un barrido controlado de 58 modelos, permite aislar el efecto de la geometría de enmascaramiento en comparaciones reproducibles.
- Extracción de embeddings para búsqueda o clustering de registros EEG en grandes cohortes de investigación.

## Benchmarks y rendimiento

Resultados downstream con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas (balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Métrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,668 ± 0,016 | 5 |
| bcic2020-3 | balanced acc. | 0,293 ± 0,017 | 5 |
| bcic2a | balanced acc. | 0,321 ± 0,011 | 5 |
| chbmit | balanced acc. | 0,887 ± 0,045 | 5 |
| faced | balanced acc. | 0,168 ± 0,005 | 5 |
| isruc-sleep | balanced acc. | 0,605 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,771 ± 0,017 | 5 |
| physionet | balanced acc. | 0,362 ± 0,011 | 5 |
| seed-v | balanced acc. | 0,294 ± 0,001 | 5 |
| seed-vig | R² | −0,841 ± 0,012 | 5 |
| tuab | balanced acc. | 0,769 ± 0,003 | 5 |
| tuev | balanced acc. | 0,921 ± 0,002 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en forma de tabla; el paper referenciado contiene la comparación entre las 58 variantes de geometría de enmascaramiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los 12,69 M de parámetros del codificador; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento original usó 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r12cm_L16 (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face (recomendado por los autores) |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face (recomendado por los autores) |

No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de otros autores (por ejemplo, arquitecturas basadas en transformers específicas de EEG ajenas a este barrido); indíquese como no disponible.

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por los autores: el paper aconseja r = 9 cm y L = 2, por lo que su uso por defecto no está justificado por los resultados del estudio.
- Los rendimientos en varios conjuntos son bajos o negativos: bcic2020-3 (0,293), bcic2a (0,321), seed-v (0,294) y seed-vig (R² = −0,841) indican que el extractor congelado no captura información útil para esas tareas; no debe asumirse un rendimiento aceptable sin validación.
- El modelo solo distribuye el codificador: no incluye el predictor JEPA ni el profesor EMA, de modo que no puede reproducirse el preentrenamiento completo a partir de estos pesos.
- Requiere que todos los canales tengan posición 3D en metros y que la señal esté a 200 Hz en voltios; un preprocesado incorrecto (por ejemplo, estandarizar antes) degrada la entrada.
- No procesa texto ni lenguaje: no tiene capacidades multilingües, de tool calling ni de agentes.
- Riesgo de sobreajuste a la distribución del corpus REVE (323 grabaciones con licencia abierta); la generalización a otros montajes o poblaciones clínicas no está garantizada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos de los datos REVE subyacentes y las condiciones de uso clínico en cada jurisdicción.
- Para uso clínico real se requiere validación regulatoria y supervisión profesional; los resultados presentados son de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/ximmpkge
