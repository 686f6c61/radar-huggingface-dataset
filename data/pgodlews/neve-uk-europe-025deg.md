# pgodlews/neve-uk-europe-025deg

## Resumen

Névé UK & Europe 0.25° Regional Surface Weather Forecaster es un modelo de predicción meteorológica regional de superficie desarrollado por pgodlews, entrenado para emitir pronósticos nativos a 0,25° (aproximadamente 28 km) con un horizonte de hasta 48 horas sobre Reino Unido, Irlanda, Atlántico Norte, Islandia y Europa occidental, septentrional y central. Cubre una malla exacta de 90 × 270 puntos (6 teselas Névé) entre 45,25°N–67,50°N y 45,00°O–22,25°E, con 18 variables de superficie de ERA5.

El modelo tiene 10,72 millones de parámetros y un checkpoint de 41 MB en safetensors, lo que permite inferencia en CPU de portátil (aproximadamente 1,2 s para un pronóstico de 48 h) o en GPU (aproximadamente 87 ms en una RTX 3090). Se entrenó durante 46 años de reanálisis ERA5 (1979–2024, 134.416 fotogramas cada 3 horas) en una única RTX 3090 en unas 5 horas.

Su relevancia radica en que demuestra que un forecaster regional de alta resolución puede entrenarse y desplegarse con recursos de consumo, con errores de ±1,03 °C de RMSE a 24 h en temperatura a 2 m y 0,86 de ROC-AUC en ocurrencia de lluvia sobre 1.212 rollouts no vistos de 2025–2026. Su ámbito honesto es de 3 a 24 horas (útil hasta unas 36 h); más allá pierde habilidad frente a modelos globales de predicción numérica del tiempo (ECMWF IFS, Met Office UKV, GraphCast).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-ResUNet de 3 niveles con 4 bloques FlashAttention (SDPA) y bloques depthwise ConvNeXt 7×7 en el cuello de botella |
| Parametros totales | 10.720.403 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de series temporales; entrada de 2 estados consecutivos cada 3 h más tendencia, terreno estático y codificación cíclica de hora y día del año) |
| Tipos de cuantizacion | No disponible (checkpoint en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (41 MB, paridad bit-exacta 0,00e+00, sin pickle) |

## Arquitectura y entrenamiento

La red, denominada `LeedsUKWeatherNet` / `RegionalWeatherNet`, es una ConvNeXt-ResUNet de tres niveles que reduce la resolución de 90×270 a 48×136, 24×68 y 12×34. En el cuello de botella incorpora cuatro bloques de FlashAttention (SDPA) de dominio completo junto con bloques depthwise ConvNeXt de kernel 7×7, de modo que los sistemas del Atlántico Norte pueden atender directamente a Reino Unido y Europa en un solo paso. La entrada combina dos estados consecutivos cada 3 horas `[x_{t-3h}, x_t]`, su tendencia `x_t - x_{t-3h}`, campos estáticos (latitud y longitud normalizadas, máscara tierra-mar exacta y proxy barométrico de elevación `-8400 · ln(sp / msl)` que resuelve los Pennines, las Highlands escocesas, Gales, los Alpes y los montes escandinavos) y canales cíclicos de hora UTC y día del año. Dispone de dos cabezas de salida: una actualización residual de estado de 18 canales con acotado físico vectorizado (i10fg, tp, sd, tcwv, ssrd, cape, swh ≥ 0; tcc en [0, 1]) y un logit binario calibrado de ocurrencia de lluvia P(tp > 0).

Los datos provienen del perfil `fine` del dataset `pgodlews/neve-era5` (18 variables de superficie de ERA5 a cadencia de 3 horas, solo ERA5 final sin contaminación de ERA5T). El entrenamiento usó 134.416 fotogramas de 1979-01 a 2024-12 (aproximadamente 71 GB leídos por HTTP range a través de 6 teselas) y dejó como test retenido 4.864 fotogramas de 2025-01 a 2026-08, incluyendo la tormenta Éowyn. El entrenamiento se hizo en dos etapas en una RTX 3090 en bf16 con una pérdida espacial con atenuación interior y un énfasis gaussiano suave de factor 2 sobre Leeds/Gran Bretaña: la etapa 1 (un paso de 3 h, 12 épocas, 149,5 min) redujo la MSE de validación de 0,19384 (persistencia) a 0,04228 (−78,2 %) y la BCE de lluvia de 0,2714 a 0,1769; la etapa 2 (ajuste fino autorregresivo multi-paso, 6 épocas: 2×6 h, 2×12 h, 2×24 h, 157,6 min) refinó el rollout de 24 h. No se documenta RLHF ni DPO, al tratarse de un modelo de predicción y no de lenguaje.

## Capacidades

- Predicción meteorológica regional de superficie a 0,25° con 18 variables de ERA5, hasta un horizonte de 48 horas (16 pasos de 3 h).
- Pronóstico autorregresivo multi-paso con ajuste fino específico para rollouts de 6, 12 y 24 horas.
- Clasificación binaria calibrada de ocurrencia de lluvia (P(tp > 0)) mediante cabeza dedicada.
- Acotado físico de variables no negativas y de fracción nubosa en [0, 1].
- Condicionamiento temporal cíclico (hora UTC y día del año) y geográfico mediante terreno estático de alta resolución efectiva.
- Soporte de entradas personalizadas: la clase `NeveRegionalForecaster` acepta tanto lecturas de rango de Névé ERA5/ERA5T como tensores propios de forma `(2, 18, 90, 270)`.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Pronóstico local para Reino Unido e Irlanda: generación de predicciones de 3 a 24 h de temperatura, viento, lluvia y presión para puntos concretos como Leeds, Londres, Edimburgo o Dublín aprovechando el énfasis gaussiano de entrenamiento en Gran Bretaña y la malla de 28 km.
- Avisos meteorológicos operativos de corto plazo: la cabeza de ocurrencia de lluvia con 0,86 de ROC-AUC permite disparar alertas de precipitación en un horizonte de 6 a 24 h con una única pasada de inferencia en CPU (1,2 s).
- Cuantificación de incertidumbre en gestión de riesgo meteorológico: los rollouts autorregresivos ajustados en la etapa 2 permiten construir trayectorias de 24 a 36 h para estimar escenarios de viento y precipitación en activos expuestos (energía eólica, seguros, logística portuaria).
- Prototipado de investigación en predicción regional: el notebook de Colab y el código `modeling_neve_regional.py` permiten reproducir el entrenamiento o experimentar con entradas propias de `(2, 18, 90, 270)` en una GPU de consumo o incluso en CPU.
- Aplicaciones embebidas y en el borde: con 41 MB de checkpoint y unos 500 MB de RAM, el modelo puede desplegarse en una Raspberry Pi 5, un VPS de bajo coste o un portátil sin GPU para pronósticos de un día completo.
- Educación y demostraciones de predicción con IA: la animación de la tormenta Éowyn a 48 h y 0,25° sirve como material didáctico comparando el pronóstico frente a la verdad de ERA5.
- Evaluación comparativa frente a persistencia y modelos numéricos: los archivos `summary.json` y `metrics.json` permiten reproducir la comparación de habilidad frente a persistencia (mejora del −78,2 % en MSE a 3 h) en pipelines de benchmarking propios.

## Benchmarks y rendimiento

| Metrica | Valor | Ambito |
|---|---|---|
| RMSE temperatura a 2 m (24 h) | ±1,03 °C | Interior de Reino Unido/Europa |
| RMSE temperatura a 2 m (24 h, Leeds) | ±1,24 °C | Celdas de Leeds |
| RMSE MSLP (Leeds) | ±2,68 hPa | Celdas de Leeds |
| RMSE racha de viento | ±1,93 m/s | Dominio |
| ROC-AUC ocurrencia de lluvia | 0,86 | 1.212 rollouts no vistos 2025–2026-08 |
| MSE de validación (un paso de 3 h) | 0,04228 frente a 0,19384 de persistencia (−78,2 %) | Val retenida |
| BCE de lluvia (validación) | 0,1769 (partía de 0,2714) | Val retenida |
| Latencia 48 h (16 pasos), GPU RTX 3090 | 87 ms (5,4 ms/paso) | Benchmark GPU |
| Latencia 48 h (16 pasos), CPU | 1,17 s (73 ms/paso) | Benchmark CPU |
| VRAM / RAM | 110 MB VRAM / ~500 MB RAM | Inferencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de modelo de lenguaje) porque el modelo no es de lenguaje. Tampoco hay comparación directa publicada con GraphCast, ECMWF IFS o Met Office UKV más allá de la advertencia cualitativa de pérdida de habilidad más allá de 30–48 h.

## Requisitos de hardware

- VRAM estimada: 110 MB de VRAM en GPU para un pronóstico completo de 48 h (16 pasos); aproximadamente 500 MB de RAM en CPU.
- GPU recomendadas: funciona en cualquier GPU con 2 GB o más; el benchmark de referencia es una RTX 3090 (87 ms), y se cita compatibilidad con GPU T4 gratuitas de Colab, L4, A100 y Apple MPS. El entrenamiento se realizó en una única RTX 3090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más, como RTX 3050, RTX 4060, GTX 1660, así como en Apple Silicon con MPS.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante PyTorch puro con `modeling_neve_regional.py` y `model.safetensors`, más el notebook de Colab.
- Latencia y throughput: 87 ms por pronóstico de 48 h en RTX 3090 (5,4 ms/paso) y 1,17 s en CPU (73 ms/paso). No se publica throughput por lotes.
- Almacenamiento: 41 MB de disco para `model.safetensors`, más unos 15 MB por fecha de inicialización al recuperar dos marcas temporales desde Névé/ECMWF.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion/horizonte | Ambito | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Névé UK & Europe 0.25° | 10,72 M | 0,25° (~28 km), 48 h | Reino Unido, Atlántico Norte y Europa | CC BY 4.0 | Hugging Face, 41 MB | ±1,03 °C RMSE T2m a 24 h; 0,86 ROC-AUC lluvia |
| GraphCast | No disponible en la informacion | Global | Global | No disponible | No disponible | No disponible en la informacion |
| ECMWF IFS | No disponible en la informacion | Global | Global | No disponible | No disponible | No disponible en la informacion |
| Met Office UKV | No disponible en la informacion | Regional Reino Unido | Reino Unido | No disponible | No disponible | No disponible en la informacion |

La información disponible solo cita GraphCast, ECMWF IFS y Met Office UKV como referencias frente a las que el modelo pierde habilidad más allá de 30–48 h; no se aportan parámetros, licencias ni cifras de rendimiento de esas alternativas, por lo que no se pueden tabular con rigor. No se conocen otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de pronóstico de superficie: no incluye niveles de presión en altura ni forzamiento lateral externo, lo que limita la habilidad a 3–24 h (útil hasta unas 36 h) y provoca deterioro frente a modelos globales 3D más allá de 30–48 h.
- Sistemas atlánticos rápidos que entran por el oeste de 45°O y la ausencia de dinámica de corriente en chorro (jet stream) degradan la habilidad con el horizonte.
- El entrenamiento aplicó un énfasis gaussiano de factor 2 sobre Leeds/Gran Bretaña, por lo que el rendimiento puede ser ligeramente heterogéneo fuera de esa zona (por ejemplo, 1,24 °C en Leeds frente a 1,03 °C en el interior del dominio).
- Acotado físico aplicado solo a ciertas variables; no se documenta tratamiento de valores atípicos extremos ni de eventos severos más allá de lo observado en ERA5.
- Riesgo de deriva en rollouts autorregresivos largos por acumulación de error, mitigado parcialmente con el ajuste fino multi-paso.
- No es un modelo de lenguaje: no puede usarse para tareas de texto, código, visión, tool calling ni agentes; los tags de idioma no están disponibles.
- Licencia CC BY 4.0: permite uso comercial y obras derivadas con atribución obligatoria; no hay restricciones de uso indicadas más allá de la atribución.
- Los datos de referencia proceden de ERA5, con su propia resolución y sesgos; la precipitaron representada (tp) es acumulada y el modelo no sustituye a un sistema operativo de predicción numérica del tiempo.
- Estado del proyecto: 65 descargas y 0 likes en el momento de la consulta; repositorio creado en diciembre de 2026 y actualizado en diciembre de 2026, por lo que el ecosistema de terceros aún es reducido.
- No se han publicado resultados de benchmarks adicionales fuera de los recogidos en `metrics.json`; conviene reproducirlos antes de asumir habilidad en dominios distintos de los evaluados (2025–2026-08).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-uk-europe-025deg
- Dataset de entrenamiento: https://huggingface.co/datasets/pgodlews/neve-era5
- Notebook de Colab (reproducción): https://colab.research.google.com/github/pgodlews/neve/blob/main/notebooks/08_leeds_uk_highres_forecaster.ipynb
- Notebook en GitHub: https://github.com/pgodlews/neve/blob/main/notebooks/08_leeds_uk_highres_forecaster.ipynb
- Repositorio GitHub del proyecto: https://github.com/pgodlews/neve
- Archivos del repo: `model.safetensors`, `modeling_neve_regional.py`, `config.json`, `stats.json`, `static_fields.npz`, `summary.json`, `metrics.json`, `08_leeds_uk_highres_forecaster.ipynb`
