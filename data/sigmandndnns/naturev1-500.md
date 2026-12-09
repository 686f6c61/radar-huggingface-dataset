# Sigmandndnns/NatureV1-500

## Resumen

NatureV1-500 es un modelo de predicción meteorológica probabilística de 89 millones de parámetros desarrollado por Sigmandndnns (Nathan), publicado bajo licencia Apache-2.0. Su objetivo es doble: pronosticar el estado global de la atmósfera hasta cinco días y, específicamente, predecir trayectoria, intensidad, intensificación rápida y llegada a tierra de ciclones tropicales. Se construye sobre iHELIX, un motor de atención que opera sobre la geometría física del planeta en lugar de una rejilla plana, y se entrena con un pipeline reanudable y autoverificable.

La entrada son seis fotogramas de la atmósfera correspondientes a las últimas 30 horas de reanálisis ERA5: 89 canales (11 campos de superficie y 6 variables en 13 niveles de presión) sobre una rejilla global de 1,5 grados. La salida incluye un rollout completo del estado atmosférico a 6, 12, 18, 24, 36, 48, 72, 96 y 120 horas, con incertidumbre asociada, además de cabezas específicas para ciclones tropicales.

El modelo es relevante como ejercicio de investigación abierta: todo el stack (motor, modelo, pipeline y verificación) es público y fue escrito por una sola persona. No obstante, el propio autor lo describe como un modelo de investigación, no operativo, y advierte explícitamente de que no debe usarse para decisiones reales. El repositorio ocupa 488,5 GB, lo que refleja la inclusión de datos y artefactos de entrenamiento además de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención geodésica (motor iHELIX), física informada |
| Parametros totales | 89.445.865 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 6 fotogramas de entrada (últimas 30 horas); horizonte de salida hasta 120 horas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (metadatos); el modelo no es lingüístico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

NatureV1 emplea un transformer con atención geodésica implementada en el motor iHELIX, que opera sobre la geometría esférica del planeta en lugar de una rejilla cartesiana plana. El modelo procesa 89 canales de entrada (11 campos de superficie y 6 variables en 13 niveles de presión) sobre una rejilla global de 1,5 grados, y genera un rollout completo de 86 canales prognósticos desde la superficie hasta 50 hPa, avanzando en pasos de 6 horas sobre su propia predicción con conservación de masa hasta 72 horas en forma de ensemble.

El entrenamiento se realizó en aproximadamente una semana de tiempo real sobre una única GPU en un cuaderno alojado (molab), incluyendo reinicios de sesión y reconfiguración; solo la etapa de rollout consumió 74 horas de GPU. Los datos provienen de ERA5 (a través de WeatherBench2) y HURDAT2 para ciclones. El pipeline incorpora etapas sucesivas: la versión 0.11 añadió imágenes infrarrojas de satélite centradas en la tormenta para las cabezas de huracanes y corrigió hallazgos de un ejercicio de red team (probabilidades calibradas, monitor de entrada y restricciones de estructura físicamente imposible). Las versiones 0.12, 0.13, 0.13.1 y 0.14 añaden mejoras de código, física de ciclones sin red neuronal, dirección mediante vientos de modelos dinámicos y mezcla con ensembles multi-modelo.

## Capacidades

- Predicción meteorológica global probabilística: rollout completo del estado atmosférico a 6, 12, 18, 24, 36, 48, 72, 96 y 120 horas, con media e intervalo del 90%.
- Predicción de trayectoria de ciclones tropicales como escenarios probabilísticos, no como una única trayectoria determinista.
- Predicción de intensidad, intensificación rápida y llegada a tierra para ciclones tropicales.
- Detección de génesis: el componente de física de ciclones (versión 0.13) identifica el 68% de las formaciones con una mediana de 24 horas de antelación.
- Física de ciclones sin red neuronal: 39 módulos de física de ciclones tropicales medidos sobre 4.447 pronósticos de 407 tormentas en todas las cuencas.
- Asimilación de datos y decodificador de 0,25 grados en la versión 0.13.
- Capacidad de combinación con otros modelos (destilación multi-profesor, mezcla con GFS, ECMWF IFS, AIFS, GraphCast-GFS, GEFS).
- Monitor de entrada y probabilidades calibradas desde la versión 0.11.
- No soporta tool calling, agentes ni capacidades lingüísticas: no es un modelo de lenguaje.

## Casos de uso

- Investigación en predicción meteorológica con arquitecturas geométricas: el modelo sirve como referencia reproducible para estudiar atención geodésica aplicada a rejillas esféricas, con todo el código y el pipeline publicados.
- Evaluación de física informada en ciclones: los 39 módulos de física de ciclones de la versión 0.13 permiten analizar el comportamiento de un consenso físico sobre 407 tormentas en cuencas y temporadas no vistas durante el ajuste.
- Generación de ensembles probabilísticos de trayectoria: dado el centro actual de una tormenta, el modelo produce escenarios de trayectoria con incertidumbre, útiles para estudios de riesgo y comparación de metodologías.
- Docencia y formación en meteorología computacional: el pipeline autoverificable y el cuaderno único facilitan reproducir el entrenamiento y la evaluación en un entorno académico.
- Comparación de métodos de corrección de sesgo: las versiones 0.13.1 y 0.14 documentan cómo la dirección con vientos de modelos dinámicos y la mezcla multi-modelo reducen errores de trayectoria (72 h: 512 a 184 km, y después a 142 km), lo que permite estudiar técnicas de blending.
- Análisis de impacto costero en el Caribe: el sandbox de enjambre de la versión 0.13 mapea impactos parish por parish a partir de fijaciones satelitales minuto a minuto, adecuado para investigación de impactos, no para alertas operativas.
- Estudio de calibración y red teaming en modelos científicos: los hallazgos documentados sobre modos de fallo y las correcciones introducidas en 0.11 ofrecen un caso práctico de auditoría de modelos físicos.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a versiones sucesivas y a componentes específicos. Se resumen a continuación los datos disponibles:

| Evaluación | Resultado | Contexto |
|---|---|---|
| Trayectoria de huracanes, temporada 2023 (El Niño fuerte, no vista) | Supera a la dirección puramente física y a la extrapolación lineal en todos los plazos | Varias veces menos preciso que el National Hurricane Center y los principales modelos globales |
| Física de ciclones v0.13 (4.447 pronósticos, 407 tormentas, temporadas 2018 y 2020-2022) | Supera a la extrapolación lineal en todos los plazos de 6 a 120 h (+12% a +38%, intervalos claros de cero); supera a CLIPER en todos los plazos | No supera a GraphCast, Pangu-Weather, HRES, Aurora, FGN (WeatherNext 2), FuXi ni GenCast más allá de 6 h |
| Combinación con otros modelos (v0.13) | Nunca peor que cualquiera de ellos por separado; mejor a 6-12 h | — |
| Detección de génesis (v0.13) | 68% de las formaciones detectadas, mediana de 24 h de antelación | — |
| Trayectoria con dirección dinámica v0.13.1 (held-out) | Reducción del error del 12% al 65%; a 72 h: 512 a 184 km; ligeramente por delante de HRES solo hasta 72 h | — |
| Mezcla multi-modelo v0.14 (held-out) | Reducción adicional del 11% a 24 h y del 19-23% a 48-120 h; a 72 h: 142 km | — |
| Huracán Melissa (v0.13.1) | La trayectoria curva hacia el norte hacia Jamaica; la intensidad sigue muy por debajo de la real | — |
| Cono de incertidumbre (v0.13) | No mejor que el cono fijo | — |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 89,4 millones de parámetros, los pesos en precisión completa ocuparían aproximadamente 0,36 GB, pero el repositorio de 488,5 GB incluye datos y artefactos adicionales.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU en un cuaderno alojado (molab), lo que sugiere que el modelo cabe en hardware de una sola GPU, pero no se especifica el modelo exacto.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: el paquete se instala con `pip install naturev1[all]` y el motor con `pip install ihelix`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NatureV1-500 | 89,4 M | 6 fotogramas de entrada; hasta 120 h de salida | Inferior a GraphCast, Pangu-Weather, HRES, Aurora, FGN, FuXi y GenCast más allá de 6 h en ciclones; mejor que extrapolación lineal y CLIPER | Apache-2.0 | Hugging Face y PyPI |
| GraphCast | No disponible en la información | No disponible | Supera a NatureV1 en ciclones más allá de 6 h | No disponible | No disponible |
| Pangu-Weather | No disponible en la información | No disponible | Supera a NatureV1 en ciclones más allá de 6 h | No disponible | No disponible |
| GenCast | No disponible en la información | No disponible | Supera a NatureV1 en ciclones más allá de 6 h | No disponible | No disponible |

Los datos de los modelos comparables no se detallan en la información proporcionada; solo se indica que NatureV1 no los supera en plazos superiores a 6 horas en la tarea de ciclones.

## Limitaciones y advertencias

- Modelo de investigación, no operativo: el autor advierte explícitamente de que no debe usarse para decisiones reales y remite al National Hurricane Center para pronósticos operativos.
- Precisión limitada: es varias veces menos preciso que el National Hurricane Center y los principales modelos globales en trayectoria de huracanes.
- Falla en intensificación rápida: el modelo no captura este fenómeno, como demuestra el caso del huracán Melissa, donde la intensidad quedó muy por debajo de la real.
- Cabezas de superficie sin habilidad: las salidas directas de temperatura a 2 m, presión a nivel del mar, viento a 10 m y precipitación no se actualizaron tras la etapa de rollout y no tienen habilidad en esta versión; debe usarse el rollout.
- Cabeza de tipo meteorológico nunca entrenada: existe pero no se muestra.
- Cono de incertidumbre no mejor que el fijo en la versión 0.13.
- Modos de fallo documentados: un ejercicio de red team identificó fallos que el autor recomienda conocer antes de usar cualquier salida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede generar estructuras físicamente imposibles antes de las correcciones de la versión 0.11.
- Limitaciones de idioma: el modelo no procesa lenguaje natural; los metadatos indican inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las advertencias del autor sobre su falta de precisión operativa desaconsejan cualquier uso en producción crítica.
- Versiones no entrenadas: las versiones 0.12 y posteriores describen código listo pero no entrenado; los pesos publicados corresponden a una etapa anterior según `training_record.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sigmandndnns/NatureV1-500
- Paquete naturev1 en PyPI: https://pypi.org/project/naturev1/
- Motor ihelix en PyPI: https://pypi.org/project/ihelix/
- National Hurricane Center: https://www.nhc.noaa.gov
- Dataset WeatherBench2/ERA5: https://huggingface.co/datasets/weatherbench2/era5
- Dataset HURDAT2: no disponible como enlace directo en la información proporcionada
