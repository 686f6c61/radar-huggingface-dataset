# pgodlews/neve-berry-heat-pinn

## Resumen

Névé Berry Heat es una red neuronal informada por la física (PINN) de autoría de pgodlews que estima la temperatura de los racimos de uva y su exposición térmica en episodios de ola de calor. El modelo envuelve una red residual en torno al balance radiativo-convectivo del racimo y aprende tanto la temperatura media como la dispersión entre racimos individuales, devolviendo probabilidades calibradas `P(berry > 35 °C)` y `P(berry > 40 °C)` con resolución de 10 minutos.

Se publica en dos variantes con pesos safetensors de 3.323 y 3.371 parámetros respectivamente (unos 13 KB por miembro): una alimentada con datos ERA5 y otra que incorpora un termómetro de aire en la zona de frutos. Fue evaluada en ambas direcciones de validación cruzada entre años (2020 → 2021 y 2021 → 2020) sobre 362.532 lecturas emparejadas de Cehegín (Murcia, España), reduciendo el error máximo diario de temperatura del racimo desde 4,61 °C con ERA5 bruto hasta 1,10 °C, y el error de horas diarias por encima de 35 °C de 2,08 a 0,76 horas/día.

Su relevancia es doble: demuestra que un modelo de apenas 3.323 parámetros puede superar a referencias ajustadas en una tarea agronómica concreta, y documenta la limitación de generalización al tratarse de un prototipo de un solo viñedo y una sola variedad (Monastrell regada en Cehegín), por lo que sus coeficientes físicos requieren calibración local antes de usarse en otros climas o sistemas de conducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal residual con restricción física (PINN); balance radiativo-convectivo más término residual; miembro único por checkpoint (sin datos de tamaño de ensamblado) |
| Parametros totales | 3.323 (`era5_berry_pinn`) / 3.371 (`local_air_berry_pinn`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de regresión puntual sobre vectores de 10 o 11 características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida numérica, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de la ecuación física `T_berry = T_air + c_rad · solar / (1 + c_wind · wind) + residual`: la temperatura del racimo se modela como temperatura del aire más un incremento radiativo amortiguado por el viento, y una red neuronal residual aprende las correcciones que la física simple no captura (incluida la dispersión entre racimos soleados y sombreados). La salida incluye una media (`mu_berry_c`), una desviación (`sigma_berry_c`) y probabilidades calibradas de superar 35 °C y 40 °C, lo que permite sumar probabilidades para obtener horas diarias esperadas de estrés térmico.

La variante ERA5 recibe 10 características (temperatura de rejilla, variación de temperatura, radiación solar en W/m², punto de rocío, viento y codificaciones armónicas de la hora del día y del día de temporada). La variante de aire local añade la lectura del termómetro de la zona de frutos (11 características). El entrenamiento se realizó sobre el conjunto de datos `pgodlews/neve-era5`, con las 362.532 lecturas de 10 minutos de 2020 y 2021 en Cehegín, y la evaluación se hizo en validación cruzada entre años en ambos sentidos únicamente sobre parcelas control sin calefacción (186 días-raíz en 2021 y 184 en 2020).

## Capacidades

- Estimación de temperatura de racimo cada 10 minutos a partir de variables meteorológicas o de un termómetro de zona de frutos.
- Cálculo de probabilidades calibradas `P(berry > 35 °C)` y `P(berry > 40 °C)` por intervalo de 10 minutos.
- Derivación de horas diarias esperadas por encima de umbrales térmicos mediante suma de probabilidades.
- Modelado de la dispersión entre racimos individuales (media y desviación) dentro de una misma cepa.
- Estimación del error de exposición diaria (MAE de horas por encima de umbral).
- Ejecución en CPU o GPU muy ligera por el reducido tamaño (3.323 parámetros, 13 KB).
- No dispone de generación de texto, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Aviso de ola de calor en viñedo: alimentando el checkpoint ERA5 con la previsión meteorológica de rejilla, el modelo estima cada 10 minutos la probabilidad de que los racimos superen 35 °C y 40 °C, permitiendo activar riego, sombreo o vendimia anticipada antes de que el episodio sea evidente en la temperatura del aire.
- Planificación de protección solar con sensores en planta: usando el checkpoint `local_air_berry_pinn` con un termómetro de zona de frutos, se traducen lecturas de aire bajo la cubierta a exposición térmica real de los racimos soleados y sombreados para decidir el momento de aplicar malla o caolín.
- Registro histórico de exposición térmica: reanálisis ERA5 de temporadas pasadas con el checkpoint ERA5 para reconstruir las horas anuales por encima de 35 °C y 40 °C en una parcela y comparar años, variedades o fechas de poda.
- Evaluación de riesgo de quemado de baya: integrando las probabilidades en un índice de exposición acumulada por día, el modelo aporta una señal continua de estrés térmico que puede correlacionarse posteriormente con daños observados en campo.
- Calibración de estaciones y sensores: al comparar la salida ERA5 con la salida con termómetro local en la misma parcela, se cuantifica la discrepancia entre el modelo de rejilla y la medición in situ y se decide si merece la pena instalar sensores en la zona de frutos.
- Investigación agronómica reproducible: el código y los pesos son independientes y con licencia MIT, por lo que pueden integrarse en cuadernos de análisis de microclima para reproducir el estudio 2020 ↔ 2021 o como referencia base frente a la que medir nuevos modelos.
- Integración en sistemas de soporte a la decisión de riego: las horas diarias estimadas por encima de 35 °C y 40 °C pueden alimentar umbrales de programación de riego, ya que la exposición térmica se relaciona con la demanda hídrica en episodios cálidos.

## Benchmarks y rendimiento

Resultados verificados en validación cruzada entre años sobre parcelas control sin calefacción (datos de la model card):

| Año de test (`n` días-raíz) | Modelo | MAE temperatura 10 min (°C) | MAE máx. diario (°C) | MAE horas >35 °C | MAE horas >40 °C | Brier >35 °C | Brier >40 °C |
|---|---|---:|---:|---:|---:|---:|---:|
| 2021 (186) | `ERA5_raw` | 2,688 | 4,605 | 2,075 | 0,575 | 0,08876 | 0,02530 |
| 2021 (186) | `F40_ERA5_ridge` (referencia ajustada) | 1,45 | 1,45 | 0,94 | 0,38 | 0,0408 | 0,0173 |
| 2021 (186) | `M6_ERA5_BerryPINN` | 1,284 | 1,099 | 0,755 | 0,347 | 0,03918 | 0,01617 |
| 2021 (186) | `LocalAir_raw` | 0,583 | 1,141 | 0,827 | 0,286 | 0,04174 | 0,01478 |
| 2021 (186) | `M6_LocalAir_BerryPINN` | 0,543 | 0,802 | 0,538 | 0,255 | 0,03035 | 0,01326 |
| 2020 (184) | `ERA5_raw` → `M6_ERA5_BerryPINN` | 2,78 → 1,250 | 5,16 → 1,625 | 2,23 → 0,765 | 0,45 → 0,323 | 0,094 → 0,04630 | 0,0185 → 0,01544 |
| 2020 (184) | `LocalAir_raw` → `M6_LocalAir_BerryPINN` | 0,85 → 0,628 | 1,73 → 1,053 | 1,01 → 0,683 | 0,40 → 0,248 | 0,059 → 0,04048 | 0,0188 → 0,01452 |

No se han publicado resultados de benchmarks estándar de PNL (MMLU, HumanEval, GSM8K ni similares) porque el modelo no es de lenguaje, sino de regresión numérica.

## Requisitos de hardware

- VRAM estimada: menos de 1 MB para pesos (13 KB por miembro) más el estado de numpy; inferencia completamente viable en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU, GPU integrada o GPU consumer (RTX 4090, RTX 3060, etc.) es sobredimensionada para este tamaño.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y en CPU de un solo núcleo.
- Opciones de despliegue: PyTorch o numpy en Python; no hay disponibilidad documentada para vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; con 3.323 parámetros, la inferencia puntual es del orden de microsegundos o milisegundos por lote en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos PINN de microclima de racimo en la información disponible. Los modelos comparables documentados en la misma suite son:

| Modelo | Dominio | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pgodlews/neve-berry-heat-pinn` (este) | Exposición térmica de racimo y probabilidades >35/40 °C | 3.323 / 3.371 | MIT | Hugging Face |
| `pgodlews/neve-heat-et0-drift` | Ola de calor, demanda hídrica ET₀ y detección de deriva de sensores | No disponible | No disponible | Hugging Face |
| `pgodlews/neve-vine-phenology` | Calendario fenológico de la vid (probabilidades diarias) | ~2.200 | No disponible | Hugging Face |
| `pgodlews/neve-frost-dual-height` | Riesgo de helada a 5 cm a partir de lectura a 2 m | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Prototipo de un solo sitio y una sola variedad: entrenado exclusivamente con Monastrell regada en Cehegín (Murcia) en 2020 y 2021. La arquitectura del dosel, la orientación de las filas, el desfilado de hojas, el albedo de la uva blanca frente a la tinta y el clima afectan de forma fuerte al calentamiento del racimo; no se deben asumir los mismos coeficientes en viñedos de clima fresco o con otra conducción sin calibración local.
- Exposición térmica no equivale a daño por quemado: el modelo predice umbrales de temperatura del racimo (>35 °C, >40 °C), no quemado observado en baya, arrugamiento ni pérdida de calidad enológica.
- Sesgo potencial hacia condiciones de riego y una gestión de dosel concreta del sitio de entrenamiento; no se documenta el rendimiento en otros tipos de suelo ni en parcelas sin riego.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de extrapolación física fuera del rango de entrada visto durante el entrenamiento (temperaturas, radiación y viento no cubiertos).
- Licencia MIT: uso comercial permitido; conlleva obligación de atribución y descargo de garantías.
- Tamaño de repositorio indicado como 0,0 GB; la documentación no describe los archivos auxiliares de resultados (`results/m6_berry_heat_summary.csv`, gráficos SVG) en la información disponible.
- El paquete de código `modeling_berry_heat` debe importarse desde el repositorio del modelo; no se documenta su empaquetado en PyPI.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-berry-heat-pinn
- Dataset: https://huggingface.co/datasets/pgodlews/neve-era5
- Suite completa (repositorios relacionados):
  - https://huggingface.co/pgodlews/neve-frost-dual-height
  - https://huggingface.co/pgodlews/neve-vine-phenology
  - https://huggingface.co/pgodlews/neve-microclimate-lidar
  - https://huggingface.co/pgodlews/neve-evening-frost
  - https://huggingface.co/pgodlews/neve-heat-et0-drift
  - https://huggingface.co/pgodlews/neve-vineyard-vision
