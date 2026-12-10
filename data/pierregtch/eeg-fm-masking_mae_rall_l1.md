# PierreGtch/eeg-fm-masking_mae_rall_L1

## Resumen

`eeg-fm-masking_mae_rall_L1` es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) por Pierre Guetschel (usuario de Hugging Face `PierreGtch`). Forma parte de un estudio sistemático publicado en el paper *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487) en el que se entrenan 58 codificadores con una receta idéntica y se varía únicamente la geometría de enmascaramiento: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado (MAE y JEPA). Este checkpoint concreto corresponde a la celda `r = all` (enmascaramiento sobre todos los canales) y `L = 1` (un parche temporal), con un porcentaje de parches no enmascarados del 45 %.

El modelo no es un generador de texto ni un LLM: es un extractor de características para señales EEG. Su función es convertir ventanas multicanal de EEG en representaciones latentes contextuales que sirven como entrada a clasificadores ligeros (ridge regression/classification) o para fine-tuning en tareas downstream como detección de epilepsia, clasificación de sueño o decodificación de estados cognitivos. Con 12,69 millones de parámetros en el codificador, es un modelo muy compacto que puede ejecutarse en CPU y en GPUs de consumo.

Su relevancia radica en dos factores. Primero, el paper subyacente responde a una pregunta metodológica abierta en el campo de los foundation models de EEG: qué geometría de enmascaramiento produce mejores representaciones. Segundo, la liberación de 58 checkpoints con receta controlada permite a la comunidad aislar el efecto de una sola variable y reutilizar los pesos bajo licencia CC-BY-4.0. Este checkpoint en particular es el de referencia para la celda `r = all, L = 1` y no el recomendado por los autores (que recomiendan `r = 9 cm, L = 2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (patch tokeniser `feature_encoder.*` + transformer `model.*`), preentrenado como masked autoencoder (MAE) |
| Parametros totales | 12.692.096 (codificador; el decodificador MAE no se distribuye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrada segmentada en parches de 1 s (200 muestras a 200 Hz) con solapamiento de 20 muestras; el numero de parches depende de `n_times` configurado en el wrapper |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no aplica (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (`model.safetensors` en raiz + `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de masked autoencoding aplicado a EEG. La senal se divide en parches de 1 segundo (200 muestras a 200 Hz) con un solapamiento de 20 muestras entre parches consecutivos. Un tokenizador de parches (`feature_encoder.*`) proyecta cada parche multicanal a un embedding, y un transformer (`model.*`) procesa la secuencia de parches no enmascarados. La geometria de enmascaramiento de este checkpoint es `r = all` (se enmascaran todos los canales de forma conjunta) y `L = 1` (un unico parche temporal por mascara), dejando visible el 45 % de los parches (`pct_unmasked = 0.45`). Durante el preentrenamiento, un decodificador ligero reconstruye la senal cruda de los parches enmascarados; ese decodificador no se incluye en el repositorio, que solo distribuye el codificador evaluado en el paper.

El preentrenamiento utiliza el subconjunto con licencia abierta del corpus REVE (323 grabaciones), elegido para que los pesos puedan redistribuirse. El schedule comprende 10 epocas en 2 GPUs H100, batch size de 600 por GPU, learning rate de 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. El checkpoint publicado en la raiz corresponde al final de la epoca 10; los estados de las epocas 1 a 9 se guardan en subcarpetas `epoch_01/` a `epoch_09/` con las mismas claves y el mismo `config.json`. El wrapper `ContextualEncoderBenchmarkWrapper` aplica internamente el escalado de entrada: multiplica por un factor de 1e+06 (los datos deben estar en voltios) y aplica un `median_std_clip` por ventana con recorte en sigma = 15, por lo que no debe estandarizarse la senal antes de pasarla al modelo. El modelo es agnostico al montaje: acepta cualquier numero y conjunto de canales siempre que cada uno tenga una posicion 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`).

## Capacidades

- Extraccion de caracteristicas contextuales a partir de senales EEG multicanal con montaje arbitrario (cualquier numero y disposicion de electrodos con posicion 3D).
- Generacion de embeddings por parche temporal y representaciones agregadas aptas para clasificacion y regresion con sondas lineales (ridge).
- Aprendizaje autosupervisado sin etiquetas: el preentrenamiento no requiere anotaciones, solo senal cruda.
- Transferencia a tareas downstream mediante congelacion del codificador y sonda ridge, o mediante fine-tuning completo.
- Compatibilidad con el benchmark OpenEEGBench a traves de `PretrainedBackbone` y del wrapper `ContextualEncoderBenchmarkWrapper`.
- Checkpoints intermedios (epocas 1 a 9) para estudiar la dinamica de entrenamiento y seleccionar el punto optimo por tarea.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es exclusivamente un codificador de senal.

## Casos de uso

- Deteccion de crisis epilepticas: el codificador puede congelarse y alimentar un clasificador ridge para distinguir segmentos con actividad epileptiforme en registros tipo CHB-MIT. En la evaluacion del autor alcanza un balanced accuracy de 0,874 ± 0,020 en `chbmit`, lo que lo hace directamente utilizable como extractor en pipelines de monitorizacion.
- Clasificacion de estadios de sueno: con 0,682 ± 0,003 de balanced accuracy en `isruc-sleep`, sirve como extractor para sistemas de puntuacion automatica de sueno a partir de EEG de una sola noche, reduciendo el coste de anotacion manual.
- Deteccion de anomalias en EEG clinico (TUAB): con 0,783 ± 0,002 en `tuab`, puede integrarse en herramientas de triaje que prioricen registros anormales para revision por neurologos.
- Clasificacion de eventos en EEG intracraneal (TUEV): 0,903 ± 0,044 en `tuev` lo posiciona como extractor competitivo para tareas de deteccion de eventos en registros invasivos, util en investigacion de interfaces cerebro-computador.
- Investigacion en interfaces cerebro-computador (BCI): aunque su rendimiento en `bcic2a` (0,432 ± 0,002) es limitado, el modelo sirve como linea base reproducible para comparar geometrias de enmascaramiento y arquitecturas en tareas de imagineria motora.
- Estudios de carga cognitiva y aritmetica mental: con 0,691 ± 0,026 en `arithmetic_zyma2019`, puede emplearse en experimentos de neurociencia cognitiva para clasificar estados mentales a partir de EEG.
- Analisis de depresion mayor (MDD): 0,807 ± 0,004 en `mdd_mumtaz2016` permite usarlo como extractor en estudios de biomarcadores EEG de depresion, siempre con validacion clinica independiente.
- Reproducibilidad metodologica: al formar parte de una familia de 58 checkpoints con receta identica, es util para experimentos controlados que aíslen el efecto de la geometria de enmascaramiento en el rendimiento downstream.

## Benchmarks y rendimiento

Resultados publicados por el autor en OpenEEGBench con codificador congelado y sonda ridge sobre caracteristicas contextuales aplanadas, 12 datasets y 5 semillas. Balanced accuracy para clasificacion y R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,691 ± 0,026 | 5 |
| bcic2020-3 | balanced acc. | 0,269 ± 0,019 | 5 |
| bcic2a | balanced acc. | 0,432 ± 0,002 | 5 |
| chbmit | balanced acc. | 0,874 ± 0,020 | 5 |
| faced | balanced acc. | 0,312 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,682 ± 0,003 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,807 ± 0,004 | 5 |
| physionet | balanced acc. | 0,553 ± 0,003 | 5 |
| seed-v | balanced acc. | 0,282 ± 0,001 | 5 |
| seed-vig | R² | -0,380 ± 0,011 | 5 |
| tuab | balanced acc. | 0,783 ± 0,002 | 5 |
| tuev | balanced acc. | 0,903 ± 0,044 | 5 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en una tabla unificada; el paper referencia los 58 checkpoints de la familia, pero no se aportan aqui los numeros de los modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el codificador de 12,69 M de parametros (aproximadamente 51 MB de pesos mas activaciones). Cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o fine-tuning, una RTX 4090, A100 o H100 aceleran el proceso, pero no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, etc.), y tambien en CPU.
- Opciones de despliegue: el modelo se carga con `safetensors.torch.load_file` y el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking` (instalable con `pip install git+https://github.com/PierreGtch/eeg-fm-masking`). Integracion con OpenEEGBench via `PretrainedBackbone`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de senal).
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano (12,69 M de parametros) y la entrada de parches de 1 s, se espera latencia muy baja, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_rall_L1 (este) | 12,69 M | Parches de 1 s a 200 Hz, montaje arbitrario | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible en la informacion | Parches de 1 s a 200 Hz, radio 9 cm, L = 2 | no disponible | CC-BY-4.0 | Hugging Face (recomendado por los autores) |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible en la informacion | Parches de 1 s a 200 Hz, radio 9 cm, L = 2, marco JEPA | no disponible | CC-BY-4.0 | Hugging Face (recomendado por los autores) |

La comparativa con modelos de otros autores (por ejemplo, otros foundation models de EEG) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Este checkpoint no es el recomendado por los autores: el paper sugiere `r = 9 cm, L = 2`; usar `r = all, L = 1` solo si se busca reproducir esa celda concreta o como linea base.
- Rendimiento bajo en varias tareas: balanced accuracy de 0,269 en `bcic2020-3`, 0,282 en `seed-v` y 0,312 en `faced`, y R² negativo (-0,380) en `seed-vig`. No es adecuado como extractor universal sin validacion por tarea.
- Requisitos de entrada estrictos: muestreo a 200 Hz, unidades en voltios, posiciones de canal en metros y no estandarizar la senal antes de pasarla (el wrapper aplica su propio escalado). Un preprocesado incorrecto degrada las representaciones.
- El repositorio solo contiene el codificador; el decodificador MAE no se distribuye, por lo que no puede usarse para reconstruccion de senal tal cual.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; el codigo es MIT. Verificar obligaciones de atribucion en productos derivados.
- Sesgos y alucinacion: al ser un extractor de caracteristicas no genera texto, por lo que el riesgo de alucinacion linguistica no aplica; sin embargo, puede producir representaciones erroneas en montajes o poblaciones no representadas en el corpus REVE (323 grabaciones), lo que se traduce en predicciones sesgadas aguas abajo.
- Limitacion de idioma/poblacion: el corpus de preentrenamiento no se detalla por demografia en la informacion disponible; la generalizacion a poblaciones clinicas distintas no esta garantizada.
- Los checkpoints intermedios (epocas 1 a 9) usan el mismo `config.json`; cargarlos requiere el mismo procedimiento y `strict=False`, dejando fuera el buffer de posiciones de canal y la cabeza de clasificacion.
- No hay resultados de benchmarks frente a modelos de otros autores en la informacion proporcionada; las comparaciones deben hacerse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rall_L1
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado (MAE): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado (JEPA): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento en Weights & Biases: https://wandb.ai/pierregtch/chan-inv-clf/runs/yqzaq5j1
