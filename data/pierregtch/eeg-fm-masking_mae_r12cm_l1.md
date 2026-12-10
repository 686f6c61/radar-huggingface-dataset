# PierreGtch/eeg-fm-masking_mae_r12cm_L1

## Resumen

`eeg-fm-masking_mae_r12cm_L1` es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE) por Pierre Guetschel (PierreGtch). Forma parte de un estudio sistemático de 58 encoders entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales × 6 longitudes temporales × 2 marcos de trabajo. Este checkpoint concreto usa un radio espacial de 12 cm y una longitud temporal de 1 parche.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de forma agnóstica al montaje de electrodos. Con 12,69 millones de parámetros en el encoder, es lo bastante pequeño para ejecutarse en hardware modesto, y su entrenamiento sobre el subconjunto con licencia abierta del corpus REVE (323 grabaciones) permite redistribuir los pesos bajo CC-BY-4.0.

Es relevante porque el paper asociado (arXiv:2609.33487) concluye que la geometría de enmascaramiento importa: la configuración recomendada es r = 9 cm y L = 2, no la de este checkpoint (r = 12 cm, L = 1). Aun así, este modelo sirve como punto de comparación y como encoder funcional para extracción de características y evaluación con OpenEEGBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches y autoencoder enmascarado (MAE); se publica solo el encoder |
| Parametros totales | 12.692.096 (encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de senal EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: el encoder procesa únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches enmascarados. La señal se divide en parches de 1 segundo (200 muestras a 200 Hz, con solapamiento de 20 muestras). El enmascaramiento es espacial y temporal: radio espacial r = 12 cm y longitud temporal L = 1 parche, con un parámetro `pct_unmasked` de 0,45. El encoder es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros.

El preentrenamiento usa el subconjunto con licencia abierta del corpus REVE (323 grabaciones). El schedule es de 10 épocas sobre 2 × H100, batch size de 600 por GPU, learning rate 0,00024 con warm-up de 3080 pasos y decaimiento hasta 1e-06, y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 están en subcarpetas `epoch_01/` a `epoch_09/`. No se documenta en la información disponible el uso de RLHF o DPO (no aplica a un modelo de señal). El wrapper aplica internamente escalado por ventana (`median_std_clip`, clip en σ = 15) y multiplica por 1e+06, por lo que los datos no deben estandarizarse previamente.

## Capacidades

- Extracción de características contextuales de señales EEG multicanal, con cualquier montaje de electrodos que incluya posiciones 3D.
- Clasificación y regresión downstream mediante sonda ridge sobre las características congeladas (evaluado en OpenEEGBench).
- Aprendizaje autosupervisado de representaciones sin etiquetas; el encoder puede congelarse o afinarse.
- Adaptación a distintas tareas EEG: aritmética mental, imaginación motora, detección de crisis epilépticas, sueño, depresión, atención visual, entre otras.
- No soporta tool calling, function calling, agentes ni generación de texto: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de visión/audio en el sentido convencional.

## Casos de uso

- Detección de crisis epilépticas: con características congeladas y una sonda ridge se obtiene 0,863 de balanced accuracy en chbmit; útil como extractor en pipelines de monitorización continua con revisión humana.
- Clasificación de estados de sueño: 0,659 de balanced accuracy en isruc-sleep; el encoder puede integrarse en herramientas de análisis de polisomnografía para preetiquetar épocas.
- Detección de anomalías en EEG clínico: 0,808 de balanced accuracy en tuab; sirve como primera etapa de triaje antes de la lectura de un especialista.
- Investigación en imaginación motora: 0,463 de balanced accuracy en bcic2a; útil como baseline reproducible para comparar geometrías de enmascaramiento y arquitecturas.
- Análisis de atención visual: 0,317 de balanced accuracy en faced; adecuado para experimentos controlados donde se busca un encoder ligero y agnóstico al montaje.
- Extracción de características para modelos posteriores: al publicarse solo el encoder, se puede usar como front-end congelado en pipelines de PyTorch y combinar con clasificadores específicos.
- Estudio comparativo de geometrías de enmascaramiento: los checkpoints de épocas 1 a 9 permiten analizar la evolución del aprendizaje y reproducir los experimentos del paper.

## Benchmarks y rendimiento

Evaluación con encoder congelado y sonda ridge sobre características contextuales aplanadas, 12 datasets × 5 semillas. Balanced accuracy para clasificación, R² para `seed-vig`.

| Dataset | Metrica | Resultado (media ± sd) | Semillas |
|---|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,654 ± 0,014 | 5 |
| bcic2020-3 | balanced acc. | 0,258 ± 0,013 | 5 |
| bcic2a | balanced acc. | 0,463 ± 0,012 | 5 |
| chbmit | balanced acc. | 0,863 ± 0,011 | 5 |
| faced | balanced acc. | 0,317 ± 0,002 | 5 |
| isruc-sleep | balanced acc. | 0,659 ± 0,009 | 5 |
| mdd_mumtaz2016 | balanced acc. | 0,844 ± 0,016 | 5 |
| physionet | balanced acc. | 0,580 ± 0,004 | 5 |
| seed-v | balanced acc. | 0,283 ± 0,002 | 5 |
| seed-vig | R² | -0,082 ± 0,004 | 5 |
| tuab | balanced acc. | 0,808 ± 0,002 | 5 |
| tuev | balanced acc. | 0,919 ± 0,031 | 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para el encoder de 12,69 M de parámetros; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento del paper usó 2 × H100, pero la inferencia y la extracción de características caben en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con el paquete `eeg-fm-masking`; integración con OpenEEGBench mediante `PretrainedBackbone`. No hay versiones publicadas para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r12cm_L1 | 12,69 M (encoder) | Parches de 1 s a 200 Hz, montaje libre | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | Parches de 1 s a 200 Hz, montaje libre | Configuración recomendada por el paper; resultados no disponibles aquí | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | Parches de 1 s a 200 Hz, montaje libre | Configuración recomendada por el paper; resultados no disponibles aquí | CC-BY-4.0 | Hugging Face |

## Limitaciones y advertencias

- Este checkpoint no es la configuración recomendada por el paper: la geometría óptima es r = 9 cm y L = 2; usar este modelo como referencia principal puede infravalorar el rendimiento del enfoque.
- Rendimiento bajo en algunas tareas: 0,258 en bcic2020-3, 0,283 en seed-v y 0,317 en faced, cercanos a niveles de azar en clasificación binaria o multiclase desbalanceada.
- R² negativo en seed-vig (-0,082): la sonda ridge no supera a un predictor trivial en esa tarea.
- Requiere datos con posiciones 3D de electrodos en metros y muestreo a 200 Hz; no admite otras frecuencias sin remuestreo previo.
- No debe estandarizarse la señal antes de la entrada: el wrapper aplica su propio escalado.
- Solo se publica el encoder; el decodificador MAE no está incluido, por lo que no se puede usar para reconstrucción directa.
- Riesgo de alucinación no aplica (no genera texto), pero las predicciones downstream pueden ser erróneas y no deben usarse sin validación clínica.
- Sesgos conocidos: no documentados en la información disponible; el corpus REVE puede no representar todas las poblaciones o condiciones clínicas.
- Licencia CC-BY-4.0 permite uso comercial con atribución; el código es MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r12cm_L1
- Paper: https://arxiv.org/abs/2609.33487
- Web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento en W&B: https://wandb.ai/pierregtch/chan-inv-clf/runs/0e8r79dk
- Modelo recomendado (MAE r9cm L2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Modelo recomendado (JEPA r9cm L2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
