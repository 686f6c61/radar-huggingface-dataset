# whowhatwherewhyhow/stratum

## Resumen

Stratum NYC v3 es un ensemble multi-modelo de codigo abierto (licencia MIT) desarrollado por el usuario de Hugging Face `whowhatwherewhyhow` para la prediccion causal de riesgos en infraestructura urbana de Nueva York. No es un modelo de lenguaje: es un sistema de forecasting espacio-temporal que cubre 65.615 segmentos de carretera de OpenStreetMap (287.370 aristas dirigidas con 6 atributos), 262 Neighborhood Tabulation Areas y 300 corredores arteriales, y predice de forma conjunta seis familias de riesgos (baches, inundaciones, roturas de tuberias, ordenes de cuadrilla, calificaciones de pavimento y supervivencia multi-horizonte).

El checkpoint unificado `stratum_nyc_v3_unified.pt` (0,1 GB) combina cuatro familias de modelos: una red neuronal de grafos `StratumNetV3` con `GATv2Conv` de 5 semillas y factorizacion de sesgo de reporte, tres GBDT a escala completa (XGBoost, LightGBM y CatBoost) y un meta-stacker de nivel 2 con calibracion Split Conformal al 80%. Ademas integra pronosticos causales semanales de Google TimesFM 2.5 (200M parametros) a nivel de NTA, corredor y distrito para capturar la amplitud de las olas estacionales de congelacion-deshielo.

Su relevancia radica en que separa matematicamente el riesgo fisico real (`P_phys`) del sesgo de notificacion ciudadana via 311 (`P_obs = P_phys * p_rep_eff`), garantizando gradiente nulo `dP_phys/dx_rep == 0`, algo que ningun GBDT puede hacer por si solo. Es un caso practico de ensemble hibrido GNN + arboles + foundation time-series para decision municipal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble hibrido: GNN `StratumNetV3` (GATv2Conv con edge_dim=6, 5 semillas) + XGBoost + LightGBM + CatBoost + meta-stacker nivel 2 + TimesFM 2.5 como entrada temporal |
| Parametros totales | no disponible (checkpoint de 0,1 GB; TimesFM 2.5 integrado tiene 200M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizontes de prediccion 30/60/90/180/365 dias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de Hugging Face); datos geograficos de Nueva York |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint unificado `stratum_nyc_v3_unified.pt`) |
| Libreria | timesfm |
| Pipeline | tabular-classification |
| Cobertura geografica | 65.615 segmentos OSM, 287.370 aristas dirigidas, 262 NTAs, 300 corredores, 5 distritos |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Stratum v3 resuelve cuatro problemas estadisticos distintos con cuatro familias de modelos apiladas. `StratumNetV3` es una GNN con `GATv2Conv(edge_dim=6)` de 5 semillas que propaga mensajes por aristas viales con 6 atributos fisicos, intercambia informacion con supernodos de NTA y corredor a 1 salto, y aplica una factorizacion de dos torres con mascara de entrada para separar `P_obs = P_phys * p_rep_eff` con fuga de gradiente exactamente nula (`max |dP_phys/dx_rep| == 0.0` verificado en cada checkpoint). Ademas impone curvas de supervivencia monotonas en `[30, 60, 90, 180, 365]` dias y una cabeza ZINB (Zero-Inflated Negative Binomial) para conteos de reparacion a 90 dias.

Los tres GBDT se entrenan a escala completa en GPU: XGBoost con `QuantileDMatrix` y `NEGATIVE_SHARE = 1.0`, LightGBM con arboles leaf-wise y CatBoost con arboles simetricos oblivious. Un meta-stacker de nivel 2 ajustado solo en validacion combina los logits base con simplex/ridge sin tocar etiquetas de test, y un calibrador Split Conformal convierte las puntuaciones en intervalos de incertidumbre al 80% (cobertura empirica del 79,2%-80,5% en los 5 origenes). TimesFM 2.5 (200M, `google/timesfm-2.5-200m-pytorch`) aporta pronosticos causales semanales con `normalize_inputs=False`, media aditiva y cuantiles q10/q50/q90 sobre las 262 NTAs, 300 corredores y 5 distritos, mas un guardrail macro de intervalo de prediccion al 80%.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se infiere el uso de datos de NYC DOT, DEP y 311 con ventanas rodantes de 2017 a 2026.

## Capacidades

- Prediccion conjunta de seis familias de riesgo: baches (`P_obs` y `P_phys`), inundaciones de calle, roturas de tuberia de agua, ordenes de cuadrilla, calificacion de pavimento `<= 5.0` y supervivencia multi-horizonte.
- Supervivencia discreta multi-horizonte monotona en 30, 60, 90, 180 y 365 dias.
- Conteos de reparacion a 90 dias con ZINB.
- Intervalos de incertidumbre calibrados al 80% via Split Conformal.
- Descomposicion del sesgo de reporte ciudadano (`P_obs = P_phys * p_rep_eff`) con fuga de gradiente exactamente nula.
- Atribuciones por bloque con TreeSHAP exacto en los GBDT.
- Pronosticos temporales macro de amplitud estacional via TimesFM 2.5 (NTAs, corredores, distritos).
- Razonamiento causal y analisis de supervivencia integrados en el ensemble.
- No es un modelo generativo: no soporta tool calling, ni modo thinking, ni vision, ni audio, ni conversacion multi-turno.

## Casos de uso

- Planificacion de mantenimiento de pavimento: el modelo ordena los 65.615 segmentos por riesgo fisico `P_phys` de bache a 90 dias, permitiendo priorizar cuadrillas por corredor y NTA con atribuciones TreeSHAP por bloque para justificar la decision.
- Gestion de activos de agua: la cabeza de roturas de tuberia (DEP water-main breaks) y la supervivencia a 180/365 dias permiten programar inspecciones y renovaciones antes de fallos criticos.
- Mitigacion de inundaciones urbanas: la prediccion conjunta de inundaciones de calle y baches en la misma arista vial permite identificar intersecciones con riesgo combinado y coordinar DEP con DOT.
- Presupuestacion estacional ante olas de congelacion-deshielo: los pronosticos de TimesFM 2.5 con guardrail macro al 80% permiten anticipar la amplitud de picos invernales de reparaciones (reduccion de MAE de 714,8 a 641,2 segmentos/ventana en la ablacion 2025-2026).
- Auditoria de equidad en notificaciones 311: al separar `P_obs` de `P_phys`, el municipio puede detectar zonas con baja propension de reporte (`p_rep_eff` bajo) y corregir sesgos en la asignacion de recursos.
- Cuantificacion de incertidumbre para decisiones regulatorias: los intervalos Split Conformal al 80% (cobertura empirica 79,2%-80,5%) permiten presentar rangos defendibles ante presupuestos y auditorias.
- Transferencia de backbone fisico entre ciudades: la componente `StratumNetV3` disenada para capturar estructura de grafo vial y debiasing de reporte es reutilizable como base para otros municipios con datos OSM.

## Benchmarks y rendimiento

Comparativa de 5 origenes rodantes (2017 a 2025, media sobre NYC):

| Familia de modelo | AUC media | P@50 media | MAE ciudad media | \|Error de pico\| medio | Rol en el stack |
|---|---|---|---|---|---|
| `v3_stacked` (stack completo) | 0,8643 | 84,5% | 617,4 | 12,9% | Mejor en las 4 metricas |
| XGBoost solo | 0,8636 | 83,8% | 641,7 | 13,0% | Ranker tabular principal + TreeSHAP |
| CatBoost solo | 0,8626 | 83,6% | 666,2 | 15,6% | Estabilizador de varianza y picos |
| LightGBM solo | 0,8625 | 83,5% | 715,1 | 14,9% | Detector leaf-wise de bolsas locales |
| `StratumNetV3` (GNN) solo | 0,8580 | 77,4% | 1.005,5 | 20,1% | Aristas de grafo, `P_phys`, supervivencia |

Ablacion de TimesFM 2.5 en la ventana de test 2025-2026: reduce el MAE de XGBoost de 714,8 a 641,2 segmentos/ventana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint unificado ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (RTX 3060 o superior) y probablemente en CPU para inferencia por lotes.
- GPU recomendadas: el entrenamiento de los GBDT usa GPU (`QuantileDMatrix`, CatBoost GPU); para inferencia no se especifica. Una A100 o H100 no es necesaria para servir el checkpoint.
- Cabe en GPU consumer: si, dado el tamano de 0,1 GB; el modelo base TimesFM 2.5 (200M) es la componente mas pesada y cabe en GPUs de 8-16 GB.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI; es un checkpoint `.pt` cargado via `v3_unified.load_unified_city_model`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stratum NYC v3 (stack completo) | Ensemble GNN + GBDT + TimesFM | 65.615 segmentos NYC, 6 riesgos | 0,8643 | MIT | Hugging Face |
| XGBoost solo con senales TimesFM | GBDT tabular | misma cobertura | 0,8636 | MIT (via Stratum) | incluido en el stack |
| CatBoost solo | GBDT oblivious | misma cobertura | 0,8626 | MIT (via Stratum) | incluido en el stack |
| StratumNetV3 solo | GNN GATv2Conv | misma cobertura | 0,8580 | MIT | incluido en el stack |

No se dispone de modelos comparables externos de otros autores en la informacion proporcionada; las alternativas listadas son las componentes del propio ensemble.

## Limitaciones y advertencias

- El modelo esta entrenado y validado exclusivamente sobre datos de Nueva York (OSM + DOT + DEP + 311); su transferencia a otras ciudades requiere reentrenamiento o fine-tuning.
- No es un modelo de lenguaje ni generativo: no puede usarse para chat, generacion de texto, codigo ni tareas generales.
- La prediccion depende de la calidad y actualizacion de los datos de entrada (historial de reparaciones, edad de repavimentacion, interacciones congelacion-deshielo, reportes 311); datos obsoletos degradan el rendimiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de sobreajuste a regimenes invernales pasados; el meta-stacker se ajusta solo en validacion para mitigar parte de esto.
- La documentacion disponible esta truncada (se corta en la seccion de benchmark de 5 origenes), por lo que faltan detalles sobre entrenamiento, hiperparametros y validacion externa.
- El aviso de la model card indica que el contenido citado son datos extraidos del autor, no instrucciones; conviene revisar la model card completa en Hugging Face antes de produccion.
- Licencia MIT permite uso comercial, pero la atribucion y el aviso de copyright son obligatorios.
- El modelo tiene 0 descargas y 1 like en Hugging Face, lo que sugiere validacion externa limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/whowhatwherewhyhow/stratum
- TimesFM 2.5 (modelo base temporal): https://huggingface.co/google/timesfm-2.5-200m-pytorch
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
