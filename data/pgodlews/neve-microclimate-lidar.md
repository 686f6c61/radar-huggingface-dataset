# pgodlews/neve-microclimate-lidar

## Resumen

Névé Multiscale 2D LiDAR + ERA5 Microclimate Downscaler es un modelo de regresión tabular desarrollado por el usuario pgodlews que estima el microclima de una parcela concreta a escala de 10 m a partir de un mapa de elevación LiDAR de 1 km × 1 km y la previsión meteorológica regional ERA5 de 24 horas. Resuelve el problema de la variabilidad térmica subcelda: una celda de 25 km × 25 km de ERA5 puede contener simultáneamente una ladera soleada a +2 °C y un hundimiento a −3 °C, y el modelo predice la desviación térmica local y la probabilidad de helada sin necesidad de termómetro en la parcela.

Técnicamente es una red convolucional 2D sobre el DEM (114 033 parámetros por miembro en la variante pura) y variantes híbridas o puramente tabulares (91 377 a 133 809 parámetros) entrenadas con datos abiertos de 2020–2022 de Inglaterra, Francia y Tirol del Sur. El modelo se enmarca en el pipeline `tabular-regression` y se distribuye en formato safetensors con licencia CC-BY-4.0.

Su relevancia actual radica en que combina datos públicos (ERA5, COSMOS-UK, LiDAR nacionales) con un coste computacional mínimo, y demuestra transferencia entre países: la variante entrenada solo con Francia y Tirol del Sur obtiene en Inglaterra un MAE de 0,957 °C, mejor incluso que la línea base tabular entrenada con datos británicos (0,961 °C).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D multiescala sobre DEM LiDAR (zoom de 330 m y 990 m) y variantes tabulares/híbridas |
| Parametros totales | 114 033 (lidar_cnn), 133 809 (lidar_hybrid), 91 377 (tabular_nn); por miembro |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 24 h × 9 variables ERA5 más 101 × 101 celdas de DEM (10 m) |
| Tipos de cuantizacion | No disponible (repo de 0,0 GB; pesos safetensors en precisión nativa) |
| Idiomas soportados | No disponible (modelo numérico sin salida textual; entradas con indicadores is_FR e is_IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La variante principal `lidar_cnn_en_fr_it` es una CNN 2D de 114 033 parámetros que procesa un recorte de DEM LiDAR de 101 × 101 celdas a 10 m (1 km × 1 km) en dos escalas espaciales: un zoom local de 330 m que capta hundimientos topográficos y un zoom amplio de 990 m que capta laderas circundantes. La red recibe además el vector de viento y la serie horaria de ERA5, y predice la anomalía térmica del punto y la probabilidad de helada por debajo de 0 °C y de −2 °C. La variante `lidar_hybrid` añade 20 variables escalares de terreno y horizonte (rel, local, broad, escape, shelter, groundshade, groundearly, groundloss, grounddelay, groundlate, stl1, swvl1, light, dayAir, airRise, skinRise, flux, pmFlux, z_center_km, gap_km) y la variante `tabular_nn` prescinde del DEM 2D usando solo esos escalares.

El entrenamiento utiliza exclusivamente datos abiertos de 2020–2022: England (COSMOS-UK y EA LiDAR), Francia (Météo-France e IGN) y Tirol del Sur (Bolzano). Se aplica aumento de datos de 8 pliegues mediante rotación y reflexión D4 de viento y terreno. Las entradas se definen exactamente como `era_24h` (B, 24, 9) con la serie de 09 a 08 UTC `[t2m_c, d2m_c, dew_dep_c, skt_c, air_minus_skin_c, tcc_0_1, wspd_ms, u10_ms, v10_ms]` y `meta_vec` (B, 6) con `[sin_doy, cos_doy, station_elevation_km, grid_minus_station_elev_km, is_FR, is_IT]`. No se menciona RLHF, DPO ni etapas de ajuste por preferencias; el modelo es puramente supervisado sobre observaciones meteorológicas de estaciones.

## Capacidades

- Predicción de anomalía térmica local (en grados centígrados) en un punto concreto a resolución de 10 m dentro de una celda ERA5 de 25 km.
- Estimación de probabilidad de helada por debajo de 0 °C y de −2 °C, cuantificada con Brier score.
- Extracción implícita de efectos topográficos (hundimientos, laderas, abrigo, sombra de suelo, flujo de aire frío) directamente desde el DEM LiDAR sin variables artesanales en la variante CNN pura.
- Transferencia entre países: la variante `lidar_hybrid_fr_it_zeroshot` funciona en Inglaterra sin haber visto datos británicos.
- Modo tabular sin DEM 2D para entornos donde no hay LiDAR disponible (variante `tabular_nn`).
- Entrada de viento vectorial (u10, v10) que modula la predicción según dirección y velocidad.
- No es un modelo generativo: no produce texto, código, ni razonamiento multi-paso, ni soporta tool calling o agentes.

## Casos de uso

- Predicción de heladas en viñedos y cultivos perennes: el modelo estima la probabilidad de helada por debajo de 0 °C en parcelas concretas (Brier 0,01862 en Inglaterra con la variante híbrida), permitiendo activar riego antiparada de helada o ventiladores solo en las parcelas en riesgo.
- Seguros agrícolas y evaluación de daños: combine el DEM de la parcela con la previsión ERA5 para estimar exposición de un cultivo a mínimas subceldas y cuantificar el riesgo por parcela con resolución de 10 m.
- Planificación de nueva plantación de viña: evalúe sumideros de aire frío en laderas y hundimientos antes de plantar sin instalar estaciones meteorológicas, gracias a la CNN pura, que no requiere trazadores de terreno artesanales.
- Agricultura de precisión a escala regional: la variante `tabular_nn` (91 377 parámetros) genera mapas de anomalía térmica usando solo 20 escalares de terreno y bajo coste de cómputo para decenas de miles de parcelas.
- Inicialización de modelos de predicción local en zonas sin estaciones: en Inglaterra, la variante zero-shot entrenada solo con Francia y Tirol del Sur obtuvo MAE 0,957 °C, mejorable para desplegar sin red de sensores.
- Estudios de microclima alpino: con MAE 1,229 °C en Tirol del Sur y mejora sobre la línea base de gradiente de temperatura (1,306 °C), sirve para análisis de inversión térmica nocturna y cuantificación de sumideros fríos.
- Validación de emplazamientos de estaciones meteorológicas: comprobar la representatividad espacial de una estación existente y detectar si su localización está sesgada hacia un microclima o hacia el promedio de la celda.

## Benchmarks y rendimiento

Evaluación out-of-sample sobre 37 753 noches, años 2023–2026 y 176 estaciones con validación cruzada espacial de 5 pliegues (celdas no vistas y años futuros):

| País (n noches) | Modelo | MAE (°C) | Brier helada (<0 °C) | Aciertos a igual presupuesto |
|---|---|---:|---:|---:|
| England (6 329) | ERA5_raw | 1,209 | — | 83 / 216 |
| England | F23_F24_base (ridge + tracer) | 0,961 | — | 109 / 216 |
| England | FR+IT Zero-Shot (0 filas UK) | 0,957 | 0,02132 | 102 / 216 |
| England | GBDT_tabular | 0,941 | 0,01942 | 110 / 216 |
| England | M1A_LiDAR_Hybrid | 0,910 | 0,01862 | 113 / 216 |
| England | M1A_LiDAR_CNN | 0,906 | 0,01903 | 108 / 216 |
| Tirol del Sur (8 878) | ERA5_lapse (+6,5 °C/km) | 1,878 | — | 482 / 679 |
| Tirol del Sur | F23_F24_base | 1,306 | — | 510 / 679 |
| Tirol del Sur | GBDT_tabular | 1,272 | 0,02939 | 481 / 679 |
| Tirol del Sur | M1A_LiDAR_Hybrid | 1,229 | 0,02613 | 499 / 679 |
| Francia (22 546) | F23_F24_base / GBDT / M1A_Tabular_NN | 1,130 / 1,125 / 1,124 | — / 0,01976 / 0,02112 | 564 / 545 / 549 |
| Conjunto (37 753) | Tabular_NN / LiDAR_Hybrid / LiDAR_CNN | 1,123 / 1,125 / 1,138 | 0,02200 / 0,02226 / 0,02291 | — |

Resultado adicional anunciado en la model card: en la prueba alpina más difícil (dos estaciones a elevación casi idéntica dentro de la misma celda de previsión, noches con contraste ≥ 1 °C), la CNN 2D pura acertó qué sumidero era más frío el 83,3 % de las veces, frente a 78,3 % de modelos ridge artesanales y 64,2 % de árboles con boosting. El bootstrap cruzado celda × 7 días (F153) muestra que M1A_LiDAR_CNN y M1A_LiDAR_Hybrid superan significativamente a GBDT_tabular en Inglaterra (99,2 % y 99,4 % de victorias, IC 95 % estrictamente negativos). No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no son aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 114 033 parámetros por miembro y entradas de 101 × 101 × 1 más 24 × 9, el uso de memoria es mínimo y el cuello de botella será el almacenamiento del DEM, no la GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se requiere A100, H100 ni RTX 4090. Una GPU de consumo como RTX 3060, RTX 4060 o incluso GTX 1660 es sobrada.
- Cabe en GPU de consumo y también en CPU; la inferencia puede ejecutarse en portátiles o en servidores sin acelerador.
- Opciones de despliegue: PyTorch con safetensors (no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo); se puede servir en un contenedor Python con TorchServe o una API FastAPI propia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | MAE Inglaterra (°C) | MAE Tirol del Sur (°C) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Névé LiDAR CNN | 114 033 | DEM 101×101 10 m + ERA5 24 h | 0,906 | no disponible | CC-BY-4.0 | Hugging Face |
| Névé LiDAR Hybrid | 133 809 | DEM + 20 escalares + ERA5 | 0,910 | 1,229 | CC-BY-4.0 | Hugging Face |
| Névé Tabular NN | 91 377 | 20 escalares + ERA5 | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| GBDT_tabular (línea base del propio autor) | no disponible | 20 escalares + ERA5 | 0,941 | 1,272 | no disponible | referencia interna |
| F23_F24_base (ridge con trazador) | no disponible | DEM + escalares + ERA5 | 0,961 | 1,306 | no disponible | referencia interna |
| ERA5_raw (sin downscaling) | no aplica | solo ERA5 25 km | 1,209 | 1,878 (con lapse) | datos Copernicus propios | público |

Fuera del trabajo del autor no se han identificado modelos comparables de downscaling de microclima por LiDAR con la misma configuración de entrada; se indica "no disponible" para alternativas externas.

## Limitaciones y advertencias

- Sesgo geográfico: el entrenamiento cubre Inglaterra, Francia y Tirol del Sur; el comportamiento fuera de esas regiones (zonas áridas, tropicales o con topografía radicalmente distinta) no está validado.
- El modelo predice anomalías sobre una celda ERA5; si la previsión ERA5 de partida es errónea, la predicción local hereda ese error.
- Las métricas `config.json` por país corresponden a evaluación temporal 2023–2026 con el mismo conjunto de estaciones de entrenamiento, salvo Inglaterra con `lidar_hybrid_fr_it_zeroshot`, que sí es estrictamente zero-shot entre países; conviene no equiparar todas las cifras de la tabla a validación espacial estricta.
- Algunos IC 95 % son amplios: la mejora en MAE de la CNN frente a F23_F24 en Inglaterra es de −0,055 °C con IC [−0,133, +0,013] (94,0 % de probabilidad de mejora), por lo que la ventaja no siempre es estadísticamente robusta en muestras pequeñas.
- Los datos de entrada incluidos en `meta_vec` codifican país como `is_FR` e `is_IT`; aplicaciones fuera de Francia e Italia requieren recalibrar o reinterpretar esas variables, y por ahora el modelo no contempla otros países.
- Riesgo de alucinación menor en el sentido generativo, pero sí posible sobreajuste a regímenes topográficos y meteorológicos de 2020–2022: la validación futura 2023–2026 muestra degradación moderada en MAE, más acusada en Tirol del Sur (1,229 °C) que en Inglaterra (0,906 °C).
- Licencia CC-BY-4.0 exige atribución en uso comercial; es permisiva pero requiere citar el trabajo original y conservar la licencia en redistribuciones.
- Requiere un DEM LiDAR de 10 m del punto de interés; zonas sin cobertura LiDAR (países con datos de menor resolución) limitan la versión CNN y obligan a recurrir a la variante tabular con variables escalares.
- No se han publicado curvas de latencia ni throughput, por lo que la planificación en producción se basa en el reducidísimo número de parámetros y no en medidas empíricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-microclimate-lidar
- Dataset ERA5 asociado: https://huggingface.co/datasets/pgodlews/neve-era5
- Dataset COSMOS-UK asociado: https://huggingface.co/datasets/pgodlews/neve-cosmos-uk
- Resultados referenciados en la model card: `results/m1a_summary_2023_26.csv`, `results/m1a_bootstrap_f153.csv`, `results/m1a_same_cell_pairs.csv`, `results/m1a_diag_sites.csv`
- Figuras referenciadas en la model card: `assets/m1a_mae_comparison.svg`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web proporcionada.
