# PierreGtch/eeg-fm-masking_mae_rone_L8

## Resumen

`eeg-fm-masking_mae_rone_L8` es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE, masked autoencoder). Lo desarrolla Pierre Guetschel (PierreGtch) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG, publicado en el artículo *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). El modelo forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de trabajo.

El problema que aborda es la falta de criterios empíricos sobre cómo enmascarar señales EEG durante el preentrenamiento autosupervisado. Este checkpoint concreto emplea una máscara de radio espacial de un canal (`r = one channel`) y longitud temporal de 8 parches (`L = 8`), con un 45 % de parches visibles (`pct_unmasked = 0.45`). El codificador tiene 12,69 millones de parámetros y produce representaciones contextuales de la señal que pueden usarse congeladas para tareas posteriores (extracción de características) o afinarse.

Es relevante porque el artículo concluye que la geometría de enmascaramiento óptima es `r = 9 cm`, `L = 2`, y publica este y otros checkpoints para que la comunidad pueda reproducir y comparar. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros, y se evaluó sobre 12 conjuntos de datos de OpenEEGBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador con tokenizador de parches (masked autoencoder, MAE) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (codificador unicamente; sin decodificador MAE) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: el codificador procesa los parches no enmascarados de la senal EEG y un decodificador ligero reconstruye la senal cruda de los parches enmascarados. En este checkpoint, la mascara cubre un radio espacial de un solo canal y una longitud temporal de 8 parches, dejando visible el 45 % de los parches. El repositorio publica solo el codificador (tokenizador de parches `feature_encoder.*` y transformer `model.*`), que es exactamente el conjunto de tensores cargado en la evaluacion downstream del articulo; el decodificador MAE no se incluye.

El preentrenamiento usa el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribucion de los pesos. El calendario es de 10 epocas sobre 2 GPU H100, con tamano de lote de 600 por GPU, tasa de aprendizaje de 0,00024 (calentamiento de 3080 pasos, valor final 1e-06) y decaimiento de peso de 0,01. El checkpoint publicado corresponde al final de la epoca 10; las epocas 1 a 9 estan en los subdirectorios `epoch_01/` a `epoch_09/`. La entrada debe estar a 200 Hz, en voltios (el wrapper aplica un factor de 1e+06 y un escalado `median_std_clip` con recorte en sigma = 15, por lo que no hay que estandarizar previamente), y las posiciones de canal deben ir en metros (formato MNE `info["chs"][i]["loc"][:3]`).

## Capacidades

- Extraccion de caracteristicas contextuales de senales EEG multicanal, con pipeline `feature-extraction`.
- Codificacion agnostica al montaje: funciona con cualquier numero y conjunto de canales, siempre que cada canal tenga posicion 3D.
- Evaluacion con codificador congelado y sonda ridge (regresion/clasificacion) sobre caracteristicas aplanadas.
- Afinamiento downstream mediante OpenEEGBench (`PretrainedBackbone`).
- Acceso a checkpoints intermedios (epocas 1 a 9) para estudiar la evolucion del preentrenamiento.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo de senal, no linguistico.

## Casos de uso

- Clasificacion de estados cognitivos y tareas mentales: con el codificador congelado y una sonda ridge se obtiene un 72,0 % de exactitud balanceada en `arithmetic_zyma2019`, util para prototipos de interfaces cerebro-computador.
- Deteccion de crisis epilepticas: el modelo alcanza un 89,1 % de exactitud balanceada en `chbmit`, adecuado como extractor de caracteristicas en sistemas de alerta temprana.
- Deteccion de anomalias en EEG clinico: un 79,8 % en `tuab` permite usarlo como base para cribado de registros anormales.
- Clasificacion de eventos en EEG intracraneal: un 90,3 % en `tuev` lo hace apto para pipelines de investigacion en neurofisiologia.
- Estadificacion del sueno: un 64,4 % en `isruc-sleep` sirve como componente de extraccion en estudios de sueno.
- Analisis de trastornos depresivos: un 86,3 % en `mdd_mumtaz2016 lo respalda como extractor en investigacion clinica.
- Investigacion comparativa de geometrias de enmascaramiento: al compartir receta con otros 57 checkpoints, permite aislar el efecto de la mascara sobre el rendimiento downstream.

## Benchmarks y rendimiento

Resultados del articulo con codificador congelado y sonda ridge sobre 12 conjuntos de datos de OpenEEGBench (5 semillas). Exactitud balanceada para clasificacion y R² para `seed-vig`:

| Conjunto de datos | Metrica | Puntuacion (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | exactitud balanceada | 0,720 ± 0,017 |
| bcic2020-3 | exactitud balanceada | 0,271 ± 0,015 |
| bcic2a | exactitud balanceada | 0,439 ± 0,007 |
| chbmit | exactitud balanceada | 0,891 ± 0,028 |
| faced | exactitud balanceada | 0,301 ± 0,004 |
| isruc-sleep | exactitud balanceada | 0,644 ± 0,002 |
| mdd_mumtaz2016 | exactitud balanceada | 0,863 ± 0,005 |
| physionet | exactitud balanceada | 0,563 ± 0,010 |
| seed-v | exactitud balanceada | 0,287 ± 0,002 |
| seed-vig | R² | -0,112 ± 0,006 |
| tuab | exactitud balanceada | 0,798 ± 0,004 |
| tuev | exactitud balanceada | 0,903 ± 0,028 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parametros, los pesos en FP32 ocupan aproximadamente 51 MB y en FP16 unos 25 MB. El cuello de botella es la senal de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el entrenamiento del articulo uso 2 x H100 con lote de 600 por GPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` mediante el wrapper `ContextualEncoderBenchmarkWrapper`; integracion con OpenEEGBench para evaluacion y afinamiento. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_rone_L8 (este) | 12,69 M | no disponible | MAE | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | no disponible | MAE | CC-BY-4.0 | Hugging Face (recomendado en el articulo) |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | no disponible | JEPA | CC-BY-4.0 | Hugging Face (recomendado en el articulo) |

Las tres variantes comparten receta de entrenamiento y solo difieren en geometria de mascara y marco; el articulo recomienda `r = 9 cm`, `L = 2`. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de senal EEG: no procesa texto, imagen ni audio, y no ofrece generacion ni razonamiento.
- Requiere entrada a 200 Hz exactos, en voltios y con posiciones de canal en metros; cualquier desviacion invalida las representaciones.
- El repositorio contiene solo el codificador; no incluye el decodificador MAE, por lo que no permite reconstruccion de senal directamente.
- El checkpoint publicado no es la geometria recomendada por el articulo (`r = 9 cm`, `L = 2`), sino una variante de comparacion.
- Riesgo de sobreajuste o bajo rendimiento en conjuntos con pocas muestras o montajes muy distintos a los del corpus REVE; los resultados en `bcic2020-3` (0,271), `faced` (0,301) y `seed-v` (0,287) son cercanos al azar.
- El R² negativo en `seed-vig` (-0,112) indica que el modelo no captura bien esa tarea de regresion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del corpus REVE subyacente.
- Posibles sesgos derivados de la composicion del corpus de preentrenamiento (323 grabaciones), no documentados en detalle.
- No hay datos publicados sobre calibracion, robustez ante artefactos o comportamiento en poblaciones no representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rone_L8
- Articulo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/h4ckwdd0
