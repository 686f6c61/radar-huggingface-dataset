# whowhatwherewhyhow/stratum-chicago

## Resumen

Stratum Chicago v3 es un ensemble espacio-temporal multicapa desarrollado por el usuario de Hugging Face `whowhatwherewhyhow` para la prediccion y priorizacion de riesgos en infraestructura municipal de Chicago. No es un modelo de lenguaje: combina una red neuronal de grafos (`StratumNetV3`, basada en `GATv2Conv` con atributos de arista), tres familias de gradient boosting (`XGBoost`, `LightGBM`, `CatBoost`), un meta-stacker de nivel 2 y un calibrador de conformal prediction, todo empaquetado en un unico checkpoint (`stratum_chicago_v3_unified.pt`) que se carga mediante `v3_unified.load_unified_city_model`.

El sistema cubre 60.875 segmentos de carretera de OpenStreetMap en Chicago (249.760 aristas dirigidas con 6 atributos), 77 Community Areas oficiales con poblacion del Censo de EE. UU. de 2020 y 300 corredores arteriales. Predice conjuntamente cuatro tipos de riesgo: baches (`potholes`), inundaciones de calle (`street_flooding`), roturas de tuberias principales (`water_main_breaks`) y ordenes de trabajo de cuadrillas (`crew_orders`), con horizontes de supervivencia de 30, 60, 90, 180 y 365 dias, conteos ZINB a 90 dias e intervalos de incertidumbre conformal al 80 %.

Su relevancia radica en el enfoque de separacion estadistica: los arboles aportan ranking tabular auditable con `TreeSHAP`, la red de grafos aporta topologia de la red viaria y descomposicion del sesgo de reporte (`P_obs = P_phys * p_rep_eff`), y los pronosticos semanales de Google TimesFM 2.5 (68.775 series) anclan la amplitud de las olas de baches invernales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble apilado de 4 familias: `StratumNetV3` (GATv2Conv con `edge_dim=6`, supernodos de Community Area y corredor, factorizacion two-tower de sesgo de reporte), XGBoost (`QuantileDMatrix`), LightGBM (leaf-wise) y CatBoost (symmetric oblivious trees); meta-stacker de nivel 2 y calibrador Split Conformal al 80 % |
| Parametros totales | no disponible (checkpoint unico `stratum_chicago_v3_unified.pt`; tamano del repo 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo opera sobre grafos de 60.875 segmentos / 249.760 aristas y 68.775 series semanales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico espacio-temporal, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch unico) |
| Features de entrada | 186 features de nodo / 214 features de arbol |
| Horizontes de prediccion | 30, 60, 90, 180 y 365 dias (supervivencia discreta); conteos ZINB a 90 dias |
| Integracion de series temporales | Google TimesFM 2.5 (`google/timesfm-2.5-200m-pytorch`), 68.775 series semanales |
| Libreria declarada | `timesfm` |
| Region | US |

## Arquitectura y entrenamiento

El diseno es deliberadamente un stack de cuatro modelos porque, segun el autor, ninguna arquitectura unica resuelve bien las cuatro tareas estadisticas implicadas. Los tres GBDT (profundidad en XGBoost, leaf-wise en LightGBM, arboles simetricos en CatBoost) dominan el ranking por segmento sobre 16 anos de registros de reparacion del CDOT, cortes de servicios, carga de autobuses de la CTA e historial de ciclos de hielo-deshielo, y proporcionan drivers `TreeSHAP` exactos por bloque. La red `StratumNetV3` aporta paso de mensajes sobre 249.760 aristas fisicas con 6 atributos, descomposicion two-tower del sesgo de reporte con fuga de gradiente nula verificada (`max |dP_phys / dx_rep| == 0.0`), curvas de supervivencia monotonas garantizadas en `[30, 60, 90, 180, 365]` dias y conteos ZINB de severidad. Ademas, sus pesos fisicos son transferibles entre ciudades: el warm-start desde el backbone preentrenado de Nueva York eleva el AUC a 12 meses en Chicago de 0,88636 a 0,89379 (+0,00743), algo que los arboles tabulares no pueden hacer directamente entre esquemas de agencia distintos.

La pila de features (186 de nodo / 214 de arbol) integra CDOT Potholes Patched (`wqdh-9gek`, `7as2-ds3y`), Chicago 311 (`v6vf-nfxy`), CDOT Public-Way Street Openings and Restorations (`pubx-yq2d`), Chicago Department of Buildings Permits (`ydr8-5enu`), CTA Bus Stops and Ridership (`mq3i-nnqe`), CDOT Traffic Volume y Winter Snow Routes (`gc7y-n4xa`, `pfsx-4n4m`, `mcad-r2g5`), Urban Forestry (`SEF/SEC/SEE`), clima ERA5 de Open-Meteo y propension de reporte por Community Area del Censo de 2020. La integracion de TimesFM 2.5 usa pronosticos semanales causales localizados (`normalize_inputs=False`, media aditiva y cuantiles `q10/q50/q90`) para anclar la amplitud macro de las olas invernales; el error de conteo en la ola invernal de Chicago v3 se situa en +3,82 % (-3,48 % en configuracion zero-config). El blending de nivel 2 y el calibrador conformal se ajustan solo en validacion, sin tocar los tramos de test.

## Capacidades

- Prediccion conjunta de cuatro riesgos municipales: baches (`P_obs` y `P_phys`), inundaciones de calle (`AAE` y `CHECKFOR`), roturas de tuberia principal (`WM3` y `AAD`) y ordenes de cuadrilla (descubrimientos internos del CDOT frente a quejas 311 `PHF`).
- Supervivencia discreta multi-horizonte con monotonia garantizada en 30, 60, 90, 180 y 365 dias.
- Conteos de reparacion a 90 dias mediante Zero-Inflated Negative Binomial (ZINB).
- Intervalos de incertidumbre calibrados al 80 % por Split Conformal.
- Separacion explicita de sesgo de reporte ciudadano frente a fallo fisico mediante factorizacion two-tower con fuga de gradiente nula.
- Explicabilidad por bloque con `TreeSHAP` en las tres familias de arboles.
- Transferencia entre ciudades mediante warm-start de pesos fisicos del backbone `StratumNetV3` (demostrada desde Nueva York).
- Anclaje macro de series temporales con Google TimesFM 2.5 sobre 68.775 series semanales.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Planificacion de mantenimiento vial: priorizar los segmentos con mayor `P_phys` a 90 dias para asignar cuadrillas del CDOT, usando `TreeSHAP` para justificar cada decision ante auditoria publica.
- Gestion de olas de baches invernales: anticipar el volumen de reparaciones durante episodios de hielo-deshielo del lago Michigan combinando el ranking por segmento de los GBDT con la amplitud macro de TimesFM 2.5 (error de conteo +3,82 %).
- Deteccion de riesgos de inundacion y rotura de tuberias: cruzar las predicciones de `street_flooding` y `water_main_breaks` con el historial de aperturas de via publica (`pubx-yq2d`) para programar inspecciones preventivas antes de la temporada de lluvias.
- Analisis de equidad en infraestructura: comparar `P_obs` frente a `P_phys` por Community Area para identificar zonas donde las quejas 311 subrepresentan el deterioro fisico real, gracias a la factorizacion de sesgo de reporte.
- Presupuestacion municipal basada en riesgo: agregar los conteos ZINB a 90 dias por Community Area y corredor arterial para estimar costes de reparacion con intervalos conformales al 80 %.
- Investigacion en causalidad urbana: emplear las curvas de supervivencia monotonas y las variables de permisos de obra (`ydr8-5enu`) y clima ERA5 para estudiar el efecto de intervenciones previas sobre la probabilidad de fallo.
- Transferencia a otras ciudades: reutilizar el backbone `StratumNetV3` preentrenado en Chicago o Nueva York como inicializacion para municipios con pocos datos, aprovechando la mejora documentada de +0,00743 de AUC a 12 meses en escenarios de baja disponibilidad.

## Benchmarks y rendimiento

Evaluacion fuera de muestra en Chicago, comparando la configuracion zero-config (`config/chicago.yaml`, `7as2-ds3y`) y el stack multiagencia de 16 anos (`config/chicago_enriched.yaml`, `2025-07` a `2026-07`):

| Brazo de benchmark | Tramo de test | AUC estacional naive | AUC con 2 anos de historial | AUC Stratum Chicago v3 | Delta vs historial | p-valor DeLong emparejado | F1 | P@50 | P@1% | Error de nivel de oleada |
|---|---|---|---|---|---|---|---|---|---|---|
| Full Multi-Agency v3 | `2025-07` a `2026-07` | 0,73654 | 0,83988 | 0,90275 | +0,06287 | < 1e-300 | 0,5587 | 0,9246 | 0,8227 | +3,82 % |
| Zero-Config Single-Feed v3 | `2017-0...` (truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de transferencia: el warm-start desde el backbone preentrenado de Nueva York eleva el AUC a 12 meses en Chicago de 0,88636 a 0,89379 (+0,00743). En configuracion zero-config, el error de conteo de la oleada invernal es -3,48 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint se distribuye como archivo `.pt` unico y el tamano del repositorio figura como 0.0 GB, por lo que no se puede estimar con fiabilidad.
- GPU recomendadas: no disponible. El entrenamiento menciona uso de GPU para XGBoost (`QuantileDMatrix`) y CatBoost, y carga de TimesFM 2.5 (modelo de 200M parametros), pero no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `v3_unified.load_unified_city_model` desde el checkpoint `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion proporcionada. El autor menciona explicitamente dos referencias internas: un GBDT unico con features de oleada de TimesFM 2.5 (que captura la mayor parte del AUC bruto si la simplicidad es el unico objetivo) y el backbone preentrenado de Nueva York usado para warm-start. No hay datos publicados de esos dos brazos en la informacion disponible.

| Modelo | Parametros | Contexto / alcance | AUC (test 2025-07 a 2026-07) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stratum Chicago v3 (Full Multi-Agency) | no disponible | 60.875 segmentos, 249.760 aristas, 68.775 series | 0,90275 | MIT | Hugging Face |
| GBDT unico + TimesFM 2.5 | no disponible | no disponible | no disponible (el autor indica que captura "la mayor parte del AUC bruto") | no disponible | no disponible |
| StratumNetV3 con warm-start NYC | no disponible | no disponible | 0,89379 (AUC a 12 meses) | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especifico de Chicago: las features, los esquemas de agencia y los identificadores de dataset (`wqdh-9gek`, `7as2-ds3y`, `v6vf-nfxy`, etc.) son propios del CDOT y de la ciudad; su uso fuera de Chicago requiere reentrenamiento o transferencia.
- El sesgo de reporte ciudadano frente a fallo fisico se modela explicitamente, pero la calidad de `P_phys` depende de la cobertura y fidelidad de los registros historicos de reparacion.
- Las predicciones de series temporales dependen de TimesFM 2.5 y de datos meteorologicos ERA5 de Open-Meteo; la disponibilidad o latencia de esas fuentes condiciona la inferencia en produccion.
- Los intervalos conformales al 80 % asumen intercambiabilidad entre calibracion y test; su cobertura puede degradarse ante cambios de regimen (por ejemplo, inviernos atipicos o cambios en las politicas de reporte del 311).
- El checkpoint se publica sin documentacion de requisitos de hardware, versiones de dependencias ni procedimiento de reproduccion; el repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que no ha sido validado por terceros.
- La licencia MIT permite uso comercial, pero no se especifican condiciones sobre los datos subyacentes de terceros (Censo, CTA, Open-Meteo), que tienen sus propias licencias.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de generacion de texto.
- El tramo de test de la configuracion zero-config aparece truncado en la informacion disponible (`2017-0...`), por lo que sus metricas no se pueden verificar.

## Enlaces

- Hugging Face: https://huggingface.co/whowhatwherewhyhow/stratum-chicago
- Google TimesFM 2.5 (dependencia declarada): https://huggingface.co/google/timesfm-2.5-200m-pytorch
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
