# PierreGtch/eeg-fm-masking_mae_r12cm_L16

## Resumen

`eeg-fm-masking_mae_r12cm_L16` es un codificador de electroencefalografía (EEG) preentrenado mediante un autoencoder enmascarado (MAE), desarrollado por Pierre Guetschel (usuario de Hugging Face `PierreGtch`) en el marco del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de enmascaramiento: 5 radios espaciales y 6 longitudes temporales. Este checkpoint concreto corresponde a un radio espacial de 12 cm y una longitud temporal de 16 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de patologías, sueño, imaginación motora, etc.). Con 12,69 millones de parámetros en el codificador, es deliberadamente compacto, y su valor reside en la comparabilidad sistemática dentro del estudio y en su licencia permisiva (CC-BY-4.0), que permite redistribuir los pesos.

Es relevante ahora porque los modelos fundacionales de EEG están emergiendo como infraestructura para neurotecnología e investigación clínica, y este trabajo aporta evidencia empírica sobre qué geometría de enmascaramiento conviene. El propio autor recomienda para uso general los checkpoints `r9cm_L2` (MAE y JEPA), por lo que este checkpoint debe considerarse una variante de ablation más que la opción por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (encoder de masked autoencoder, MAE) |
| Parametros totales | 12.692.096 (solo codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada en parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); número de canales y de tiempos variable |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión nativa) |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (`model.safetensors` y subcarpetas `epoch_01/` a `epoch_09/`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder enmascarado: el codificador procesa únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal cruda de los parches ocultos. La señal se divide en parches de 1 segundo (200 muestras a 200 Hz con solapamiento de 20 muestras) y el enmascaramiento se define por una geometría espacial (radio de 12 cm) y temporal (16 parches). El parámetro `pct_unmasked` es 0,45. El codificador es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros.

El preentrenamiento utilizó el subconjunto de licencia abierta del corpus REVE (323 grabaciones), lo que permite redistribuir los pesos. El régimen fue de 10 épocas en 2 GPU H100, con batch de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. El checkpoint publicado corresponde al final de la época 10; las épocas 1 a 9 se incluyen como subcarpetas. El wrapper aplica internamente un factor de escala de 1e+06 (entrada en voltios) y un escalado por ventana `median_std_clip` con recorte en σ = 15, por lo que no debe estandarizarse la señal previamente.

## Capacidades

- Extracción de características de señales EEG con codificador congelado o ajustado finamente.
- Clasificación downstream mediante regresión ridge sobre características contextuales aplanadas.
- Generalización entre montajes: funciona con cualquier número y disposición de electrodos con posición 3D.
- Manejo de señales de múltiples sujetos y múltiples conjuntos de datos (12 datasets evaluados en OpenEEGBench).
- Representación contextual que captura información temporal y espacial a través de los parches.
- Compatibilidad con el ecosistema OpenEEGBench mediante `PretrainedBackbone`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales; es exclusivamente un codificador de señales biomédicas.

## Casos de uso

- Detección de anomalías epilépticas: con características congeladas y una sonda ridge se obtiene una balanced accuracy de 0,897 en `chbmit`, lo que permite construir un detector de crisis con muy poco etiquetado y bajo coste computacional.
- Clasificación de estados de sueño: el modelo alcanza 0,637 en `isruc-sleep`; puede integrarse en pipelines de polisomnografía para segmentar fases del sueño a partir de EEG de scalp.
- Detección de depresión: con 0,830 en `mdd_mumtaz2016`, sirve como extractor para cribados asistidos en investigación clínica, siempre con validación adicional.
- Monitorización de atención y carga cognitiva: el dataset `tuab` (0,778) y `tuev` (0,858) muestran utilidad en tareas de normalidad/anormalidad y eventos, aplicable a interfaces cerebro-computador.
- Investigación en imaginación motora: aunque el rendimiento en `bcic2a` es modesto (0,409), el modelo es útil como línea base reproducible para comparar geometrías de enmascaramiento y arquitecturas.
- Ablation y estudio metodológico: al compartir receta con otros 57 checkpoints, permite aislar el efecto de la geometría de enmascaramiento en el rendimiento downstream, un caso de uso directamente alineado con el paper.
- Prototipado rápido en entornos con recursos limitados: sus 12,69 M de parámetros permiten inferencia en CPU o GPU de gama baja para experimentos exploratorios.

## Benchmarks y rendimiento

Resultados de OpenEEGBench con codificador congelado y sonda ridge (12 datasets, 5 semillas; balanced accuracy para clasificación, R² para `seed-vig`):

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,672 ± 0,030 |
| bcic2020-3 | balanced acc. | 0,273 ± 0,015 |
| bcic2a | balanced acc. | 0,409 ± 0,018 |
| chbmit | balanced acc. | 0,897 ± 0,031 |
| faced | balanced acc. | 0,280 ± 0,011 |
| isruc-sleep | balanced acc. | 0,637 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,830 ± 0,002 |
| physionet | balanced acc. | 0,546 ± 0,010 |
| seed-v | balanced acc. | 0,277 ± 0,002 |
| seed-vig | R² | -0,303 ± 0,008 |
| tuab | balanced acc. | 0,778 ± 0,002 |
| tuev | balanced acc. | 0,858 ± 0,002 |

No se han publicado en la información disponible comparaciones numéricas directas con otros modelos fundacionales de EEG; el paper compara las 58 geometrías entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión nativa para el codificador de 12,69 M de parámetros; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en 2 × H100, pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `safetensors`, integración con `open_eeg_bench.backbone.PretrainedBackbone`; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; dado el tamaño, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_r12cm_L16 (este) | 12,69 M | Parches de 1 s a 200 Hz, canales variables | Ver tabla de benchmarks | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | Igual | Recomendado por el autor; cifras no disponibles en esta ficha | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | No disponible | Igual | Recomendado por el autor; cifras no disponibles en esta ficha | CC-BY-4.0 | Hugging Face |

No se dispone de datos de otros modelos fundacionales de EEG (por ejemplo, de familias como EEGPT o BIOT) en la información proporcionada, por lo que la comparación numérica con ellos queda como no disponible.

## Limitaciones y advertencias

- El propio autor recomienda `r9cm_L2` (MAE o JEPA) como configuración por defecto; este checkpoint es una variante de ablation y no la opción óptima.
- Rendimiento bajo en varios datasets: `bcic2020-3` (0,273), `seed-v` (0,277) y `faced` (0,280) están cerca del azar para clasificación balanceada; `seed-vig` presenta R² negativo (-0,303), lo que indica peor ajuste que predecir la media.
- Solo se publica el codificador; el decodificador MAE no está incluido, por lo que no puede usarse para reconstrucción directa sin reentrenar esa parte.
- Requiere entrada en voltios a 200 Hz y posiciones de canal en metros; un preprocesado incorrecto invalida las representaciones.
- Riesgo de sesgo por el corpus de preentrenamiento (subconjunto abierto de REVE, 323 grabaciones): la cobertura demográfica y clínica es limitada y puede no representar poblaciones diversas.
- No es un modelo generativo ni conversacional; no debe emplearse para tareas de texto, tool calling o agentes.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el código es MIT; deben respetarse ambas condiciones y citar el paper.
- Los resultados proceden de una sonda ridge con codificador congelado; el ajuste fino puede alterar el rendimiento y requiere validación propia antes de producción.
- No hay información sobre cuantizaciones ni optimizaciones de despliegue, lo que limita la reproducibilidad de latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r12cm_L16
- Paper: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Checkpoint recomendado MAE: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Checkpoint recomendado JEPA: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Run de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/nd67puc3
