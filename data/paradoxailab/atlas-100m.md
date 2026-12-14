# paradoxailab/atlas-100m

## Resumen

Atlas-100M es un modelo compacto de predicción espacio-temporal desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) que unifica en un único conjunto de pesos la predicción meteorológica, la calidad del aire y el tráfico viario. Con 98.599.994 parámetros, emplea una arquitectura específica para datos de estaciones: un codificador por estación, atención entre estaciones con sesgo geométrico aprendido, dinámica latente por pasos temporales y un decodificador de cuantiles (10/50/90 %) que predice el cambio respecto a la última observación.

El modelo se construyó a partir de Atlas-5K 24.1M mediante un crecimiento exacto de parámetros y se entrenó durante 100.000 pasos con datos reales de estaciones: WEATHER-5K (5.672 estaciones), CPCB de PM2.5 en toda la India (263 estaciones) y seis redes viarias estadounidenses. El entrenamiento completo se ejecutó en una sola A100 en 317,6 minutos con semilla 700, y el pre-registro se publicó antes de la primera ejecución en GPU, lo que refuerza la trazabilidad metodológica.

Su relevancia radica en que compite directamente con modelos fundacionales de series temporales de mayor tamaño en predicción meteorológica (gana 100 de 100 comparaciones frente a diez modelos zero-shot) y en calidad del aire, aunque pierde claramente frente a especialistas entrenados en tráfico. La licencia Apache 2.0 y su tamaño contenido lo hacen desplegable en hardware modesto, si bien sus limitaciones en presión a nivel del mar y en estaciones no vistas deben tenerse en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador por estación (8 bloques residuales) → atención entre estaciones con sesgo geométrico aprendido → dinámica latente (7 bloques por paso) → decodificador de cuantiles (10/50/90 %) que predice el delta respecto a la última observación; anchura 784, 16 cabezas |
| Parametros totales | 98.599.994 (núcleo compartido 94.755.808 + adaptadores: meteorología 779.932, calidad del aire 2.983.932, tráfico 80.322) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es un transformer espacio-temporal adaptado a estaciones de observación. Cada estación se codifica con 8 bloques residuales; después se aplica atención entre estaciones con un sesgo geométrico aprendido que incorpora la distancia relativa; la dinámica latente se avanza paso a paso con 7 bloques por paso temporal; y un decodificador de cuantiles emite los percentiles 10, 50 y 90 de la variación respecto a la última observación. El ancho es de 784 con 16 cabezas de atención. Los adaptadores de dominio (meteorología, calidad del aire, tráfico) comparten el núcleo, de modo que el modelo multi-dominio almacena una sola copia del núcleo y vistas específicas por dominio.

El entrenamiento usó exclusivamente datos reales de estaciones: WEATHER-5K (5.672 estaciones), PM2.5 del CPCB de toda la India (263 estaciones) y seis redes viarias de EE. UU. Fueron 100.000 pasos en una A100 (317,6 minutos, semilla 700). El modelo se obtuvo por crecimiento exacto desde Atlas-5K 24.1M (verificación G0: mismas predicciones antes de entrenar). No se documenta RLHF ni DPO, al no ser un modelo lingüístico. La validación sigue un protocolo pre-registrado (PREREG.md) con tests pareados y corrección de Holm; un resultado se considera victoria solo si p < 0,01 y el intervalo de confianza al 95 % excluye el cero.

## Capacidades

- Predicción meteorológica multi-variable: temperatura, punto de rocío, dirección y velocidad del viento y presión a nivel del mar.
- Predicción de calidad del aire (PM2.5) sobre estaciones de la India.
- Predicción de tráfico a partir de redes viarias (siguiente hora en pasos de 5 minutos).
- Predicción espacio-temporal con contexto de vecinos: el mecanismo de atención entre estaciones incorpora la geometría de la red.
- Salida probabilística mediante cuantiles (10/50/90 %), útil para intervalos de incertidumbre.
- Integración híbrida con pronósticos globales (ECMWF IFS, AIFS, NOAA GFS) como entrada adicional en la vista meteorológica.
- Modelo multi-dominio con un único conjunto de pesos y vistas por dominio (meteorología 95,5M, calidad del aire, tráfico).
- No soporta tool calling, agentes, visión ni audio: es un modelo numérico de series temporales, no un LLM.

## Casos de uso

- Predicción meteorológica local a corto plazo: usar la vista meteorológica (`atlas100m_weather_view.pt`) para pronosticar temperatura, viento y punto de rocío en estaciones concretas, aprovechando la atención entre estaciones vecinas para capturar correlaciones espaciales.
- Corrección de sesgo de pronósticos globales: la variante híbrida (`hybrid/hybrid2_best.pt`) lee las salidas de ECMWF IFS, AIFS y GFS y reduce el error en temperatura (−19 % frente a IFS crudo), punto de rocío (−25 %) y viento (−30 %), lo que la hace útil en cadenas operativas que ya consumen modelos globales.
- Monitorización de calidad del aire urbana: la vista de calidad del aire predice PM2.5 en estaciones del CPCB; adecuada para paneles de alerta temprana en ciudades indias, con la cautela de que en estaciones nunca vistas solo supera a Time-MoE y TTM.
- Investigación en modelos fundacionales de series temporales: el pre-registro y el informe completo de victorias, empates y derrotas permiten replicar y auditar comparaciones metodológicamente rigurosas.
- Predicción de tráfico en redes viarias donde no exista un especialista entrenado: los follow-ups de tráfico (p. ej. `Atlas-100M-TXL2`) no pierden frente a modelos fundacionales (18 victorias, 12 empates), por lo que sirven como línea base razonable cuando no hay STID, Graph WaveNet o STAEformer disponibles.
- Evaluación comparativa de modelos zero-shot: dado que el modelo gana 100 de 100 comparaciones frente a diez modelos fundacionales en meteorología, puede usarse como referencia fuerte en benchmarks internos de forecasting espacio-temporal.
- Prototipado rápido en una sola GPU: con 98,6M de parámetros y pesos de 3,6 GB en el repositorio, es viable iterar en una A100 o en GPUs de gama alta de consumo, aunque no se documentan requisitos exactos de VRAM.

## Benchmarks y rendimiento

Meteorología, test completo de 2023 (5.672 estaciones, MAE):

| Variable | MAE Atlas-100M | Comparación con PhysicsFormer | Comparación con ECMWF-HRES |
|---|---|---|---|
| Temperatura | 1,396 | −9,9 % (mejor) | No disponible |
| Punto de rocío | 1,466 | −7,8 % (mejor) | No disponible |
| Dirección del viento | 53,23 | −7,2 % (mejor) | No disponible |
| Velocidad del viento | 1,172 | −3,1 % (mejor) | No disponible |
| Presión a nivel del mar | 1,474 | +3,1 % (peor) | Peor (0,86) |

Meteorología frente a diez modelos fundacionales zero-shot (709 estaciones, test 2023 y periodo en vivo 2024-25): 100 victorias de 100 comparaciones. Frente a TimesFM 3.0 en el test de 2023: temperatura −25,9 %, punto de rocío −25,6 %, dirección del viento −14,6 %, velocidad del viento −11,2 %, presión −25,1 %.

Calidad del aire (PM2.5, toda la India): victoria frente a Chronos-Bolt, Chronos-2, Sundial, TimesFM 2.5, Time-MoE, TiRex y TTM en estaciones entrenadas; empate con TimesFM 3.0, TimesFM 3.0 multivariante (+0,8 %, ligeramente peor) y Atlas-India v1.0. En estaciones nunca entrenadas solo gana a Time-MoE y TTM.

Tráfico (seis redes viarias, siguiente hora en pasos de 5 min): derrota clara en la v1.0, con 22 derrotas de 24 comparaciones frente a especialistas entrenados (STID, Graph WaveNet, STAEformer, PWM-Dyn v0.6r), entre un 4 % y un 27 % peor; frente a fundacionales zero-shot, 7 victorias, 11 empates y 12 derrotas. Los follow-ups mejoran: Atlas-100M-TXL2 (20,45M parámetros de tráfico, 118.974.606 en total) logra 18 victorias y 12 empates frente a fundacionales, y 4 victorias, 13 empates y 7 derrotas frente a especialistas y PWM-Dyn.

Meteorología en India (68 estaciones, 2023 y 2024-25): a la par de los fundacionales, con 19 victorias, 74 empates y 7 derrotas de 100.

Híbrido con pronósticos globales (178 estaciones, 2025, horizonte de 24 h): victoria frente a IFS crudo y corregido por sesgo en temperatura (−19 % / −11 %), punto de rocío (−25 % / −16 %), dirección del viento (−22 %) y velocidad del viento (−30 % / −17 %); victoria frente a GFS crudo y corregido en las cinco variables; victoria frente a AIFS crudo en temperatura y viento (resto empates); derrota frente a IFS corregido por sesgo en presión (+12 %). Total: 45 victorias, 9 empates y 1 derrota.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los pesos del repositorio ocupan 3,6 GB, pero el modelo multi-dominio almacena el núcleo una sola vez; la inferencia en FP32 requeriría aproximadamente 0,4 GB solo para los 98,6M de parámetros, más memoria para activaciones y datos de estaciones.
- GPU recomendadas: el entrenamiento se realizó en una A100. Para inferencia, una GPU con al menos 8-16 GB de VRAM debería ser suficiente, aunque no se documentan cifras exactas.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 y similares, dado el tamaño contenido, pero no se confirma en la información disponible.
- Opciones de despliegue: carga mediante PyTorch con las utilidades del repositorio (`m100.multi.MultiAtlas.load`, `atlas.grow.load_any`, `m100.traffic_plus.load_plus`, `m100.hybrid.HybridData`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-100M | 98,6M | No disponible | Gana 100/100 a fundacionales en meteorología; pierde frente a especialistas en tráfico | Apache 2.0 | Hugging Face + GitHub |
| TimesFM 3.0 | No disponible | No disponible | Atlas le gana en meteorología (−25,9 % en temperatura); empate en calidad del aire | No disponible | No disponible |
| Chronos-Bolt / Chronos-2 | No disponible | No disponible | Atlas gana en estaciones entrenadas de calidad del aire | No disponible | No disponible |
| STAEformer / PWM-Dyn | No disponible | No disponible | Superan a Atlas-100M v1.0 en tráfico (4-27 % mejor); TXL2 reduce la brecha | No disponible | No disponible |
| PhysicsFormer | No disponible | No disponible | Atlas gana en 4 de 5 variables meteorológicas; pierde en presión (+3,1 %) | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado por tarea frente a modelos zero-shot: los fundacionales comparados no se ajustaron finamente en estos conjuntos, y Atlas vio años anteriores de las mismas estaciones y a sus vecinas, lo que puede inflar la ventaja.
- Débil en presión a nivel del mar: pierde frente a PhysicsFormer (+3,1 %) y frente a ECMWF-HRES (0,86), y también frente a IFS corregido por sesgo en la variante híbrida (+12 %).
- Débil en estaciones nunca vistas: en calidad del aire solo supera a Time-MoE y TTM; en India está a la par, no por delante, de los fundacionales.
- Tráfico: la v1.0 pierde claramente frente a especialistas entrenados (22 derrotas de 24). El autor advierte explícitamente de no usar la vista de tráfico donde exista un modelo de tráfico entrenado.
- Una sola semilla de entrenamiento por modelo, lo que limita la estimación de varianza entre ejecuciones.
- No es un modelo global en rejilla y no se ha comparado con modelos world model de vídeo o robótica.
- Comparaciones pendientes: GraphCast y la comparación con estaciones indias aún no están completas; los veredictos pueden cambiar (desviaciones 7-9 del pre-registro).
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de estaciones y variables entrenadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los checksums (`SHA256SUMS`) y las dependencias del repositorio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradoxailab/atlas-100k (según la información proporcionada: https://huggingface.co/paradoxailab/atlas-100m)
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Marcador de resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/m100/STANDINGS.md
- Pre-registro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/m100/PREREG.md
- Informe completo: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/m100/RESULTS.md
- Modelo base Atlas-5K 24.1M: https://huggingface.co/PARADOXAIlabs/atlas-5k-25m
