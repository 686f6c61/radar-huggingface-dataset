# PierreGtch/eeg-fm-masking_jepa_r9cm_L16

## Resumen

`eeg-fm-masking_jepa_r9cm_L16` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (usuario PierreGtch) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. No es un modelo generativo de texto: es un extractor de características que transforma ventanas de señal EEG en representaciones vectoriales reutilizables para tareas downstream (clasificación de patologías, sueño, carga cognitiva, etc.).

El modelo forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de preentrenamiento (MAE y JEPA). Esta variante concreta usa JEPA (joint-embedding predictive architecture) con radio espacial de 9 cm y longitud temporal de 16 parches, y un 45 % de parches sin enmascarar. El checkpoint publicado corresponde al final de la época 10 de 10, el evaluado en el paper.

Con 12,69 millones de parámetros en el codificador, es un modelo deliberadamente compacto, pensado para ser entrenado y desplegado con recursos modestos. Su relevancia radica en que acompaña a un paper que aísla el efecto de la geometría de enmascaramiento sobre el rendimiento downstream, un factor poco estudiado en la literatura de modelos fundacionales de EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser) y preentrenamiento JEPA; el repo contiene solo el codificador |
| Parametros totales | 12.692.096 (12,69 M) en el codificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras; el wrapper acepta `n_times` variable |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (modelo de señal EEG, no lingüístico) |
| Licencia | CC-BY-4.0 (pesos); código bajo MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json` y `metadata.json`; subcarpetas `epoch_01/` a `epoch_09/` con checkpoints intermedios |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) que segmenta la señal en ventanas de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras) y un transformer (`model.*`) que produce embeddings contextuales. El preentrenamiento es de tipo JEPA: un predictor proyecta el contexto del codificador hacia los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. El repo publica únicamente el codificador estudiante; el predictor JEPA y el profesor EMA no se incluyen.

Los datos de preentrenamiento son el subconjunto con licencia abierta del corpus REVE (323 grabaciones), elegido para permitir la redistribución de los pesos. El entrenamiento duró 10 épocas en 2 × H100, con batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. La innovación metodológica del trabajo es el barrido controlado de geometrías de máscara: radio espacial (9 cm en este caso) y longitud temporal (16 parches), con `pct_unmasked` de 0,45. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

## Capacidades

- Extracción de características de señal EEG: convierte ventanas multicanal en embeddings contextuales listos para sondas lineales o fine-tuning.
- Clasificación downstream mediante sonda ridge sobre características aplanadas (el protocolo evaluado en OpenEEGBench).
- Independencia de montaje: funciona con cualquier número y disposición de electrodos si se aportan posiciones 3D.
- Entrada a 200 Hz en unidades de voltios, con escalado interno por ventana (`median_std_clip`, recorte en σ = 15); no requiere estandarización previa.
- Checkpoints intermedios por época (1 a 9) para estudiar dinámicas de entrenamiento o seleccionar el mejor punto.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un codificador de señal, no un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Detección de crisis epilépticas: con un 0,919 de balanced accuracy en chbmit (sonda ridge congelada), el codificador sirve como extractor para un clasificador de crisis en monitorización continua de EEG.
- Clasificación de etapas de sueño: 0,646 en isruc-sleep permite integrarlo en pipelines de polisomnografía para segmentar el sueño a partir de EEG.
- Detección de anomalías en EEG (tuab): 0,800 de balanced accuracy lo hace útil como base para cribado de EEG anormal en entornos clínicos.
- Clasificación de eventos en tuev: 0,906 de balanced accuracy para eventos EEG, adecuado para etiquetado automático de registros.
- Investigación en biomarcadores de depresión: 0,806 en mdd_mumtaz2016 lo posiciona como extractor para estudios de trastorno depresivo mayor.
- Evaluación de carga cognitiva: 0,697 en arithmetic_zyma2019 permite usarlo en experimentos de carga mental y neuroergonomía.
- Comparación metodológica: al ser uno de 58 codificadores con receta idéntica, sirve como referencia controlada para estudiar el efecto de la geometría de máscara en nuevos datasets.
- Prototipado rápido: con 12,69 M de parámetros y pesos de 0,5 GB, se puede cargar y evaluar en una sola GPU consumer para experimentos exploratorios.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificación, R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,697 ± 0,028 | 5 |
| bcic2020-3 | balanced acc. | 0,294 ± 0,010 | 5 |
| bcic2a | balanced acc. | 0,391 ± 0,006 | 5 |
| chbmit | balanced acc. | 0,919 ± 0,016 | 5 |
| faced | balanced acc. | 0,249 ± 0,009 | 5 |
| isruc-sleep | balanced acc. | 0,646 ± 0,002 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,806 ± 0,018 | 5 |
| physionet | balanced acc. | 0,487 ± 0,005 | 5 |
| seed-v | balanced acc. | 0,300 ± 0,001 | 5 |
| seed-vig | R² | −0,399 ± 0,161 | 5 |
| tuab | balanced acc. | 0,800 ± 0,005 | 5 |
| tuev | balanced acc. | 0,906 ± 0,027 | 5 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha; el paper referencia la comparación entre las 58 variantes de geometría de máscara.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el codificador tiene 12,69 M de parámetros y el repo pesa 0,5 GB, por lo que cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para entrenamiento el autor usó 2 × H100 con batch de 600 por GPU.
- Cabe en GPU consumer: sí, sin cuantización; el cuello de botella es la ventana de señal, no el modelo.
- Opciones de despliegue: el paquete oficial `eeg-fm-masking` (pip desde GitHub) con `ContextualEncoderBenchmarkWrapper`, o `open_eeg_bench.backbone.PretrainedBackbone` para evaluación y fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r9cm_L16 (este) | 12,69 M | Parches de 1 s a 200 Hz, `n_times` variable | JEPA, r = 9 cm, L = 16 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz | MAE, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | No disponible | Parches de 1 s a 200 Hz | JEPA, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |

Las otras 55 variantes de la colección comparten receta y licencia; los parámetros del codificador son presumiblemente idénticos (12,69 M), pero no se confirman en la información disponible. No se dispone de comparación con modelos fundacionales de EEG de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo de señal, no de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Rendimiento desigual por dataset: varios resultados están cerca del azar o por debajo (bcic2020-3 0,294; seed-v 0,300; faced 0,249) y `seed-vig` da R² negativo (−0,399), lo que indica que la sonda lineal no captura bien esa tarea.
- El checkpoint publicado no es la configuración recomendada por el paper: los autores recomiendan r = 9 cm y L = 2, no L = 16.
- Solo se publica el codificador; el predictor JEPA y el profesor EMA no están incluidos, por lo que no se puede reproducir el preentrenamiento completo desde este repo.
- La entrada debe respetar estrictamente 200 Hz, unidades en voltios y posiciones de canal en metros; desviarse de este protocolo invalida el escalado interno.
- El wrapper aplica su propio escalado (`median_std_clip`, recorte en σ = 15); estandarizar los datos antes degrada el resultado.
- El preentrenamiento usa solo el subconjunto con licencia abierta de REVE (323 grabaciones), lo que puede limitar la generalización frente a modelos entrenados con corpus mayores.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código va bajo MIT.
- No se documentan sesgos demográficos ni de adquisición; al ser datos EEG clínicos, pueden existir sesgos de población y de montaje no cuantificados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden producir clasificaciones erróneas con alta confianza si se usan fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante MAE recomendada: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante JEPA recomendada: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/8e9ucmvt
