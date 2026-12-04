# PARADOXAIlabs/atlas-wx

## Resumen

Atlas-WX es un modelo de predicción meteorológica estación a estación desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh). No es un modelo de lenguaje: es un modelo de series temporales entrenado desde cero sobre observaciones horarias de la red NOAA GHCNh, con 8.791 estaciones congeladas y el periodo 1995-2022 como datos de entrenamiento. Predice cinco variables (temperatura, punto de rocío, dirección y velocidad del viento y presión a nivel del mar) con horizontes de 1 a 7 días, y en su segunda etapa incorpora también la precipitación a 6 horas.

El modelo sigue una metodología poco habitual: todas las reglas del experimento (datos, tamaños, criterio de selección, test de 2025, oponentes y 13 predicciones con probabilidades) se preregistraron en el repositorio antes de ejecutar los entrenamientos. La etapa 1 comparó cinco tamaños entre 9,9 M y 251,9 M de parámetros y concluyó que el más pequeño (9,94 M) era el mejor, con un E de validación de 0,28813 frente a 0,29007-0,29162 de los modelos mayores. La etapa 2 partió de ese checkpoint de 10 M, lo amplió de forma que preserva la función para leer los pronósticos operativos de ECMWF IFS, NOAA GFS y ECMWF AIFS, y lo evaluó una sola vez sobre todos los pronósticos de 2025.

La relevancia actual reside en el resultado de esa evaluación: en 810 celdas familia × oponente, Atlas-WX obtuvo 739 victorias, 40 empates y 21 derrotas frente a IFS, GFS y AIFS en crudo y con corrección de sesgo, MOS, persistencia y climatología. Es un modelo pequeño (10,9 M de parámetros en la etapa 2) que compite con sistemas operativos globales en un dominio acotado, el pronóstico puntual en estaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales entrenado desde cero; el repositorio construye la red a partir de la cfg del checkpoint mediante `atlas.grow.load_any`) |
| Parametros totales | 9.942.032 (etapa 1, seleccionado); 10.932.172 (etapa 2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 h de observaciones horarias de entrada en la estación y sus 15 vecinas más cercanas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 (pesos y código); datos GHCNh bajo términos de NOAA NCEI |
| Formato de pesos | checkpoints PyTorch (`.pt`); librería pytorch |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (capas, tipo de bloque, mecanismo de atención). Lo que sí se documenta es el procedimiento de escalado: cinco tamaños (9,9 M, 28,5 M, 97,6 M, 185,3 M y 251,9 M de parámetros) construidos mediante crecimiento funcional-preservante a partir del modelo de 10 M ya entrenado, de modo que los modelos mayores arrancan exactamente donde terminó el pequeño. La validación se hizo sobre 2023 (cada cuarta estación, cada sexta hora; 64.457.695 puntos) con una métrica E definida como la media sobre T, Td, WD, WS y SLP de MAE dividido por la escala de referencia del benchmark.

El resultado del escalado es contraintuitivo: todos los modelos crecidos empeoraron al seguir entrenando (E de 0,29007 a 0,29162 frente a 0,28813 del 10 M), y cuatro de las cinco predicciones preregistradas de la etapa 1 fallaron (W1, W2, W11, W13); solo W12 se cumplió. La etapa 2 tomó el checkpoint de 10 M, lo ensanchó preservando la función para aceptar como entrada los pronósticos emitidos de IFS, GFS y AIFS (la corrida 00/12 UTC más reciente emitida al menos 6 h antes de cada inicio) y añadió la predicción de precipitación a 6 h. Se entrenó solo con 2024 y alcanzó un E2 de validación de 0,2116 en el tope de 100.000 pasos.

## Capacidades

- Pronóstico puntual de temperatura, punto de rocío, dirección del viento, velocidad del viento y presión a nivel del mar en estaciones meteorológicas, con horizontes de 1 a 7 días.
- Pronóstico de precipitación acumulada a 6 horas (incorporado en la etapa 2).
- Asimilación de pronósticos operativos como entrada: lee las salidas emitidas de ECMWF IFS, NOAA GFS y ECMWF AIFS en la estación objetivo.
- Modelado espacial local: usa las 15 estaciones vecinas más cercanas además de la estación objetivo, con 48 h de historial horario.
- Cobertura global: 8.791 estaciones congeladas de la red GHCNh.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Pronóstico operativo en estaciones terrestres: el modelo produce predicciones a 1-7 días de cinco variables en cualquier estación de las 8.791 cubiertas, útil para servicios meteorológicos con redes densas de observación.
- Corrección (post-procesado) de pronósticos numéricos: al leer IFS, GFS y AIFS emitidos, actúa como downscaling estadístico y reduce el error frente a los modelos globales en crudo y con corrección de sesgo, con mejoras de -0,293 a -0,149 °C en temperatura a día 1.
- Predicción de precipitación a corto plazo: la salida P6 aporta MAE entre -0,657 y -0,202 mm frente a los oponentes en la mayoría de regiones, adecuada para avisos de lluvia a 6 h.
- Sustituto ligero de MOS: supera a Model Output Statistics en temperatura, punto de rocío y viento a día 1 en la mayoría de celdas, con un coste computacional de un modelo de 10,9 M de parámetros.
- Investigación en escalado de modelos científicos: el repositorio documenta con logs, hashes SHA256 y resultados por run un experimento de escalado con preregistro, reutilizable como referencia metodológica.
- Despliegue en entornos con recursos limitados: el tamaño del checkpoint (repo de 2,3 GB con todos los archivos) y los 10,9 M de parámetros permiten inferencia en CPU o GPU de gama baja para un conjunto de estaciones.
- Evaluación comparativa de modelos meteorológicos: el conjunto de resultados de 2025 con Diebold-Mariano, bootstrap por estación y corrección de Holm sirve como banco de pruebas reproducible frente a IFS, GFS, AIFS, MOS, persistencia y climatología.

## Benchmarks y rendimiento

Etapa 1, validación sobre 2023 (E menor es mejor):

| Modelo | Parametros | Mejor paso | Validation E | vs 10M |
|---|---:|---:|---:|---:|
| wx_s1_10m_s600.pt | 9.942.032 | 200.000 | 0,28813 | — |
| wx_s1_30m_s600.pt | 28.472.032 | 2.000 | 0,29007 | +0,67% |
| wx_s1_100m_s600.pt | 97.621.300 | 2.000 | 0,29142 | +1,14% |
| wx_s1_185m_s600.pt | 185.252.968 | 2.000 | 0,29129 | +1,10% |
| wx_s1_250m_s600.pt | 251.879.368 | 2.000 | 0,29162 | +1,21% |

Etapa 2, test único sobre todos los pronósticos de 2025 en 8.791 estaciones (810 celdas familia × oponente):

| Resultado | Celdas |
|---|---:|
| WIN | 739 |
| TIE | 40 |
| LOSS | 21 |
| No evaluable | 10 |

Diferencia de error medio (Atlas-WX menos oponente; negativo = Atlas-WX mejor), día 1:

| Variable | vs IFS con corrección de sesgo (rango en 5 regiones) | vs MOS |
|---|---|---|
| T (°C) | -0,293 a -0,149 | -0,157 a -0,056 |
| Td (°C) | -0,229 a -0,120 | -0,166 a -0,001 |
| WS (m/s) | -0,221 a -0,152 | -0,075 a -0,021 |
| SLP (hPa) | -0,053 a +0,043 | +0,006 a +0,080 |
| P6 MAE (mm) | -0,657 a -0,202 | -0,657 a -0,043 |

Las 21 derrotas se concentran en presión a nivel del mar frente a IFS/AIFS con corrección de sesgo y MOS (14 celdas), precipitación a 6 h en India frente a IFS/GFS/AIFS en crudo (6 celdas, con datos escasos) y una celda de punto de rocío. Las predicciones preregistradas W3-W8 se cumplieron.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 10,9 M de parámetros, el checkpoint de etapa 2 ocupa del orden de decenas de MB en fp32, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060 o superior) e incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de series temporales). La carga se realiza con `hf_hub_download` y `atlas.grow.load_any` del repositorio `paradox-world-model`, y la inferencia con `atlas/wx/run_atlas_wx.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto de entrada | Rendimiento en el test 2025 | Licencia |
|---|---|---:|---|---|---|
| Atlas-WX (etapa 2) | Series temporales, estación puntual | 10.932.172 | 48 h × 16 estaciones | 739 WIN / 21 LOSS frente a IFS, GFS, AIFS, MOS, persistencia y climatología | Apache-2.0 |
| ECMWF IFS | Modelo numérico global | no disponible | global | Oponente; Atlas-WX mejor en T, Td y WS, peor en SLP | propietaria |
| NOAA GFS | Modelo numérico global | no disponible | global | Oponente; Atlas-WX mejor en la mayoría de celdas | pública (NOAA) |
| ECMWF AIFS | Modelo de IA global | no disponible | global | Oponente; Atlas-WX mejor salvo en SLP | propietaria |
| MOS | Post-procesado estadístico | no disponible | no disponible | Oponente; Atlas-WX mejor en T, Td y WS a día 1 | no disponible |

No se comparó con modelos de IA meteorológica como GraphCast o WeatherNext 2, según indica la propia model card.

## Limitaciones y advertencias

- Es un modelo de pronóstico puntual en estaciones, no un modelo global en rejilla; WeatherBench 2 es una tarea distinta y los resultados no son transferibles.
- La etapa 2 requiere como entrada los pronósticos emitidos de IFS, GFS y AIFS en la estación; sin esas entradas no puede operar en su configuración evaluada.
- Un solo seed por tamaño; los archivos de etapa 1 solo tienen resultados de validación y el test de 2025 corresponde a la etapa 2.
- Derrotas documentadas en presión a nivel del mar (14 celdas) y en precipitación a 6 h en India con datos escasos (6 celdas): no usar SLP como variable principal sin verificación local.
- El laboratorio no reclama el estado de "mejor": su regla (§6 del preregistro) solo lo permite tras ganar a todos los oponentes en el test de 2025 y superar además un test en vivo de 90 días, que no consta como realizado.
- Cobertura limitada a las 8.791 estaciones congeladas de GHCNh; no hay garantía para ubicaciones fuera de esa red.
- Datos de entrenamiento hasta 2022 (etapa 1) y 2024 (etapa 2); posible degradación ante regímenes climáticos no representados.
- Licencia Apache-2.0 para pesos y código, pero los datos GHCNh quedan sujetos a los términos de NOAA NCEI.
- No hay información sobre sesgos, calibración de incertidumbre ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-wx
- Repositorio de código: https://github.com/paradoxailab/paradox-world-model
- Directorio del modelo en el repo: `atlas/wx/`
- Preregistro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_WX.md
- Informe etapa 1: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/wx/results/STAGE1.md
- Informe test 2025: `results/TEST_2025.md` (en el repositorio)
- Resultados por familia: `results/TEST_2025_families.csv` (en el repositorio)
- Tabla de todos los modelos del laboratorio: https://github.com/paradoxailab/paradox-world-model/blob/main/MODELS_ALL.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Sitio del laboratorio: https://paradoxailab.com
