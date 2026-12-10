# PierreGtch/eeg-fm-masking_jepa_r9cm_L4

## Resumen

eeg-fm-masking_jepa_r9cm_L4 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Se trata de uno de los 58 codificadores entrenados con una receta idéntica en la que solo cambia la geometría de enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 marcos de autosupervisión). Este modelo concreto usa un marco JEPA (joint-embedding predictive architecture) con radio espacial de 9 cm y longitud temporal de 4 parches.

El modelo es un transformer de 12,69 millones de parámetros que actúa como extractor de características congeladas sobre señales EEG. Su relevancia radica en que es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros. Está pensado como backbone para evaluación y fine-tuning en la suite OpenEEGBench.

La ventana de contexto no se expresa en tokens sino en parches de 1 segundo a 200 Hz (200 muestras con solapamiento de 20 muestras). El checkpoint publicado corresponde al final de la época 10 de 10 y se distribuye solo con el codificador (sin el predictor JEPA ni el profesor EMA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de parches + transformer), preentrenamiento JEPA |
| Parametros totales | 12.692.096 (12,69 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Parches de 1 s a 200 Hz (200 muestras, solapamiento de 20); ventana total no especificada en la informacion disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senal EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (encoder only) + config.json + metadata.json; checkpoints intermedios epoch_01 a epoch_09 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA: un predictor mapea el contexto codificado por el encoder a los embeddings que un profesor EMA produce para los parches enmascarados, sin regularizador de varianza/covarianza. El tokenizador de parches (`feature_encoder.*`) y el transformer (`model.*`) son los tensores publicados; el predictor y el profesor EMA no se incluyen. Los pesos publicados son los del encoder estudiante, tal como se evaluaron en el paper.

El preentrenamiento usó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), con un esquema de 10 épocas en 2 × H100, batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay 0,01. La entrada se procesa a 200 Hz en parches de 1 s; el wrapper multiplica por 1e+06 (entrada en voltios) y aplica escalado `median_std_clip` por ventana con recorte en σ = 15. El parámetro `pct_unmasked` es 0,45. El paper recomienda r = 9 cm y L = 2; este checkpoint usa L = 4.

## Capacidades

- Extraccion de caracteristicas EEG: genera embeddings contextuales a partir de senales multicanal con posiciones 3D de electrodos.
- Agnosticismo de montaje: funciona con cualquier numero y conjunto de canales, siempre que cada canal tenga posicion en metros (formato MNE `info["chs"][i]["loc"][:3]`).
- Evaluacion con encoder congelado: pensado para sonda ridge sobre caracteristicas aplanadas (clasificacion y regresion).
- Fine-tuning supervisado: integrable como backbone en OpenEEGBench mediante `PretrainedBackbone`.
- Checkpoints intermedios: épocas 1 a 9 disponibles en subcarpetas para estudiar la dinamica de entrenamiento.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: es un modelo de representacion de senal, no un modelo generativo de texto.

## Casos de uso

- Clasificacion de tareas cognitivas: con el encoder congelado y una sonda ridge se obtiene un balanced accuracy de 0,722 en arithmetic_zyma2019, util para prototipos de interfaces cerebro-computador.
- Deteccion de crisis epilepticas: el modelo alcanza 0,882 de balanced accuracy en chbmit, adecuado como extractor previo a un clasificador de eventos.
- Deteccion de anomalias en EEG clinico: con 0,940 en tuev y 0,810 en tuab, sirve para cribado de segmentos anormales en pipelines de revision.
- Clasificacion de estados de sueno: 0,686 en isruc-sleep permite construir un estadificador de fases del sueno sobre caracteristicas congeladas.
- Investigacion en depresion: 0,840 en mdd_mumtaz2016 lo hace util para estudios de biomarcadores con pocas etiquetas.
- Estudio de geometrias de enmascaramiento: al ser uno de 58 modelos con receta identica, permite ablaciones controladas sobre el efecto del radio y la longitud del enmascaramiento.
- Fine-tuning en nuevos montajes: su agnosticismo de canales facilita adaptarlo a equipos con configuraciones de electrodos distintas a las del preentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card: encoder congelado, ridge sobre caracteristicas contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificacion y R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,722 ± 0,019 | 5 |
| bcic2020-3 | balanced acc. | 0,276 ± 0,023 | 5 |
| bcic2a | balanced acc. | 0,426 ± 0,010 | 5 |
| chbmit | balanced acc. | 0,882 ± 0,028 | 5 |
| faced | balanced acc. | 0,278 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,686 ± 0,006 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,840 ± 0,005 | 5 |
| physionet | balanced acc. | 0,536 ± 0,008 | 5 |
| seed-v | balanced acc. | 0,307 ± 0,002 | 5 |
| seed-vig | R² | -0,277 ± 0,006 | 5 |
| tuab | balanced acc. | 0,810 ± 0,003 | 5 |
| tuev | balanced acc. | 0,940 ± 0,025 | 5 |

Los resultados en bcic2020-3, faced y seed-v estan cerca del azar, y el R² negativo en seed-vig indica que el modelo no captura bien esa tarea de regresion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,69 M de parametros, el encoder en fp32 ocupa aproximadamente 50 MB, y en fp16 unos 25 MB. El repo completo pesa 0,5 GB por incluir los checkpoints intermedios.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento original uso 2 × H100, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: el codigo oficial via `pip install git+https://github.com/PierreGtch/eeg-fm-masking`, con `ContextualEncoderBenchmarkWrapper` y `safetensors.torch.load_file`; integracion con OpenEEGBench mediante `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Marco | Mascara (r, L) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r9cm_L4 (este) | 12,69 M | JEPA | 9 cm, 4 parches | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | JEPA | 9 cm, 2 parches | CC-BY-4.0 | Hugging Face (recomendado en el paper) |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | MAE | 9 cm, 2 parches | CC-BY-4.0 | Hugging Face (recomendado en el paper) |

Los tres pertenecen a la misma familia de 58 codificadores con receta identica; las diferencias de rendimiento entre ellos son el objeto del paper. No se dispone de comparativas con modelos EEG de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El repo contiene solo el encoder; el predictor JEPA y el profesor EMA no se distribuyen, por lo que no se puede reproducir el preentrenamiento completo con estos pesos.
- El checkpoint publicado es el de la epoca 10; las epocas 1 a 9 estan en subcarpetas y pueden tener rendimiento distinto.
- Requiere estrictamente senales a 200 Hz en voltios y posiciones de canal en metros; no estandarizar los datos antes de pasarlos al wrapper.
- Rendimiento pobre en varias tareas: bcic2020-3 (0,276), faced (0,278) y seed-v (0,307) estan cerca del azar, y seed-vig tiene R² negativo (-0,277).
- El paper recomienda r = 9 cm y L = 2; este checkpoint usa L = 4, por lo que no es la configuracion optima segun los autores.
- Entrenado solo con el subconjunto de licencia abierta de REVE (323 grabaciones), lo que limita la diversidad de datos respecto al corpus completo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; el codigo es MIT.
- No es un modelo de texto ni generativo: no admite prompts, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo por la composicion del corpus de preentrenamiento y por la poblacion de los datasets de evaluacion; no se documentan analisis de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L4
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado (JEPA, r9cm L2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Modelo recomendado (MAE, r9cm L2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Run de entrenamiento en W&B: https://wandb.ai/pierregtch/chan-inv-clf/runs/sxgumypr
