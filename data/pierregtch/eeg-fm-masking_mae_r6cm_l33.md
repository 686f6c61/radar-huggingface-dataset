# PierreGtch/eeg-fm-masking_mae_r6cm_L33

## Resumen

eeg-fm-masking_mae_r6cm_L33 es un codificador de electroencefalografía (EEG) preentrenado, desarrollado por Pierre Guetschel (autor del repositorio PierreGtch), que forma parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo es uno de los 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de trabajo (MAE y JEPA). Este modelo concreto corresponde a un radio espacial de 6 cm y una longitud temporal de 33 parches, con un 45 % de parches sin enmascarar.

La relevancia del modelo reside en su papel como pieza de un experimento controlado: permite aislar el efecto de la geometría de enmascaramiento sobre la calidad de las representaciones aprendidas, en lugar de presentar un modelo aislado sin contexto comparativo. El codificador tiene 12,69 millones de parámetros, opera sobre señales de EEG a 200 Hz y es agnóstico al montaje, es decir, admite cualquier número y disposición de canales siempre que cada uno tenga una posición 3D en metros.

El modelo se distribuye únicamente como codificador (sin el decodificador MAE) en formato safetensors, con pesos bajo licencia CC-BY-4.0 y código bajo MIT. Está pensado para extracción de características congeladas y para ajuste fino en tareas descendentes mediante OpenEEGBench, y el artículo recomienda otras configuraciones (r = 9 cm, L = 2) por encima de esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked autoencoder (MAE) sobre transformer con tokenizador de parches; se distribuye solo el codificador |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada segmentada en parches de 1 s (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors`, codificador; subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de autoencoder enmascarado: un tokenizador convierte la señal EEG en parches de 1 segundo (200 muestras a 200 Hz, con 20 muestras de solapamiento) y un transformer procesa únicamente los parches visibles; un decodificador ligero, no incluido en el repositorio, reconstruye la señal cruda de los parches enmascarados durante el preentrenamiento. La máscara tiene un radio espacial de 6 cm y una longitud temporal de 33 parches, con una proporción de parches sin enmascarar (`pct_unmasked`) de 0,45. El wrapper `ContextualEncoderBenchmarkWrapper` aplica internamente un factor de escala de 1e+06 (entrada en voltios) y un escalado `median_std_clip` con recorte en σ = 15 por ventana, por lo que los datos no deben estandarizarse previamente.

El preentrenamiento utiliza el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El entrenamiento consta de 10 épocas en 2 GPU H100, con tamaño de lote de 600 por GPU, tasa de aprendizaje de 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de peso de 0,01. El checkpoint publicado corresponde al final de la época 10, y se incluyen las épocas 1 a 9 como checkpoints intermedios con las mismas claves de tensor y el mismo `config.json`.

## Capacidades

- Extracción de características de señales EEG: genera representaciones contextuales a partir de ventanas multicanal, aptas para sondas lineales o ajuste fino.
- Agnóstico al montaje: funciona con cualquier número y conjunto de canales, siempre que cada canal tenga una posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`).
- Procesamiento de señales a 200 Hz con parches de 1 s y solapamiento de 20 muestras.
- Evaluación congelada mediante sonda ridge sobre características aplanadas, tal como se reporta en el artículo.
- Compatibilidad con OpenEEGBench a través de `PretrainedBackbone` para evaluación y ajuste fino estandarizados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, de visión ni de audio; su dominio es exclusivamente EEG.

## Casos de uso

- Clasificación de estados de sueño: el modelo obtiene 0,697 de exactitud balanceada en isruc-sleep con el codificador congelado, por lo que puede usarse como extractor de características en pipelines de puntuación automática de sueño sin reentrenar el codificador.
- Detección de crisis epilépticas: con 0,876 de exactitud balanceada en chbmit, es adecuado como base para sistemas de alerta temprana en monitorización prolongada de EEG.
- Detección de anomalías en EEG clínico: los 0,799 de exactitud balanceada en tuab lo hacen útil para cribado de EEG anormal frente a normal en entornos de diagnóstico asistido.
- Clasificación de trastornos psiquiátricos: los 0,847 en mdd_mumtaz2016 permiten emplearlo como extractor en estudios de depresión mayor a partir de registros EEG.
- Reconocimiento de eventos en interfaces cerebro-computador: los 0,436 en bcic2a y 0,278 en bcic2020-3 indican un rendimiento limitado, por lo que se recomienda como punto de partida para ajuste fino antes de desplegarlo en decodificación motora.
- Investigación comparativa sobre enmascaramiento: al formar parte de una familia de 58 modelos con receta idéntica, sirve para reproducir el estudio de geometrías de máscara y como línea base controlada en experimentos de representación.
- Extracción de características en pipelines de investigación con pocos datos: al ser un codificador congelado de 12,69 M de parámetros, permite aplicar sondas lineales sobre datasets pequeños sin coste de reentrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 conjuntos de datos y 5 semillas. Exactitud balanceada para clasificación y R² para `seed-vig`.

| Dataset | Métrica | Puntuación (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | exactitud balanceada | 0,682 ± 0,013 | 5 |
| bcic2020-3 | exactitud balanceada | 0,278 ± 0,007 | 5 |
| bcic2a | exactitud balanceada | 0,436 ± 0,010 | 5 |
| chbmit | exactitud balanceada | 0,876 ± 0,047 | 5 |
| faced | exactitud balanceada | 0,297 ± 0,015 | 5 |
| isruc-sleep | exactitud balanceada | 0,697 ± 0,002 | 5 |
| mdd_mumtaz2016 | exactitud balanceada | 0,847 ± 0,005 | 5 |
| physionet | exactitud balanceada | 0,570 ± 0,006 | 5 |
| seed-v | exactitud balanceada | 0,289 ± 0,002 | 5 |
| seed-vig | R² | -0,192 ± 0,011 | 5 |
| tuab | exactitud balanceada | 0,799 ± 0,011 | 5 |
| tuev | exactitud balanceada | 0,925 ± 0,025 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de la misma familia ni frente a alternativas externas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el codificador en precisión original (12,69 M de parámetros, aproximadamente 51 MB en fp32); el repositorio completo ocupa 0,5 GB por los checkpoints intermedios.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; para ajuste fino con lotes grandes se recomiendan A100 o H100, que son las usadas en el preentrenamiento (2 × H100, lote 600 por GPU).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), dado el reducido tamaño del codificador.
- Opciones de despliegue: PyTorch con safetensors y el paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r6cm_L33 (este) | 12,69 M | Parches de 1 s a 200 Hz, agnóstico al montaje | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz, agnóstico al montaje | No disponible en esta ficha | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz, agnóstico al montaje | No disponible en esta ficha | CC-BY-4.0 | Hugging Face |

Los dos modelos alternativos pertenecen a la misma familia de 58 codificadores y son las configuraciones recomendadas por el artículo (r = 9 cm, L = 2). No se dispone de datos de benchmarks de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el codificador; el decodificador MAE no se distribuye, por lo que no es posible reentrenar el objetivo de reconstrucción tal cual desde estos pesos.
- El artículo recomienda explícitamente las configuraciones r = 9 cm y L = 2 por encima de esta; usar esta variante como opción por defecto no está respaldado por los resultados del estudio.
- Rendimiento bajo en varias tareas descendentes: 0,278 en bcic2020-3, 0,289 en seed-v, 0,297 en faced y R² negativo de -0,192 en seed-vig, lo que indica que las características congeladas no capturan bien esas tareas.
- Requisitos de entrada estrictos: muestreo a 200 Hz, unidades en voltios, posiciones de canal en metros y escalado interno propio; preprocesar o estandarizar los datos por cuenta propia altera el comportamiento esperado.
- Dependencia de la posición 3D de cada canal: sin metadatos de localización no puede aplicarse la geometría de máscara ni el wrapper.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de sobreinterpretar representaciones en dominios alejados de los datos de preentrenamiento (323 grabaciones del subconjunto abierto de REVE).
- Licencia CC-BY-4.0 en los pesos: permite uso comercial con atribución; el código está bajo MIT. Es necesario citar el artículo correspondiente.
- Sesgos conocidos: no documentados en la información disponible; la composición del corpus REVE puede introducir sesgos de población y de montaje que no se detallan.
- El modelo no procesa texto ni otros dominios; cualquier uso fuera de EEG requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r6cm_L33
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/ab3zq84f
