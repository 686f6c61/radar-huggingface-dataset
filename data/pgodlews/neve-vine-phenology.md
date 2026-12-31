# pgodlews/neve-vine-phenology

## Resumen

Névé Vine Phenology es una red neuronal física-guiada (physics-guided) de tamaño ultrarreducido (2.240 parámetros por miembro en su checkpoint base, 5.061 en la variante con atención sobre historial) desarrollada por el usuario pgodlews. Resuelve un problema concreto de viticultura: predecir las cuatro etapas fenológicas de la vid (primera hoja/brotación, plena floración, ablandamiento del fruto y vendimia) a partir de una serie diaria de temperaturas mínima y máxima durante 457 días, junto con latitud, longitud, altitud y cultivar (Müller-Thurgau o Riesling).

Su relevancia radica en que sustituye las fórmulas clásicas de suma de grados-día por curvas diferenciables de frío invernal ("chill") y forzamiento primaveral ("forcing") que respetan la biología de la planta. Frente a la línea base de Parker day-60 heat, reduce el error absoluto medio (MAE) de vendimia de 11,66 días a 8,67 días en primaveras cálidas (2024-2025) sin observaciones locales, y hasta 5,42 días cuando se dispone de 1 a 5 años de registros previos del mismo viñedo.

El modelo está pensado para acoplarse a un modelo de heladas (pgodlews/neve-frost-dual-height) y estimar el riesgo de helada justo después de la brotación. Se distribuye en formato safetensors con licencia CC-BY-4.0 y pipeline tabular-regression.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal física-guiada (physics-guided neural network) con curvas diferenciables de chill y forcing; variante con atención sobre historial local (`site_history_attn`) |
| Parametros totales | 2.240 (checkpoint `diff_pheno_weather_only`); 5.061 (checkpoint `site_history_attn`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 457 días de temperatura diaria + metadatos de sitio y cultivar) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; tamaño de ~8,8 KB por miembro) |
| Idiomas soportados | No disponible (modelo numérico/tabular, sin procesamiento de lenguaje natural) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal física-guiada de muy pocos parámetros que modela explícitamente las curvas de acumulación de frío invernal (chill) y de forzamiento térmico primaveral (forcing) como funciones diferenciables y aprendibles, en lugar de usar umbrales de calendario fijos. La entrada consiste en 457 días de temperaturas mínima y máxima (desde el 1 de agosto del año anterior hasta el 31 de octubre), junto con latitud, longitud, altitud y cultivar. La salida es una curva de probabilidad diaria estrictamente monótona para cada una de las cuatro etapas fenológicas, lo que permite obtener una función de masa de probabilidad (PMF) diaria calibrada.

El entrenamiento se realizó sobre 3.086 secuencias del conjunto DWD (Deutscher Wetterdienst) del periodo 1991-2010, con el dataset asociado `pgodlews/neve-era5`. La variante `site_history_attn` añade un mecanismo de atención sobre un tensor `hist_feat` de forma (B, 5, 9) que codifica hasta 5 informes previos estrictamente anteriores del mismo viñedo (residuos de las cuatro etapas respecto a la predicción weather-only, observaciones normalizadas y log1p de la edad en años), con máscara `hist_mask` para el relleno. No se documentan datos de RLHF ni DPO; el ajuste es supervisado sobre observaciones fenológicas.

## Capacidades

- Predicción de cuatro etapas fenológicas de la vid: primera hoja (budburst), plena floración, ablandamiento del fruto (veraison) y vendimia.
- Salida de una curva de probabilidad diaria estrictamente monótona por etapa, apta para modelos de riesgo acoplados.
- Modelado de frío invernal y forzamiento térmico con curvas aprendibles que respetan la biología de la planta.
- Adaptación al microclima local mediante el checkpoint `site_history_attn` con 0 a 5 años de registros previos del viñedo.
- Manejo de dos cultivares: Müller-Thurgau y Riesling.
- Integración con modelos de heladas (neve-frost-dual-height) para estimar exposición a heladas tras la brotación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo numérico tabular, no de lenguaje).

## Casos de uso

- Planificación de vendimia en bodega: el modelo genera una PMF diaria de la fecha de vendimia a partir de las temperaturas de la temporada, permitiendo programar turnos de recolección y logística con antelación y cuantificar la incertidumbre en días.
- Gestión del riesgo de heladas tras la brotación: acoplando la PMF de primera hoja con el modelo de heladas neve-frost-dual-height se obtiene la probabilidad de helada inmediatamente después del budburst, útil para decidir activación de sistemas antihelada.
- Ajuste por microclima de parcela: con 1 a 5 años de registros previos del mismo viñedo, el checkpoint `site_history_attn` reduce el error de vendimia en primaveras cálidas de 11,66 a 5,42 días, lo que permite previsiones específicas por parcela.
- Evaluación de impacto climático: al sustituir umbrales de calendario fijos por curvas de chill y forcing, el modelo captura el adelanto fenológico en inviernos y primaveras cálidas, útil para estudios de adaptación varietal.
- Asistencia a decisiones de tratamientos fitosanitarios: las fechas previstas de floración y ablandamiento sirven para programar aplicaciones en ventanas fenológicas sensibles.
- Investigación agronómica reproducible: con 2.240 parámetros y ~8,8 KB por miembro, el modelo es desplegable en entornos con recursos mínimos y auditable, adecuado para experimentos comparativos sobre series climáticas.
- Sistemas de alerta temprana regional: combinando predicciones weather-only para muchas celdas de rejilla con datos ERA5 se pueden generar mapas de riesgo fenológico a escala regional sin observaciones locales.

## Benchmarks y rendimiento

Resultados verificados fuera de muestra (años no vistos 2011-2025 y celdas de rejilla no vistas), según la model card:

| Periodo (n) | Modelo | First Green MAE (d) | Full Bloom MAE (d) | Softening MAE (d) | Harvest MAE (d) | Harvest Bias (d) |
|---|---|---:|---:|---:|---:|---:|
| 2011-2023 (1.103) | Calendar median (F33) | 9,05 | 8,96 | 14,18 | 11,39 | +8,00 |
| 2011-2023 (1.103) | Parker day-60 heat (F33) | 6,19 | 6,50 | 13,41 | 10,93 | +1,29 |
| 2011-2023 (1.103) | Baseline fallida: reset desde softening | — | — | — | 16,05 | -2,02 |
| 2011-2023 (1.103) | HistGradientBoosting | 7,34 | 8,02 | 14,94 | 10,92 | +6,89 |
| 2011-2023 (1.103) | M3_DiffPheno (weather-only, 2,2k) | 6,18 | 6,24 | 12,94 | 8,77 | +5,37 |
| 2011-2023 (1.103) | M3_MidSeason (residual shrinkage) | 6,18 | 6,00 | 13,06 | 8,00 | +4,25 |
| 2011-2023 (1.103) | M3_SiteHistory_all (0..5 previos, 5k) | 5,44 | 5,35 | 8,07 | 6,63 | +1,87 |
| 2011-2023 (n=963, ≥5 previos) | M3_Rolling5_Avg | 5,36 | 4,97 | 7,57 | 6,39 | +0,79 |
| 2011-2023 (n=963, ≥5 previos) | M3_SiteHistory_Attn (5k + PMF) | 5,26 | 5,03 | 7,89 | 6,48 | +1,66 |
| 2024-2025 (71) | Parker day-60 heat (F33) | 5,58 | 7,93 | 13,69 | 11,66 | -8,11 |
| 2024-2025 (71) | M3_DiffPheno (weather-only) | 5,85 | 7,53 | 12,76 | 8,67 | +4,74 |
| 2024-2025 (71) | M3_SiteHistory_all (0..5 previos) | 5,21 | 6,13 | 8,16 | 5,42 | -1,18 |
| 2024-2025 (n=66, ≥5 previos) | M3_Rolling5_Avg | 5,45 | 5,43 | 7,17 | 5,53 | -1,34 |
| 2024-2025 (n=66, ≥5 previos) | M3_SiteHistory_Attn | 5,20 | 6,06 | 7,98 | 5,32 | -1,10 |

Acoplamiento con modelo de heladas (419 informes de vid alemanes, 2013-2025):

- PMF de primera hoja de M3 × neve-frost-dual-height a 5 cm sin observaciones locales: Brier 0,1305 frente a 0,1384 de F100 (294 aciertos / 67 falsos).
- PMF de M3 × M1B Prior a 2 m con calibración previa de heladas: Brier 0,1500 frente a 0,1547 (71 aciertos / 32 falsos).
- PMF de M3 × M1B Regional a 2 m sin observaciones locales: Brier 0,1981 frente a 0,1955 de F100 (84 aciertos / 85 falsos), ligeramente peor.
- Con fecha real de primera hoja observada × M1B Prior, las falsas alarmas a 2 m se reducen a la mitad (41 → 20; Brier 0,0839 → 0,0783).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB por miembro (2.240 parámetros, ~8,8 KB de pesos en safetensors; ~44 KB el archivo de 5 semillas). Cabe en cualquier dispositivo.
- GPU recomendadas: ninguna en particular; el modelo puede ejecutarse en CPU sin problema. Cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) es sobrada.
- Cabe en consumer GPU: sí, con enorme margen.
- Opciones de despliegue: PyTorch nativo (librería declarada), carga directa de safetensors. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput estimados: no disponibles de forma explícita; por el tamaño (2.240 parámetros) la inferencia es prácticamente instantánea incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento (Harvest MAE, 2024-2025) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Névé Vine Phenology (weather-only) | 2.240 | 457 días + metadatos | 8,67 d | CC-BY-4.0 | Hugging Face |
| Névé Vine Phenology (site_history_attn) | 5.061 | 457 días + metadatos + 0..5 años previos | 5,42 d (5,32 d con ≥5 previos) | CC-BY-4.0 | Hugging Face |
| Parker day-60 heat (F33) | Fórmula clásica | Serie térmica | 11,66 d | No aplica | Método publicado |
| Calendar median (F33) | Estadístico | Calendario | 11,39 d (2011-2023) | No aplica | Método publicado |
| HistGradientBoosting | No disponible | Serie térmica | 10,92 d (2011-2023) | No disponible | Referencia interna del benchmark |

## Limitaciones y advertencias

- Entrenado únicamente con datos DWD de Alemania (1991-2010); la transferencia a otras regiones vitícolas no está validada.
- Solo cubre dos cultivares (Müller-Thurgau y Riesling); no se documenta comportamiento en otras variedades.
- El sesgo de vendimia en el checkpoint weather-only es de +4,74 días en primaveras cálidas (2024-2025), lo que puede ser relevante si no se dispone de historial local.
- La variante `site_history_attn` depende de 0 a 5 años de registros previos del mismo viñedo; sin ellos, el rendimiento se degrada al del modelo weather-only.
- Los checkpoints distribuidos se entrenaron sobre las 3.086 secuencias DWD 1991-2010 (todas las celdas) para cobertura de despliegue, por lo que las métricas de config.json reflejan evaluación temporal, no de celdas no vistas.
- El acoplamiento con el modelo de heladas a 2 m sin observaciones locales está ligeramente por detrás de la línea base F100 (Brier 0,1981 frente a 0,1955).
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar obligaciones de atribución en producción.
- Es un modelo numérico tabular; no procesa lenguaje natural ni admite tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de extrapolación fuera del rango climático de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-vine-phenology
- Dataset asociado: https://huggingface.co/datasets/pgodlews/neve-era5
- Modelo de heladas acoplado: https://huggingface.co/pgodlews/neve-frost-dual-height
- Resultados del benchmark (referenciados en la model card): `results/m3_phenology_summary.csv`
- Resultados de acoplamiento (referenciados en la model card): `results/m3_coupled_f98_f100.csv`
- Gráfico comparativo (referenciado en la model card): `assets/m3_phenology_comparison.svg`
