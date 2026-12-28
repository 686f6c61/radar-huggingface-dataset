# pgodlews/neve-vineyard-replant-s2

## Resumen

Névé vineyard replanting vs drought detector es una red neuronal de detección de cambios diseñada para distinguir un viñedo replantado recientemente de uno maduro afectado por sequía severa utilizando imágenes del satélite europeo Sentinel-2. El problema que aborda es conocido: un viñedo nuevo, marrón y seco, es visualmente casi idéntico a uno maduro en estrés hídrico, y la variabilidad interanual del NDVI (del orden de +0,23 en 2021 a −0,25 en 2022) provoca más de 100 falsas alarmas en detectores ingenuos basados en caídas de verdor. El modelo compara el cambio interanual de NDVI de cada parcela con el de sus 8 viñedos vecinos más cercanos, que vivieron el mismo verano, de modo que una caída aislada sugiere replanting y no sequía.

Es un modelo extremadamente pequeño, con 3.279 parámetros por miembro del ensemble (12,8 KB), lo que lo hace viable sobre CPU y en entornos con recursos muy limitados. Lo desarrolla el usuario pgodlews dentro de la suite abierta Névé, que agrupa nueve modelos independientes para viticultura. Su relevancia radica en el coste marginal nulo de despliegue y en que se publican resultados out-of-sample verificados sobre 4.642 parcelas-año en comunas no vistas. El repositorio de Hugging Face no contiene pesos todavía (tamaño 0.0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña con componente de ensemble (nombre de clase `ReplantS2Ensemble`), entrada tabular de 13 características |
| Parametros totales | 3.279 por miembro (12,8 KB por miembro) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de clasificación por parcela; 13 características por muestra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (según etiquetas del repositorio); cifras en la model card: sin pesos publicados (0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un ensemble de redes neuronales mínimas sobre 13 características tabulares extraídas de Sentinel-2 y de datos catastrales/agrícolas: NDVI previo y actual, diferencia bruta, diferencia relativa regularizada por comuna, diferencia relativa respecto a vecinos, NDVI actual y previo de vecinos, z-score de la diferencia local, desviación estándar de la diferencia entre vecinos, edad en años de la parcela, logaritmo del área, pendiente en porcentaje y logaritmo de píxeles interiores. La clave del método es que el modelo normaliza cada observación contra sus 8 parcelas vecinas más próximas, lo que cancela la variabilidad meteorológica interanual compartida.

El entrenamiento declara un protocolo estricto 2018-2020 como train y 2021-2022 con comunas no vistas como test, con la variante adicional de un buffer espacial de 1.000 m. Las comparativas de la model card son contra regresión logística centrada en comuna (`F133_RegCentred_LogReg`) y un GBDT local-vecinal (`GBDT_LocalNeighbour`), más un baseline de NDVI bruto (`F133_Raw_NDVI`) que falla claramente. No se detallan en la información disponible el tamaño de los datasets, la composición exacta de eventos positivos por año, ni detalles de regularización o funciones de pérdida más allá de la métrica Brier reportada.

## Capacidades

- Detección retrospectiva de replanting en parcelas de viñedo a partir de pares de imágenes Sentinel-2 de verano anterior y actual.
- Salida probabilística (`p_replanted`) por parcela, apta para umbrales operativos (p. ej. 0,5 o 0,1).
- Uso de contexto espacial vecinal (8 vecinos más cercanos) para discriminar estrés por sequía (correlacionado entre parcelas) de cambios causados por labores agrícolas.
- Entrada tabular de 13 características precalculadas (no consume imágenes en bruto).
- Despliegue standalone con `ReplantS2Ensemble.from_pretrained` en PyTorch (dependencias ligeras).
- Acompañado de un script de modelado (`modeling_replant_s2`) de licencia MIT para inferencia directa.
- No dispone de soporte de tool calling, agentes, capacidades multilingües ni modo thinking (tarea puramente predictiva).

## Casos de uso

- Monitorización operacional de parcelas en cooperativas vitícolas: cada verano se ejecuta la inferencia sobre las parcelas dadas de alta y se eleva al equipo agronómico la lista de parcelas candidatas a replanting con su probabilidad. Adecuado porque el modelo cancela el efecto año mediante vecinos y reduce las falsas alarmas (de 538 a 9 con umbral 0,1 en los datos 2021-2022 a 0 m de buffer).
- Confección de registros catastrales y gestoría de ayudas PAC: detectar parcelas que han sido recalificadas o modificadas sin declaración, usando los pares de imágenes públicas Sentinel-2 sin coste.
- Validación de siniestros y reclamaciones de seguros agrícolas: usar la probabilidad del modelo como señal previa antes de inspección de campo, diferenciando sequía indemnizable de replanting.
- Priorización de inspecciones de campo: con umbrales altos (p ≥ 0,5) se obtiene alrededor del 97 % de precisión en los resultados publicados (31/41 con 1 falsa alarma), lo que convierte la lista en un orden de visita.
- Dimensionado de la producción y predicción de disponibilidad de uva: identificar replantings adelanta decisiones de compra estructural.
- Integración en pipelines de teledetección en producción: al ser un modelo de 3.279 parámetros con inferencia trivial, puede correr en Lambda/Cloud Functions sobre features tabulares ya extraídas por otro sistema de procesamiento de Sentinel-2, sin GPUs.
- Teaching / validación metodológica: su model card publica resultados negativos y ablaciones, útil como ejemplo reproducible de detección de cambios con contexto vecinal en un pequeño repositorio.
- Herramienta educativa y reproducible: para universidades que quieran mostrar un pipeline completo de teledetección (extracción de NDVI, agregación parcelaria, entrenamiento, validación espacial).

## Benchmarks y rendimiento

Resultados out-of-sample publicados por el autor (train 2018-2020, test 2021-2022, comunas y parcelas no vistas):

| Test (n / eventos) | Buffer | Modelo | Brier | PR-AUC | ROC-AUC | Detectados @p≥0,5 (falsas) | Detectados @p≥0,1 (falsas) |
|---|---|---:|---:|---:|---:|---:|---:|
| Fechas primarias (4.642 / 41) | 0 m | F133_Raw_NDVI (baseline fallido) | 0,02256 | 0,376 | 0,750 | 19 (113) | 21 (538) |
| Fechas primarias (4.642 / 41) | 0 m | F133_RegCentred_LogReg | 0,00382 | 0,722 | 0,901 | 24 (4) | 31 (30) |
| Fechas primarias (4.642 / 41) | 0 m | GBDT_LocalNeighbour | 0,00332 | 0,768 | 0,915 | 29 (7) | 32 (24) |
| Fechas primarias (4.642 / 41) | 0 m | M4B_ReplantS2Net (3,3k) | 0,00239 | 0,799 | 0,892 | 31 (1) | 32 (9) |
| Fechas primarias (4.642 / 41) | 1.000 m | F133_RegCentred_LogReg | 0,00383 | 0,717 | 0,901 | 24 (3) | 31 (29) |
| Fechas primarias (4.642 / 41) | 1.000 m | M4B_ReplantS2Net | 0,00245 | 0,813 | 0,898 | 29 (0) | 32 (10) |
| Fechas S2 alternativas (4.544 / 40) | 0 m | F133_RegCentred_LogReg | 0,00521 | 0,576 | 0,886 | 15 (3) | 24 (17) |
| Fechas S2 alternativas (4.544 / 40) | 0 m | M4B_ReplantS2Net | 0,00436 | 0,722 | 0,891 | 17 (2) | 25 (6) |
| Fechas S2 alternativas (4.544 / 40) | 1.000 m | M4B_ReplantS2Net | 0,00441 | 0,710 | 0,904 | 17 (1) | 24 (5) |

La mejora declarada sobre la regresión logística previa es de un 37,5 % en error Brier. El patrón notable es que en fechas alternativas la detección a p≥0,5 cae de 31 a 17 parcelas.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable (del orden de decenas de KB por miembro del ensemble, más overhead de framworks); cabe en CPU.
- GPU recomendada: ninguna; cualquier CPU con numpy/PyTorch es suficiente. Si se procesan millones de parcelas, una GPU consumer básica (RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer (desde iGPU hasta RTX 4090), y también en entornos Raspberry Pi.
- Opciones de despliegue: inferencia Python directa con PyTorch y `safetensors`; no está pensado para vLLM/TGI/Ollama/llama.cpp (no es un LLM).
- Latencia y throughput estimados: no publicados; dado el tamaño (3.279 parámetros), el cuello de botella será la extracción previa de características desde Sentinel-2, no la inferencia.
- Nota importante: el repositorio declara 0.0 GB y no incluye pesos; la inferencia directa con `from_pretrained` fallará hasta que se publiquen los safetensors.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| M4B_ReplantS2Net (este) | Red neuronal tabular con contexto vecinal | 3.279 por miembro | n/a (13 features) | MIT | Repositorio Hugging Face sin pesos publicados |
| F133_RegCentred_LogReg | Regresión logística | no disponible | n/a (13 features) | no disponible | baseline interno, no publicado como repo |
| GBDT_LocalNeighbour | Gradient boosting con features vecinales | no disponible | n/a (13 features) | no disponible | baseline interno, no publicado como repo |
| F133_Raw_NDVI | Umbraling sobre NDVI bruto | 0 (heurístico) | n/a | n/a | baseline fallido en la model card |

No se han identificado en la información disponible modelos públicos comparables de detección de replanting de viñedo vía Sentinel-2; la única comparación disponible es frente a los baselines reportados por el propio autor.

## Limitaciones y advertencias

- Reconocimiento retrospectivo tras la plantación: requiere imágenes claras de verano anterior y actual; no predice lo que va a ocurrir.
- Necesita al menos 3 píxeles interiores de 10 m, a 7,1 m o más dentro del límite de la parcela; las parcelas muy estrechas o pequeñas quedan fuera del alcance (17/58 eventos sin píxeles interiores suficientes en el dataset F133).
- Sensibilidad a fechas de adquisición: con fechas alternativas de Sentinel-2 la detección a p≥0,5 cae de 31 a 17 parcelas, aunque el PR-AUC mejora de 0,576 a 0,722.
- No puede demostrar causalidad sin verdad de campo: granizo severo, labores inter-fila intensas o arranque sin posterior replantación producen caídas locales de NDVI similares al replanting.
- Limitación de dominio: entrenado solo sobre vinos de una región (communes del autor); la generalización a otras denominaciones o variedades no está validada.
- Licencia MIT permite uso comercial, pero el modelo es un clasificador probabilístico, no un dictamen agronómico definitivo; no debe usarse como única fuente para decisiones legales o de indemnización.
- Riesgo de alucinación no aplicable; riesgo equivalente: clasificar erróneamente parcelas debido a cobertura nubosa o fechas dispares.
- En el momento de la consulta no hay pesos publicados (repo 0.0 GB), por lo que la integración directa con `from_pretrained` no funciona aún.

## Enlaces

- Hugging Face (repositorio del modelo): https://huggingface.co/pgodlews/neve-vineyard-replant-s2
- Suite Névé (otros modelos del autor):
  - https://huggingface.co/pgodlews/neve-frost-dual-height
  - https://huggingface.co/pgodlews/neve-vine-phenology
  - https://huggingface.co/pgodlews/neve-microclimate-lidar
  - https://huggingface.co/pgodlews/neve-evening-frost
  - https://huggingface.co/pgodlews/neve-heat-et0-drift
  - https://huggingface.co/pgodlews/neve-vineyard-vision
