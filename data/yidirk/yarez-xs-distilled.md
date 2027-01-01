# yidirk/yarez-xs-distilled

## Resumen

Yarez-xs-distilled es un modelo de prediccion probabilistica de series temporales desarrollado por el usuario yidirk y publicado bajo el identificador `yidirk/yarez-xs-distilled` en Hugging Face. Su proposito concreto es el pronostico de variables electricas y mecanicas de un motor de induccion (corriente RMS, temperatura de devanado, vibracion RMS y nivel de bandas laterales) junto con la estimacion de riesgo de fallo, orientado a mantenimiento predictivo y monitorizacion de condicion.

El modelo es extremadamente pequeno: los metadatos del Hub indican 148.241 parametros (la model card lo redondea a 0,15 M), lo que lo situa en la categoria de modelos ligeros desplegables en CPU o en dispositivos de borde. Emite 9 cuantiles (q05 a q95) por canal y horizonte, ademas de una probabilidad de fallo acumulada, y trabaja con pasos de 15 minutos, una ventana de contexto de 512 pasos y un horizonte de 64 pasos.

Su relevancia actual es metodologica: no se ha entrenado con datos reales de planta, sino exclusivamente con un simulador fisico. Esto lo convierte en una referencia util para evaluar pipelines de pronostico probabilistico y calibracion conforme, pero tambien en un modelo que exige validacion y recalibracion antes de cualquier uso decisorio en produccion. La libreria propietaria `yarez` (version 0.5.0) es necesaria para cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura interna; se infiere un modelo de series temporales con parcheado de 16 pasos, sin confirmacion del autor) |
| Parametros totales | 148.241 (segun metadatos del Hub; la model card indica 0,15 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 512 pasos (se recomienda un historial de al menos 512 puntos); horizonte de prediccion de 64 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales; no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Canales y variables declarados en la model card:

| Tipo de variable | Nombres |
|---|---|
| Objetivos (targets) | `i_rms`, `t_wind`, `vib_rms`, `sideband_db` |
| Covariables conocidas en futuro | `load`, `t_amb` |
| Covariable pasada | `v_supply` |

Otros datos tecnicos relevantes: pasos temporales de 15 minutos, parches de 16 pasos, 6.000 pasos de entrenamiento, calibracion conforme no aplicada, version de libreria Yarez 0.5.0.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo: no se indica si es un transformer, un modelo basado en parches tipo patch-TST, una SSM o una red convolucional. Los unicos datos estructurales disponibles son que opera sobre parches de 16 pasos, con una ventana de contexto de 512 pasos y un horizonte de 64 pasos, y que produce una salida probabilistica de 9 cuantiles (q05 a q95) por cada canal objetivo, ademas de una probabilidad de fallo dentro de una ventana de pasos configurable.

El entrenamiento se realizo durante 6.000 pasos sobre datos generados por un simulador fisico, sin datos reales de planta. No se especifica el numero de tokens, el volumen del dataset sintetico, la composicion de escenarios ni si se emplearon tecnicas de ajuste por preferencias (RLHF o DPO), algo por otra parte poco habitual en modelos de forecasting numerico. Tampoco se aplico calibracion conforme en la version publicada, aunque la API expone un metodo `calibrate` para hacerlo. La evaluacion se realizo sobre el propio simulador, con metricas de pinball, cobertura y Brier.

## Capacidades

- Pronostico probabilistico multi-canal: genera 9 cuantiles (q05 a q95) para los canales `i_rms`, `t_wind`, `vib_rms` y `sideband_db`, con horizonte de 64 pasos de 15 minutos (16 horas).
- Pronostico condicionado a covariables: admite covariables conocidas en el futuro (`load`, `t_amb`) y covariables pasadas (`v_supply`), lo que permite simular escenarios de carga y temperatura ambiente.
- Estimacion de riesgo por umbral: la API `risk(canal, umbral)` calcula la probabilidad de superar un umbral dado en un canal concreto (por ejemplo, `vib_rms` por encima de 7,0).
- Probabilidad de fallo acumulada: `failure_probability_within(n)` devuelve la probabilidad de fallo dentro de una ventana de `n` pasos.
- Backtesting y calibracion: la libreria ofrece `yarez backtest` y `YarezForecaster.calibrate` para validar y recalibrar sobre datos reales.
- Sin capacidades de lenguaje natural, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de proposito general.

## Casos de uso

- Monitorizacion de condicion de motores de induccion en planta: el modelo consume 512 pasos de historial (128 horas a 15 minutos por paso) y devuelve bandas de prediccion para corriente, temperatura y vibracion, lo que permite detectar desviaciones respecto al comportamiento esperado antes de que se alcancen umbrales criticos.
- Mantenimiento predictivo con planificacion de paradas: la salida `failure_probability_within(n)` permite priorizar intervenciones en funcion de la probabilidad de fallo a 8, 16 o 24 horas, integrándose en un sistema de gestion de ordenes de trabajo.
- Analisis de bandas laterales como indicador de fallo mecanico: el canal `sideband_db` con su cuantil q95 (`quantile(0.95, "sideband_db")`) sirve para vigilar la evolucion de componentes frecuenciales asociados a excentricidad o dano en rodamientos.
- Simulacion de escenarios de carga: al aceptar `load` y `t_amb` como covariables futuras, permite estimar el impacto de un aumento de carga o de temperatura ambiente sobre la vibracion y la temperatura de devanado antes de aplicar el cambio en la planta.
- Prototipado de pipelines de pronostico probabilistico: al ser un modelo de 0,15 M de parametros entrenado en simulador, es adecuado como banco de pruebas para evaluar metricas de pinball, cobertura y Brier, y para validar el flujo de calibracion conforme antes de pasar a modelos entrenados con datos reales.
- Despliegue en dispositivos de borde o pasarelas industriales: el reducido numero de parametros y el formato safetensors permiten ejecutar la inferencia en equipos con recursos limitados junto a la adquisicion de datos del motor, sin depender de la nube.
- Docencia e investigacion en forecasting probabilistico: sirve como ejemplo reproducible de generacion de cuantiles y evaluacion de calibracion con datos sinteticos de un simulador fisico.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor sobre el simulador:

| Metrica | Valor |
|---|---|
| Pinball | 0,1404 |
| Cobertura 90 % (cov90) | 0,8364 |
| Cobertura 50 % (cov50) | 0,4759 |
| Pinball `i_rms` | 0,0987 |
| Pinball `t_wind` | 0,0905 |
| Pinball `vib_rms` | 0,1387 |
| Pinball `sideband_db` | 0,2684 |
| Brier | 0,0393 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible. Las metricas anteriores corresponden exclusivamente al simulador de entrenamiento y no a datos de planta reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precision de 32 bits para los 148.241 parametros; el cuello de botella real es el tamano del lote de historial (512 pasos por 7 canales), no los pesos.
- GPU recomendadas: no se requieren GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es sobrada; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, y tambien en CPU de gama baja o en dispositivos de borde.
- Opciones de despliegue: la model card solo documenta la libreria `yarez` (version 0.5.0) mediante `YarezForecaster.from_pretrained`. No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, y al no ser un modelo de lenguaje estas herramientas no son aplicables de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede senalar como referencia cualitativa que los modelos de forecasting probabilistico de series temporales para mantenimiento predictivo suelen tener ordenes de magnitud mas de parametros (millones), pero no se han aportado datos verificables para establecer una comparacion numerica. Por tanto, la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yidirk/yarez-xs-distilled | 148.241 | 512 pasos (horizonte 64) | MIT | Hugging Face, requiere libreria `yarez` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sinteticos de un simulador fisico: el autor advierte explicitamente de que no hay garantia de comportamiento en una maquina real.
- Los umbrales criticos del simulador son valores plausibles pero no calibrados; la etiqueta de "fallo" aprendida corresponde a la severidad critica simulada, no a un fallo real observado.
- La calibracion conforme no se ha aplicado en la version publicada: las coberturas obtenidas (0,8364 para el 90 % y 0,4759 para el 50 %) quedan por debajo de lo nominal, lo que indica intervalos de prediccion demasiado estrechos.
- Es obligatorio validar con datos reales (`yarez backtest`) y recalibrar (`YarezForecaster.calibrate`) antes de cualquier uso para toma de decisiones.
- No sustituye a la monitorizacion conforme a normativa ni al juicio de un experto; el propio autor lo indica.
- Requiere la libreria `yarez` 0.5.0, de codigo no incluido en el repositorio de Hugging Face; esto condiciona la portabilidad y el mantenimiento.
- El rendimiento por canal es desigual: el error de pinball en `sideband_db` (0,2684) es casi el triple que en `t_wind` (0,0905), por lo que las predicciones de bandas laterales son las menos fiables.
- El repositorio no incluye datos de idioma ni capacidades de texto; cualquier uso fuera de series temporales numericas no esta soportado.
- El modelo se publico el 1 de enero de 2027 con 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de uso en produccion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no obstante, las limitaciones tecnicas anteriores siguen aplicando en cualquier uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidirk/yarez-xs-distilled
- Perfil del autor: https://huggingface.co/yidirk
- Libreria `yarez`: no se proporciona enlace en la informacion disponible.
- Paper, blog, repositorio de codigo y demo: no disponibles.
