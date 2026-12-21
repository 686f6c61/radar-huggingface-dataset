# ytuing/NiTSFM

## Resumen

NiTSFM (NIO Time Series Foundation Model) es un modelo fundacional para predicción de series temporales desarrollado por NIO. Se trata de un transformer de aproximadamente 300 millones de parámetros, entrenado desde cero sobre una mezcla de datos sintéticos y reales, diseñado para realizar predicciones zero-shot en múltiples dominios sin necesidad de ajuste específico.

El modelo destaca por su soporte de predicción probabilística mediante cuantiles, su capacidad de condicionarse en covariables futuras conocidas (como calendarios o promociones planificadas) y su entrenamiento e inferencia multi-patch, que combina predicciones a distintas resoluciones temporales (patch sizes de 2, 4, 8 y 16). Soporta contextos de hasta 32.768 pasos y horizontes de predicción de 512 por pasada, extensibles por bloques.

Es relevante ahora porque los modelos fundacionales de series temporales están emergiendo como alternativa a los enfoques clásicos (ARIMA, ETS) y a los modelos específicos por dominio, permitiendo predicciones zero-shot con incertidumbre cuantificada. Sin embargo, el repositorio actual solo contiene documentación y resultados de evaluación: los pesos, una API y ejemplos de inferencia no están disponibles todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-based |
| Parametros totales | Aproximadamente 300M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos no publicados en el repositorio) |

## Arquitectura y entrenamiento

NiTSFM es un transformer que procesa observaciones históricas como patches de pasos temporales. El entrenamiento multi-patch expone al modelo a distintos tamaños de patch, permitiendo representar patrones temporales a múltiples resoluciones; en inferencia se combinan predicciones de patch sizes 2, 4, 8 y 16. El modelo incorpora condicionamiento sobre covariables futuras conocidas (calendario, promociones planificadas) y produce cuantiles de predicción para describir la incertidumbre a lo largo del horizonte.

El entrenamiento combina series sintéticas (para diversidad de patrones temporales) y series reales. El único conjunto de datos divulgado es `gifteval-pretrain`; el resto de los datos de entrenamiento no se detalla. No se menciona el número total de tokens ni el uso de RLHF o DPO. El checkpoint evaluado es `final_8192`, con configuraciones de inferencia específicas por benchmark (contexto de 16.384 en GIFT-Eval y de 32.768 en TIME y fev-bench).

## Capacidades

- Predicción zero-shot de series temporales en múltiples dominios sin ajuste específico.
- Predicción probabilística mediante cuantiles.
- Predicción multivariante: soporta múltiples series objetivo.
- Covariables pasadas y covariables futuras conocidas.
- Manejo de valores ausentes (marcados como null).
- Inferencia por lotes en flujos de evaluación.
- Horizonte de predicción de 512 pasos por pasada, extensible bloque a bloque.
- Entrenamiento e inferencia multi-patch con tamaños 2, 4, 8 y 16.
- No dispone de capacidades de generación de texto, código, visión ni tool calling (es un modelo numérico de forecasting).

## Casos de uso

- Planificación de demanda de vehículos: NiTSFM puede predecir ventas futuras a partir de series históricas con covariables de calendario y campañas planificadas, aprovechando su contexto de 32.768 pasos para capturar estacionalidades anuales.
- Predicción de demanda de repuestos de posventa: el modelo soporta predicción multivariante de múltiples referencias simultáneamente, útil para planificar inventario de piezas con alta variabilidad.
- Pronóstico de consumo eléctrico industrial: con covariables futuras conocidas (turnos, festivos, paradas programadas), el modelo produce cuantiles que permiten dimensionar contratos de energía y márgenes de seguridad.
- Análisis de escenarios y planificación operativa: la salida probabilística (cuantiles) permite construir intervalos de confianza para evaluar riesgos en planes de capacidad.
- Evaluación comparativa de modelos de forecasting: el modelo sirve como referencia zero-shot en benchmarks como GIFT-Eval, fev-bench y TIME para investigar metodologías de predicción.
- Predicción con datos incompletos: al admitir valores nulos, puede aplicarse a series con huecos de medición sin imputación previa obligatoria, siempre que se preprocesen a una rejilla temporal regular.

## Benchmarks y rendimiento

Resultados locales reportados por el autor con el checkpoint `final_8192`:

| Benchmark | Metrica | NiTSFM | Direccion |
|---|---|---:|---|
| GIFT-Eval (97 tareas) | Normalized MASE | 0,667433 | Menor es mejor |
| GIFT-Eval | Normalized CRPS | 0,456182 | Menor es mejor |
| fev-bench (100 tareas) | SQL Skill Score | 49,17% | Mayor es mejor |
| fev-bench | MASE Skill Score | 38,09% | Mayor es mejor |
| TIME (98 tareas) | Normalized MASE | 0,632 | Menor es mejor |
| TIME | Normalized CRPS | 0,5281 | Menor es mejor |

MASE mide el error absoluto escalado; CRPS y SQL evalúan la calidad de las predicciones probabilísticas. Los skill scores se expresan en porcentaje según el procedimiento de fev-bench. No se proporcionan comparaciones numéricas con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (con ~300M de parámetros, una estimación razonable en FP16 sería de aproximadamente 0,6-1 GB de pesos, más overhead de contexto y lotes, pero el dato no está confirmado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros sería plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: no disponible; el repositorio no incluye pesos ni ejemplos de inferencia ejecutables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la información disponible. Como referencia de categoría, existirían otros modelos fundacionales de series temporales (por ejemplo, los evaluados en GIFT-Eval y TIME), pero no se dispone de datos comparativos concretos de parámetros, contexto o rendimiento frente a NiTSFM en la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados en el repositorio; solo hay documentación y resultados de evaluación. No es posible ejecutar inferencia actualmente.
- La calidad del pronóstico depende de la cantidad y representatividad de los datos históricos.
- Cambios estructurales, eventos inusuales, observaciones dispersas y la ausencia de covariables futuras pueden degradar la precisión.
- Los intervalos de cuantiles deben verificarse para calibración en el dominio objetivo antes de su uso operativo.
- El modelo no está diseñado para inferencia causal ni como única base para decisiones de alto impacto.
- Las observaciones irregulares pueden requerir preprocesamiento a una rejilla temporal regular.
- La mayoría de los datos de entrenamiento no se divulgan, lo que limita la reproducibilidad y el análisis de sesgos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/ytuing/NiTSFM
- GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- fev-bench leaderboard: https://huggingface.co/spaces/autogluon/fev-leaderboard
- TIME leaderboard: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
