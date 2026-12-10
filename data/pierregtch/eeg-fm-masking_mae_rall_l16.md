# PierreGtch/eeg-fm-masking_mae_rall_L16

## Resumen

`eeg-fm-masking_mae_rall_L16` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Se trata de uno de los 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este modelo concreto corresponde al marco MAE (masked autoencoder), con radio espacial `r = all` (todas las canales) y longitud temporal `L = 16` parches.

El modelo resuelve el problema de obtener representaciones útiles de señales EEG sin etiquetas, un dominio donde los datos anotados son escasos y costosos. Con solo 12,69 millones de parámetros en el codificador, ofrece una alternativa ligera a los grandes modelos fundacionales de EEG, pensada para extracción de características con el codificador congelado y una sonda ridge, o para ajuste fino supervisado.

Es relevante ahora porque forma parte de un barrido sistemático y reproducible que permite aislar el efecto de una decisión de diseño concreta (la geometría de enmascaramiento) sobre el rendimiento downstream, algo poco habitual en la literatura de modelos fundacionales de EEG. El checkpoint publicado es el del final de la época 10, el evaluado en el artículo, y se distribuye junto con los checkpoints intermedios de las épocas 1 a 9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser) y decodificador MAE ligero; el repo contiene solo el codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras), con `n_times` configurable |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (señal EEG, no texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` y subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado (MAE) para señales EEG. El codificador procesa únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches enmascarados. La entrada se divide en parches de 1 segundo (200 muestras a 200 Hz con solapamiento de 20 muestras), y el tokenizador de parches incorpora la posición 3D de cada canal en metros, lo que hace al modelo agnóstico al montaje: funciona con cualquier número y conjunto de canales siempre que cada uno tenga coordenadas 3D. La geometría de enmascaramiento de este checkpoint es `r = all` (se enmascaran todas las canales) y `L = 16` parches, con `pct_unmasked = 0.45`.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para que los pesos puedan redistribuirse. El calendario es de 10 épocas en 2 GPU H100, con tamaño de lote de 600 por GPU, tasa de aprendizaje 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de pesos 0,01. El wrapper aplica internamente un factor de escala de 1e+06 y un escalado `median_std_clip` por ventana con recorte en σ = 15, por lo que los datos no deben estandarizarse previamente.

## Capacidades

- Extracción de características de señales EEG multicanal con codificador congelado (pipeline `feature-extraction`).
- Clasificación y regresión downstream mediante sonda ridge sobre características contextuales aplanadas, según el protocolo OpenEEGBench.
- Ajuste fino supervisado sobre tareas EEG etiquetadas.
- Independencia de montaje: acepta cualquier número y disposición de canales si se proporcionan posiciones 3D en metros.
- Manejo de ventanas de longitud variable mediante el parámetro `n_times` del wrapper.
- Checkpoints intermedios (épocas 1 a 9) para estudiar la evolución del preentrenamiento o seleccionar el punto de control óptimo.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señal, no un modelo generativo de lenguaje.

## Casos de uso

- Investigación en modelos fundacionales de EEG: sirve como punto de comparación controlado para estudiar cómo afecta la geometría de enmascaramiento al rendimiento downstream, ya que comparte receta exacta con otros 57 codificadores del mismo barrido.
- Clasificación de estados de sueño: con el codificador congelado y una sonda ridge se obtiene una precisión balanceada de 0,578 ± 0,005 en `isruc-sleep`, suficiente como línea base ligera para prototipos de monitorización del sueño.
- Detección de eventos epilépticos: el modelo alcanza 0,866 ± 0,057 de precisión balanceada en `chbmit` con solo 12,69 M de parámetros, lo que lo hace adecuado para prefiltrar segmentos en pipelines de revisión clínica.
- Detección de anomalías en EEG clínico: 0,746 ± 0,005 en `tuab` permite usarlo como extractor de características en sistemas de triaje que priorizan registros anómalos para revisión médica.
- Investigación en depresión: 0,801 ± 0,023 en `mdd_mumtaz2016` lo convierte en una base para estudios de biomarcadores EEG de trastornos del estado de ánimo con datos limitados.
- Despliegue en entornos con recursos restringidos: sus 12,69 M de parámetros y su naturaleza de codificador permiten inferencia en CPU o GPU de gama baja, útil para dispositivos de adquisición EEG en el borde.
- Protocolos de evaluación reproducibles: integración directa con OpenEEGBench mediante `PretrainedBackbone`, lo que facilita comparaciones estandarizadas entre codificadores en 12 conjuntos de datos.

## Benchmarks y rendimiento

Resultados downstream con codificador congelado y sonda ridge sobre características contextuales aplanadas (12 conjuntos de datos, 5 semillas; precisión balanceada para clasificación, R² para `seed-vig`):

| Conjunto de datos | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | precisión balanceada | 0,602 ± 0,023 | 5 |
| bcic2020-3 | precisión balanceada | 0,259 ± 0,010 | 5 |
| bcic2a | precisión balanceada | 0,352 ± 0,007 | 5 |
| chbmit | precisión balanceada | 0,866 ± 0,057 | 5 |
| faced | precisión balanceada | 0,255 ± 0,015 | 5 |
| isruc-sleep | precisión balanceada | 0,578 ± 0,005 | 5 |
| mdd_mumtaz2016 | precisión balanceada | 0,801 ± 0,023 | 5 |
| physionet | precisión balanceada | 0,492 ± 0,007 | 5 |
| seed-v | precisión balanceada | 0,271 ± 0,004 | 5 |
| seed-vig | R² | -0,416 ± 0,014 | 5 |
| tuab | precisión balanceada | 0,746 ± 0,005 | 5 |
| tuev | precisión balanceada | 0,941 ± 0,001 | 5 |

No se han publicado en la información disponible resultados comparativos directos frente a otros modelos en estos mismos conjuntos de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parámetros en fp32 los pesos ocupan aproximadamente 51 MB, y el consumo adicional depende del tamaño de lote y de `n_times`.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en 2 H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eeg-fm-masking_mae_rall_L16` (este) | 12,69 M | parches de 1 s, `n_times` configurable | MAE, r = all, L = 16 | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_mae_r9cm_L2` | no disponible en la información | parches de 1 s, `n_times` configurable | MAE, r = 9 cm, L = 2 (recomendado en el artículo) | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_jepa_r9cm_L2` | no disponible en la información | parches de 1 s, `n_times` configurable | JEPA, r = 9 cm, L = 2 (recomendado en el artículo) | CC-BY-4.0 | Hugging Face |

Los tres modelos comparten receta de entrenamiento y corpus; las diferencias son la geometría de enmascaramiento y, en el caso JEPA, el marco de aprendizaje. El artículo recomienda `r = 9 cm, L = 2` frente a la configuración de este checkpoint (`r = all, L = 16`). No se dispone de datos de benchmarks comparativos entre estos tres checkpoints en la información proporcionada.

## Limitaciones y advertencias

- El repo contiene solo el codificador; el decodificador MAE no se incluye, por lo que no es posible usarlo para reconstrucción de señal sin reentrenar esa parte.
- La configuración de enmascaramiento de este checkpoint (`r = all`, `L = 16`) no es la recomendada por los autores; el artículo sugiere `r = 9 cm, L = 2`, disponible en otros checkpoints de la colección.
- Resultados downstream débiles en varios conjuntos: `bcic2020-3` (0,259), `faced` (0,255) y `seed-v` (0,271) están cerca del azar, y `seed-vig` presenta R² negativo (-0,416), lo que indica que las características no capturan bien esa tarea.
- Requiere que todos los canales tengan posición 3D en metros; sin metadatos de montaje el modelo no puede procesar la señal correctamente.
- Exige una frecuencia de muestreo de 200 Hz y unidades en voltios, con escalado interno propio; preestandarizar los datos altera el resultado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreinterpretar las características en tareas alejadas del corpus de preentrenamiento (323 grabaciones del subconjunto abierto de REVE).
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código del repositorio asociado es MIT.
- No se documentan sesgos demográficos ni de adquisición del corpus de entrenamiento en la información disponible.
- Solo 13 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rall_L16
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Registro de entrenamiento (Weights & Biases): https://wandb.ai/pierregtch/chan-inv-clf/runs/q7ui5yvk
