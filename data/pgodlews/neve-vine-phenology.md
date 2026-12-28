# pgodlews/neve-vine-phenology

## Resumen

Névé Vine Phenology es una red neuronal física-guiada (physics-guided) y diferenciable de tamano ultrarreducido, desarrollada por el usuario pgodlews dentro de la familia de modelos "Névé". Su proposito es predecir las cuatro fases fenologicas de la vid (primera hoja/budburst, plena floracion, ablandamiento de la baya o veraison y vendimia) a partir de una serie diaria de temperaturas minimas y maximas, junto con latitud, longitud, altitud y cultivar. Sustituye las formulas clasicas de suma de grados-dia, que fallan en inviernos y primaveras calidos, por curvas de frio ("chill") y forzamiento ("forcing") suaves y aprendibles.

El modelo mas pequeno tiene 2.240 parametros (8,8 KB por miembro) y se distribuye como pesos safetensors en un repositorio de 0,0 GB. Se entrena con observaciones del servicio meteorologico aleman DWD (1991-2010, 3.086 secuencias) en ERA5. Su relevancia ahora es que demuestra que una red fisicamente guiada de 2.240 parametros puede superar a un HistGradientBoosting en error de prediccion de la vendimia, y que su salida (una curva de probabilidad monotona diaria) puede acoplarse a modelos de heladas para estimar el riesgo de helada tras el brote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal physics-guided y diferenciable (familia Névé), sin detalle de capas en la model card |
| Parametros totales | 2.240 (checkpoint `diff_pheno_weather_only`); 5.061 (checkpoint `site_history_attn`); tamano de archivo por 5 semillas ~44 KB y ~100 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencia de entrada fija de 457 dias diarios (1 de agosto del ano anterior a 31 de octubre) |
| Tipos de cuantizacion | No disponible (pesos en float32, tamano de 8,8 KB por miembro) |
| Idiomas soportados | No disponible (modelo numerico; cultivar codificado en el input) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal physics-guided y diferenciable que modela de forma suave y aprendible las funciones de frio (chill) y forzamiento (forcing) de la vid, en lugar de fijar fechas de calendario. La entrada son 457 dias de pares (Tmin, Tmax) mas latitud, longitud, altitud y un identificador de cultivar (0 = Muller-Thurgau, 1 = Riesling). La salida es una curva de probabilidad estrictamente monotona por cada una de las cuatro fases, disenada para poder encadenarse con el modelo de heladas `pgodlews/neve-frost-dual-height`.

Se ofrecen dos checkpoints: `diff_pheno_weather_only` (2.240 parametros, solo meteorologia) y `site_history_attn` (5.061 parametros, con atencion sobre 0 a 5 anos de informes previos del mismo vinedo para adaptarse a su microclima). El entrenamiento se realizo con 3.086 secuencias del DWD aleman del periodo 1991-2010, usando el dataset `pgodlews/neve-era5`. La evaluacion se hizo fuera de muestra en anos futuros (2011-2023, n=1.103; y 2024-2025, n=71) y en celdas ERA5 no vistas espacialmente. No se documentan en la model card detalles de RLHF/DPO ni datos de composicion del dataset, dado que el objetivo es una tarea de regresion fenologica y no de generacion de texto.

## Capacidades

- Prediccion diaria y monotona de probabilidad para cuatro etapas fenologicas: primera hoja, plena floracion, ablandamiento (veraison) y vendimia, con conversion a dias esperados desde el 1 de marzo.
- Incorporacion de variables geoespaciales (latitud, longitud, altitud) y de cultivar.
- Ajuste opcional al microclima local mediante 0 a 5 informes historicos de la misma parcela (`site_history_attn`).
- Salida acoplable a modelos de heladas para calcular exposicion al riesgo de helada tras el brote.
- No es un modelo de lenguaje: no hace generacion de texto, razonamiento generalista, codigo ni tool calling.
- Solo cubre dos cultivares alemanes (Muller-Thurgau y Riesling).

## Casos de uso

- Planificacion de operaciones de vendimia: a partir de la curva de dias esperados hasta vendimia por probabilidad acumulada, un productor programa la recoleccion y la mano de obra con mayor antelacion y con intervalos de confianza derivados de la curva monotona.
- Gestion del riesgo de heladas en post-brotes: multiplicando la distribucion diaria de "primera hoja" del modelo por las probabilidades nocturnas de helada de `pgodlews/neve-frost-dual-height`, se reduce a la mitad las falsas alarmas a 2 m (de 41 a 20) y mejora el Brier de 0,0839 a 0,0783.
- Asesoramiento agronomico a cooperativas: integrando la prediccion en un panel de campo para recomendar tratamientos defensivos, poda y muestreos, evitando calendarios fijos que fallan en primaveras calidas.
- Adaptacion a microclimas de parcela: con 1 a 5 anos de notas historicas del mismo vinedo, `site_history_attn` reduce el error de vendimia en 2024-2025 de 11,66 dias (referencia Parker) a 5,42 dias, permitiendo un asesoramiento local de precision.
- Investigacion climatica y fenologica: evaluando el impacto de anos anomalos sobre la fenologia de variedades especificas, con un modelo de 2.240 parametros que se puede ejecutar en bucle sobre rejillas ERA5 sin coste computacional apreciable.
- Escenarios climaticos futuros en viticultura: dado que la entrada es una serie diaria de temperaturas, se puede alimentar con escenarios proyectados para estimar desplazamientos de la fenologia y del calendario de vendimia.
- Control de calidad en bodega y logistica: anticipando cambios en la fecha de vendimia para ajustar capacidades de recepcion de uva y transporte con antelacion de semanas.

## Benchmarks y rendimiento

Resultados fuera de muestra extraidos de la model card:

| Periodo (n) | Modelo | Primera hoja MAE (d) | Plena floracion MAE (d) | Ablandamiento MAE (d) | Vendimia MAE (d) | Sesgo vendimia (d) |
|---|---|---:|---:|---:|---:|---:|
| 2011-2023 (1.103) | Mediana de calendario (F33) | 9,05 | 8,96 | 14,18 | 11,39 | +8,00 |
| | Calor dia-60 Parker (F33) | 6,19 | 6,50 | 13,41 | 10,93 | +1,29 |
| | Baseline fallido: reset naive tras ablandamiento | - | - | - | 16,05 | -2,02 |
| | HistGradientBoosting | 7,34 | 8,02 | 14,94 | 10,92 | +6,89 |
| | M3_DiffPheno (solo meteorologia, 2,2k params) | 6,18 | 6,24 | 12,94 | 8,77 | +5,37 |
| | M3_MidSeason (shrinkage residual aprendido) | 6,18 | 6,00 | 13,06 | 8,00 | +4,25 |
| | M3_SiteHistory (0..5 informes previos, 5k params) | 5,44 | 5,35 | 8,07 | 6,63 | +1,87 |
| 2024-2025 primaveras calidas (71) | Calor dia-60 Parker (F33) | 5,58 | 7,93 | 13,69 | 11,66 | -8,11 |
| | M3_DiffPheno (solo meteorologia) | 5,85 | 7,53 | 12,76 | 8,67 | +4,74 |
| | M3_SiteHistory (0..5 informes previos) | 5,21 | 6,13 | 8,16 | 5,42 | -1,18 |

Acoplamiento extremo a extremo con el modelo de heladas (419 informes alemanes, 2013-2025): las falsas alarmas de helada post-brotes a 2 m se reducen de 41 a 20, con Brier de 0,0839 a 0,0783 y 120 aciertos frente a 126; a 5 cm supera a la linea base F100 (0,1305 frente a 0,1384) sin observaciones locales.

## Requisitos de hardware

- Inferencia en CPU: el checkpoint `diff_pheno_weather_only` (2.240 parametros, ~8,8 KB por miembro) y el `site_history_attn` (5.061 parametros) se ejecutan en CPU sin GPU, con consumo de memoria negligible.
- VRAM estimada: practicamente nula; el cuello de botella sera el tamano del lote si se procesan rejillas extensas, no el modelo.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier dispositivo de consumo, incluidos moviles y Raspberry Pi.
- Opciones de despliegue: PyTorch con el codigo MIT "standalone" que acompana al repositorio (`modeling_phenology.PhenologyEnsemble`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la model card; previsiblemente del orden de milisegundos por secuencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/contexto | Vendimia MAE 2011-2023 (d) | Vendimia MAE 2024-2025 (d) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Névé Vine Phenology (weather-only) | 2.240 | 457 dias + geolocalizacion + cultivar | 8,77 | 8,67 | MIT | Hugging Face |
| Névé Vine Phenology (site_history_attn) | 5.061 | 457 dias + 0..5 informes previos | 6,63 | 5,42 | MIT | Hugging Face |
| Calor dia-60 Parker (formula clasica) | 0 | Grados-dia desde 1 marzo | 10,93 | 11,66 | - | Libro de referencia |
| Mediana de calendario (F33) | 0 | Fechas fijas | 11,39 | No reportado | - | Referencia historica |
| HistGradientBoosting | No disponible | Series diarias | 10,92 | No reportado | No disponible | Baseline interno |

No se identifican otros modelos publicos comparables de fenologia de la vid en la informacion disponible.

## Limitaciones y advertencias

- Solo dos cultivares alemanes (Muller-Thurgau, Riesling); otras variedades o climas mediterraneos/hemisferio sur requieren fine-tuning o adaptacion con historial local.
- La vendimia depende en parte de decisiones humanas (estilo de vino, acidez, presion de enfermedades, disponibilidad de mano de obra), no solo de temperatura; por eso el error con solo meteorologia queda en ~8,7 dias.
- El baseline de reinicio de grados-dia tras el ablandamiento produce un error catastrofico de 16,05 dias; no se recomienda esa aproximacion.
- La salida del modelo es una probabilidad monotona; su fiabilidad fuera de la ventana 1991-2025 o fuera de celdas ERA5 es incierta y no se documenta.
- Sesgos no disponibles explicitamente en la model card, aunque el sesgo de vendimia permanece (+4,74 d en primaveras calidas incluso con site_history_attn, -1,18 d con historial).
- Licencia MIT: uso comercial permitido, siempre que se mantenga la atribucion y el aviso de licencia.
- Antes de usar en produccion con variedades o regiones distintas se recomienda recalibrar con observaciones locales.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-vine-phenology
- Modelo de heladas acoplado: https://huggingface.co/pgodlews/neve-frost-dual-height
- Dataset de entrenamiento: https://huggingface.co/datasets/pgodlews/neve-era5
- Resultados y ficheros de evaluacion citados en la model card: `results/m3_phenology_summary.csv` y `results/m3_coupled_f98_f100.csv` (dentro del repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
