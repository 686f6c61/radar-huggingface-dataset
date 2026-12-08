# PARADOXAIlabs/atlas-earth-10m-h

## Resumen

Atlas-Earth-10M-H es un modelo compacto de tipo "world model" para predicción de variables del sistema terrestre, desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh). Se trata de la versión v2 de Atlas-Earth-10M, un modelo de 9,94 millones de parámetros que combina observaciones con pronósticos numéricos operativos (NWP híbrido) para predecir temperatura, viento, presión, calidad del aire, oleaje, radiación y variables hidrológicas en estaciones meteorológicas, boyas y emplazamientos USCRN.

La innovación principal de esta versión es la incorporación de "guidance": el modelo lee pronósticos emitidos por IFS, GFS, AIFS, GFS-Wave y GFS de radiación y suelo, que entran a través de una capa de rango 32 inicializada a cero (52.512 parámetros). Esto garantiza que en el paso 0 el modelo sea idéntico a v1 y que el ajuste se realice de forma incremental y controlada. El entrenamiento parte de v1 (warm start) y se ejecuta durante 40.000 pasos en una única GPU Colab L4 en 61 minutos.

El aspecto más relevante es metodológico: todas las reglas, particiones de datos, oponentes y predicciones probabilísticas se pre-registraron en el repositorio antes de descargar datos de v2, y el test de 2026 se evaluó una sola vez. Los resultados se reportan con victorias, empates y derrotas (160 WIN · 16 TIE · 24 LOSS sobre 200 comparaciones), incluyendo explícitamente los casos donde el modelo pierde. La licencia es Apache 2.0 y el repositorio de Hugging Face está vacío (0,0 GB), por lo que los pesos no están disponibles en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido observacional + NWP con capa de guidance de rango 32 (52.512 parámetros) inicializada a cero |
| Parametros totales | 9,94 M (aproximadamente 9.940.000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`earth10mH_best.pt`) |

## Arquitectura y entrenamiento

El modelo es un híbrido que combina un núcleo propio (heredado de Atlas-Earth-10M v1, sin detalles arquitectónicos publicados en la información disponible) con una capa de guidance de rango 32 que inyecta pronósticos NWP externos. La inicialización a cero de esa capa asegura que el modelo arranque exactamente como v1 y aprenda únicamente la corrección que aportan los pronósticos operativos. El checkpoint publicado corresponde al paso 40.000, seleccionado sobre la validación de septiembre a diciembre de 2025.

El entrenamiento se realizó con warm start desde v1 (SHA-256 `4eab8ad2ea8d444fbe5ceb8ac34e03021c0de4ee6c4edb18d32145fb9161839b`), 40.000 pasos en una Colab L4 durante 61 minutos, semilla 801, AdamW con learning rate 3e-4 y dropout de guidance 0,2. Las particiones son: entrenamiento hasta 2025-08-31 (ventanas guiadas desde 2024-02-01), validación 2025-09-01 a 2025-12-31 y test 2026-01-01 a 2026-11-30. Los datos provienen de los releases `earth-data-v1`, `earth-data-v2`, `earth-opponents-v1` y `earth-guidance-v2` en GitHub, con verificación SHA-256. No se reporta número de tokens ni composición detallada del dataset en la información disponible.

## Capacidades

- Predicción de temperatura, punto de rocío, presión a nivel del mar, velocidad y dirección del viento a día 1.
- Predicción de altura y periodo de ola (comparado con GFS-Wave y ECMWF WAM).
- Predicción de radiación solar (DSWRF) y variables de suelo (comparado con GFS).
- Predicción de calidad del aire en India: PM2,5, NO₂ y O₃ (comparado con CAMS).
- Predicción de variables hidrológicas (etiqueta "hydrology"; alcance exacto no detallado).
- Lectura e integración de pronósticos operativos IFS, GFS, AIFS, GFS-Wave y GFS de radiación y suelo.
- Evaluación estadística integrada: Diebold-Mariano con corrección Newey-West, Holm y bootstrap por bloques de estación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo numérico de series temporales, no un LLM.

## Casos de uso

- Corrección de pronósticos NWP en estaciones: el modelo toma la salida de IFS, GFS o AIFS y produce una predicción corregida de viento a día 1, donde supera a las versiones en bruto y con corrección de sesgo según el test de 2026.
- Predicción de oleaje en boyas: integra GFS-Wave y produce altura y periodo de ola; el periodo de ola ganó a GFS-Wave y ECMWF WAM en 2026, lo que lo hace útil para aplicaciones marinas y de energía offshore.
- Calidad del aire en India: predice PM2,5, NO₂ y O₃ superando a CAMS con corrección de sesgo, adecuado para sistemas de alerta sanitaria urbana.
- Estimación de radiación solar para plantas fotovoltaicas: predice DSWRF a día 1 superando a GFS con corrección de sesgo, útil para planificación de generación solar.
- Variables de suelo para agricultura: predice humedad y estado del suelo a partir de GFS, relevante para riego de precisión y seguimiento de sequías.
- Investigación metodológica reproducible: el pre-registro, la evaluación única y los scripts publicados permiten replicar el experimento y auditar cada comparación, útil para docencia y para validar pipelines de evaluación.
- Prototipado de bajo coste: con 9,94 M de parámetros y entrenamiento en una L4 en 61 minutos, sirve como base para experimentos de modelado híbrido en equipos con recursos limitados.

## Benchmarks y rendimiento

Resultados del test de 2026 (1 de enero a 30 de noviembre), 200 comparaciones, evaluadas una sola vez:

| Métrica | v2 (Atlas-Earth-10M-H) | v1 (Atlas-Earth-10M) |
|---|---|---|
| Victorias | 160 | 138 |
| Empates | 16 | 21 |
| Derrotas | 24 | 41 |
| Comparaciones totales | 200 | 200 |

Criterio: victoria = menor MAE medio con p ajustado por Holm < 0,01 (Diebold-Mariano, Newey-West) y intervalo bootstrap 95 % por bloques de estación que excluye 0; derrota = el espejo; en otro caso, empate.

| Comparación específica | Resultado |
|---|---|
| v2 frente a v1 en las mismas horas-estación de 2026 | 41 WIN · 0 TIE · 3 LOSS |
| Derrotas frente a v1 | India: temperatura (+9 % MAE), punto de rocío (+16 % MAE), presión a nivel del mar (+11 % MAE) |
| Familias ganadas frente a todos los sistemas probados | 33 de 46 |
| Temperatura día 1, resto del mundo, frente a AIFS con corrección de sesgo | 1,35 °C frente a 1,13 °C (derrota) |
| Temperatura día 1, resto del mundo, frente a IFS con corrección de sesgo | Empate |
| Presión a nivel del mar | Derrota frente a todos los sistemas NWP |
| Dirección del viento | Derrota frente a IFS, GFS y AIFS en bruto |
| Altura de ola día 1 | Derrota frente a ECMWF WAM con corrección de sesgo |
| Puntuación Brier de las predicciones pre-registradas | 0,261 (4 de 8 predicciones probadas se cumplieron) |

No se probaron Atlas-WX Stage 2, FGN2 (WeatherNext 2), FourCastNet v2, Aurora 1.0, STOFS, National Water Model, GloFAS ni índices climáticos lentos. El autor no reclama ser "el mejor del mundo".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 9,94 M de parámetros, el peso en fp32 ocupa aproximadamente 40 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4 (Colab).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (formato `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth-10M-H (v2) | 9,94 M | No disponible | 160 WIN / 16 TIE / 24 LOSS en 2026 | Apache 2.0 | Pesos anunciados, repo vacío en HF (0,0 GB) |
| Atlas-Earth-10M (v1) | No disponible (aproximadamente 9,9 M) | No disponible | 138 WIN / 21 TIE / 41 LOSS en 2026 | Apache 2.0 | Disponible en HF |
| IFS / AIFS (ECMWF) | No disponible | No disponible | Mejor en temperatura con corrección de sesgo y en presión a nivel del mar | Propietaria / operativa | Servicio operativo |
| GFS / GFS-Wave (NOAA) | No disponible | No disponible | Peor en viento día 1 y periodo de ola que v2; mejor en presión a nivel del mar | Dominio público | Servicio operativo |
| CAMS (ECMWF) | No disponible | No disponible | Peor en PM2,5, NO₂ y O₃ en India que v2 | Propietaria / operativa | Servicio operativo |

No se dispone de comparación directa con Atlas-WX Stage 2, FGN2, FourCastNet v2 ni Aurora 1.0 porque no fueron probados en el test de 2026.

## Limitaciones y advertencias

- Temperatura y punto de rocío: AIFS con corrección de sesgo es mejor a día 1 en el resto del mundo (1,35 frente a 1,13 °C de MAE); con IFS con corrección de sesgo hay empate.
- Presión a nivel del mar: todos los sistemas NWP son muy superiores.
- Dirección del viento: pierde frente a IFS, GFS y AIFS en bruto.
- India: peor que v1 y que NWP con corrección de sesgo en temperatura (+9 % MAE), punto de rocío (+16 %) y presión (+11 %).
- Altura de ola a día 1: ECMWF WAM con corrección de sesgo es mejor.
- El repositorio de Hugging Face aparece con 0,0 GB y sin pesos publicados en el momento de la consulta; el checkpoint existe pero no es descargable desde allí.
- El test cubre solo 11 meses de 2026; los índices climáticos lentos no se evaluaron por ser un periodo demasiado corto.
- No se probaron varios modelos de referencia relevantes (Atlas-WX Stage 2, FGN2, FourCastNet v2, Aurora 1.0, STOFS, National Water Model, GloFAS), por lo que las conclusiones son relativas al conjunto de oponentes elegido.
- El modelo no es un LLM: no procesa lenguaje natural, no soporta tool calling ni agentes, y las etiquetas de idioma no aplican.
- Riesgo de sobreajuste al conjunto de oponentes y a las variables seleccionadas; el pre-registro mitiga pero no elimina este riesgo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de exactitud ni SLA operativo.
- No se reportan sesgos geográficos más allá de la peor actuación en India; la cobertura de datos se limita a las fuentes citadas (estaciones, boyas y USCRN).

## Enlaces

- Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-h
- Modelo v1: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m
- Repositorio de código: https://github.com/paradoxailab/paradox-world-model
- Pre-registro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH_V2.md
- Web del laboratorio: https://paradoxailab.com
- Cita: ParadoxAI Lab (Aditya Kumar, Anupam Singh), *Atlas-Earth-10M-H: a pre-registered test of a compact hybrid model of the Earth elements*, 2026.
