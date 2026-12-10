# PierreGtch/eeg-fm-masking_jepa_rone_L33

## Resumen

eeg-fm-masking_jepa_rone_L33 es un codificador de electroencefalografía (EEG) preentrenado mediante aprendizaje autosupervisado, desarrollado por PierreGtch en el marco de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de entrenamiento. Este modelo concreto corresponde a la celda de radio espacial de un canal y longitud temporal de 33 parches, dentro del marco JEPA.

La arquitectura es un transformer de tipo JEPA (joint-embedding predictive architecture): un predictor proyecta el contexto del codificador hacia los embeddings que produce un profesor EMA para los parches enmascarados, sin regularizador de varianza/covarianza. El codificador tiene 12,69 millones de parámetros y trabaja sobre señales de EEG muestreadas a 200 Hz, cortadas en parches de 1 segundo con solapamiento de 20 muestras. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros.

Su relevancia radica en que acompaña a un artículo que analiza empíricamente qué geometría de enmascaramiento funciona mejor para EEG, un dominio con corpus limitados y alta variabilidad entre sujetos y montajes. El modelo está publicado como extractor de características congeladas para OpenEEGBench y su licencia CC-BY-4.0 permite redistribución de pesos. No obstante, el propio autor recomienda las variantes r = 9 cm y L = 2 como configuración óptima, por lo que esta celda debe interpretarse como parte de un barrido comparativo más que como el checkpoint de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches; marco JEPA (predictor + profesor EMA) |
| Parametros totales | 12.692.096 (codificador; el predictor y el profesor EMA no se distribuyen) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) con un transformer (`model.*`). En el marco JEPA, un predictor transforma las representaciones del contexto visible para aproximarlas a los embeddings que un profesor EMA genera a partir de los parches enmascarados; no se emplea regularizador de varianza/covarianza. Los pesos publicados corresponden únicamente al codificador estudiante, que es exactamente lo evaluado en el artículo. La máscara de este checkpoint usa radio espacial de un canal, longitud temporal de 33 parches y `pct_unmasked` = 0,45.

El preentrenamiento utilizó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El régimen fue de 10 épocas sobre 2 GPU H100, con batch de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. Se publican además los checkpoints de fin de época 1 a 9 en subcarpetas `epoch_01/` a `epoch_09/`, con las mismas claves y `config.json`. La entrada exige 200 Hz, unidades en voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con recorte en σ = 15) y posiciones de canal en metros vía MNE.

## Capacidades

- Extracción de características de señales EEG para clasificación y regresión con sonda ridge sobre características contextuales aplanadas.
- Aprendizaje autosupervisado sin etiquetas: representaciones reutilizables con codificador congelado o ajuste fino.
- Independencia de montaje: admite cualquier número y disposición de canales con posición 3D.
- Procesamiento de ventanas temporales largas mediante parches de 1 s con solapamiento.
- Soporte de evaluación estandarizada a través de OpenEEGBench (`PretrainedBackbone`).
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales; es un codificador de representaciones, no un modelo generativo.

## Casos de uso

- Clasificación de estados cognitivos y tareas mentales: con el codificador congelado y una regresión ridge se obtienen resultados directos en conjuntos como arithmetic_zyma2019 (0,674 de balanced accuracy), útil para prototipos de interfaces cerebro-computador sin reentrenar el backbone.
- Detección de crisis epilépticas: el modelo alcanza 0,899 de balanced accuracy en chbmit con sonda lineal, lo que permite construir un detector de eventos con bajo coste de ajuste.
- Monitorización del sueño: con 0,682 en isruc-sleep, sirve como extractor para etapas de sueño en pipelines de polisomnografía automatizada.
- Detección de anomalías en EEG clínico: los 0,782 en tuab y 0,916 en tuev lo hacen adecuado para cribado de registros anómalos y artefactos.
- Investigación en biomarcadores psiquiátricos: 0,846 en mdd_mumtaz2016 permite usarlo como base para estudios de depresión con ajuste ligero.
- Evaluación comparativa de geometrías de enmascaramiento: al ser una de 58 celdas con receta idéntica, sirve para reproducir el barrido del artículo y analizar el efecto del radio y la longitud de máscara.
- Extracción de embeddings para búsqueda y agrupamiento de registros EEG: las características contextuales permiten clustering de sujetos o sesiones sin etiquetas.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 conjuntos por 5 semillas. Balanced accuracy para clasificación y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,674 ± 0,016 | 5 |
| bcic2020-3 | balanced acc. | 0,246 ± 0,014 | 5 |
| bcic2a | balanced acc. | 0,392 ± 0,015 | 5 |
| chbmit | balanced acc. | 0,899 ± 0,040 | 5 |
| faced | balanced acc. | 0,247 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,682 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,846 ± 0,005 | 5 |
| physionet | balanced acc. | 0,508 ± 0,014 | 5 |
| seed-v | balanced acc. | 0,306 ± 0,003 | 5 |
| seed-vig | R² | -0,330 ± 0,015 | 5 |
| tuab | balanced acc. | 0,782 ± 0,002 | 5 |
| tuev | balanced acc. | 0,916 ± 0,021 | 5 |

No se han publicado en la informacion disponible comparaciones numéricas frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 12,69 M de parámetros del codificador; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento original usó 2 × H100, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con el wrapper `ContextualEncoderBenchmarkWrapper` del repositorio `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rone_L33 | 12,69 M | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | JEPA | CC-BY-4.0 | Hugging Face (recomendado por el autor) |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | MAE | CC-BY-4.0 | Hugging Face (recomendado por el autor) |

Los tres pertenecen a la misma familia de 58 codificadores con receta idéntica; la diferencia es la geometría de enmascaramiento y el marco. No se dispone de datos de rendimiento comparativo entre celdas en la información proporcionada.

## Limitaciones y advertencias

- El autor recomienda r = 9 cm y L = 2; esta celda (r = un canal, L = 33) no es la configuración de referencia y su rendimiento es desigual entre conjuntos.
- Resultados bajos en varios benchmarks: bcic2020-3 (0,246), faced (0,247), seed-v (0,306) y bcic2a (0,392), cercanos o por debajo de líneas base triviales en algunos casos.
- R² negativo en seed-vig (-0,330), lo que indica que las características no capturan bien esa tarea de regresión.
- El modelo solo distribuye el codificador; el predictor JEPA y el profesor EMA no están incluidos, por lo que no se puede reanudar el preentrenamiento completo con estos pesos.
- Requiere datos en voltios, a 200 Hz y con posiciones de canal en metros; un preprocesado incorrecto invalida los resultados.
- Entrenado sobre 323 grabaciones del subconjunto abierto de REVE: posible sesgo hacia las poblaciones, montajes y equipos presentes en ese corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT.
- No es un modelo generativo ni lingüístico; no admite prompts de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rone_L33
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/x51ltw3v
- Variante recomendada JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
