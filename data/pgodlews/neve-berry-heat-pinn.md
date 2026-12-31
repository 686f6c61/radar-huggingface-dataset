# pgodlews/neve-berry-heat-pinn

## Resumen

Névé Berry Heat & Sunburn-Exposure Residual PINN es una red neuronal residual guiada por física (physics-informed neural network, PINN) desarrollada por el usuario pgodlews para estimar la temperatura de racimos de uva y su exposición térmica en viñedos. El modelo añade un residuo neuronal sobre un anclaje de balance térmico radiativo-convectivo (`T_berry_eq = T_air + c_rad · solar / (1 + c_wind · wind)`) y predice tanto la temperatura media del racimo como su dispersión entre racimos individuales, emitiendo probabilidades calibradas `P(berry > 35°C)` y `P(berry > 40°C)` cada 10 minutos.

Con solo 3.323 parámetros por miembro (aproximadamente 13 KB), el modelo aborda un problema agronómico concreto: la temperatura dentro de un racimo soleado puede superar en 5-10°C la previsión meteorológica regional, lo que dificulta anticipar daños por golpe de calor. Se distribuyen dos checkpoints (uno basado en ERA5 y otro en termómetro de aire de zona frutal) entrenados con datos de Cehegín (Murcia, España) de 2020-2021, con validación cruzada entre años que reduce el error diario máximo de 4,61°C a 1,10°C frente a ERA5 en bruto.

Es relevante ahora porque demuestra que modelos de muy bajo coste computacional, con anclaje físico explícito y validación temporal estricta, pueden sustituir o complementar sensores en viñedo para sistemas de alerta temprana de estrés térmico, un caso de uso creciente en viticultura mediterránea bajo escenarios de olas de calor más frecuentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP residual guiado por física (PINN) sobre anclaje radiativo-convectivo; ensemble de miembros |
| Parámetros totales | 3.323 (`era5_berry_pinn`) / 3.371 (`local_air_berry_pinn`) por miembro |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento; ~13 KB por miembro) |
| Idiomas soportados | no disponible (modelo numérico tabular, sin capacidades lingüísticas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (carga vía `BerryHeatEnsemble.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal feed-forward residual (MLP) que opera sobre 10 características tabulares: temperatura de rejilla (`grid_c`), cambio de temperatura (`grid_change`), radiación solar (`solar_wm2`), punto de rocío (`dew_c`), viento (`wind_ms`), cuatro codificaciones cíclicas del reloj diurno (`sin`, `cos`, `sin2`, `cos2`) y día de temporada (`season_day`). Sobre esa entrada, el modelo calcula un anclaje físico de equilibrio térmico radiativo-convectivo y aprende un residuo neuronal que corrige el sesgo del anclaje y modela la dispersión entre racimos. La salida incluye media (`mu_berry_c`), desviación (`sigma_berry_c`) y probabilidades calibradas de superar umbrales de 35°C y 40°C.

El entrenamiento se realizó con el dataset `pgodlews/neve-era5`, sobre 362.532 lecturas emparejadas cada 10 minutos de viñedos Monastrell de regadío en Cehegín (Murcia, España) durante 2020-2021, en parcelas control sin calefacción. La validación es estricta en ambas direcciones entre años (2020 → 2021 y 2021 → 2020). Los checkpoints publicados agrupan ambas temporadas (53.280 filas) para maximizar cobertura de despliegue, por lo que no deben reevaluarse sobre Cehegín 2020-2021 como muestra fuera de entrenamiento. No se especifica en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación (no aplicables a un modelo tabular).

## Capacidades

- Regresión tabular de temperatura de racimo de uva a resolución de 10 minutos.
- Predicción de la dispersión entre racimos individuales (media y desviación calibrada).
- Estimación de probabilidades calibradas de superar umbrales térmicos: `P(berry > 35°C)` y `P(berry > 40°C)`.
- Cálculo de horas diarias esperadas por encima de umbrales mediante suma de probabilidades.
- Dos modos de entrada: sin sensor en planta (a partir de variables ERA5) o con termómetro de aire de zona frutal.
- Integración de un anclaje físico radiativo-convectivo que impone estructura monótona en la componente principal (aunque el residuo MLP puede invertir derivadas locales).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo numérico puro.

## Casos de uso

- **Alertas tempranas de golpe de calor en viñedo**: el modelo emite `P(berry > 40°C)` cada 10 minutos a partir de variables ERA5, lo que permite activar protocolos de sombreo, riego o vendimia anticipada sin necesidad de sensores en planta.
- **Traducción de lecturas de termómetro de zona frutal a exposición real del racimo**: con el checkpoint `local_air_berry_pinn`, una lectura de aire bajo dosel se convierte en exposición térmica de racimos soleados y sombreados, algo que un termómetro de aire no captura directamente.
- **Planificación de vendimia y calidad enológica**: la suma de probabilidades por encima de umbrales da horas diarias esperadas de estrés térmico, un indicador útil para decidir fechas de recolección y estimar impacto en acidez y aromas.
- **Evaluación de riesgo climático histórico y futuro**: al funcionar sobre series ERA5, el modelo puede aplicarse a reanálisis de décadas pasadas o proyecciones climáticas para cuantificar cambios en exposición térmica de racimos en una parcela o comarca.
- **Investigación agronómica comparativa**: permite comparar orientación de filas, manejo de canopy o aclareo de hojas evaluando cómo cambia la distribución de temperaturas de racimo bajo distintos escenarios, siempre con recalibración local.
- **Sustitución parcial de sensores en plantaciones comerciales**: en parcelas sin presupuesto para redes de termopares, el checkpoint ERA5 ofrece una estimación con error diario máximo de ~1,1°C, suficiente para sistemas de decisión de riego y sombreo.
- **Validación de modelos meteorológicos de alta resolución**: el modelo sirve como referencia física para comprobar si las predicciones de mesoescala subestiman la temperatura real de los racimos en días de radiación intensa.

## Benchmarks y rendimiento

Resultados verificados en validación cruzada entre años (parcelas control sin calefacción, 2020 ↔ 2021) según la model card:

| Año test (n días-raíz) | Modelo | MAE temp. 10 min (°C) | MAE máx. diario (°C) | MAE horas >35°C | MAE horas >40°C | Brier >35°C | Brier >40°C |
|---|---|---:|---:|---:|---:|---:|---:|
| 2021 (186) | ERA5_raw | 2,688 | 4,605 | 2,075 | 0,575 | 0,08876 | 0,02530 |
| 2021 (186) | F40_ERA5_ridge (ref.) | 1,45 | 1,45 | 0,94 | 0,38 | 0,0408 | 0,0173 |
| 2021 (186) | M6_ERA5_BerryPINN | 1,284 | 1,099 | 0,755 | 0,347 | 0,03918 | 0,01617 |
| 2021 (186) | LocalAir_raw | 0,583 | 1,141 | 0,827 | 0,286 | 0,04174 | 0,01478 |
| 2021 (186) | F40_local_fit (ref.) | 0,65 | no disponible | 0,504 | 0,251 | 0,03602 | 0,01593 |
| 2021 (186) | M6_LocalAir_BerryPINN | 0,543 | 0,802 | 0,538 | 0,255 | 0,03035 | 0,01326 |
| 2020 (184) | ERA5_raw | 2,776 | 5,162 | 2,234 | 0,445 | 0,09401 | 0,01854 |
| 2020 (184) | F40_ERA5_ridge (ref.) | no disponible | no disponible | 0,80 | 0,29 | 0,0462 | 0,0147 |
| 2020 (184) | M6_ERA5_BerryPINN | 1,250 | 1,625 | 0,765 | 0,323 | 0,04630 | 0,01544 |
| 2020 (184) | LocalAir_raw | 0,853 | 1,731 | 1,008 | 0,396 | 0,05947 | 0,01882 |
| 2020 (184) | F40_local_fit (ref.) | no disponible | no disponible | 0,932 | 0,382 | 0,06157 | 0,01995 |
| 2020 (184) | M6_LocalAir_BerryPINN | 0,628 | 1,053 | 0,683 | 0,248 | 0,04048 | 0,01452 |

Resumen: el checkpoint ERA5 reduce el MAE de máximo diario de 4,61°C a 1,10°C en 2021 y de 5,16°C a 1,63°C en 2020 frente a ERA5 en bruto. El checkpoint local-air mejora la referencia ridge `F40_local_fit` en Brier y MAE de temperatura en la mayoría de métricas, aunque la ridge mantiene ventaja en horas >40°C de 2020 y horas >35°C con aire local en 2021.

## Requisitos de hardware

- **VRAM estimada**: inferior a 1 MB por miembro (3.323 parámetros en safetensors, ~13 KB); el modelo cabe holgadamente en CPU.
- **GPU recomendadas**: no requiere GPU. Cualquier CPU moderna ejecuta la inferencia en microsegundos por lote; opcionalmente puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin aprovechamiento real.
- **Cabe en consumer GPU**: sí, en cualquier GPU y también en Raspberry Pi o microcontroladores con Python.
- **Opciones de despliegue**: carga directa con PyTorch vía `BerryHeatEnsemble.from_pretrained` desde el Hub de Hugging Face; no aplican vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; por el tamaño (3.323 parámetros) se espera latencia submilisegundo por muestra en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Névé Berry Heat PINN (ERA5) | 3.323 | no aplica | PINN residual sobre anclaje radiativo-convectivo | cc-by-4.0 | Hugging Face |
| Névé Berry Heat PINN (local air) | 3.371 | no aplica | PINN residual con termómetro de zona frutal | cc-by-4.0 | Hugging Face |
| F40_ERA5_ridge (referencia del autor) | no disponible | no aplica | Regresión ridge sobre variables ERA5 | no disponible | Referencia interna del estudio |
| F40_local_fit (referencia del autor) | no disponible | no aplica | Regresión ridge sobre aire local | no disponible | Referencia interna del estudio |

No se han identificado en la información disponible otros modelos públicos comparables de estimación de temperatura de racimo basados en PINN; las alternativas más cercanas son las regresiones ridge del propio autor, que el PINN supera en la mayoría de métricas de temperatura y Brier, con excepciones puntuales ya señaladas.

## Limitaciones y advertencias

- **Anclaje físico blando, no restricción monótona dura**: aunque el término radiativo-convectivo crece estrictamente con la radiación solar y decrece con el viento, el residuo MLP también recibe esas variables y puede invertir la derivada local. Añadir +2 m/s de viento en sol intenso predice racimos ligeramente más calientes en ~52% de las franjas para `local_air_berry_pinn` (cambio medio −0,06°C) y ~31% para `era5_berry_pinn` (cambio medio −0,22°C). No debe usarse para simulaciones contrafactuales de intervención de viento.
- **Prototipo de un solo sitio y una sola variedad**: entrenado exclusivamente con Monastrell de regadío en Cehegín (Murcia) durante 2020-2021. La arquitectura del dosel, la orientación de filas, el aclareo de hojas, el albedo de la piel de la uva y el clima afectan fuertemente al calentamiento de racimos; no asumir que los coeficientes transfieren a climas fríos o sistemas de conducción distintos sin recalibración local.
- **Exposición térmica ≠ daño por golpe de calor**: el modelo predice umbrales de temperatura de racimo (>35°C, >40°C), no daño observado por asoleado ni pasificación.
- **Sesgo de validación**: los checkpoints publicados agrupan 2020 y 2021, por lo que las métricas de la tabla corresponden a validación cruzada entre años y no a evaluación fuera de muestra de los pesos publicados.
- **Sin capacidades lingüísticas ni multimodales**: no es un LLM; no admite prompts en texto, tool calling ni razonamiento multi-paso.
- **Licencia cc-by-4.0**: permite uso comercial con atribución; el código de modelado (`modeling_berry_heat.py`) se indica como MIT en la model card.
- **Riesgo de alucinación**: no aplica en sentido lingüístico, pero el residuo MLP puede extrapolar de forma no física fuera del rango de entrenamiento (temperaturas, radiación o viento fuera de los valores observados en Cehegín 2020-2021).

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-berry-heat-pinn
- Dataset asociado: https://huggingface.co/datasets/pgodlews/neve-era5
- Código de modelado (MIT): `modeling_berry_heat.py` en el repositorio del modelo
- Resumen visual de resultados: `assets/m6_berry_heat_summary.svg` en el repositorio
- Resultados en CSV: `results/m6_berry_heat_summary.csv` y `berry40_probabilities.csv` en el repositorio
