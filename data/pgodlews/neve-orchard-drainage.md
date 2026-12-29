# pgodlews/neve-orchard-drainage

## Resumen

Névé Agro · Orchard drainage and frost es un modelo de regresión física guiada (PhysicsGuidedFrostNet) desarrollado por Piotr Godlewski (usuario pgodlews) dentro de la colección Névé Agro. Su propósito es estimar la temperatura mínima nocturna a 2 metros y el riesgo de helada en huertos, combinando datos meteorológicos de reanálisis (ERA5) con coordenadas geográficas, características del terreno y, opcionalmente, mediciones locales de una estación meteorológica. Resuelve el problema de cómo la topografía local modula las estimaciones de temperatura basadas únicamente en modelos meteorológicos de rejilla, relevantes para agricultura de precisión y ciencia climática.

El modelo se distribuye como dos ensembles de 5 miembros cada uno: uno que utiliza únicamente el terreno junto con observaciones de rejilla vespertinas (physics_gated_drainage_en_at_ch_grid21) y otro que añade observaciones locales de una estación (physics_gated_drainage_en_at_ch_local21). Está orientado a inferencia en CPU con Python 3.11+ y se entrenó con observaciones de estaciones en Inglaterra, Austria y Suiza durante el período 2020-2022, incorporando fuentes de LiDAR de alta resolución (Environment Agency, geoland.at, swissALTI3D).

Su relevancia radica en la combinación de una compuerta aprendida (rad_gate) que aplica un ajuste topográfico específico al pronóstico meteorológico base, permitiendo evaluar cómo la ingeniería de drenaje o la intervención del terreno puede influir en el riesgo de helada. La licencia CC BY 4.0 (para pesos y resultados agregados) y MIT (para código) facilita su uso en investigación medioambiental y desarrollo de herramientas agrícolas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysicsGuidedFrostNet (ensembles de 5 miembros con compuerta aprendida) |
| Parametros totales | 5 miembros por ensemble (el número de parámetros por miembro no está detallado; repositorio reportado con 0.0 GB) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (el modelo no procesa texto; entrada fija de rejilla 111×111 con celdas de 10 m) |
| Tipos de cuantizacion | No disponible (pesos Safetensors sin cuantización reportada) |
| Idiomas soportados | No disponibles (el modelo no es de lenguaje natural) |
| Licencia | CC BY 4.0 (pesos, escaladores y resultados agregados); MIT (código y documentación) |
| Formato de pesos | Safetensors (2 archivos) |

## Arquitectura y entrenamiento

PhysicsGuidedFrostNet es un ensemble de regresión física guiada de 5 miembros que combina, bajo una compuerta aprendida, variables meteorológicas de rejilla (ERA5 a las 21 UTC), coordenadas geográficas y características del terreno derivadas de modelos digitales de elevaciones. El modelo recibe un grid completo de 111×111 celdas de 10 m de elevación del terreno (bare-earth), con la estación centrada en la celda [55, 55], y produce una estimación de la temperatura mínima a 2 m (mu), una probabilidad de mañana subcero (prob), el ajuste topográfico aplicado (terrain_delta) y la fuerza de la compuerta (rad_gate). La variante local añade mediciones de temperatura del aire de la estación a las 15, 18 y 21 UTC.

El entrenamiento y la selección del modelo utilizaron observaciones de estaciones en Inglaterra, Austria y Suiza durante 2020-2022. Las fuentes de terreno incluyen LiDAR de la Environment Agency, geoland.at y swissALTI3D; los campos de rejilla provienen de ERA5. No se menciona explícitamente el uso de RLHF/DPO, pero al tratarse de un modelo de regresión numérica, estos métodos no son aplicables. La innovación técnica destacable es la compuerta aprendida (rad_gate) que modula el efecto del terreno sobre la estimación base del pronóstico meteorológico, permitiendo separar la contribución topográfica del efecto puramente meteorológico.

## Capacidades

- Estimación de temperatura mínima nocturna a 2 metros (mu) con ajuste topográfico integrado.
- Predicción de probabilidad de mañana con temperaturas subcero (prob).
- Cálculo de un término de ajuste topográfico (terrain_delta) y una medida de fuerza de la compuerta (rad_gate).
- Dos modos de inferencia: solo rejilla meteorológica vespertina o rejilla más mediciones locales a 15, 18 y 21 UTC.
- Inferencia offline en CPU sobre Python 3.11+ (no requiere GPU).
- Verificación de integridad de pesos mediante la función verify_weights.
- Exportación de resultados en formato tabular (DataFrame) para análisis posterior.
- No soporta tool calling, agentes, visión, audio ni capacidades de lenguaje natural.

## Casos de uso

- Evaluación retrospectiva de riesgo de helada en estudios climáticos: el modelo permite cuantificar cómo diferentes resoluciones de terreno (p. ej., 90 m frente a terrain fino) afectan las alertas de helada en estaciones english, austríacas y suizas, útil para calibrar umbrales de investigación.
- Análisis de intervenciones de drenaje en huertos: comparando las estimaciones de terrain_delta con distintas versiones de un modelo digital de elevaciones, se puede simular el impacto de cambios topográficos (drenajes, zanjas) en la temperatura mínima nocturna.
- Validación de redes de estaciones meteorológicas: el modo local permite cuantificar cuánto aporta una estación meteorológica en el huerto frente a una estimación solo con datos de rejilla ERA5, informando decisiones sobre dónde instalar sensores.
- Investigación en agricultura de precisión: integrar la salida mu y prob en pipelines de análisis de datos para generar mapas de riesgo de helada por parcela con resolución de 10 m, usando un grid DEM real como entrada.
- Desarrollo de herramientas reproducibles en Python: el repositorio expone solo terrain_frost y verify_weights; puede importarse en entornos offline de investigación o en notebooks de análisis climático, congelando la versión v0.2.0.
- Estudios de sensibilidad a la resolución del terreno en cuencas o zonas de montaña (Austria, Suiza, Inglaterra): comparar predicciones con DEM real frente a DEM remuestreado a 90 m para evaluar cuánto detalle se pierde en la modelización de heladas.
- Generación de benchmarks de referencia para comparar nuevos algoritmos de regresión física guiada en el dominio de agroclimatología.

## Benchmarks y rendimiento

Experimento independiente con terreno en Inglaterra, período 2023-25 (29 estaciones):

| Configuración | Mañanas por estación (conteo) | Eventos no detectados | Falsas alertas |
|---|---|---|---|
| Solo meteorología | 42 | 430 | — |
| Terreno 90 m | 45 | 275 | — |
| Terreno fino | 53 | 270 | — |

Otros datos del informe: con solo meteorología se detectaron 104 de 146 eventos con 430 falsas alertas; con terreno fino se detectaron 93 con 270 falsas alertas. El control a 90 m obtuvo el menor coste total (725) frente a 800 del terreno fino y 850 de solo meteorología, considerando diez falsas alertas por fallo. No se publican métricas estándar como MMLU, HumanEval o GSM8K por no ser un modelo de lenguaje.

## Requisitos de hardware

- Inferencia exclusivamente en CPU (tamaño de repositorio 0.0 GB, pesos Safetensors pequeños).
- No se especifican requisitos mínimos de memoria, pero un grid de 111×111 en float32 ocupa aproximadamente 50 KB por variable, por lo que la memoria requerida es mínima (unas pocas decenas de MB).
- No requiere GPU; puede ejecutarse en portátiles convencionales y entornos virtuales de investigación.
- Despliegue directo en Python 3.11+ con las dependencias de requirements.txt; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de regresión numérica).
- Latencia y throughput no reportados; la inferencia es offline, sin servicio de red.

## Comparativa con modelos similares

No se han localizado modelos comparables en la información disponible. Los modelos de regresión física guiada para agroclimatología con este formato de ensemble y control topográfico son escasos; los enfoques alternativos habituales (modelos meteorológicos de rejilla, regresiones basadas en LSTM o modelos de downscaling estadístico) no se han incluido en la documentación proporcionada.

## Limitaciones y advertencias

- Los experimentos son retrospectivos y orientados a investigación ambiental; no constituyen una herramienta operativa de alerta en tiempo real, ya que los datos de reanálisis (ERA5) pueden llegar tarde para decisiones en vivo.
- Los modelos no miden daño real en cultivos, temperatura del tejido vegetal, duración de la helada ni pérdida de cosecha, y no emiten recomendaciones operativas de protección.
- Las temperaturas dentro del huerto, el daño al fruto y el rendimiento no están validados.
- La extrapolación geográfica puede ser deficiente al depender de coordenadas; una subida o bajada de temperatura no permite establecer causalmente el efecto de una intervención del terreno.
- Los resultados son proxies de estaciones meteorológicas, no de condiciones reales a nivel de parcela.
- Licencia CC BY 4.0 para pesos y resultados agregados (requiere atribución), MIT para código; se deben conservar los créditos de los proveedores de datos y sus términos de uso (DATA_SOURCES.md).
- Los datos de observaciones y mapas originales no se distribuyen con el modelo.
- No disponible: cobertura geográfica fuera de Inglaterra, Austria y Suiza; idiomas y capacidades de lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-orchard-drainage
- Repositorio GitHub (v0.2.0): https://github.com/pgodlews/neve-agro/tree/v0.2.0
- Release y wheel completo: https://github.com/pgodlews/neve-agro/releases/tag/v0.2.0
- Colección Névé Agro: https://huggingface.co/collections/pgodlews/neve-agro-6b340e627aeb7c5d8bb126fa
- Créditos de datos: https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/DATA_SOURCES.md
- Documentación de entradas: https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/docs/INPUTS.md
- Hashes de pesos: https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/neve_agro/weights/sha256.json
- Métodos de evaluación: https://github.com/pgodlews/neve-agro/blob/v0.2.0/benchmarks/README.md
- Tablas agregadas (advertencias, temperatura, resolución, shuffled, coordenadas, donors): enlazadas dentro del repositorio Hugging Face en la carpeta benchmarks/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia MIT (código): https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/LICENSE
- NOTICE: https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/NOTICE
- CITATION.cff: https://huggingface.co/pgodlews/neve-orchard-drainage/blob/v0.2.0/CITATION.cff
