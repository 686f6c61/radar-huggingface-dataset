# shareefa98/wus-ski-snowfall-aifs-subs

## Resumen

El modelo `wus-ski-snowfall-aifs-subs` es un sistema de downscaling y calibración estadística para la predicción subestacional (1 a 4 semanas) de ganancia de equivalente de agua en nieve (SWE) en 836 estaciones de montaña SNOTEL/CDEC del oeste de Estados Unidos y 89 estaciones de esquí de la misma región. Lo desarrolla el usuario shareefa98 y se construye sobre el modelo meteorológico subestacional de código abierto AIFS-SUBS v0.1 de ECMWF (51 miembros, CC BY 4.0).

El problema que resuelve es concreto: los modelos globales subestacionales operan a resoluciones de unos 100 km y presentan sesgos y baja correlación de anomalías en la escala de cuenca montañosa, lo que los hace poco útiles para planificación de nieve en estaciones de esquí. Este sistema aplica una capa de downscaling físico-estadístico (PST Physics+EMOS) y un adaptador LoRA de rango 16 con anclaje de deriva sobre el backbone congelado de AIFS-SUBS, reduciendo el RMSE de la semana 1 de 1,412" a 0,773" y elevando la correlación de anomalías de 0,362 a 0,812.

Es relevante porque demuestra que un modelo de ~0,94 GB con adaptadores ligeros (11,88 MB de LoRA más checkpoints de calibración de menos de 1 MB) puede superar a GEFSv12 de NOAA en la semana 2 en correlación de anomalías (0,520 frente a 0,384) y en R² frente a climatología (+24,8 % frente a -0,2 %) para un caso de uso operativo muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone AIFS-SUBS v0.1 de ECMWF (modelo meteorológico subestacional, 51 miembros) + capa de downscaling PST Physics+EMOS + adaptador LoRA de rango 16 con Slow-Boundary |
| Parametros totales | No disponible (backbone base ~0,94 GB; adaptadores y checkpoints suman ~13,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte temporal de 1 a 4 semanas, días 1 a 28) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida numérica de precipitación en forma de nieve, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`) para checkpoints y adaptadores; `.npz` y `.pkl` para metadatos y tablas de climatología |

## Arquitectura y entrenamiento

El sistema es una arquitectura en capas sobre el modelo AIFS-SUBS v0.1 de ECMWF, que actúa como backbone congelado. La capa 2 (L2) combina un downscaling estadístico PST (Probabilistic Statistical Downscaling) a escala diaria de montaña con calibración CSGD (Censored and Shifted Gamma Distribution) para la ganancia de SWE. Sobre el backbone se añade un adaptador LoRA de rango 16 con un mecanismo Slow-Boundary y anclaje de deriva (drift-anchored v2), que ajusta las representaciones del modelo base sin modificar sus pesos originales.

El entrenamiento se diseñó para evitar fugas de información: la climatología de referencia cubre 1981-2016 excluyendo explícitamente el periodo 2007-2011, que se reserva como conjunto de validación retenido. El modelo de downscaling Stage-2 se entrena con 5 semillas para robustez. Los checkpoints incluidos son: `snowfall_model_v2_detrended.pt` (0,74 MB, 5 semillas), `l2_pst_physics_emos.pt` (0,75 MB, con benchmark sobre 2007-11 retenido y 2025-26 bloqueado) y `l2_aifs_lora_sb_v2_detrended.pt` (11,88 MB, LoRA rango 16). No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento más allá de las observaciones USDA SNOTEL y CA CDEC.

## Capacidades

- Predicción subestacional de ganancia de SWE a 1-4 semanas (días 1-28) para 836 estaciones de montaña del oeste de EE. UU.
- Downscaling de predicciones globales de ~100 km a escala de estación de montaña.
- Ranking de 89 estaciones de esquí del oeste de EE. UU. por probabilidad de nevada, con correlación de rango de 0,77 en semana 1.
- Calibración probabilística mediante CSGD para distribuciones de ganancia de SWE.
- Generación de condiciones iniciales de lag cero a partir de ECMWF Open Data (script incluido).
- Adaptación mediante LoRA sobre backbone congelado, lo que permite ajuste sin reentrenar el modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de predicción meteorológica, no un modelo de lenguaje.

## Casos de uso

- Planificación operativa de estaciones de esquí: el sistema permite clasificar las 89 estaciones cubiertas por probabilidad de nevada a 1-2 semanas, con una correlación de rango de 0,77 en semana 1, lo que ayuda a decidir apertura de pistas, cañones de nieve y personal.
- Gestión de recursos hídricos en cuencas de montaña: la predicción calibrada de ganancia de SWE en 836 estaciones SNOTEL/CDEC permite estimar aportes de deshielo con semanas de antelación, útil para embalses y regadío.
- Investigación en downscaling estadístico: el sistema sirve como referencia reproducible (checkpoints, scripts y climatología incluidos) para comparar métodos de calibración sobre AIFS-SUBS.
- Evaluación comparativa de modelos meteorológicos: los resultados head-to-head frente a GEFSv12 y climatología histórica permiten usar el sistema como benchmark en estudios de predicción subestacional.
- Avisos de riesgo de aludes y nieve extrema: la calibración CSGD proporciona distribuciones de ganancia de SWE que permiten estimar probabilidad de eventos por encima de umbrales.
- Planificación de temporada de deportes de invierno: el ranking de estaciones a semanas 3-4, aunque con menor habilidad (correlación de rango 0,57-0,58), se puede usar como climatología ajustada para reservas y logística.
- Integración en pipelines de investigación meteorológica: los scripts de inferencia y de construcción de condiciones iniciales desde ECMWF Open Data permiten automatizar ejecuciones periódicas.

## Benchmarks y rendimiento

Resultados verificados sobre 836 estaciones de montaña del oeste de EE. UU. (periodo retenido 2007-11, climatología sin fugas 1981-2016):

| Modelo | Semana 1 RMSE / r anomalía / R² | Semana 2 RMSE / r anomalía / R² | Semanas 3-4 RMSE / r anomalía / R² |
|---|---|---|---|
| AIFS-SUBS v0.1 crudo (L0, zero-shot) | 1,412" / 0,362 / -13,0 % | 1,513" / 0,196 / -27,6 % | 2,677" / 0,030 / -68,2 % |
| Media histórica (1981-2016) | 1,329" / 0,000 / 0,0 % | 1,340" / 0,000 / 0,0 % | 2,064" / 0,000 / 0,0 % |
| L2 AIFS congelado + downscaling | 0,779" / 0,811 / +65,6 % | 1,135" / 0,527 / +28,3 % | 1,943" / 0,336 / +11,5 % |
| L2 AIFS fine-tuned LoRA + downscaling | 0,773" / 0,812 / +66,2 % | 1,124" / 0,537 / +29,6 % | 1,939" / 0,343 / +11,8 % |

Comparativa directa frente a NOAA GEFSv12 (semana 2, 16 inicios, 12.759 pares de estación):

| Modelo | r SWE agrupada | r anomalía | RMSE semana 2 | Sesgo | R² vs. climatología |
|---|---|---|---|---|---|
| AIFS-SUBS v0.1 crudo (L0, 100 km) | 0,391 | 0,088 | 1,879" | -0,892" | -37,6 % |
| NOAA GEFSv12 (NWP 2020, `weasd_sfc` crudo) | 0,508 | 0,384 | 1,603" | -0,469" | -0,2 % |
| L2 AIFS congelado + downscaling | 0,625 | 0,491 | 1,405" | -0,238" | +23,1 % |
| L2 AIFS fine-tuned LoRA + downscaling | 0,642 | 0,520 | 1,389" | -0,244" | +24,8 % |

Habilidad de ranking en 89 estaciones de esquí (2007-11 retenido, 174 inicios): semana 1 correlación de rango 0,44 → 0,77 (+0,33), Top-5 recibe +35 % más nieve que el Top-5 climatológico (14,8× el Bottom-5); semana 2 0,44 → 0,57 (+0,13), Top-5 +13 % (7,5-7,8× el Bottom-5); semanas 3-4 0,55 → 0,57-0,58 (+0,02-0,03), con recomendación de emitir como climatología.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone AIFS-SUBS v0.1 pesa ~0,94 GB en pesos, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM debería ser suficiente para el backbone más los adaptadores; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del backbone y de los adaptadores (LoRA de 11,88 MB, checkpoints de calibración de menos de 1 MB).
- Opciones de despliegue: inferencia mediante PyTorch con los scripts incluidos (`scripts/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo numérico.
- Latencia y throughput: no disponibles.
- Requiere descarga separada del backbone base AIFS-SUBS v0.1 (~0,94 GB) desde `ecmwf/aifs-subs-crps-0.1`.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / cobertura | Habilidad semana 2 (r anomalía) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wus-ski-snowfall-aifs-subs (este modelo) | Downscaling + calibración sobre AIFS-SUBS | Estación de montaña, 836 estaciones + 89 resorts | 0,520 | CC BY 4.0 | Hugging Face |
| AIFS-SUBS v0.1 (ECMWF) | Modelo subestacional global | ~100 km, global | 0,088 (crudo) | CC BY 4.0 | Hugging Face (`ecmwf/aifs-subs-crps-0.1`) |
| NOAA GEFSv12 | Modelo NWP operativo | Global, resolución operativa | 0,384 | Pública (NOAA) | Operativo NOAA |
| Climatología histórica 1981-2016 | Referencia estadística | Estación | 0,000 (por definición) | — | — |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo presenta un sesgo negativo de -0,244" en semana 2, inferior al de AIFS-SUBS crudo (-0,892") y al de GEFSv12 (-0,469"), pero no nulo.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones con baja habilidad real; en semanas 3-4 la correlación de anomalías cae a 0,343 y el propio autor recomienda emitir el ranking como climatología.
- Limitaciones de contexto o idioma: cobertura geográfica restringida al oeste de EE. UU. (836 estaciones SNOTEL/CDEC y 89 estaciones de esquí); no es aplicable a otras regiones sin reentrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; debe respetarse también la licencia del backbone AIFS-SUBS v0.1 (CC BY 4.0) y de las observaciones USDA SNOTEL / CA CDEC.
- Caveat para producción: el modelo se construyó sobre AIFS-SUBS v0.1 y requiere descarga separada del backbone; los resultados de benchmark usan el periodo retenido 2007-11 y un periodo bloqueado 2025-26, pero no se garantiza el mismo rendimiento en temporadas futuras.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se especifican tipos de cuantización ni requisitos de hardware detallados, lo que dificulta la planificación de despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shareefa98/wus-ski-snowfall-aifs-subs
- Backbone AIFS-SUBS v0.1 de ECMWF: https://huggingface.co/ecmwf/aifs-subs-crps-0.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
