# pgodlews/neve-climate-fingerprint-uk-europe

## Resumen

Névé UK & Europe 0.25° Climate Fingerprint Detector es una red neuronal convolucional (CNN) de detección y atribución del cambio climático desarrollada por el usuario pgodlews. El modelo resuelve una tarea concreta: dada una única mapa meteorológico diario de anomalía (desestacionalizado) sobre el dominio UK, Irlanda, Atlántico Norte, Islandia y Europa occidental, septentrional y central a resolución de 0,25° (rejilla de 90 × 270), predice el año del que procede ese mapa. De este modo aísla la huella forzada del cambio climático por encima del ruido sinóptico diario.

El modelo se entrena sobre 37 años (1979–2025) del dataset pgodlews/neve-era5 (perfil fine), con 13.514 mapas diarios de anomalía, y se evalúa sobre 10 años completamente no vistos (1980, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025). Es relevante porque demuestra que la señal del cambio climático es detectable a partir de un solo día de observaciones y cuantifica qué variables atmosféricas portan esa señal, incluyendo un experimento de ablación sin termómetros.

Se distribuye como pesos safetensors de 5,4 MB (1,36 M de parámetros) con licencia CC-BY-4.0, lo que permite ejecución en CPU de portátil en milisegundos. No es un simulador climático futuro: es una herramienta de diagnóstico, detección e interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ClimateFingerprintNet), estilo Barnes et al. (GRL 2019) |
| Parametros totales | 1.359.858 (1,36 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: mapas de 90 × 270 × variables) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo climático, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors y no_thermometer_14var.safetensors) |

## Arquitectura y entrenamiento

El modelo es una CNN que recibe mapas meteorológicos diarios de anomalía (una vez sustraída la climatología estacional mensual) sobre una rejilla de 90 × 270 a 0,25°. La versión completa usa 18 variables; existe una ablación de 14 variables ("No-Thermometer") que elimina t2m, d2m, skt y sst. La climatología estacional mensual se calcula estrictamente sobre los 37 años de entrenamiento (seasonal_climatology_monthly.npz), sin fuga temporal hacia los años de test.

El entrenamiento emplea 13.514 mapas diarios de anomalía de 37 años; la evaluación usa 10 años completamente retenidos (3.653 días no vistos). El ciclo estacional se resta antes del entrenamiento y de la inferencia. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de aumento de datos más allá de la desestacionalización. La innovación principal es metodológica: usar la predicción del año como sonda de la huella climática forzada y medir la importancia de variables mediante permutación (incluyendo la ablación sin termómetros).

## Capacidades

- Detección de la huella del cambio climático a partir de un único día de mapa meteorológico de anomalía.
- Predicción del año de procedencia de un mapa (regresión sobre 1979–2025).
- Agregación temporal: predicciones promediadas a 30 días y a año mejoran la precisión.
- Atribución e interpretabilidad: importancia de variables por permutación e importancia espacial.
- Ablación "sin termómetros": detecta la señal climática usando solo humedad (tcwv), inestabilidad (CAPE), nieve (sd), nubes, vientos y oleaje.
- Análisis de tendencias regionales y por ciudad (p. ej. Leeds) a partir de los ficheros de estadísticas incluidos.
- Ejecución en CPU de portátil en milisegundos.

## Casos de uso

- Atribución climática rápida: dado un mapa diario de reanálisis, estimar a qué época se parece y cuantificar el desplazamiento respecto a la climatología de referencia; útil para comunicar la señal del cambio climático con una métrica objetiva.
- Investigación en detectabilidad: usar el modelo como sonda para estudiar qué variables atmosféricas portan la huella forzada, comparando la versión completa con la ablación sin termómetros.
- Validación de datasets de reanálisis: detectar saltos o discontinuidades (p. ej. la transición de SST HadISST2 a OSTIA en septiembre de 2007) observando predicciones anómalas.
- Docencia y divulgación: demostrar en un portátil, en milisegundos, que un solo día de observaciones contiene información sobre el año climático.
- Análisis regional de tendencias: generar scorecards por ciudad o región (temperatura, horas de helada, horas cálidas, extremos de precipitación) a partir de los ficheros de estadísticas incluidos.
- Control de calidad de pipelines meteorológicos: comprobar que mapas de entrada producen predicciones de año coherentes con su fecha real, como test de integridad de datos.

## Benchmarks y rendimiento

Evaluación sobre 10 años completamente no vistos (3.653 días):

| Modelo | Día único no visto | Media 30 días | Media anual |
|---|---|---|---|
| CNN completa 18 variables | MAE 3,83 años (R² = 0,840) | MAE 3,55 años (R² = 0,869) | MAE 3,25 años (R² = 0,924) |
| CNN sin termómetros 14 variables | MAE 7,50 años (R² = 0,546) | MAE 6,68 años (R² = 0,672) | MAE 5,71 años (R² = 0,778) |

Tendencias físicas reportadas (vs base 1981–2010, 0,25° fine): tierra europea +2,20 °C (+0,48 °C/década); SST del Mar del Norte +1,58 °C (+0,34 °C/década); tierra del Reino Unido +1,41 °C (+0,31 °C/década); tcwv +2,09 %/década. Para Leeds: +1,63 °C total, horas de helada −47 %, horas cálidas +79 %, precipitación extrema (p99) +8 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo pesa 5,4 MB en safetensors y 1,36 M de parámetros.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con al menos 1 GB de memoria.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) e incluso en CPU de portátil.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub; el wrapper ClimateFingerprintDetector.from_pretrained carga los pesos directamente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: milisegundos por inferencia en CPU de portátil según la model card; no se proporcionan cifras exactas de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Tarea | Licencia |
|---|---|---|---|---|
| Névé Climate Fingerprint (este) | CNN | 1,36 M | Detección/atribución climática | CC-BY-4.0 |
| Barnes et al. (GRL 2019) | CNN | no disponible | Detección de huella climática | no disponible |
| Simuladores climáticos (p. ej. emuladores de CMIP) | variable | variable | Proyección futura | variable |

La información disponible no proporciona resultados numéricos de modelos comparables en el mismo dominio y protocolo de evaluación, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- No es un simulador climático futuro: mapea meteorología a año y no puede extrapolar escenarios de emisiones 2050–2100.
- Caveat de reanálisis: la transición de SST HadISST2 a OSTIA en septiembre de 2007 puede afectar a la importancia de variables y a las predicciones; en la CNN completa la importancia por permutación está dominada por sst (+10,5 años de MAE al permutar).
- Dependencia del dominio: entrenado para UK, Irlanda, Atlántico Norte, Islandia y Europa occidental/septentrional/central a 0,25°; no se garantiza su validez fuera de esa región.
- Dependencia del dataset: los resultados están ligados a pgodlews/neve-era5 (perfil fine); otros productos de reanálisis pueden introducir sesgos.
- Sin datos publicados sobre sesgos sociales, alucinación o multilingüismo (no aplican a un modelo climático).
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar los términos exactos para redistribución de pesos derivados.
- Uso responsable: las predicciones de año son una sonda diagnóstica, no una prueba pericial de atribución individual de eventos extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-climate-fingerprint-uk-europe
- Dataset: https://huggingface.co/datasets/pgodlews/neve-era5
- Referencia científica: Barnes et al., GRL 2019 (estilo de detección y atribución con CNN)
