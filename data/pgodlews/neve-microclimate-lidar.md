# pgodlews/neve-microclimate-lidar

## Resumen
Névé microclimate lidar es un conjunto de modelos ligeros (entre 91.377 y 133.809 parámetros por miembro) desarrollado por el usuario pgodlews para corregir a escala local las predicciones meteorológicas regionales de temperatura mínima. Concretamente, estima el "bolsillo frío" (cold pocket) de un punto concreto de 10 m de resolución a partir de una rejilla de elevación 3D de 1 km × 1 km (101 × 101 celdas, procedente de LiDAR/DTM público) y de 24 horas de variables ERA5 (temperatura, viento, humedad y nubosidad), sin necesidad de termómetro en la parcela.

La motivación es agronómica y vitícola: una previsión regional asigna una única temperatura a una celda de 25 km × 25 km, mientras que en esa misma celda una ladera orientada al sol puede estar a +2 °C y un hundimiento 500 m más abajo a −3 °C por acumulación de aire frío nocturno. El modelo predice la anomalía térmica del punto y la probabilidad de helada (< 0 °C y < −2 °C), con un enfoque de red convolucional 2D equivariante a rotaciones D4 y condicionada por la dirección del viento.

El repositorio se publica bajo licencia MIT, con pesos en safetensors y código PyTorch independiente. Los resultados verificados fuera de muestra (37.753 noches, 176 estaciones, años 2023-2026) muestran mejoras de entre 0,02 y 0,07 °C de MAE frente a líneas base tabulares en Inglaterra y Tirol del Sur, y una tasa de acierto del 83,3 % al discriminar qué estación es más fría entre dos puntos de elevación casi idéntica dentro de la misma celda de previsión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 2D equivariante a rotaciones D4 sobre rejilla de elevación LiDAR, con codificación temporal de ERA5 (24 h) y vector de metadatos; variantes tabulares (MLP) y híbridas (CNN + escalares de terreno/horizonte) |
| Parametros totales | 114.033 (`lidar_cnn_en_fr_it`), 133.809 (`lidar_hybrid_en_fr_it` y `lidar_hybrid_fr_it_zeroshot`), 91.377 (`tabular_nn_en_fr_it`), por miembro del conjunto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana espacial de 101 × 101 celdas a 10 m (1 km × 1 km) y ventana temporal de 24 h |
| Tipos de cuantizacion | No disponible; pesos en `safetensors` (formato estándar de precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo geoespacial; las siglas EN, FR, IT de los checkpoints designan países, no idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento
Las variantes principales son CNN 2D sobre el mapa de elevación de 1 km × 1 km a 10 m de resolución. La rejilla de entrada se rota respecto a la dirección del viento para aprovechar la equivariancia D4, de modo que la red extrae patrones de hundimiento y ladera a dos escalas (330 m y 990 m). El condicionamiento meteorológico se inyecta como secuencia de 24 horas (09:00–08:00 UTC) con 9 canales ERA5, junto a un vector de metadatos que incluye seno y coseno de la dirección del viento, altitud en kilómetros, `gap_km`, indicadores de país (FR, IT) y una temperatura de anclaje (`era_anchor`). La salida es la media `mu_tn_c`, la desviación `sigma_tn_c` y las probabilidades `p_tn_lt_0c` y (según el uso descrito) `< −2 °C`.

El entrenamiento usa datos abiertos de 2020 a 2022: ERA5 y COSMOS-UK (datasets referenciados en la model card como `pgodlews/neve-era5` y `pgodlews/neve-cosmos-uk`), junto con LiDAR de la Environment Agency de Inglaterra, Météo-France + IGN y Bolzano en Tirol del Sur. Hay cuatro checkpoints: `lidar_cnn_en_fr_it` (solo DEM 101 × 101, sin rasgos de terreno artesanales), `lidar_hybrid_en_fr_it` (DEM más 20 escalares de terreno y horizonte), `tabular_nn_en_fr_it` (sin DEM, solo 24 h ERA5 + 20 escalares) y `lidar_hybrid_fr_it_zeroshot` (entrenado solo con Francia y Tirol del Sur, sin filas del Reino Unido, para demostrar transferencia transfronteriza). No se documentan fases de RLHF, DPO u otras técnicas de alineación; el entrenamiento es supervisado sobre estaciones meteorológicas.

## Capacidades
- Predicción de temperatura mínima local y anomalía térmica respecto a la previsión regional ERA5, con salida de incertidumbre (`mu_tn_c`, `sigma_tn_c`).
- Estimación probabilística de helada: `P(T < 0 °C)` y, según la model card, también `P(T < −2 °C)`.
- Inferencia a partir de una rejilla de elevación 101 × 101 a 10 m (LiDAR o DTM público), sin instrumentación en parcela.
- Variantes sin rejilla 2D (`tabular_nn`) para casos en que solo se dispone de escalares de terreno y horizonte.
- Equivariancia a rotaciones D4 respecto a la dirección del viento, que permite comparar laderas y hundimientos orientados de forma distinta.
- Transferencia entre regiones (checkpoint entrenado sin datos del Reino Unido que supera a la línea base entrenada en el país sobre muestras de Reino Unido).
- No es un modelo generativo de texto: no tiene tool calling, ni modo thinking, ni capacidades multilingües en el sentido habitual. La model card no menciona visión ni audio.

## Casos de uso
- Predicción de helada en viñedos sin sensor en parcela: dada la previsión ERA5 de 24 h y una rejilla DTM de 1 km alrededor de la ladera, el modelo devuelve la temperatura mínima esperada y la probabilidad de bajar de 0 °C y de −2 °C, lo que permite decidir encendido de estufas o riego antihelada por subparcelas.
- Cartografía de bolsillos fríos a partir de LiDAR ya existente: aplicando el checkpoint `lidar_cnn_en_fr_it` sobre los mosaicos de DTM público se generan mapas de anomalía térmica nocturna por hectárea y noche, con un coste de 114.033 parámetros por inferencia, lo que permite procesar miles de rejillas en CPU.
- Segmentación de riesgo en planes de seguros agrícolas: combinar `sigma_tn_c` y probabilidades de helada por punto con series históricas para tarificar riesgos a escala de parcela.
- Validación de ubicaciones para nuevas plantaciones: comparar dos parcelas candidatas con datos de 24 h y su DEM a 10 m; el modelo acierta cuál es más fría en el 83,3 % de los casos con menos de 100 m de diferencia de altitud dentro de la misma celda (test alpino).
- Transferencia transfronteriza sin reentrenar: desplegar `lidar_hybrid_fr_it_zeroshot` en una nueva región sin datos históricos propios, con MAE de 0,957 °C en Inglaterra (0 filas de entrenamiento británicas) frente a 1,209 °C de ERA5 sin corregir.
- Integración en un pipeline meteorológico operativo: `MicroclimateEnsemble.from_pretrained("pgodlews/neve-microclimate-lidar", checkpoint=...)` devuelve diccionarios con `mu_tn_c`, `sigma_tn_c` y `p_tn_lt_0c`; el modelo cabe en un servidor modesto y admite ejecución por lotes nocturnos.
- Investigación y ablación geofísica: la separación en tres checkpoints (CNN puro sobre DEM, híbrido con escalares, solo tabular) permite estudiar cuánto aporta la forma del terreno frente a descriptores agregados de horizonte y valle.

## Benchmarks y rendimiento
Evaluación fuera de muestra sobre 2023-2026, 37.753 noches y 176 estaciones, con celdas ERA5 separadas espacialmente.

| País (noches) | Modelo | MAE (°C) | Brier helada (< 0 °C) | Aciertos igual presupuesto |
|---|---|---:|---:|---:|
| Inglaterra (6.329) | `ERA5_raw` | 1,209 | no disponible | 83 / 216 |
| | `F23_F24_base` (ridge + trazador) | 0,961 | no disponible | 109 / 216 |
| | `FR+IT Zero-Shot → EN` | 0,957 | 0,02132 | 102 / 216 |
| | `GBDT_tabular` | 0,941 | 0,01942 | 110 / 216 |
| | `M1A_LiDAR_Hybrid` | 0,910 | 0,01862 | 113 / 216 |
| | `M1A_LiDAR_CNN` | 0,906 | 0,01903 | 108 / 216 |
| Tirol del Sur (8.878) | `ERA5_lapse` (+6,5 °C/km) | 1,878 | no disponible | 482 / 679 |
| | `F23_F24_base` | 1,306 | no disponible | 510 / 679 |
| | `GBDT_tabular` | 1,272 | 0,02939 | 481 / 679 |
| | `M1A_LiDAR_Hybrid` | 1,229 | 0,02613 | 499 / 679 |
| Francia (22.546) | `F23_F24_base` | 1,130 | no disponible | 564 / 679 (según fila de la model card: 564) |
| | `GBDT_tabular` | 1,125 | 0,01976 | 545 |
| | `M1A_Tabular_NN` | 1,124 | 0,02112 | 549 |

Resultados adicionales citados en la model card: en el test alpino duro (dos estaciones a elevación casi igual, misma celda de previsión), la CNN 2D pura acierta qué bolsillo es más frío el 83,3 % de las veces, frente al 78,3 % de los modelos ridge artesanales y el 64,2 % de los gradientes boosted. En Inglaterra, `M1A_LiDAR_CNN` obtiene el mejor MAE (0,906 °C, con victoria en el 94 % de los bootstraps frente a `F153`) y `M1A_LiDAR_Hybrid` el mejor Brier y número de aciertos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no corresponden a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: mínima; con 91.377 a 133.809 parámetros por miembro y entradas de 101 × 101 × 24 × 9, el consumo dominante es el tensor de entrada, no los pesos. Cabe holgadamente en menos de 1 GB de memoria, tanto en GPU como en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 4090, A100 o H100 son totalmente sobredimensionadas. El modelo está pensado para ejecutarse en CPU por lotes.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer, y también en CPU.
- Opciones de despliegue: código PyTorch propio (`modeling_microclimate.MicroclimateEnsemble.from_pretrained`), con pesos en safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red geoespacial.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (menos de 134 k parámetros), se espera que la latencia esté dominada por la preparación del DEM y la inferencia en lote.

## Comparativa con modelos similares
No se identifican modelos públicos comparables en la información disponible; las alternativas evaluadas en la model card son líneas base internas, no modelos publicados.

| Alternativa | Tipo | Parámetros | Contexto / entrada | MAE Inglaterra (°C) | MAE Tirol del Sur (°C) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| `lidar_cnn_en_fr_it` (este modelo) | CNN 2D D4 sobre DEM | 114.033 | 101 × 101 a 10 m + 24 h ERA5 | 0,906 | no disponible | MIT | Hugging Face |
| `lidar_hybrid_en_fr_it` | CNN + escalares | 133.809 | DEM + 20 escalares | 0,910 | 1,229 | MIT | Hugging Face |
| `GBDT_tabular` | Árboles boosted | no disponible | 24 h ERA5 + 20 escalares | 0,941 | 1,272 | no disponible | no disponible |
| `F23_F24_base` | Ridge + trazador de terreno | no disponible | Estadísticos | 0,961 | 1,306 | no disponible | no disponible |
| `ERA5_raw` / `ERA5_lapse` | Rejilla regional | no aplica | 25 km | 1,209 | 1,878 | no disponible | ERA5 (público) |

## Limitaciones y advertencias
- Hundimientos fríos de suelo arenoso o turboso: en Chobham (Inglaterra), un bolsillo frío plano sobre arenisca con 55 heladas en 240 noches, todos los modelos de rejilla fallaron sistemáticamente; `M1A_LiDAR_Hybrid` obtuvo 2,56 °C de MAE y un sesgo cálido de +2,1 °C. La forma del terreno no detecta la inercia térmica del suelo; se requiere termómetro en sitio o datos de suelo para esos casos.
- Drenajes de valle a gran escala: las ventanas de 1 km no capturan la acumulación de aire frío a lo largo de 12-23 km (caso del trío Valles/Terento/Funes en Tirol del Sur), donde los escalares tabulares (`M1A_Tabular_NN` con 0,78 °C de MAE por pares; `GBDT` con 0,75 °C) superan a la CNN.
- Francia queda prácticamente empatada con modelos más simples: la ventaja del modelo es marginal (1,124 vs. 1,125 °C de MAE) y el GBDT mantiene el mejor Brier (0,01976 frente a 0,02112).
- La model card está incompleta en su sección final de Francia ("over rolling Fr..."), por lo que no hay descripción completa de ese bloque de resultados.
- Riesgo de alucinación en el sentido habitual: no aplica (no es generativo); el riesgo es de sobreconfianza en la probabilidad de helada en terrenos con suelos de baja conductividad o drenajes de valle largos.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones relevantes, manteniendo el aviso de copyright; no hay datos de sesgos demográficos porque el modelo no procesa texto ni personas.
- Repositorio recién creado (0 descargas, 0 likes, tamaño 0.0 GB): no se ha verificado la integridad de los pesos publicados ni la disponibilidad del módulo `modeling_microclimate` fuera de la referencia de la model card.
- Idiomas: no disponible; no se esperan capacidades lingüísticas.

## Enlaces
- Hugging Face: https://huggingface.co/pgodlews/neve-microclimate-lidar
- Dataset ERA5 referenciado: https://huggingface.co/datasets/pgodlews/neve-era5
- Dataset COSMOS-UK referenciado: https://huggingface.co/datasets/pgodlews/neve-cosmos-uk
- Resultados en el repositorio: `results/m1a_summary_2023_26.csv`, `results/m1a_same_cell_pairs.csv`, `results/m1a_diag_sites.csv`
- Figura de comparación MAE: `assets/m1a_mae_comparison.svg`
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
