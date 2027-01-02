# ravlad/Syn1-Hybrid-10M

## Resumen

Syn1-Hybrid-10M es un modelo fundacional de forecasting de series temporales desarrollado por Syn Research, publicado en Hugging Face bajo el identificador `ravlad/Syn1-Hybrid-10M`. Se trata de un predictor probabilístico zero-shot compacto con 9,91 M de parámetros en total, diseñado para generar pronósticos (mediana y cuantiles de 0,1 a 0,9) sobre series históricas sin necesidad de ajuste específico por dominio.

El modelo divide su arquitectura en un backbone univariante de 8,16 M de parámetros y un adaptador desacoplado de covariables de 1,75 M que solo se ejecuta cuando se proporcionan covariables, lo que permite un coste de inferencia inferior en escenarios sin información exógena. Soporta contextos de longitud variable, valores faltantes (`NaN`) y, opcionalmente, características de calendario para datos diarios o de mayor granularidad.

Su relevancia radica en la combinación de tamaño reducido (apto para entornos con recursos limitados) con resultados competitivos en GIFT-Eval frente a modelos notablemente más grandes como Timestral-28M o Chronos-Bolt-Small, manteniéndose por debajo de Seasonal Naive en todas las configuraciones evaluadas de MASE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone univariante (8,16 M) + adaptador desacoplado de covariables (1,75 M) |
| Parametros totales | 9,91 M |
| Parametros activos | no disponible |
| Longitud de contexto | Variable por serie (cualquier longitud de array 1D); ventana de predicción configurable (por defecto en el ejemplo: 28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (repo de 0,0 GB; carga vía `Syn1HybridForecaster.from_pretrained`) |

## Arquitectura y entrenamiento

Syn1-Hybrid-10M es un modelo híbrido de series temporales compuesto por dos módulos. El backbone univariante, de 8,16 M de parámetros, procesa la serie histórica y produce los pronósticos probabilísticos (mediana y nueve cuantiles del 0,1 al 0,9). El adaptador de covariables, de 1,75 M, se ejecuta de forma condicional únicamente si se aportan covariables y, según la model card, aporta ganancias principalmente con covariables conocidas en el futuro. El modelo admite características de calendario aplicables por defecto a datos diarios o de mayor granularidad (`calendar_min_dt_s=86400`), ajustable a datos de un minuto en adelante (`calendar_min_dt_s=60`).

El preentrenamiento fue híbrido sobre series sintéticas y datos reales públicos: el corpus GiftEvalPretrain y ocho conjuntos de datos públicos del entrenamiento de Chronos. La evaluación en GIFT-Eval es estrictamente zero-shot, sin ajuste fino y sin datos de las particiones de test en el entrenamiento. La model card no detalla el número de tokens ni si hubo entrenamiento con RLHF/DPO (no disponible).

## Capacidades

- Pronóstico probabilístico zero-shot de series temporales con salida de mediana y cuantiles 0,1 a 0,9.
- Manejo de series de longitud variable en una misma llamada (`contexts` como lista de arrays 1D de longitudes arbitrarias).
- Soporte de valores faltantes mediante `NaN` en las series de entrada.
- Covariables futuras (`future_covariates`, forma `[n_covariates, len(context) + prediction_length]`) y pasadas (`past_covariates`, forma `[n_covariates, len(context)]`), con el adaptador activándose solo cuando corresponde.
- Características de calendario opcionales parametrizadas por `starts` y `freq`, con umbral de granularidad configurable (`calendar_min_dt_s`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Previsión de demanda minorista: para cada SKU se pasa su histórico de ventas con `freq="D"` y se obtienen mediana y cuantiles a 28 días, lo que permite fijar niveles de stock vinculados a percentiles concretos (por ejemplo, el cuantil 0,9 para inventario de seguridad).
- Planificación de capacidad en infraestructura TI: forecasting de consumo de CPU, memoria o tráfico de red por nodo usando series de un minuto o por hora, ajustando `calendar_min_dt_s` y `freq` a la granularidad del dato.
- Gestión energética y predicción de carga eléctrica: previsión de consumo horario o diario con efectos estacionales semanales; la integración de características de calendario captura automáticamente el patrón día de la semana y festivos cuando el dato es diario o más grueso.
- Atención al cliente ya no: no aplica, al no ser un modelo de texto. Se sustituye por previsión de volumen de tickets o llamadas por franja horaria para dimensionar equipos de agentes.
- Monitorización industrial y mantenimiento predictivo: pronóstico de variables de sensores (temperatura, vibración, presión) por activo, usando los cuantiles para detectar desviaciones respecto a la banda esperada.
- Planificación financiera operativa: proyección de flujo de caja o de cobros semanales a partir de históricos contables, con distribución de escenarios en forma de cuantiles para análisis de riesgo.
- Rellenado de huecos y saneado de series: el soporte directo de `NaN` permite introducir series reales incompletas sin imputación previa y obtener pronósticos robustos.
- Evaluación comparativa de pipelines: gracias a la reproducción oficial con el cargador `gift_eval` y `evaluate_model` de GluonTS, sirve como baseline reproducible en estudios de forecasting.

## Benchmarks y rendimiento

Resultados en GIFT-Eval (97 configuraciones, media geométrica de la métrica relativa a Seasonal Naive; menor es mejor):

| Modelo | rel. MASE | short | medium | long | rel. CRPS / WQL |
|---|---:|---:|---:|---:|---:|
| Syn1-Hybrid-10M | 0,6814 | 0,6625 | 0,6971 | 0,7170 | 0,4659 |
| Timestral-28M | 0,6780 | 0,6524 | 0,7006 | 0,7253 | 0,4610 |
| Timestral-5M | 0,7049 | 0,6734 | 0,7375 | 0,7594 | 0,4789 |
| Chronos-Bolt-Small | 0,8221 | 0,7416 | 0,9200 | 0,9623 | 0,5767 |

Notas de la model card: ninguna configuración es peor que Seasonal Naive en MASE (0 de 97); sí hay una configuración peor en CRPS/WQL.

Resultados en fev-bench (100 tareas, media geométrica relativa a Seasonal Naive, con `calendar_min_dt_s=60`):

| Configuración | Métrica relativa |
|---|---:|
| Con covariables conocidas en el futuro | 0,5123 |
| Sin covariables | 0,5229 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 9,91 M de parámetros en precisión FP32 el peso del modelo ocupa aproximadamente 40 MB, por lo que la memoria necesaria viene dominada por el tamaño de los batch de series y la longitud de contexto, no por los parámetros.
- GPU recomendadas: no disponible en la model card. El tamaño del modelo es compatible con cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y cabe sobradamente en tarjetas con 4 GB de VRAM o menos. La reproducción de GIFT-Eval requiere una GPU, sin especificar modelo.
- Cabe en GPU consumer: sí, con una estimación de peso del orden de 40 MB en FP32, cualquier GPU consumer moderna es suficiente; incluso CPU es viable para lotes pequeños.
- Opciones de despliegue: la librería oficial `syn1-hybrid` (instalable vía `pip install "syn1-hybrid[calendar] @ git+https://huggingface.co/ravlad/Syn1-Hybrid-10M"`) expone `Syn1HybridForecaster` y selecciona el dispositivo con `device="auto"`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no disponible; no aplica a modelos de series temporales en PyTorch puro).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Carga típica por llamada: `predict([history], prediction_length=28, starts=["2024-01-01"], freq="D")` produjo en el ejemplo de la model card un array de forma `(1, 28)` para la mediana y `(1, 28, 9)` para los cuantiles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GIFT-Eval rel. MASE | GIFT-Eval rel. CRPS/WQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Syn1-Hybrid-10M | 9,91 M | Variable (arbitraria) | 0,6814 | 0,4659 | Apache-2.0 | Hugging Face (`ravlad/Syn1-Hybrid-10M`) |
| Timestral-28M | 28 M | no disponible | 0,6780 | 0,4610 | no disponible | no disponible |
| Timestral-5M | 5 M | no disponible | 0,7049 | 0,4789 | no disponible | no disponible |
| Chronos-Bolt-Small | no disponible | no disponible | 0,8221 | 0,5767 | no disponible | no disponible |

Syn1-Hybrid-10M se sitúa entre Timestral-5M y Timestral-28M en MASE y CRPS/WQL, con un coste de parámetros muy inferior al de Timestral-28M y muy por delante de Chronos-Bolt-Small en ambas métricas.

## Limitaciones y advertencias

- Modelo numérico de series temporales: no procesa texto ni lenguajes naturales, por lo que cualquier aplicación de NLP queda fuera de su alcance.
- Sesgos y cobertura de dominio: entrenado con datos sintéticos, el corpus GiftEvalPretrain y ocho datasets públicos de Chronos; el comportamiento fuera de dominios representados en el preentrenamiento puede degradarse y no se documentan sesgos específicos (no disponible).
- Riesgo de alucinación: no aplica en el sentido habitual de texto generativo, pero sí existe riesgo de pronósticos poco fiables en series muy cortas, con muchos `NaN` o con patrones no vistos; los cuantiles expresan incertidumbre y conviene usarlos en lugar de la sola mediana.
- Covariables pasadas: la model card indica que el adaptador ayuda principalmente con covariables conocidas en el futuro y que las covariables solo pasadas a menudo no aportaron mejora en sus pruebas; no cabe esperar mejoras sistemáticas en ese caso.
- Calendario: por defecto solo se aplican características de calendario a datos diarios o más gruesos (`calendar_min_dt_s=86400`); para datos de minuto hay que ajustar el parámetro a `calendar_min_dt_s=60`, como se hizo en las pruebas de fev-bench.
- Licencia: Apache-2.0, permisiva para uso comercial; conviene verificar la licencia de los datasets de entrenamiento (GiftEvalPretrain y los datasets públicos de Chronos) al redistribuir derivados.
- Cifras en benchmarks condicionadas al protocolo: los valores de GIFT-Eval dependen del cargador oficial de Salesforce y de `evaluate_model` de GluonTS; desviaciones en el pipeline de evaluación pueden alterar la comparación.
- Reproducción: el notebook oficial requiere Python 3.11 y una GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ravlad/Syn1-Hybrid-10M
- Notebook de reproducción de GIFT-Eval: https://huggingface.co/ravlad/Syn1-Hybrid-10M/blob/main/gift_eval_reproduce.ipynb
- Instalación directa de la librería: `pip install "syn1-hybrid[calendar] @ git+https://huggingface.co/ravlad/Syn1-Hybrid-10M"`
