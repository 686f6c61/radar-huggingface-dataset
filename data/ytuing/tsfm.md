# ytuing/TSFM

## Resumen

NiTSFM (NIO Time Series Foundation Model) es un modelo fundacional de predicción de series temporales desarrollado por NIO y entrenado desde cero sobre una mezcla de datos sintéticos y reales. Con aproximadamente 300 millones de parámetros y una arquitectura basada en Transformer, está disenado para realizar predicciones zero-shot en multiples dominios sin necesidad de reentrenamiento especifico. El repositorio de Hugging Face (ytuing/TSFM) publica la model card y los resultados de evaluacion, pero no distribuye todavia los pesos ni un servicio de inferencia.

El modelo aborda la prediccion probabilistica de series temporales con soporte para variables covariables pasadas y futuras conocidas, multiples series objetivo (multivariante), valores ausentes marcados como nulos y horizontes de prediccion de 512 pasos por pasada, extensibles por bloques. Su relevancia radica en la combinacion de entrenamiento multi-patch (tamanos de patch 2, 4, 8 y 16) con condicionamiento en covariables futuras, lo que permite aplicar un unico modelo a problemas de demanda, energia y analitica operativa sin ajuste fino.

La licencia Apache 2.0 y la publicacion de resultados en tres benchmarks de referencia (GIFT-Eval, fev-bench y TIME) lo convierten en un candidato a evaluar para equipos que necesitan forecasting probabilistico zero-shot, aunque la ausencia actual de pesos descargables limita su uso inmediato en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-based |
| Parametros totales | Aproximadamente 300 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados en el repositorio) |

## Arquitectura y entrenamiento

NiTSFM es un Transformer que procesa observaciones historicas como patches de pasos temporales. El entrenamiento multi-patch expone al modelo a distintos tamanos de patch, de modo que aprende patrones temporales a multiples resoluciones; en inferencia, la configuracion evaluada combina predicciones de patch sizes 2, 4, 8 y 16 (ensamblado multi-patch). La condicionacion en covariables incorpora entradas futuras conocidas (calendario, promociones planificadas) cuando estan disponibles, y la salida es probabilistica mediante cuantiles que describen la incertidumbre a lo largo del horizonte de prediccion.

El entrenamiento combina series sinteticas (que aportan diversidad de patrones temporales) y series reales (que exponen al modelo a patrones de aplicaciones practicas). El unico conjunto de datos divulgado es `gifteval-pretrain`; el resto de los datos de entrenamiento no se detalla. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El horizonte de prediccion es de 512 pasos por forward pass, ampliable bloque a bloque para horizontes mayores. El checkpoint final se evaluo con ajustes de inferencia especificos por benchmark: limite de contexto de 16384 en GIFT-Eval y de 32768 en TIME y fev-bench.

## Capacidades

- Prediccion zero-shot de series temporales en multiples dominios sin reentrenamiento.
- Prediccion probabilistica mediante cuantiles por horizonte.
- Prediccion multivariante con multiples series objetivo.
- Soporte de covariables pasadas y de covariables futuras conocidas (calendario, promociones).
- Manejo de valores ausentes marcados como nulos (`null`).
- Entrenamiento e inferencia multi-patch con ensamblado de patch sizes 2, 4, 8 y 16.
- Horizontes de 512 pasos por forward pass, extensibles por bloques.
- Inferencia por lotes (batch) en flujos de evaluacion.
- No dispone de capacidades de vision, audio, generacion de texto ni tool calling: es un modelo numerico especifico de forecasting.

## Casos de uso

- Prediccion de ventas de vehiculos: el modelo puede proyectar matriculaciones o pedidos futuros condicionando en covariables de calendario (campanas, cierres de trimestre) gracias al soporte de covariables futuras conocidas y a la prediccion cuantil para acotar escenarios optimista y pesimista.
- Demanda de repuestos de posventa: con historial de consumos por referencia y multiples series objetivo, NiTSFM genera predicciones multivariantes que alimentan politicas de stock de seguridad usando los cuantiles como margen de incertidumbre.
- Consumo electrico industrial: el modelo predice carga horaria o diaria condicionando en calendarios laborables y dias festivos, con horizontes de 512 pasos y extension por bloques para planificacion semanal.
- Planificacion de operaciones y analitica operativa: escenarios what-if combinando distintos valores de covariables futuras (promociones planificadas, festivos) para comparar curvas de demanda sin reentrenar el modelo.
- Evaluacion comparativa de modelos de forecasting: los resultados publicados en GIFT-Eval, fev-bench y TIME permiten usar NiTSFM como referencia en estudios de benchmark de series temporales.
- Investigacion academica en modelos fundacionales de series temporales: la combinacion de entrenamiento multi-patch, covariable conditioning y prediccion probabilistica ofrece un caso de estudio documentado con protocolo de evaluacion detallado (97, 100 y 98 tareas en los tres benchmarks).
- Sustitucion de baselines estacionales en pipelines internos: al reportarse metricas normalizadas frente a seasonal-naive, un equipo puede validar si el modelo supera a su baseline actual antes de adoptarlo cuando se publiquen los pesos.

## Benchmarks y rendimiento

| Benchmark | Metrica | NiTSFM | Direccion |
|---|---|---:|---|
| GIFT-Eval | Normalized MASE | 0.667433 | Menor es mejor |
| GIFT-Eval | Normalized CRPS | 0.456182 | Menor es mejor |
| fev-bench | SQL Skill Score | 49.17% | Mayor es mejor |
| fev-bench | MASE Skill Score | 38.09% | Mayor es mejor |
| TIME | Normalized MASE | 0.632 | Menor es mejor |
| TIME | Normalized CRPS | 0.5281 | Menor es mejor |

MASE mide el error absoluto escalado de la prediccion; CRPS y scaled quantile loss (SQL) evaluan las predicciones probabilisticas. Los skill scores de fev-bench se reportan en porcentaje. GIFT-Eval cubre 97 tareas, fev-bench 100 tareas y TIME 98 tareas, con agregacion relativa a la linea base seasonal-naive. No se proporcionan resultados de comparacion numerica frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo Transformer denso de 300 millones de parametros en precision completa (FP32) requeriria aproximadamente 1,2 GB solo para pesos, cuantizado a 8 bits en torno a 300 MB y a 4 bits en torno a 150 MB, mas memoria para activaciones, KV cache y estado de patches (estas cifras son estimaciones genericas, no publicadas por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se han publicado pesos ni requisitos).
- Opciones de despliegue: no disponible; el repositorio no incluye pesos, API ni ejemplos ejecutables de inferencia. El modelo se describe como compatible con inferencia por lotes en los flujos de evaluacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| NiTSFM (NIO) | ~300M | 32768 | Transformer multi-patch, zero-shot, probabilistico, covariables | Apache 2.0 | No publicados (repositorio de documentacion) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no se incluye ninguna comparacion cuantitativa con modelos de la misma categoria; los benchmarks publicados (GIFT-Eval, fev-bench, TIME) permiten situar el modelo frente a las lineas base seasonal-naive, pero no frente a otros modelos fundacionales.

## Limitaciones y advertencias

- Pesos y API no disponibles: el repositorio solo publica model card y resultados de benchmark; no se puede ejecutar el modelo actualmente.
- La calidad del forecast depende de la cantidad y representatividad del historial; cambios estructurales, eventos atipicos y observaciones dispersas degradan la precision.
- Las covariables futuras no disponibles reducen la exactitud; el modelo asume calendarios o promociones planificadas para condicionar la prediccion.
- Los intervalos cuantiles deben comprobarse por calibracion en el dominio objetivo antes de usarlos en produccion.
- No esta disenado para inferencia causal ni como unica base para decisiones de alto impacto.
- Las observaciones irregulares pueden requerir preprocesado a una rejilla temporal regular.
- Tipos de cuantizacion, formatos de pesos y requisitos de hardware no estan documentados.
- No se detalla la composicion completa del dataset de entrenamiento (solo `gifteval-pretrain`), lo que limita el analisis de sesgos y cobertura de dominios.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos impide ejercerlo de momento.

## Enlaces

- [Hugging Face: ytuing/TSFM](https://huggingface.co/ytuing/TSFM)
- [GIFT-Eval (Salesforce) - leaderboard](https://huggingface.co/spaces/Salesforce/GIFT-Eval)
- [fev-bench (AutoGluon) - fev-leaderboard](https://huggingface.co/spaces/autogluon/fev-leaderboard)
- [TIME (Real-TSF) - leaderboard](https://huggingface.co/spaces/Real-TSF/TIME-leaderboard)
