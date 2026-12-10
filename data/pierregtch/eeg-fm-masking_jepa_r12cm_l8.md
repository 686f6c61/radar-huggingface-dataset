# PierreGtch/eeg-fm-masking_jepa_r12cm_L8

## Resumen

`eeg-fm-masking_jepa_r12cm_L8` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (usuario de Hugging Face `PierreGtch`) como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). No es un modelo generativo de lenguaje, sino un modelo fundacional de senales biomedicas que produce representaciones vectoriales (embeddings) a partir de ventanas de EEG multicanal, pensado para extraerse como backbone congelado y alimentar clasificadores ligeros en tareas neurologicas descendentes.

El modelo forma parte de una familia controlada de 58 codificadores entrenados con exactamente la misma receta y en los que solo varia la geometria de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de autosupervision. Esta variante concreta usa un marco JEPA (joint-embedding predictive architecture) con radio espacial de 12 cm y longitud temporal de 8 parches. El codificador tiene 12,69 millones de parametros, opera a 200 Hz y es agnostico al montaje: acepta cualquier numero y conjunto de canales siempre que cada uno tenga coordenadas 3D en metros.

Su relevancia es metodologica: el paper no propone un unico modelo "mejor", sino que aisla el efecto de la geometria de enmascaramiento sobre el rendimiento descendente. Esta variante r=12 cm, L=8 no es la recomendada por los autores (que apuntan a r=9 cm, L=2), pero sirve como punto de comparacion reproducible. La licencia CC-BY-4.0 permite redistribuir los pesos, algo poco habitual en modelos fundacionales de EEG, donde muchos entrenamientos usan corpus con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser `feature_encoder.*` + transformer `model.*`); preentrenamiento JEPA con predictor y profesor EMA (no incluidos en el repo) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada dividida en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); numero de parches segun la duracion de la ventana, no disponible un maximo explicito |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no aplica (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (`model.safetensors` + subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador sigue un diseno de transformer sobre parches temporales: la senal EEG se corta en parches de 1 segundo (200 muestras con 20 de solapamiento) y un tokenizador especifico de canal proyecta cada parche, condicionado por la posicion 3D del electrodo, a la dimension del transformer. Esta condicion espacial es lo que hace el modelo independiente del montaje. El entrenamiento usa JEPA: un predictor transforma los embeddings de contexto del codificador en los embeddings que un profesor EMA genera para los parches enmascarados, sin regularizador de varianza/covarianza. La geometria de mascara de esta variante es radio espacial r = 12 cm y longitud temporal L = 8 parches, con `pct_unmasked = 0.45`.

Los datos de preentrenamiento son el subconjunto de licencia abierta del corpus REVE (323 grabaciones), elegido precisamente para que los pesos puedan redistribuirse. El calendario es corto y reproducible: 10 epocas en 2 GPU H100, batch de 600 por GPU, learning rate 0.00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, weight decay 0.01. Se publican los checkpoints de fin de epoca 1 a 9, ademas del de la epoca 10 evaluado en el paper, lo que permite estudiar la evolucion del preentrenamiento. El repo contiene unicamente el codificador estudiante; ni el predictor JEPA ni el profesor EMA se distribuyen.

## Capacidades

- Extraccion de caracteristicas (feature extraction) de senales EEG multicanal a 200 Hz.
- Independencia de montaje: funciona con cualquier numero y disposicion de electrodos, siempre que cada canal tenga posicion 3D en metros.
- Escalado interno de entrada: multiplica por 1e+06 (asume voltios) y aplica normalizacion `median_std_clip` por ventana con recorte en sigma = 15; no requiere estandarizacion previa.
- Representaciones contextuales: los embeddings capturan contexto temporal y espacial, adecuados para sondas lineales (ridge) congeladas.
- Soporte de ajuste fino completo mediante la envoltura `ContextualEncoderBenchmarkWrapper` y OpenEEGBench.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un codificador puro de senal.
- Modo de evaluacion congelado (`PretrainedBackbone`) para comparaciones reproducibles entre datasets.

## Casos de uso

- Deteccion de crisis epilepticas: con un codificador congelado y una regresion ridge sobre las caracteristicas contextuales se obtiene una balanced accuracy de 0,908 en chbmit, lo que lo hace util como extractor en pipelines de monitorizacion de unidades de cuidados intensivos.
- Clasificacion de estados de sueno: alcanza 0,681 en isruc-sleep con sonda lineal, adecuado para prototipos de estadiacion automatica sin reentrenar el backbone.
- Deteccion de anomalias en EEG clinico (tuab): 0,785 de balanced accuracy como extractor congelado, util para triaje previo a revision neurologica.
- Deteccion de eventos epileptiformes en tuev: 0,792, aprovechable en herramientas de preetiquetado de registros largos para reducir carga de anotacion.
- Investigacion en biomarcadores de depresion: 0,835 en mdd_mumtaz2016, sirve como base para estudios de correlacion entre representaciones y diagnosticos.
- Carga cognitiva y aritmetica mental: 0,708 en arithmetic_zyma2019, aplicable en interfaces cerebro-computador experimentales.
- Reproduccion metodologica: al ser una de 58 variantes con receta identica, permite aislar el efecto de la geometria de mascara en experimentos propios, cargando distintos checkpoints de epoca para estudiar la dinamica de preentrenamiento.

## Benchmarks y rendimiento

Resultados del paper con codificador congelado y sonda ridge (12 datasets, 5 semillas). Balanced accuracy para clasificacion y R² para `seed-vig`:

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,708 ± 0,024 | 5 |
| bcic2020-3 | balanced acc. | 0,259 ± 0,022 | 5 |
| bcic2a | balanced acc. | 0,346 ± 0,007 | 5 |
| chbmit | balanced acc. | 0,908 ± 0,041 | 5 |
| faced | balanced acc. | 0,254 ± 0,005 | 5 |
| isruc-sleep | balanced acc. | 0,681 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,835 ± 0,004 | 5 |
| physionet | balanced acc. | 0,462 ± 0,008 | 5 |
| seed-v | balanced acc. | 0,305 ± 0,002 | 5 |
| seed-vig | R² | -0,810 ± 0,040 | 5 |
| tuab | balanced acc. | 0,785 ± 0,003 | 5 |
| tuev | balanced acc. | 0,792 ± 0,065 | 5 |

No se proporcionan en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla; el paper referencia las variantes r=9 cm, L=2 como recomendadas, pero sin cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 12,69 M de parametros, en fp32 ocupa aproximadamente 51 MB de pesos; en fp16 unos 25 MB. La memoria dominante sera la de las activaciones, proporcional al numero de canales y a la duracion de la ventana.
- GPU recomendadas: cualquier GPU moderna sirve; H100/A100 son utiles solo para lotes grandes o ajuste fino. Una RTX 4090 o incluso una GPU integrada puede ejecutar inferencia.
- Cabe holgadamente en GPU de consumo (RTX 3060, 4060, 4090) y en CPU para inferencia por lotes pequenos.
- Despliegue: el repo esta pensado para PyTorch puro con `safetensors` y la libreria `eeg-fm-masking` (instalacion via `pip install git+https://github.com/PierreGtch/eeg-fm-masking`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r12cm_L8 (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA, r=12 cm, L=8 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | JEPA, r=9 cm, L=2 (recomendado por el paper) | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | parches de 1 s a 200 Hz | MAE, r=9 cm, L=2 (recomendado por el paper) | CC-BY-4.0 | Hugging Face |
| Resto de la coleccion (55 variantes) | no disponible por variante | parches de 1 s a 200 Hz | MAE o JEPA con distintas geometrias | CC-BY-4.0 | Hugging Face |

No se dispone de datos de rendimiento de las variantes comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, no hace tool calling ni razona en el sentido de los LLM. Cualquier uso fuera de extraccion de caracteristicas EEG es inadecuado.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios y posiciones de canal en metros. Un preprocesado incorrecto (por ejemplo, estandarizar antes de pasar los datos) degrada las representaciones.
- El repo solo contiene el codificador; el predictor JEPA y el profesor EMA no se distribuyen, lo que impide reproducir el objetivo de preentrenamiento tal cual.
- El paper recomienda r=9 cm, L=2; esta variante r=12 cm, L=8 es una de las 58 configuraciones exploradas y no la de mejor rendimiento esperado.
- Resultados descendentes desiguales: en varios datasets la balanced accuracy es baja (bcic2020-3 0,259, faced 0,254, seed-v 0,305) y el R² de seed-vig es negativo (-0,810), lo que indica que el codificador congelado no captura bien la variable de vigor en ese conjunto.
- Entrenamiento corto (10 epocas) sobre un subconjunto de REVE (323 grabaciones), lo que limita la cobertura de poblaciones, montajes y patologias.
- No se documentan evaluaciones de sesgo por edad, sexo, patologia o sitio de registro; el riesgo de generalizacion a poblaciones no representadas es real.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige citar el paper y no impone restricciones adicionales; el codigo es MIT.
- No se han publicado datos de cuantizacion ni de despliegue en runtimes de bajas prestaciones; el uso en produccion requerira validacion propia del pipeline de preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L8
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada JEPA r=9 cm, L=2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Variante recomendada MAE r=9 cm, L=2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/b5zaymrl
