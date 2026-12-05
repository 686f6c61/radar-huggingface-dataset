# PierreGtch/eeg-fm-masking_jepa_rall_L2

## Resumen

eeg-fm-masking_jepa_rall_L2 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) dentro de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este checkpoint concreto corresponde al marco JEPA, con radio espacial "all" (todos los canales) y longitud temporal de 2 parches.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin etiquetas, de modo que un clasificador lineal o una sonda ridge pueda resolver tareas downstream (detección de crisis epilépticas, clasificación de sueño, decodificación motora, etc.) con pocos datos etiquetados. Con 12,69 millones de parámetros y una ventana de entrada de 1 segundo a 200 Hz, es un modelo compacto pensado para extracción de características, no para generación de texto.

Su relevancia actual radica en que el paper asociado concluye que la geometría de enmascaramiento óptima es r = 9 cm y L = 2, por lo que este checkpoint (r = all) sirve principalmente como referencia comparativa dentro del barrido experimental. La licencia CC-BY-4.0 permite redistribuir los pesos, algo poco habitual en modelos fundacionales de EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador sobre parches EEG con tokenizador de parches y enmascaramiento espaciotemporal; marco JEPA con predictor y profesor EMA (no incluidos en el repo) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 segundo por parche de 200 muestras a 200 Hz, con solapamiento de 20 muestras; ventana contextual definida por el wrapper, no disponible como valor fijo |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no disponible (modelo de señales EEG, no lingüístico) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (model.safetensors más subcarpetas epoch_01 a epoch_09) |

## Arquitectura y entrenamiento

El codificador combina un tokenizador de parches (`feature_encoder.*`) que convierte la señal EEG en tokens a partir de ventanas de 1 segundo (200 muestras, solapamiento de 20) y un transformer (`model.*`). El preentrenamiento sigue el marco JEPA: un predictor proyecta las representaciones del contexto hacia los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. Este checkpoint usa radio espacial "all" (enmascara todos los canales) y longitud temporal de 2 parches, con `pct_unmasked = 0.45`.

Los datos de preentrenamiento son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido para poder redistribuir los pesos. El entrenamiento duró 10 épocas en 2 GPU H100, con batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros. La entrada debe estar en voltios; el wrapper aplica un factor de 1e+06 y un escalado `median_std_clip` con recorte en σ = 15, por lo que no hay que estandarizar los datos previamente.

## Capacidades

- Extracción de características de señales EEG multicanal para tareas downstream de clasificación y regresión.
- Independencia de montaje: funciona con cualquier conjunto de electrodos si se dispone de sus coordenadas 3D.
- Procesamiento de ventanas de 1 segundo a 200 Hz con solapamiento configurable.
- Representaciones contextuales aptas para sondas lineales (ridge) sin reentrenar el codificador.
- Fine-tuning supervisado mediante la integración con OpenEEGBench.
- Checkpoints intermedios (épocas 1 a 9) para estudiar la evolución del preentrenamiento.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Detección de crisis epilépticas: con el codificador congelado y una sonda ridge se obtiene una accuracy balanceada de 0,804 en chbmit, adecuada para sistemas de alerta temprana en monitorización continua.
- Clasificación de estados de sueño: el modelo alcanza 0,497 en isruc-sleep, útil como extractor de características en pipelines de polisomnografía que necesitan reducir la dependencia de anotaciones.
- Detección de anomalías en EEG clínico (tuab): 0,706 de accuracy balanceada permite cribar registros anómalos antes de la revisión experta.
- Investigación en interfaces cerebro-computador: sirve como extractor de referencia para comparar geometrías de enmascaramiento en tareas de decodificación motora (bcic2a, bcic2020-3).
- Estudios de reproducibilidad: al ser uno de 58 modelos con receta idéntica, permite aislar el efecto de la geometría de la máscara en experimentos controlados.
- Clasificación de estados cognitivos y vigilancia (seed-v, seed-vig): útil como línea base en estudios de carga mental, aunque el R² negativo en seed-vig desaconseja su uso directo en regresión de vigilancia.
- Preentrenamiento como inicialización: los pesos pueden servir de punto de partida para fine-tuning en datasets pequeños de EEG donde entrenar desde cero no es viable.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre características contextuales aplanadas, 12 datasets y 5 semillas. Accuracy balanceada para clasificación y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | accuracy balanceada | 0,595 ± 0,008 | 5 |
| bcic2020-3 | accuracy balanceada | 0,231 ± 0,010 | 5 |
| bcic2a | accuracy balanceada | 0,263 ± 0,007 | 5 |
| chbmit | accuracy balanceada | 0,804 ± 0,046 | 5 |
| faced | accuracy balanceada | 0,158 ± 0,003 | 5 |
| isruc-sleep | accuracy balanceada | 0,497 ± 0,005 | 5 |
| mdd_mumtaz2016 | accuracy balanceada | 0,698 ± 0,002 | 5 |
| physionet | accuracy balanceada | 0,326 ± 0,006 | 5 |
| seed-v | accuracy balanceada | 0,278 ± 0,001 | 5 |
| seed-vig | R² | -0,848 ± 0,008 | 5 |
| tuab | accuracy balanceada | 0,706 ± 0,002 | 5 |
| tuev | accuracy balanceada | 0,815 ± 0,046 | 5 |

No se han publicado en la información disponible comparaciones numéricas directas con los checkpoints recomendados (r = 9 cm, L = 2) ni con otros modelos fundacionales de EEG.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original para el codificador de 12,69 M de parámetros; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento original usó 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas por lotes moderadas.
- Opciones de despliegue: PyTorch nativo con el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Marco | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_rall_L2 (este) | 12,69 M | JEPA, r = all, L = 2 | Parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | JEPA, r = 9 cm, L = 2 | Parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | MAE, r = 9 cm, L = 2 | Parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |

Los dos checkpoints recomendados por el paper (r = 9 cm, L = 2) son las alternativas naturales; los datos de rendimiento comparativo entre ellos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es el recomendado por el paper: la geometría óptima es r = 9 cm y L = 2, por lo que este modelo debe tratarse como referencia del barrido, no como la mejor opción de la familia.
- El repo contiene solo el codificador; el predictor JEPA y el profesor EMA no se distribuyen, lo que impide reanudar el preentrenamiento tal cual.
- El R² negativo en seed-vig (-0,848) indica que las características no capturan bien la regresión de vigilancia; no usar en esa tarea sin fine-tuning.
- Rendimiento bajo en faced (0,158) y bcic2020-3 (0,231), cercano a azar en el primer caso; la transferibilidad depende fuertemente del dataset.
- Requiere entrada en voltios y posiciones de canal en metros; un preprocesado incorrecto degrada las representaciones sin aviso.
- Frecuencia de muestreo fija a 200 Hz: señales a otras tasas deben remuestrearse.
- Riesgo de sesgo por el corpus REVE (323 grabaciones de licencia abierta), con posible infrarrepresentación de poblaciones, montajes y patologías.
- Aunque la licencia CC-BY-4.0 permite uso comercial con atribución, conviene verificar las condiciones del corpus de preentrenamiento para usos derivados.
- No apto para uso clínico directo sin validación externa y supervisión médica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_rall_L2
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (JEPA, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Checkpoint recomendado (MAE, r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/a8gdctp4
