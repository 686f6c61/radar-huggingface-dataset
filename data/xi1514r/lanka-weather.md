# xi1514r/lanka-weather

## Resumen

Lanka Weather Lab es un modelo de clasificación tabular basado en LightGBM (gradient-boosted trees) desarrollado por xi1514r. Predice la probabilidad de que llueva mañana (≥ 1,0 mm) en Sri Lanka a partir de variables meteorológicas tabulares, y dispone además de un modelo complementario, solo para investigación, para lluvia intensa (≥ 50,0 mm). No es un modelo de lenguaje ni una red neuronal profunda: es un conjunto de árboles de decisión entrenado sobre reanálisis ERA5 de Open-Meteo.

El modelo se entrenó y evaluó en las 25 capitales de distrito de Sri Lanka, con datos diarios desde el 1 de enero de 1980 hasta el 27 de noviembre de 2026, y se aplica en producción a 166 localidades. Su relevancia actual radica en que, en el periodo de test (2022-2026), supera en habilidad frente a la climatología a varios modelos numéricos de predicción del tiempo (ECMWF IFS, NCEP GFS, DWD ICON, GEM) e incluso al modelo de IA ECMWF AIFS en Brier score, con una habilidad del 29,7 % frente a la climatología y un AUC de 0,897.

El modelo publicado en el sitio web es un híbrido: una corrección logística de la probabilidad de LightGBM combinada con la predicción de lluvia a un día de cinco modelos profesionales (ECMWF IFS 0,25°, GFS, ICON, ECMWF AIFS y GEM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (LightGBM) |
| Parametros totales | No disponible (no es una red neuronal; el número de árboles y hojas no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; la lista de características está en `metadata.json`) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (modelo tabular, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | Ficheros de texto de LightGBM (`rain.txt`, `heavy.txt`, `amount_10.txt`, `amount_25.txt`) y JSON auxiliares (`hybrid.json`, `hybrid_amounts.json`, `landslide.json`) |

## Arquitectura y entrenamiento

El modelo emplea LightGBM, un algoritmo de gradient boosting sobre árboles de decisión, sobre características tabulares derivadas de reanálisis ERA5 de Open-Meteo (resolución de rejilla de aproximadamente 25 km). El entrenamiento cubre el periodo 1980-01-01 a 2026-11-27 con una división temporal estricta: entrenamiento del 2 de enero de 1980 al 31 de diciembre de 2018, validación (solo para early stopping) del 1 de enero de 2019 al 31 de diciembre de 2021, y test del 1 de enero de 2022 al 27 de noviembre de 2026. La versión es `0.1.0+20261203`, entrenada el 3 de diciembre de 2026.

Se publican varios artefactos: `rain.txt` y `heavy.txt` (reentrenamiento de producción sobre todos los datos), la carpeta `eval/` con los modelos congelados que generan las métricas, `metadata.json` con la lista de características, tablas de líneas base, `metrics.json` y `REPORT.md`. Para el umbral de lluvia intensa (≥ 50 mm) el modelo es solo de investigación. La predicción publicada es híbrida: una corrección logística de la probabilidad de LightGBM con la lluvia a un día de cinco modelos numéricos, con degradación a una versión de tres modelos (`rain3`/`heavy3`: ECMWF, GFS, ICON) si faltan AIFS o GEM, y a la probabilidad de LightGBM sola si falta ECMWF.

## Capacidades

- Clasificación tabular binaria: probabilidad de lluvia ≥ 1,0 mm al día siguiente.
- Modelo secundario de lluvia intensa (≥ 50,0 mm), marcado como solo para investigación.
- Umbrales de cantidad: probabilidad de ≥ 10 mm y ≥ 25 mm (`amount_10.txt`, `amount_25.txt`), mostrados en el sitio solo si superan la habilidad frente a las probabilidades del calendario y el ranking de NASA IMERG en días nunca vistos.
- Vigilancia de lluvia para deslizamientos: probabilidad de ≥ 75, 100 y 150 mm (umbrales de aviso de NBRO), aún sin superar su test predefinido.
- Corrección híbrida con predicciones de modelos numéricos (ECMWF IFS, GFS, ICON, AIFS, GEM).
- Cobertura geográfica: 25 capitales de distrito en entrenamiento y test; 166 localidades en el sitio web.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Predicción de lluvia a un día para planificación agrícola: el modelo devuelve una probabilidad calibrada de ≥ 1,0 mm para cada distrito, útil para decidir riego, siembra o cosecha con un día de antelación.
- Aviso temprano de lluvia intensa en investigación: el modelo de ≥ 50 mm y los umbrales de ≥ 10 y ≥ 25 mm permiten estudiar episodios de precipitación extrema, con la advertencia de que no sustituyen a los avisos oficiales.
- Vigilancia de riesgo de deslizamientos: los umbrales de ≥ 75, 100 y 150 mm se alinean con los niveles de aviso de NBRO, aunque el propio autor indica que aún no han superado su test y que el sitio muestra en su lugar las cantidades de los modelos profesionales.
- Integración en un sitio o API meteorológica: el pipeline híbrido (LightGBM más corrección logística con cinco modelos numéricos) puede servirse como probabilidad de lluvia por localidad, con degradación controlada si falta algún modelo.
- Evaluación comparativa de modelos numéricos: el modelo sirve como línea base tabular frente a ECMWF IFS, GFS, ICON, AIFS o GEM en la misma rejilla de fechas y localidades.
- Investigación sobre sesgos de reanálisis: el autor compara las mismas predicciones contra ERA5, NASA IMERG y pluviómetros, lo que permite estudiar cómo cambia la habilidad según la fuente de verdad.
- Monitorización operativa de 166 localidades: el mismo modelo se aplica con las variables meteorológicas propias de cada localidad, lo que facilita despliegues de bajo coste computacional.

## Benchmarks y rendimiento

Periodo de test (2022-01-01 a 2026-11-27), predicción de lluvia al día siguiente:

| Pronóstico | Brier ↓ | Habilidad vs climatología | AUC |
|---|---|---|---|
| Modelo (LightGBM) | 0,127 | 29,7 % | 0,897 |
| Climatología | 0,180 | 0,0 % | 0,797 |
| Markov | 0,147 | 18,6 % | 0,86 |
| Persistencia | 0,206 | -14,1 % | 0,785 |

Comparación frente a modelos numéricos a un día (2025-02-18 a 2026-11-27, mismas filas):

| Pronóstico | Brier | Habilidad vs climatología | CSI |
|---|---|---|---|
| Weather Lab (LightGBM) | 0,129 | 26,8 % | 0,733 |
| Weather Lab, sí/no al 50 % | 0,181 | -3,3 % | 0,733 |
| ECMWF IFS 0,25° | 0,188 | -7,3 % | 0,738 |
| NCEP GFS | 0,213 | -21,5 % | 0,675 |
| DWD ICON | 0,235 | -34,0 % | 0,624 |
| ECMWF AIFS (modelo de IA) | 0,162 | 7,5 % | 0,774 |
| Canada GEM | 0,272 | -55,1 % | 0,603 |
| Markov | 0,146 | 16,7 % | 0,702 |
| Climatología | 0,176 | 0,0 % | 0,633 |
| Persistencia | 0,209 | -19,2 % | 0,693 |

Umbrales de cantidad:

| Umbral | Habilidad vs climatología (rango al 95 %) | AUC frente a IMERG | Sitio |
|---|---|---|---|
| ≥ 10 mm | 0,51 (0,45 a 0,56) | 0,90 | mostrado |
| ≥ 25 mm | 0,26 (0,16 a 0,36) | 0,91 | mostrado |

Umbrales de vigilancia de deslizamientos (NBRO), mitad de test:

| Nivel | Días en la mitad de test | Test |
|---|---|---|
| ≥ 75 mm (nivel 1, amarillo) | 20 | no superado |
| ≥ 100 mm (nivel 2, ámbar) | 7 | no superado |
| ≥ 150 mm (nivel 3, rojo) | 0 | no superado |

En localidades de celdas ERA5 sin punto de entrenamiento (66 localidades), la habilidad en el periodo de test frente a la climatología fue del 27,3 %, frente al 30,3 % de los puntos de distrito.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de árboles tabulares sin inferencia en GPU.
- CPU: suficiente para inferencia de un modelo LightGBM de tamaño moderado; el autor no publica número de árboles ni latencia.
- GPU recomendadas: no aplica. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier equipo con CPU, incluido un portátil de gama baja o una Raspberry Pi, siempre que se disponga de las características de entrada.
- Opciones de despliegue: librería LightGBM (Python, C++, R, Java, etc.) cargando los ficheros `rain.txt`, `heavy.txt`, `amount_10.txt` y `amount_25.txt`; el pipeline híbrido requiere además `hybrid.json` y las salidas de los modelos numéricos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de clasificación tabular de lluvia en la información disponible. La comparativa que sí publica el autor es frente a modelos numéricos de predicción del tiempo y líneas base estadísticas, resumida en la tabla siguiente:

| Modelo | Tipo | Brier (mismo periodo) | Habilidad vs climatología | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Weather Lab (LightGBM) | Gradient boosting tabular | 0,129 | 26,8 % | MIT | Hugging Face y GitHub |
| ECMWF IFS 0,25° | Modelo numérico | 0,188 | -7,3 % | Propietaria | Servicio ECMWF |
| ECMWF AIFS | Modelo de IA | 0,162 | 7,5 % | No disponible | Servicio ECMWF |
| NCEP GFS | Modelo numérico | 0,213 | -21,5 % | Dominio público | NOAA |
| DWD ICON | Modelo numérico | 0,235 | -34,0 % | No disponible | DWD |
| Canada GEM | Modelo numérico | 0,272 | -55,1 % | No disponible | ECCC |
| Markov | Línea base estadística | 0,146 | 16,7 % | No aplica | — |
| Climatología | Línea base | 0,176 | 0,0 % | No aplica | — |

## Limitaciones y advertencias

- Las métricas principales usan ERA5 (rejilla de ~25 km) como verdad de referencia. Frente a NASA IMERG y pluviómetros, la habilidad es menor, según indica el autor en `REPORT.md`.
- No es un pronóstico oficial. Para avisos meteorológicos deben usarse el Department of Meteorology Sri Lanka y el Disaster Management Centre.
- El modelo de lluvia intensa (≥ 50 mm) es solo para investigación.
- Los umbrales de vigilancia de deslizamientos (≥ 75, 100 y 150 mm) no han superado su test predefinido por escasez de días; el sitio muestra en su lugar las cantidades de los modelos profesionales.
- La cobertura de entrenamiento se limita a 25 capitales de distrito; en las 66 localidades de celdas ERA5 sin punto de entrenamiento la habilidad baja del 30,3 % al 27,3 %.
- El modelo publicado es híbrido y depende de predicciones externas de cinco modelos numéricos; si faltan AIFS o GEM se usa una versión de tres modelos y, sin ECMWF, solo la probabilidad de LightGBM.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque el autor no documenta condiciones adicionales.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni multilingües.
- No se publican el número de árboles, la lista de características ni la latencia, lo que dificulta auditar el modelo o reproducir su coste computacional.

## Enlaces

- Hugging Face: https://huggingface.co/xi1514r/lanka-weather
- Código en GitHub: https://github.com/X-355/lanka-weather
- Informe de evaluación: fichero `REPORT.md` incluido en el repositorio del modelo
- Métricas: fichero `metrics.json` incluido en el repositorio del modelo
- Metadatos de características: fichero `metadata.json` incluido en el repositorio del modelo
