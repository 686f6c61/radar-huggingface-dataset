# PierreGtch/eeg-fm-masking_jepa_r12cm_L4

## Resumen

`eeg-fm-masking_jepa_r12cm_L4` es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (usuario `PierreGtch`) dentro de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. Forma parte de una familia de 58 encoders entrenados con receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales × 6 longitudes temporales × 2 marcos de autoaprendizaje (MAE y JEPA). Este modelo concreto corresponde a un radio espacial de 12 cm y una longitud temporal de 4 parches bajo el marco JEPA.

El modelo resuelve el problema de obtener representaciones transferibles de señales EEG sin depender de etiquetas, algo crítico porque los datasets de EEG anotados son escasos, caros y heterogéneos entre montajes de electrodos. La arquitectura es un transformer sobre parches espacio-temporales con tokenizador de parches, con 12,69 M de parámetros en el codificador, y es agnóstico al montaje: acepta cualquier número y disposición de canales siempre que cada electrodo tenga coordenadas 3D en metros.

Es relevante ahora porque el paper asociado (arXiv:2609.33487) aporta evidencia empírica sobre qué geometría de enmascaramiento funciona mejor, y porque los pesos se distribuyen bajo CC-BY-4.0, lo que permite su redistribución y uso comercial. El modelo se publica como extractor de características congeladas para evaluación mediante OpenEEGBench, no como generador de texto ni como modelo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre parches espacio-temporales con tokenizador de parches; preentrenamiento JEPA (joint-embedding predictive architecture) |
| Parametros totales | 12.692.096 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); longitud máxima de ventana no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de senal EEG, no linguistico) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (`model.safetensors`, mas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El codificador tokeniza la senal EEG en parches de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras) y los procesa con un transformer. En el preentrenamiento JEPA, un predictor proyecta las representaciones del contexto hacia los embeddings que produce un profesor EMA para los parches enmascarados; no se emplea regularizador de varianza/covarianza. La mascara se define por un radio espacial `r = 12 cm` y una longitud temporal `L = 4` parches, con `pct_unmasked = 0.45`. El repositorio contiene únicamente el codificador estudiantil (tensores `feature_encoder.*` y `model.*`), no el predictor ni el profesor EMA.

El entrenamiento usó el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), 10 épocas en 2 × H100, batch size de 600 por GPU, learning rate 0.00024 con warm-up de 3080 pasos y decaimiento final hasta 1e-06, y weight decay 0.01. Se publican los checkpoints intermedios de las épocas 1 a 9 además del final (época 10). El wrapper aplica escalado por ventana `median_std_clip` con recorte en σ = 15 y factor 1e+06, de modo que los datos deben introducirse en voltios sin estandarizar previamente.

## Capacidades

- Extracción de características de senales EEG en formato de ventanas temporales, con salida de embeddings contextuales por parche.
- Independencia de montaje: admite cualquier número y conjunto de canales, siempre que cada canal tenga posición 3D en metros (formato MNE `info["chs"][i]["loc"][:3]`).
- Transferencia a tareas downstream mediante sonda ridge sobre características congeladas (clasificación y regresión).
- Soporte de fine-tuning completo a través de OpenEEGBench con `PretrainedBackbone`.
- Evaluación en 12 datasets de OpenEEGBench: aritmética mental, BCI (bcic2020-3, bcic2a), detección de crisis (chbmit), reconocimiento facial (faced), sueño (isruc-sleep), depresión (mdd_mumtaz2016), physionet, seed-v, seed-vig, tuab y tuev.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es un codificador de senal, no un modelo de lenguaje.

## Casos de uso

- Detección de crisis epilépticas: con características congeladas y una sonda lineal se obtiene balanced accuracy de 0,895 en chbmit; útil para prototipado rápido de sistemas de alerta sin reentrenar el codificador.
- Clasificación de estados de sueño: 0,699 de balanced accuracy en isruc-sleep permite construir un pipeline de estadificación con un cabezal ligero sobre las representaciones extraídas.
- Detección de anomalías en EEG clínico (tuab): 0,811 de balanced accuracy en la tarea de normal/anormal, adecuado como extractor en herramientas de triaje.
- Investigación en depresión: 0,856 en mdd_mumtaz2016 hace viable usar el codificador como base para estudios de biomarcadores con pocas etiquetas.
- Clasificación de tareas cognitivas: 0,738 en arithmetic_zyma2019 sirve para experimentos de carga cognitiva con protocolos de bajo número de ensayos.
- Evaluación comparativa de geometrías de enmascaramiento: al compartir receta con otros 57 encoders, permite aislar el efecto de `r` y `L` en el rendimiento downstream, un caso de uso metodológico directo.
- Extracción de características para modelos aguas abajo en investigación neurocientífica: el formato de salida por parche y la independencia de montaje facilitan su integración en pipelines con datasets heterogéneos.

## Benchmarks y rendimiento

Resultados de OpenEEGBench con codificador congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas (balanced accuracy para clasificación, R² para seed-vig):

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,738 ± 0,032 | 5 |
| bcic2020-3 | balanced acc. | 0,274 ± 0,009 | 5 |
| bcic2a | balanced acc. | 0,393 ± 0,003 | 5 |
| chbmit | balanced acc. | 0,895 ± 0,009 | 5 |
| faced | balanced acc. | 0,285 ± 0,006 | 5 |
| isruc-sleep | balanced acc. | 0,699 ± 0,002 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,856 ± 0,007 | 5 |
| physionet | balanced acc. | 0,500 ± 0,009 | 5 |
| seed-v | balanced acc. | 0,300 ± 0,004 | 5 |
| seed-vig | R² | -0,165 ± 0,014 | 5 |
| tuab | balanced acc. | 0,811 ± 0,004 | 5 |
| tuev | balanced acc. | 0,926 ± 0,035 | 5 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de la familia ni frente a alternativas externas.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador tiene 12,69 M de parámetros (unos 51 MB en fp32 y unos 25 MB en fp16); el consumo dominante es el de activaciones, que depende de `n_chans` y `n_times` y no está cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU con suficiente memoria para las activaciones; el entrenamiento original usó 2 × H100, pero la inferencia y la sonda ridge caben en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque el requisito exacto de activaciones no está disponible.
- Opciones de despliegue: PyTorch nativo mediante `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eeg-fm-masking_jepa_r12cm_L4` (este) | 12,69 M | parches de 1 s a 200 Hz | JEPA, r = 12 cm, L = 4 | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_jepa_r9cm_L2` | no disponible | no disponible | JEPA, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| `eeg-fm-masking_mae_r9cm_L2` | no disponible | no disponible | MAE, r = 9 cm, L = 2 (recomendado en el paper) | CC-BY-4.0 | Hugging Face |
| Otros encoders de la coleccion (58 en total) | no disponible | no disponible | variantes de r y L en MAE y JEPA | CC-BY-4.0 | Hugging Face |

Los dos modelos `r9cm_L2` son los recomendados por el paper como configuración óptima; este modelo `r12cm_L4` es una variante del barrido experimental. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un codificador de EEG: no genera texto ni responde a instrucciones, por lo que no debe evaluarse con criterios de modelos de lenguaje.
- `seed-vig` obtiene R² negativo (-0,165), lo que indica que las características congeladas no predicen la variable objetivo en ese dataset; no debe usarse como evidencia de rendimiento general.
- Rendimiento bajo en `bcic2020-3` (0,274), `faced` (0,285) y `seed-v` (0,300), cercano o por debajo del azar en tareas de múltiples clases; estos resultados desaconsejan su uso directo en esas tareas sin fine-tuning.
- Requiere que todos los canales tengan posición 3D en metros; los datasets sin localizaciones de electrodo no pueden procesarse tal cual.
- Requiere señal a 200 Hz y en voltios, con el escalado interno del wrapper; estandarizar previamente los datos introduce un error de preprocesado.
- Los pesos publicados son solo el codificador estudiantil; el predictor JEPA y el profesor EMA no están incluidos, lo que impide reanudar el preentrenamiento desde este repositorio.
- El corpus de preentrenamiento es el subconjunto abierto de REVE (323 grabaciones), con la diversidad limitada que ello implica; los sesgos por población, montaje o patología no están documentados.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de sobreconfianza en predicciones fuera de distribución de montaje o de patología.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código es MIT. Verificar la obligación de cita del paper en productos derivados.
- Solo se han publicado 16 descargas y 0 likes en el momento de la ficha; el ecosistema de terceros y el soporte comunitario son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r12cm_L4
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Modelo recomendado JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Modelo recomendado MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/fw933z81
