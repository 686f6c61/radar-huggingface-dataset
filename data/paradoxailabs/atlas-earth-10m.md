# PARADOXAIlabs/atlas-earth-10m

## Resumen

Atlas-Earth-10M es un modelo compacto de 9,89 millones de parámetros desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) para el pronóstico de variables del sistema terrestre en ubicaciones de observación. Cubre de forma conjunta siete dominios: meteorología de superficie, calidad del aire, oleaje y temperatura del mar, nivel del mar, radiación solar, humedad del suelo y caudales fluviales, además de siete índices climáticos lentos. No consume como entrada ninguna predicción de modelos numéricos de predicción del tiempo (NWP): opera exclusivamente con observaciones.

Su relevancia metodológica reside en el protocolo de evaluación: todas las reglas (datos, particiones, tamaño del modelo, oponentes, estadística y diez predicciones con probabilidades) se comprometieron en un documento de pre-registro antes de descargar ningún dato, y el conjunto de test de 2025 se puntuó una sola vez. El resultado global es de 155 victorias, 33 empates y 48 derrotas en 236 comparaciones frente a sistemas como ECMWF IFS, NOAA GFS, ECMWF AIFS, CAMS, GFS-Wave y ECMWF WAM.

El modelo se entrenó desde cero en una única GPU Colab T4 durante 120.000 pasos, lo que lo sitúa en la categoría de modelos de investigación reproducibles y de bajo coste computacional, no en la de sistemas operativos de pronóstico. La licencia Apache 2.0 facilita su reutilización y auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales con pérdida pinball por cuantiles y reconstrucción de entradas ocultas) |
| Parámetros totales | 9.889.808 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en precisión original, `earth10m_best.pt`) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con pesos, configuración y escaladores en el mismo checkpoint |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como un modelo único entrenado desde cero sobre series temporales multivariante de observaciones terrestres. El entrenamiento se realizó durante 120.000 pasos (checkpoint seleccionado en el paso 116.000 sobre validación de 2024) con el optimizador AdamW, semilla 800, y una función de pérdida compuesta por pinball loss en los cuantiles 10/50/90 % más una tarea auxiliar de reconstrucción del 15 % de las entradas ocultas. Esta combinación sugiere un esquema de aprendizaje auto-supervisado con enmascaramiento, orientado a producir predicciones probabilísticas calibradas.

Los datos provienen de fuentes públicas: NOAA GHCNh (estaciones meteorológicas), OpenAQ (calidad del aire), NOAA NDBC (boyas oceánicas), UHSLC (mareógrafos), NOAA USCRN (red de referencia climática), USGS NWIS (aforos fluviales) e índices de NOAA, NASA, NSIDC y Rutgers. El conjunto se publica como `earth-data-v1` con verificación SHA-256. Las particiones temporales son: entrenamiento hasta 2023, validación 2024 y test 2025; para los índices climáticos lentos, entrenamiento hasta 2014, validación 2015-2017 y test 2018-2025. El entrenamiento conjunto de todos los dominios se comparó con un entrenamiento solo meteorológico: el modelo conjunto resultó un 3,19 % peor en validación meteorológica de 2024 (0,25876 frente a 0,25077), lo que constituye una de las dos predicciones pre-registradas que fallaron.

## Capacidades

- Pronóstico determinista y probabilístico (cuantiles 10/50/90 %) de temperatura, temperatura de rocío, velocidad y dirección del viento y presión a nivel del mar en estaciones de superficie.
- Predicción de PM2,5, NO₂ y O₃ en monitores de calidad del aire, con resultados destacados en India pese a la casi ausencia de datos indios en entrenamiento.
- Pronóstico de altura y periodo de ola y temperatura superficial del mar en boyas.
- Predicción de nivel del mar en mareógrafos, comparada con modelos armónicos de marea y persistencia de marea más oleaje.
- Estimación de radiación solar (media de 3 horas) y variables de suelo en la red USCRN.
- Predicción de caudales en 8.478 aforos USGS.
- Pronóstico indicativo de siete índices climáticos lentos (incluido Niño 3.4, CO₂ y cobertura nivosa).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico de series temporales, no un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de modelos NWP en regiones con red de observación densa: el modelo sirve como referencia independiente y de bajo coste para detectar sesgos de IFS o GFS en variables concretas (por ejemplo, velocidad del viento en India, donde gana a los ocho oponentes).
- Monitorización de calidad del aire en regiones con escasa cobertura de modelos: dado su rendimiento near zero-shot en India sobre PM2,5, NO₂ y O₃, puede emplearse como capa de pronóstico a un día en países con archivos históricos incompletos.
- Relleno y control de calidad de series observacionales: la tarea de reconstrucción de entradas ocultas permite imputar huecos en registros de estaciones y boyas.
- Investigación sobre aprendizaje multi-dominio: el resultado del 3,19 % de degradación al entrenar conjuntamente meteorología y resto de dominios es un punto de partida reproducible para estudiar transferencia e interferencia entre tareas.
- Docencia y prototipado en ciencias del clima: con menos de 10 millones de parámetros y entrenamiento en una T4, es viable reproducir el pipeline completo en entornos académicos con recursos limitados.
- Pronóstico indicativo de índices climáticos lentos: útil para explorar la predictibilidad de series como Niño 3.4 a uno a tres meses, con la advertencia de que en varios índices pierde frente a la persistencia amortiguada.
- Auditoría de protocolos de evaluación: el pre-registro y la puntuación única del test lo convierten en un caso de estudio para metodología de benchmarks en geociencias.

## Benchmarks y rendimiento

Resultados del test de 2025 (236 comparaciones; victoria = menor error absoluto medio con p de Holm ajustada < 0,01 mediante Diebold-Mariano con Newey-West y intervalo bootstrap por bloques de estación que excluye 0):

| Elemento | Victorias | Empates | Derrotas | Oponentes |
|---|---:|---:|---:|---|
| Meteorología (día 1; 8.791 estaciones) | 38 | 11 | 31 | ECMWF IFS, NOAA GFS, ECMWF AIFS (brutos y corregidos), persistencia, climatología |
| Calidad del aire (1.281 monitores) | 28 | 2 | 0 | CAMS día 1 (bruto y corregido; India), persistencia, climatología |
| Océano (boyas NDBC) | 15 | 1 | 8 | GFS-Wave, ECMWF WAM (brutos y corregidos), persistencia, climatología |
| Nivel del mar (mareógrafos UHSLC) | 19 | 5 | 0 | marea armónica, marea más persistencia de oleaje, persistencia, climatología |
| Radiación solar (USCRN) | 4 | 0 | 2 | GFS DSWRF (bruto y corregido), persistencia |
| Suelo (USCRN) | 32 | 0 | 0 | GFS soil (bruto y corregido), persistencia, climatología |
| Ríos (8.478 aforos USGS) | 4 | 0 | 0 | persistencia, climatología |
| Índices climáticos lentos | 15 | 14 | 7 | persistencia amortiguada, persistencia, climatología |
| **Total** | **155** | **33** | **48** | |

Derrotas destacadas declaradas por los autores: frente a IFS, GFS y AIFS corregidos en temperatura y punto de rocío del día 1; frente a todos los NWP en presión y dirección del viento fuera de India; frente a GFS-Wave y ECMWF WAM en altura de ola; frente a GFS corregido en radiación solar; y frente a persistencia amortiguada en CO₂ y cobertura nivosa. No se probó contra Atlas-WX Stage 2, FGN2 de DeepMind, FourCastNet v2, Aurora 1.0, STOFS, National Water Model, GloFAS ni el plume de ENSO del IRI.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del checkpoint (9,89 M de parámetros, aproximadamente 40 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una única Colab T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, así como en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (el checkpoint incluye configuración y escaladores); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos por lote en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominios | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth-10M | 9,89 M | Meteorología, aire, océano, nivel del mar, radiación, suelo, ríos, índices | no disponible | Apache 2.0 | Hugging Face y GitHub |
| ECMWF IFS / AIFS | no disponible | Meteorología global | no aplica | propietaria / acceso restringido | operativo |
| NOAA GFS / GFS-Wave | no disponible | Meteorología y oleaje global | no aplica | pública (dominio público EE. UU.) | operativo |
| CAMS | no disponible | Calidad del aire global | no aplica | servicio Copernicus | operativo |

La comparación directa de parámetros no es significativa frente a sistemas NWP operativos, que emplean modelos de resolución global con coste computacional de varios órdenes de magnitud superior. La comparativa relevante es de error absoluto medio por elemento, recogida en la tabla de benchmarks. No se dispone de comparación publicada con FourCastNet v2, Aurora 1.0 ni FGN2, que los autores declaran explícitamente como no probados.

## Limitaciones y advertencias

- Derrotas sistemáticas frente a NWP corregidos por sesgo en temperatura, punto de rocío, presión y dirección del viento del día 1 fuera de India; no debe usarse como sustituto de un sistema operativo en esas variables.
- Pérdida frente a GFS-Wave y ECMWF WAM en altura de ola, y frente a GFS corregido en radiación solar.
- Los índices climáticos lentos se evalúan con una sola serie cada uno ("indicativo"); CO₂ y cobertura nivosa pierden frente a persistencia amortiguada.
- El entrenamiento conjunto degrada un 3,19 % el rendimiento meteorológico respecto a un modelo solo meteorológico, lo que indica interferencia entre dominios.
- Cobertura geográfica desigual: casi sin datos indios de calidad del aire en entrenamiento, aunque el rendimiento near zero-shot en India es bueno; la cobertura de ríos se limita a USGS y la de suelo y radiación a USCRN (EE. UU.).
- El test de 2025 se puntuó una sola vez y el pre-registro está comprometido, pero los propios autores declaran que no se hizo comparación con varios sistemas de referencia relevantes (FourCastNet v2, Aurora, FGN2, STOFS, National Water Model, GloFAS), por lo que no cabe afirmación de mejor modelo mundial.
- Riesgo de deriva ante cambios de régimen climático o de red observacional no representados en el periodo de entrenamiento (hasta 2023).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no procesa texto ni instrucciones, y su salida son series numéricas con cuantiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m
- Laboratorio: https://paradoxailab.com
- Repositorio de código y reglas: https://github.com/paradoxailab/paradox-world-model
- Pre-registro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH.md
- Conjunto de datos `earth-data-v1`: disponible en el repositorio de GitHub citado
- Cita: ParadoxAI Lab (Aditya Kumar, Anupam Singh), *Atlas-Earth-10M: a pre-registered test of one compact model of the Earth elements*, 2026.
