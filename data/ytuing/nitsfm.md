# ytuing/NiTSFM

## Resumen

NiTSFM (NIO Time Series Foundation Model) es un modelo fundacional de prediccion de series temporales desarrollado por NIO. Entrenado desde cero sobre una mezcla de series sinteticas y reales, esta disenado para realizar predicciones zero-shot en multiples dominios sin necesidad de reentrenamiento especifico. Con aproximadamente 300 millones de parametros, emplea una arquitectura basada en Transformer con soporte para prediccion probabilistica mediante cuantiles.

El modelo destaca por su capacidad de entrenamiento e inferencia multi-patch (tamanos de parche 2, 4, 8 y 16), lo que le permite representar patrones temporales a multiples resoluciones, asi como por su soporte para covarianzas conocidas en el futuro (calendarios, promociones planificadas). Su ventana de contexto alcanza los 32.768 pasos temporales y puede generar horizontes de prediccion de 512 pasos por pasada, extendibles por bloques.

Es relevante ahora porque los modelos fundacionales de series temporales estan emergiendo como alternativa a los enfoques clasicos (ARIMA, Prophet) y a modelos especificos por dominio, ofreciendo predicciones zero-shot con cuantificacion de incertidumbre. Sin embargo, en el momento de redactar esta ficha, los pesos del modelo no estan disponibles publicamente en el repositorio, que solo contiene documentacion y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-based con multi-patch training e inference |
| Parametros totales | Aproximadamente 300 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados actualmente) |

## Arquitectura y entrenamiento

NiTSFM procesa observaciones historicas como parches de pasos temporales, con diferentes tamanos de parche para capturar patrones a multiples resoluciones. El entrenamiento multi-patch expone al modelo a distintos tamanos durante la fase de aprendizaje, y la inferencia multi-patch combina predicciones de varios tamanos (configuraciones evaluadas con parches de 2, 4, 8 y 16). Ademas, incorpora condicionamiento sobre covarianzas futuras conocidas (informacion de calendario, promociones planificadas) y genera salidas probabilisticas mediante cuantiles de prediccion.

El entrenamiento combina datos sinteticos y reales de series temporales. El unico conjunto divulgado es `gifteval-pretrain`; el resto de datasets de entrenamiento no ha sido revelado. Las series sinteticas aportan diversidad de patrones temporales, mientras que las reales exponen al modelo a patrones propios de aplicaciones practicas. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo numerico de forecasting.

## Capacidades

- Prediccion zero-shot de series temporales en multiples dominios sin reentrenamiento.
- Prediccion probabilistica mediante cuantiles, con horizontes de 512 pasos por pasada (extensibles por bloques).
- Forecasting multivariante con multiples series objetivo.
- Soporte de covarianzas pasadas (past covariates).
- Soporte de covarianzas futuras conocidas (calendar, promociones planificadas).
- Manejo de valores faltantes (marcados como null).
- Inferencia por lotes en flujos de evaluacion.
- Multi-patch ensembling con tamanos 2, 4, 8 y 16.
- No es un modelo linguistico: no genera texto, codigo ni mantiene conversacion.

## Casos de uso

- Prediccion de ventas de vehiculos: el modelo puede proyectar demanda futura a partir de historicos de ventas y covarianzas como campanas comerciales o lanzamientos, aprovechando su capacidad zero-shot para adaptarse a distintas lineas de producto sin reentrenamiento.
- Demanda de recambios y posventa: con series historicas de consumo de piezas y covarianzas de calendario (estacionalidad, dias festivos), NiTSFM puede generar predicciones probabilistas para planificacion de inventario.
- Consumo electrico industrial: el modelo soporta series multivariantes y covarianzas futuras como tarifas horarias o calendarios de produccion, lo que permite construir previsiones con intervalos de cuantiles para gestion energetica.
- Planificacion de capacidad operativa: con contexto de hasta 32.768 pasos, puede modelar series largas de trafico, carga de sistemas o uso de recursos, permitiendo analisis de escenarios con incertidumbre cuantificada.
- Analitica operativa y mantenimiento predictivo: el soporte de valores faltantes y covarianzas pasadas lo hace adecuado para series con huecos (sensores caidos) donde se necesita una linea base probabilista.
- Evaluacion comparativa de modelos de forecasting: investigadores pueden reproducir los resultados reportados en GIFT-Eval, fev-bench y TIME para contrastar con sus propios modelos o pipelines.
- Analisis de escenarios: las predicciones por cuantiles permiten construir escenarios optimista, base y pesimista para planificacion financiera o de produccion.

## Benchmarks y rendimiento

| Benchmark | Metrica | NiTSFM | Direccion |
|---|---|---:|---|
| GIFT-Eval (97 tareas) | Normalized MASE | 0,667433 | Menor es mejor |
| GIFT-Eval (97 tareas) | Normalized CRPS | 0,456182 | Menor es mejor |
| fev-bench (100 tareas) | SQL Skill Score | 49,17 % | Mayor es mejor |
| fev-bench (100 tareas) | MASE Skill Score | 38,09 % | Mayor es mejor |
| TIME (98 tareas) | Normalized MASE | 0,632 | Menor es mejor |
| TIME (98 tareas) | Normalized CRPS | 0,5281 | Menor es mejor |

Notas de protocolo: GIFT-Eval se evaluo con limite de contexto de 16.384; TIME y fev-bench con limite de 32.768. En todas las configuraciones se empleo ensamblado multi-patch con tamanos 2, 4, 8 y 16. Las puntuaciones normalizadas se agregan frente al baseline seasonal-naive. No se ha publicado una comparacion directa con otros modelos fundacionales de series temporales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no estan publicados, por lo que no se han documentado requisitos). Como referencia orientativa para un Transformer de ~300M parametros en precision fp16, se situaria alrededor de 0,6-1 GB solo en pesos, mas memoria para activaciones dependiente del contexto (hasta 32.768 pasos) y del tamano de lote.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; con ese tamano de parametros seria previsible que cupiera en GPUs consumer recientes (por ejemplo, RTX 4090), pero no hay datos oficiales.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no proporciona pesos ni servicio de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | NiTSFM | Modelos fundacionales TSF comparables |
|---|---|---|
| Parametros | ~300M | No disponible en la informacion proporcionada |
| Contexto | 32.768 | No disponible |
| Prediccion probabilistica | Si (cuantiles) | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Pesos publicados | No (solo documentacion) | No disponible |
| Benchmarks | GIFT-Eval, fev-bench, TIME | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Los pesos del modelo, la API y los ejemplos de inferencia no estan disponibles actualmente en el repositorio; solo se ofrece documentacion y resultados de evaluacion. No es posible ejecutarlo en produccion por el momento.
- La calidad de las predicciones depende de la cantidad y representatividad de los datos historicos; cambios estructurales, eventos inusuales y observaciones dispersas degradan la precision.
- La ausencia de covarianzas futuras conocidas puede reducir la exactitud.
- Los intervalos por cuantiles deben verificarse en calibracion sobre el dominio objetivo antes de su uso operativo.
- El modelo no esta disenado para inferencia causal ni como unica base para decisiones de alto riesgo.
- Las observaciones irregulares pueden requerir preprocesado hacia una rejilla temporal regular.
- No se detallan los datos de entrenamiento mas alla de `gifteval-pretrain`, lo que dificulta auditar sesgos potenciales o riesgos de contaminacion con benchmarks.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones mal calibradas fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permitiria uso comercial, pero al no haber pesos publicados esta consideracion es teorica por ahora.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ytuing/NiTSFM
- GIFT-Eval (Space): https://huggingface.co/spaces/Salesforce/GIFT-Eval
- fev-bench leaderboard: https://huggingface.co/spaces/autogluon/fev-leaderboard
- TIME leaderboard: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
