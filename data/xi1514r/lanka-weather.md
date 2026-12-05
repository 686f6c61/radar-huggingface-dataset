# xi1514r/lanka-weather

## Resumen

Lanka Weather es un modelo de clasificación tabular basado en LightGBM (gradient-boosted decision trees) que predice la probabilidad de precipitación al día siguiente (≥ 1,0 mm) para 25 localidades de Sri Lanka. Lo desarrolla el usuario xi1514r y se publica bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda: es un conjunto de árboles potenciados entrenado sobre features meteorológicas derivadas de la reanálisis ERA5 de Open-Meteo, con un horizonte de predicción de un día.

El modelo resuelve un problema concreto de predicción probabilística de lluvia a corto plazo en una región tropical, y lo hace con un enfoque de validación temporal honesto: el conjunto de test (2022-01-01 a 2026-11-27) nunca se usa para ajuste ni para parada temprana. Según la model card, el modelo alcanza un Brier score de 0,127 y un AUC de 0,897 en el periodo de test, superando a la climatología, a un modelo de Markov y a la persistencia.

Su relevancia radica en que, con un modelo ligero de árboles, consigue una habilidad predictiva (skill score del 29,7% frente a climatología) que supera a varios modelos numéricos de predicción del tiempo (NWP) de referencia como ECMWF IFS, NCEP GFS o DWD ICON en el mismo periodo y localizaciones, según los datos reportados por el autor. Incluye además modelos auxiliares para lluvia intensa (≥ 50 mm), acumulados (≥ 10 mm y ≥ 25 mm) y umbrales de alerta de deslizamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (LightGBM) |
| Parametros totales | no disponible (no aplica; modelo de árboles) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular con lista de features en metadata.json) |
| Tipos de cuantizacion | no disponible (no aplica a LightGBM en el sentido habitual) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ficheros de texto LightGBM (`rain.txt`, `heavy.txt`, `amount_10.txt`, `amount_25.txt`) |

## Arquitectura y entrenamiento

El modelo es un conjunto de árboles de decisión potenciados por gradiente implementado con LightGBM, orientado a clasificación tabular probabilística. Predice la probabilidad de que la precipitación al día siguiente alcance o supere 1,0 mm en cada una de las 25 localidades de Sri Lanka. Los features se derivan de la reanálisis ERA5 de Open-Meteo, con datos desde 1980-01-01 hasta 2026-11-27. La lista completa de features está en `metadata.json`.

El entrenamiento usa una partición temporal estricta: entrenamiento de 1980-01-02 a 2018-12-31, validación de 2019-01-01 a 2021-12-31 (solo para parada temprana) y test de 2022-01-01 a 2026-11-27. Los ficheros `rain.txt` y `heavy.txt` son reajustes de producción sobre todos los datos; los modelos congelados que generan las métricas publicadas están en `eval/`. El modelo de lluvia intensa (≥ 50 mm) es solo para investigación. Existe además un modelo híbrido publicado (`hybrid.json`) que aplica una corrección logística a la probabilidad de LightGBM usando la predicción de lluvia al día siguiente de cinco modelos profesionales (ecmwf_ifs025, gfs_seamless, icon_seamless, ecmwf_aifs025_single, gem_global), con degradación a una versión de tres modelos (ECMWF, GFS, ICON) o al LightGBM solo si faltan datos.

## Capacidades

- Predicción probabilística de lluvia al día siguiente (≥ 1,0 mm) para 25 localidades de Sri Lanka.
- Predicción de lluvia intensa (≥ 50,0 mm), marcada como solo para investigación.
- Predicción de acumulados (≥ 10 mm y ≥ 25 mm) mediante modelos auxiliares con regla de publicación fijada a priori.
- Estimación de probabilidad de umbrales de alerta de deslizamientos de NBRO (≥ 75, 100 y 150 mm), aunque estos modelos aún no han superado su test predefinido.
- Modo híbrido que combina la probabilidad del modelo con predicciones de NWP profesionales.
- Salida probabilística calibrada (Brier score y skill score reportados), no solo clasificación binaria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Predicción de lluvia a un día para planificación agrícola local: el modelo ofrece probabilidad calibrada por localidad, útil para decidir riego o labores de campo con 24 horas de antelación.
- Avisos tempranos de lluvia intensa a escala municipal: aunque el modelo de ≥ 50 mm es solo para investigación, la probabilidad de ≥ 1,0 mm y los acumulados ≥ 10/25 mm permiten priorizar recursos en municipios con mayor riesgo.
- Alimentación de paneles meteorológicos comunitarios: al ser un modelo ligero con ficheros de texto, se puede servir desde una API sencilla que consulte las predicciones por distrito.
- Investigación en predicción estadística de precipitación tropical: la partición temporal honesta y la comparación contra NWP y climatología lo hacen útil como baseline reproducible.
- Evaluación comparativa de modelos NWP: el modelo sirve como referencia de habilidad predictiva frente a ECMWF IFS, GFS, ICON, AIFS o GEM en el mismo periodo y localizaciones.
- Prototipado de sistemas híbridos estadístico-NWP: el enfoque de corrección logística de `hybrid.json` es un ejemplo reutilizable para combinar un modelo ligero con salidas de modelos profesionales.
- Monitorización de riesgo de deslizamientos: los umbrales de NBRO (75/100/150 mm) permiten, con las cautelas indicadas, explorar alertas en zonas vulnerables.

## Benchmarks y rendimiento

Resultados en el periodo de test (2022-01-01 a 2026-11-27), predicción de lluvia al día siguiente:

| Forecast | Brier (menor mejor) | Skill vs climatología | AUC |
|---|---|---|---|
| Modelo (LightGBM) | 0,127 | 29,7% | 0,897 |
| Climatología | 0,180 | 0,0% | 0,797 |
| Markov | 0,147 | 18,6% | 0,86 |
| Persistencia | 0,206 | -14,1% | 0,785 |

Comparación contra NWP al día siguiente (2025-02-18 a 2026-11-27, mismas filas):

| Forecast | Brier | Skill vs climatología | CSI |
|---|---|---|---|
| Weather Lab (LightGBM) | 0,129 | 26,8% | 0,733 |
| Weather Lab, sí/no al 50% | 0,181 | -3,3% | 0,733 |
| ECMWF IFS 0,25° | 0,188 | -7,3% | 0,738 |
| NCEP GFS | 0,213 | -21,5% | 0,675 |
| DWD ICON | 0,235 | -34,0% | 0,624 |
| ECMWF AIFS (modelo de IA) | 0,162 | 7,5% | 0,774 |
| Canada GEM | 0,272 | -55,1% | 0,603 |
| Markov | 0,146 | 16,7% | 0,702 |
| Climatología | 0,176 | 0,0% | 0,633 |
| Persistencia | 0,209 | -19,2% | 0,693 |

Acumulados:

| Umbral | Skill vs climatología (rango 95%) | AUC vs NASA IMERG | Publicado en el sitio |
|---|---|---|---|
| ≥ 10 mm | 0,51 (0,45 a 0,56) | 0,90 | sí |
| ≥ 25 mm | 0,26 (0,16 a 0,36) | 0,91 | sí |

Umbrales de deslizamiento (NBRO):

| Nivel | Días en la mitad de test | Test |
|---|---|---|
| ≥ 75 mm (nivel 1, amarillo) | 20 | no superado |
| ≥ 100 mm (nivel 2, ámbar) | 7 | no superado |
| ≥ 150 mm (nivel 3, rojo) | 0 | no superado |

## Requisitos de hardware

- Inferencia en CPU: LightGBM con ficheros de texto se ejecuta en CPU sin GPU; el modelo es extremadamente ligero comparado con redes neuronales.
- VRAM estimada: no aplica (no requiere GPU).
- GPU recomendadas: no aplica.
- ¿Cabe en GPU de consumo? No aplica; no necesita GPU.
- Opciones de despliegue: librería LightGBM (Python, C API), servicio REST propio, integración en pipelines de datos; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza de LightGBM, la inferencia por fila es de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Brier (test comparable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lanka Weather (LightGBM) | Árboles potenciados | no aplica | no aplica | 0,127 (2022-2026) / 0,129 (2025-2026) | MIT | Hugging Face + GitHub |
| ECMWF IFS 0,25° | NWP físico | no disponible | no aplica | 0,188 (2025-2026) | no disponible | Servicio ECMWF |
| ECMWF AIFS | NWP basado en IA | no disponible | no aplica | 0,162 (2025-2026) | no disponible | Servicio ECMWF |
| NCEP GFS | NWP físico | no disponible | no aplica | 0,213 (2025-2026) | no disponible | Servicio NOAA |

La comparación es solo orientativa: los NWP cubren el globo y muchas variables, mientras que Lanka Weather está especializado en 25 localidades y una única variable objetivo.

## Limitaciones y advertencias

- La verdad de referencia es la reanálisis ERA5 (rejilla de ~25 km), no pluviómetros; puede haber sesgos sistemáticos frente a observaciones locales.
- No es un pronóstico oficial; para avisos deben usarse el Department of Meteorology de Sri Lanka y el Disaster Management Centre.
- El modelo de lluvia intensa (≥ 50 mm) es solo para investigación.
- Los modelos de umbrales de deslizamiento (75/100/150 mm) no han superado su test predefinido; el sitio muestra en su lugar los acumulados de los pronósticos profesionales.
- Cobertura geográfica limitada a 25 localidades de Sri Lanka; no es extrapolable a otras regiones sin reentrenamiento.
- El modo híbrido depende de la disponibilidad de predicciones NWP externas; si faltan modelos, la calidad puede degradarse.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de calibración deficiente en regímenes extremos poco representados.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No disponible información sobre sesgos demográficos o geográficos más allá de la cobertura declarada.

## Enlaces

- Hugging Face: https://huggingface.co/xi1514r/lanka-weather
- Repositorio de código: https://github.com/X-355/lanka-weather
- Fuente de datos ERA5 vía Open-Meteo: no disponible enlace explícito en la información proporcionada
- Model card y métricas: incluidas en el repositorio de Hugging Face (`REPORT.md`, `metrics.json`, `metadata.json`)
