# senanurcetin/ot-sentinel-zscore-detector

## Resumen

OT-Sentinel z-score detector es un artefacto publicado en Hugging Face por la autora senanurcetin que no contiene pesos neuronales entrenados. Se trata del conjunto de constantes (`scorer-params.json`) y la model card del detector estadístico que alimenta OT-Sentinel, un panel explicable de detección de anomalías para telemetría de tecnología operativa (OT) en entornos industriales. El detector decide si una lectura es anómala y qué sensores contribuyen a esa decisión; un LLM se limita a explicar el veredicto, con un mecanismo de respaldo basado en reglas cuando el LLM no está disponible.

El núcleo del sistema es una puntuación z compuesta de forma cerrada contra una línea base ajustada previamente. No hay inferencia neuronal ni ficheros de pesos: el repositorio aloja únicamente la model card y el JSON de parámetros que carga el panel. La línea base se ajustó sobre 5.000 muestras normales simuladas, no sobre datos reales de planta, y los umbrales, pesos y constantes de decaimiento son decisiones de diseño que no se calibraron con ataques etiquetados.

La relevancia del artefacto es doble. Por un lado, documenta con transparencia poco habitual un experimento de detección de anomalías evaluado sobre el benchmark público BATADAL de ataques a redes de distribución de agua. Por otro, su propia model card advierte de que el método evaluado (z-score máximo sobre 43 señales) no coincide con el scorer en producción (3 señales simuladas, suma ponderada), y que ningún detector del estudio se acerca a un punto de operación desplegable. Es material de investigación y demostración, no una función de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector estadístico de forma cerrada: puntuación z compuesta ponderada con transformación exponencial a escala de riesgo 0-100 |
| Parametros totales | No aplica (sin pesos aprendidos; solo constantes en `scorer-params.json`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesa lecturas individuales de sensores, sin ventana temporal) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la salida del detector es numérica y una etiqueta de estado; la capa LLM que explica el veredicto no forma parte de este repositorio) |
| Licencia | MIT |
| Formato de pesos | JSON (`scorer-params.json`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El detector calcula una puntuación z compuesta como suma ponderada de los valores absolutos de las z-scores por sensor: `composite_z = sum_i weight_i * |x_i - mean_i| / std_i`. Esa suma se transforma en un `risk_score` de 0 a 100 mediante `100 * (1 - exp(-risk_score_decay * composite_z))`, con `risk_score_decay` fijado en 0,25, y se clasifica como CRITICAL si el riesgo alcanza o supera 50. La línea base define tres sensores: temperatura (media 49,9337, desviación 3,3312, peso 0,4), presión (media 1009,9982, desviación 3,3758, peso 0,3) y vibración (media 0,0549, desviación 0,015, peso 0,3), todos con umbral de aviso z=2,0 y crítico z=3,0.

No hay entrenamiento en el sentido habitual. La línea base se ajustó sobre 5.000 muestras normales simuladas, no sobre datos de planta, y los umbrales, pesos y constantes de decaimiento son elecciones de diseño no ajustadas con ataques etiquetados. La evaluación publicada aplica un método distinto al del scorer en producción: un z-score máximo por muestra sobre las 43 señales horarias de BATADAL, con el protocolo fijado antes de la primera ejecución (protocolo v3). El benchmark contiene 14 ataques repartidos en dos ficheros; el fichero de test principal cubre los ataques 8 a 14 entre enero y marzo de 2017, con un PR-AUC de adivinación aleatoria en torno a 0,195.

## Capacidades

- Detección de anomalías puntuales en lecturas individuales de telemetría industrial mediante z-score compuesto ponderado.
- Atribución por sensor: `per_sensor_contributions` indica qué señales impulsan la puntuación, lo que permite explicar el veredicto.
- Clasificación binaria de estado (SECURE o CRITICAL) con umbral configurable.
- Puntuación de riesgo continua de 0 a 100, útil para priorizar alertas.
- Integración con una capa LLM que redacta la explicación del veredicto, con respaldo basado en reglas cuando el LLM no está disponible (fuera de este repositorio).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un scorer estadístico, no un modelo generativo.

## Casos de uso

- Monitorización de demostración en un panel OT: el detector puntúa lecturas de temperatura, presión y vibración y el panel muestra el riesgo y los sensores responsables, útil para ilustrar visualizaciones explicables de anomalías en charlas y prototipos.
- Docencia e investigación en ciberseguridad industrial: sirve como línea base estadística reproducible contra la que comparar detectores más complejos (EWMA, CUSUM, Isolation Forest, gradient boosting) bajo un presupuesto de falsas alarmas fijo.
- Pruebas de concepto de pipelines de telemetría: al ser un JSON con constantes y una función de puntuación de pocas líneas, se integra en prototipos de ingesta y alerta sin dependencias de GPU ni de frameworks de inferencia.
- Evaluación comparativa sobre BATADAL: el método asociado (z-score máximo por muestra) puede reproducirse sobre el benchmark público para contrastar resultados con otros detectores publicados.
- Generación de alertas explicadas en entornos de laboratorio: combinado con la capa LLM del proyecto original, permite ensayar flujos en los que un modelo de lenguaje justifica una alerta numérica previamente calculada.
- Validación de umbrales y pesos en simulaciones: los parámetros son editables y el efecto de distintos umbrales críticos o decaimientos puede estudiarse sin reentrenar nada.

## Benchmarks y rendimiento

Evaluación del método sobre el fichero de test principal de BATADAL (ataques 8-14, enero a marzo de 2017), con presupuesto de falsas alarmas idéntico entre detectores y PR-AUC de referencia aleatoria en torno a 0,195:

| Detector | Precision | Horas de ataque detectadas | PR-AUC | Intervalo 95 % del PR-AUC |
|---|---:|---:|---:|---|
| Límites estáticos | 34,1 % | 39,1 % | 0,387 | 0,246 a 0,528 |
| Max absolute z-score | 54,9 % | 26,0 % | 0,427 | 0,264 a 0,573 |
| EWMA de z-scores | 29,6 % | 47,9 % | 0,391 | 0,217 a 0,563 |
| Residuo móvil de 24 h | 43,5 % | 25,6 % | 0,316 | 0,190 a 0,481 |
| Isolation Forest | 32,1 % | 12,8 % | 0,248 | 0,155 a 0,350 |
| Gradient boosting (referencia supervisada) | 39,1 % | 16,7 % | 0,322 | 0,190 a 0,451 |

Según la regla de decisión fijada de antemano, ninguna variante temporal (EWMA, CUSUM, residuo móvil) superó al z-score en el fichero de test. Durante un ataque, las tres señales más fuertes del z-score incluyen una atacada aproximadamente tres veces más a menudo que el azar, salvo en ataques que reproducen lecturas normales. La model card advierte de que el scorer en producción no es lo que se midió en BATADAL y de que ningún detector se acerca a un punto de operación desplegable.

## Requisitos de hardware

- VRAM: no requiere GPU; el cálculo es una suma ponderada y una exponencial sobre tres valores.
- CPU: cualquier procesador moderno ejecuta la puntuación en microsegundos; no hay modelo neuronal que cargar.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos dispositivos embebidos y entornos sin acelerador.
- Despliegue: la función de puntuación se implementa en Python puro (el ejemplo de la model card usa `json` y `math`); puede portarse a cualquier lenguaje o integrarse en un servicio HTTP ligero. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados de forma explícita; por la forma cerrada del cálculo, la latencia por lectura es despreciable frente a cualquier modelo neuronal.

## Comparativa con modelos similares

| Criterio | OT-Sentinel z-score detector | Isolation Forest (referencia BATADAL) | Gradient boosting (referencia BATADAL) |
|---|---|---|---|
| Tipo | Detector estadístico de forma cerrada | Ensemble de árboles no supervisado | Modelo supervisado de árboles |
| Parámetros | Constantes en JSON, sin pesos | Modelo entrenado, tamaño no disponible | Modelo entrenado, tamaño no disponible |
| Contexto temporal | Ninguno (lectura individual) | Ventana según configuración | Ventana según configuración |
| PR-AUC en test BATADAL | 0,427 | 0,248 | 0,322 |
| Precision en test BATADAL | 54,9 % | 32,1 % | 39,1 % |
| Licencia | MIT | No disponible en la información | No disponible en la información |
| Disponibilidad | Hugging Face y GitHub del proyecto | Solo resultados publicados en el estudio | Solo resultados publicados en el estudio |

La comparación se limita a los detectores incluidos en la propia evaluación del autor; no se dispone de datos de otros modelos de la misma categoría fuera de ese estudio.

## Limitaciones y advertencias

- El scorer en producción no es el que se evaluó: BATADAL mide un z-score máximo sobre 43 señales, mientras que el panel usa 3 señales simuladas, una suma ponderada y umbrales nunca ajustados a BATADAL.
- Detección modesta: el mejor detector marca una minoría de las horas de ataque y acierta aproximadamente la mitad de las veces que alarma; ninguno se acerca a un punto de operación desplegable.
- Muestra pequeña: siete ataques por fichero, con intervalos de confianza amplios y solapados entre detectores.
- Deriva de datos: la referencia sin ataques es de 2014 y los ficheros de evaluación de 2016-2017, por lo que parte de cada cifra de falsa alarma se debe a ese desplazamiento.
- Sin contexto temporal ni gestión de datos ausentes: derivas lentas, cambios pequeños coordinados dentro de rangos normales y lecturas congeladas o ausentes pueden pasar sin detección.
- Sin atribución de causa: un fallo, un sensor defectuoso y datos manipulados pueden parecer idénticos.
- Línea base ajustada sobre datos simulados, no de planta; los umbrales y pesos son decisiones de diseño sin calibrar con ataques etiquetados.
- Restricción de uso explícita: solo investigación y demostración; no es una función de seguridad y no debe conectarse a un PLC, DCS o red de control en vivo.
- Licencia MIT para código y parámetros; los datos de BATADAL son CC BY 4.0 y no se redistribuyen en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/senanurcetin/ot-sentinel-zscore-detector
- Repositorio GitHub del proyecto: https://github.com/senanurcetin/ot-sentinel
- Protocolo de evaluación v3: https://github.com/senanurcetin/ot-sentinel/blob/46fd30784b51a558217592e3c5b1dff226b83054/docs/protocol-v3.md
- Caso de estudio completo: https://github.com/senanurcetin/ot-sentinel/blob/46fd30784b51a558217592e3c5b1dff226b83054/docs/case-study.md
- Benchmark BATADAL: https://www.batadal.net/data.html
- Licencia de los datos BATADAL: https://github.com/scy-phy/www.batadal.net/blob/master/LICENSE.md
