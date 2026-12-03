# Tafsut-FM/tafsut-adapter

## Resumen

Tafsut-Adapter es un modelo de correccion de pronosticos de series temporales desarrollado por Tafsut-FM. No genera pronosticos desde cero: toma como entrada el historial de la serie objetivo, los cuantiles de pronostico producidos por un backbone congelado y un conjunto de covariables conocidas en el momento del pronostico (horarios de apertura de tienda, promociones de precio, previsiones meteorologicas, etc.), y devuelve nueve deciles en las unidades originales del objetivo.

El modelo resuelve un problema recurrente en produccion: los backbones de forecasting suelen ignorar informacion exogena disponible en el momento de emitir el pronostico. Tafsut-Adapter actua como una capa de refinamiento ligera (50,3 millones de parametros) que ajusta los cuantiles del backbone incorporando esas covariables, sin necesidad de reentrenar el modelo base. Es agnostico respecto al backbone: acepta los cuantiles de cualquier pronosticador externo, lo que permite integrarlo sobre infraestructuras ya existentes.

La relevancia actual del modelo radica en su enfoque modular y en su licencia MIT, que facilita su adopcion comercial. Con un contexto de hasta 8.192 pasos de historial y un horizonte de 1 a 1.024 pasos por llamada, esta disenado para escenarios de demanda retail, planificacion de capacidad y operaciones con fuerte estacionalidad y eventos exogenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con parcheo no solapado de 16 pasos, streams separados para objetivo y covariables, 8 bloques, anchura 640, 10 cabezas de atencion de anchura 64, SwiGLU de anchura 1.504 |
| Parametros totales | 50.299.660 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 pasos de historial; horizonte de 1 a 1.024 pasos por llamada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `tafsut`, PyTorch) |

## Arquitectura y entrenamiento

Tafsut-Adapter es un transformer encoder que procesa la serie objetivo y las covariables en streams separados, aplicando parcheo no solapado de 16 pasos. Consta de 8 bloques con anchura 640, 10 cabezas de atencion de anchura 64 y capas SwiGLU de anchura 1.504. La salida es una correccion residual sobre los percentiles 10, 50 y 90 del backbone, seguida de una cabeza que coloca los seis deciles intermedios. Acepta entre 1 y 16 covariables alineadas temporalmente y admite valores `NaN` para entradas no disponibles por canal o fecha.

El modelo se entrena como adaptador sobre un backbone congelado (Tafsut-FEV), con una regla explicita de prevencion de leakage: las covariables futuras deben ser conocidas en el origen del pronostico. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). El informe tecnico asociado es arXiv:2611.38847.

Una innovacion destacable es el modo `anchors`: con solo tres cuantiles de entrada (10, 50 y 90), el adaptador interpola los seis deciles intermedios en unidades del objetivo; con los nueve deciles, aprende el espaciado entre ellos. Esto permite usar el adaptador con backbones que solo emiten tres cuantiles.

## Capacidades

- Correccion probabilistica de pronosticos de series temporales: devuelve nueve deciles (del 10 al 90) en las unidades originales del objetivo.
- Incorporacion de covariables exogenas: hasta 16 canales alineados temporalmente, tanto pasados como futuros conocidos en el origen.
- Agnostico al backbone: acepta cuantiles de cualquier pronosticador externo mediante `adapter.refine`.
- Manejo de datos faltantes: soporta `NaN` en canales o fechas no disponibles.
- Procesamiento por lotes: entrada `(batch, time)` para el historial y `(batch, channels, time)` para covariables.
- Pronostico zero-shot sobre el backbone Tafsut-FEV sin reentrenamiento.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo numerico de forecasting.

## Casos de uso

- Planificacion de demanda retail con calendario de apertura: el adaptador ajusta el pronostico del backbone cuando hay cierres extraordinarios o cambios de horario, como muestra el ejemplo de la model card con un cierre adicional en el periodo de pronostico.
- Ajuste por promociones de precio: introduciendo el calendario promocional como covariable futura, el modelo corrige los picos de demanda que el backbone no captura.
- Prevision de demanda energetica con meteorologia: las previsiones de temperatura y radiacion como covariables futuras permiten refinar los cuantiles del backbone en horizontes de hasta 1.024 pasos.
- Gestion de inventario multi-tienda: procesamiento por lotes de cientos de series con covariables compartidas (festivos, campañas) para generar intervalos de incertidumbre accionables.
- Refinamiento sobre infraestructura existente: si la organizacion ya opera un forecaster propio, `adapter.refine` permite añadir informacion exogena sin sustituir el modelo base.
- Planificacion de capacidad en operaciones: uso de los intervalos 60% y 80% para dimensionar personal o recursos con niveles de servicio definidos.
- Investigacion en forecasting probabilistico: banco de pruebas para estudiar la transferencia entre backbones y adaptadores con la regla de leakage documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluacion sobre FEV-Bench con ejemplos zero-shot cualitativos (16 ventanas con historial, mediana del backbone, mediana del adaptador con bandas de incertidumbre y observaciones reservadas), pero no incluye tablas de metricas (CRPS, MASE, etc.) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: con 50,3 millones de parametros, la inferencia en fp32 requiere aproximadamente 0,2 GB de pesos; en fp16 alrededor de 0,1 GB. El consumo real depende del tamano de lote y de la longitud de contexto (hasta 8.192 pasos).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100 y H100 no son necesarias para este tamano, aunque pueden aportar throughput en lotes grandes.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien funciona en CPU, como muestra el ejemplo de la model card con `device="cpu"`.
- Opciones de despliegue: paquete oficial `tafsut` (version 0.2.0, Python 3.10+) sobre PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tafsut-Adapter | 50,3 M | 8.192 pasos de historial; horizonte 1-1.024 | Adaptador de refinamiento sobre backbone congelado con covariables | MIT | Hugging Face (`Tafsut-FM/tafsut-adapter`) |
| Tafsut-FEV (backbone pareado) | no disponible | no disponible | Backbone de forecasting probabilistico | no disponible | Hugging Face (`Tafsut-FM/tafsut-fev`) |
| TiRex-2 | no disponible | no disponible | Forecasting probabilistico con protocolo de transferencia citado en la model card | no disponible | no disponible |

La model card menciona TiRex-2 en relacion con el protocolo de transferencia con prior de nueve deciles y `mode="anchors"`, pero no proporciona especificaciones completas de ese modelo. No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El adaptador no genera pronosticos autonomos: depende de los cuantiles de un backbone; su calidad esta acotada por la del pronosticador base.
- Las covariables futuras deben ser conocidas en el origen del pronostico; introducir informacion no disponible en ese momento invalida la evaluacion (regla de leakage explicita en la model card).
- El orden de canales de las covariables debe mantenerse consistente entre llamadas y lotes.
- No se documentan sesgos especificos, pero al ser un modelo numerico entrenado sobre datos de dominio (ventas retail, segun los ejemplos) puede generalizar peor en dominios muy distintos.
- Riesgo de calibracion deficiente de los intervalos si el backbone produce cuantiles muy alejados de la distribucion real.
- No se dispone de informacion sobre cuantizacion ni sobre rendimiento medido en benchmarks; conviene validar en el dominio propio antes de produccion.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero se recomienda revisar el informe tecnico para condiciones adicionales sobre el backbone pareado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tafsut-FM/tafsut-adapter
- Informe tecnico (arXiv): https://arxiv.org/pdf/2611.38847
- Paquete de inferencia (GitHub): https://github.com/Tafsut-FM/tafsut
- Ejemplos con backbone externo: https://github.com/Tafsut-FM/tafsut#use-the-adapter-with-another-model
- Backbone pareado: https://huggingface.co/Tafsut-FM/tafsut-fev
