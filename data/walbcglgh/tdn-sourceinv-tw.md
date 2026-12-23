# walbcglgh/TDN-SourceInv-TW

## Resumen

TDN-SourceInv-TW es un modelo de inversión de fuentes sísmicas desarrollado por el usuario walbcglgh que estima parámetros de terremotos (epicentro, magnitud y rango de profundidad focal) a partir exclusivamente de los valores de aceleración pico del suelo (PGA) registrados en una red de estaciones. Es la inversión de un modelo de movimiento del suelo: en lugar de predecir PGA a partir de la fuente, lee un campo de PGA y reconstruye la fuente sísmica.

Técnicamente es un conjunto (ensemble) de 14 codificadores Transformer pequeños, de aproximadamente 0,5 millones de parámetros cada uno (unos 29 MB en total), con calibración post-hoc. No requiere formas de onda, tiempos de llegada ni distancias estación-fuente: toda la geometría se deriva internamente a partir del conjunto de estaciones. El modelo está especializado en sismicidad de Taiwán y se distribuye en formato safetensors con configuración JSON, ejecutándose en CPU en pocos segundos por evento.

Su relevancia radica en que ofrece estimaciones calibradas de incertidumbre (radios de error del epicentro, semianchos de magnitud y distribuciones de probabilidad sobre rangos de profundidad) con un coste computacional mínimo, lo que lo hace útil para sistemas de alerta temprana y monitorización sísmica en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 14 codificadores Transformer (procesamiento de conjuntos de tokens de estación) |
| Parametros totales | ~0,5 M por miembro; ~7 M en el ensemble de 14 miembros (~29 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada limitada a un máximo de 256 estaciones por evento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente float32) |
| Idiomas soportados | zh (chino tradicional de Taiwán), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + config.json |

## Arquitectura y entrenamiento

El modelo es un ensemble de 14 codificadores Transformer de pequeño tamaño (~0,5 M parámetros cada uno) que procesan un conjunto no ordenado de tokens de estación. Cada token combina coordenadas proyectadas de la estación en un plano tangente local centrado en 23,7°N / 121,0°E, tres vistas normalizadas de log10(PGA) y un embedding aprendido de 8 dimensiones para el código de estación (947 estaciones más un slot neutro para códigos desconocidos). Las entradas excluyen deliberadamente formas de onda, tiempos de llegada P/S, distancias estación-fuente, azimut, magnitud, profundidad y coordenadas del evento; toda la geometría y las características de decaimiento se derivan dentro de la red a partir del propio conjunto de estaciones.

Los eventos con más de 256 estaciones se submuestrean de forma determinista: las 128 estaciones más fuertes más 128 seleccionadas aleatoriamente con una semilla derivada del hash SHA-256 del conjunto de códigos de estación ordenados, y los tokens se ordenan canónicamente. Esto garantiza que la salida dependa solo del conjunto de estaciones, independientemente del orden de las filas o del redondeo de los valores de PGA. El modelo fue entrenado bajo este régimen y se degrada si se alimenta con todas las estaciones (MAE de magnitud 0,204 y error de epicentro de 7,0 km frente a 0,143 y 6,5 km con el límite aplicado). Incluye calibración post-hoc para las estimaciones de incertidumbre. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Inversión de fuente sísmica a partir de un conjunto de valores de PGA por estación, sin necesidad de formas de onda ni tiempos de llegada.
- Estimación del epicentro (latitud, longitud) con radios de error calibrados (radius50_km y radius90_km).
- Estimación de la magnitud M con semianchos calibrados (M_halfwidth50 y M_halfwidth90).
- Distribución de probabilidad sobre seis rangos de profundidad focal (0-10, 10-20, 20-30, 30-50, 50-80 y 80+ km), incluyendo el rango más probable, su confianza, los dos rangos principales y la profundidad esperada.
- Inferencia determinista mediante submuestreo de estaciones con hash, con validación de entradas y avisos sobre entradas sospechosas.
- Ejecución en CPU en pocos segundos por evento.
- Interfaz de línea de comandos para procesar archivos CSV de estaciones y scripts de verificación de métricas y pruebas.
- Capacidades multilingües limitadas a la documentación (chino tradicional y inglés); no es un modelo generativo de texto.

## Casos de uso

- Alerta temprana de terremotos en Taiwán: el modelo puede estimar epicentro, magnitud y profundidad a partir de los PGA de las estaciones en pocos segundos en CPU, lo que permite generar avisos rápidos sin depender de infraestructura de GPU ni de procesamiento de formas de onda.
- Monitorización sísmica en tiempo real con recursos limitados: al ejecutarse en CPU y ocupar unos 29 MB, puede desplegarse en servidores modestos o incluso en estaciones locales para estimar parámetros de eventos en continuo.
- Complemento a sistemas de localización tradicionales: cuando no se dispone de tiempos de llegada fiables o de formas de onda completas, el modelo ofrece una estimación independiente del epicentro y la magnitud con incertidumbre calibrada.
- Evaluación de riesgo y estudios de sismicidad: la distribución de probabilidad sobre rangos de profundidad focal permite analizar la profundidad de eventos históricos o de catálogos con datos incompletos de PGA.
- Validación cruzada de catálogos sísmicos: comparar las estimaciones del modelo con las localizaciones publicadas puede ayudar a detectar eventos mal localizados o con datos de estaciones anómalos.
- Investigación en inversión de fuentes: al ser la inversión de un modelo de movimiento del suelo, sirve como referencia para estudiar la información contenida en los campos de PGA y para desarrollar métodos de inversión más complejos.
- Educación y prototipado: su tamaño reducido y su licencia Apache 2.0 facilitan su uso en cursos de sismología computacional y en prototipos de sistemas de monitorización.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a 294 eventos retenidos (2012-2026, M 3,4-6,7):

| Metrica | Valor |
|---|---|
| Error mediano de epicentro | 6,5 km (6,46 km en v1.1) |
| MAE de magnitud | 0,143 |
| Acierto top-1 de rango de profundidad | 56,5 % (0,565) |
| Acierto top-2 de rango de profundidad | 87,1 % |
| Cobertura de intervalos creíbles de profundidad al 80 % | 91,8 % |

En la model card se menciona una comparación con baselines, un análisis de tamaño del ensemble, desgloses y una matriz de confusión de profundidad, pero no se proporcionan los valores numéricos de esos baselines en la información disponible. Tampoco se han publicado resultados de benchmarks estándar de IA (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo pesa ~29 MB en safetensors y se ejecuta en CPU en pocos segundos por evento.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se especifican requisitos de GPU.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: scripts Python propios (source_inversion.py) con la librería PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: pocos segundos por evento en CPU según la model card; no se proporcionan cifras más detalladas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de inversión de fuentes sísmicas a partir de PGA en la documentación proporcionada. La model card menciona baselines internos y análisis de ablación, pero no identifica modelos alternativos concretos con los que comparar parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa con modelos similares no está disponible.

## Limitaciones y advertencias

- Especialización geográfica: el modelo está entrenado y calibrado para sismicidad de Taiwán, con un plano tangente centrado en 23,7°N / 121,0°E y un vocabulario de 947 estaciones; su uso fuera de esa región no está validado.
- Límite de 256 estaciones: alimentar el modelo con más de 256 estaciones degrada el rendimiento (MAE de magnitud 0,204 y error de epicentro de 7,0 km frente a 0,143 y 6,5 km); el submuestreo determinista es parte del contrato de entrada.
- Dependencia del PGA: el modelo solo usa valores de PGA; no aprovecha formas de onda ni tiempos de llegada, por lo que su precisión está acotada por la información contenida en el campo de PGA.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero las estimaciones pueden ser erróneas en eventos con pocas estaciones, PGA anómalos o fuera del rango de magnitudes de entrenamiento (M 3,4-6,7).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: la model card advierte de que el modelo se degrada si se alimenta con todas las estaciones y de que la entrada debe respetar el contrato (coordenadas proyectadas, log10(PGA) normalizado, códigos de estación conocidos o el slot neutro); las entradas sospechosas generan avisos y las claramente erróneas provocan errores con código de salida 2 en la CLI.
- Idiomas: el modelo no es multilingüe en el sentido de procesamiento de lenguaje; los idiomas zh y en se refieren a la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/walbcglgh/TDN-SourceInv-TW
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
