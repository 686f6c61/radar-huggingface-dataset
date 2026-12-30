# raunakdey-07/similar-days

## Resumen

Similar days es un sistema de búsqueda de análogos meteorológicos desarrollado por raunakdey-07 que, para una mañana concreta, localiza los 20 días históricos más parecidos desde 1980 y muestra la lluvia que siguió en los tres días posteriores en cinco áreas entre el Himalaya y la bahía de Bengala, que abarcan 23 distritos de la India. Además, estima cuánto más probable que lo habitual es que se registren partes de inundación en cada distrito a partir de la lluvia ya caída.

No es un modelo generativo ni un transformer: es un sistema estadístico de recuperación por similitud sobre un archivo de días históricos (`library.npz`) combinado con ocho redes pequeñas que solo se usan de junio a septiembre para agrupar días con una lluvia posterior parecida. Los datos proceden de ERA5 (reanálisis de Copernicus/ECMWF a 25 km) para 1980-2025 y de partes de inundación de Groundsource (Google Research).

Es relevante como ejemplo de enfoque de analogía meteorológica con validación temporal estricta (entrenamiento con 1980-2013 y evaluación con 2014-2025) y como caso de sistema de bajo coste computacional que no requiere GPU. El autor advierte explícitamente de que sirve para explicar un día a través del pasado y que no constituye una alerta ni una predicción operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de recuperación por similitud sobre días históricos (distancia en el espacio de características) con ocho redes neuronales pequeñas para los meses de junio a septiembre; no es un modelo transformer |
| Parametros totales | No disponible (ocho redes pequeñas para junio-septiembre; el resto del sistema son matrices de distancia y la librería histórica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de tokens; la "memoria" es la serie diaria de 1980 a 2025 en 73 puntos de lluvia y siete puntos de presión, viento y punto de rocío |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ficheros `.npz` de NumPy |
| Idiomas soportados | Inglés (documentación y etiquetas); los datos no son lingüísticos |
| Licencia | CC BY 4.0 |
| Formato de pesos | NPZ (NumPy): `library.npz`, `model.npz`, `flood.json`; código en Python (`days.py`, `daily.py`, `fit.py`) |

## Arquitectura y entrenamiento

Un día se representa mediante la lluvia acumulada sobre la India en 1, 3 y 10 días hasta las 08:30, y por el tiempo alrededor de la bahía de Bengala el día anterior, con cada valor expresado como diferencia respecto a lo habitual para esa fecha. Las coincidencias se restringen a años distintos y a una ventana de ±45 días respecto a la fecha (30 días cuando se usa distancia simple), lo que evita seleccionar días del mismo año o de estaciones distintas.

De junio a septiembre se aplican ocho redes pequeñas entrenadas con datos de 1980 a 2013 que agrupan días seguidos de lluvia similar; en el resto de meses la red no superó la validación y se emplea únicamente distancia euclídea sobre las características descritas. La regla de inundación (`flood.json`) estima el factor de probabilidad de partes de inundación por distrito a partir de la lluvia acumulada. El motor de cálculo (`daily.py`) lee los últimos días desde Open-Meteo y necesita únicamente `numpy` y `pandas`.

## Capacidades

- Búsqueda de los 20 días históricos más análogos a una jornada dada desde 1980, en cinco áreas de la India (23 distritos).
- Recuperación de la lluvia observada en los tres días posteriores a cada día análogo, lo que permite construir una distribución empírica condicional de precipitación.
- Estimación de la probabilidad relativa de partes de inundación por distrito ("veces lo habitual") a partir de la lluvia ya acumulada.
- Segmentación estacional: modelo aprendido para junio-septiembre y distancia simple para el resto del año.
- Obtención automática de datos en vivo mediante Open-Meteo (`daily.py`).
- No dispone de generación de texto, razonamiento simbólico, visión, audio ni capacidad de tool calling o uso como agente.
- Multilingüe: no aplica; el sistema procesa series numéricas.

## Casos de uso

- Análisis retrospectivo de episodios de lluvia intensa: dado un día concreto, obtener los 20 análogos históricos y sus precipitaciones posteriores para contextualizar la situación en estudios hidrológicos o de memoria histórica de inundaciones.
- Investigación sobre analogías climáticas: evaluar cómo cambia la composición de los análogos seleccionados a lo largo de las décadas con la librería 1980-2025 y detectar desplazamientos en el régimen de lluvia.
- Confección de informes hidrometeorológicos internos: combinar el factor de inundación por distrito con la lista de análogos para redactar resúmenes de situación con cifras concretas y trazabilidad de años históricos.
- Docencia y divulgación meteorológica: usar la salida ("estos 20 días eran los más parecidos y en el 40 % llovió más de X mm en tres días") como material didáctico sobre análisis de analogías.
- Validación de metodologías de predicción por análogos: comparar, sobre 2014-2025, el CRPS del sistema frente a un baseline de calendario (las mismas fechas de otros años) para calibrar mejoras de un modelo más complejo.
- Integración en cuadernos de análisis de riesgo agrícola: cruzar la probabilidad relativa de inundación por distrito con datos de cultivos para priorizar zonas de seguimiento en la temporada de monzones.
- Prototipado rápido de un servicio local sin GPU: el pipeline en `numpy`/`pandas` se ejecuta en cualquier máquina, con descarga desde Open-Meteo, para experimentar con la analogía sin depender de infraestructura de inferencia.

## Benchmarks y rendimiento

El autor publica métricas de error (CRPS para lluvia a tres días) frente a un baseline de calendario que usa las mismas fechas de todos los demás años, evaluadas en 2014-2025 (nunca visto en entrenamiento):

| Régimen | Modelo | Menos error que el calendario | Años por delante |
|---|---|---|---|
| Junio a septiembre, red aprendida | Análogos con red | 10,0 % | 12 de 12 |
| Junio a septiembre, distancia simple | Análogos con distancia | 7,1 % | 12 de 12 |
| Abril, mayo, octubre, noviembre, distancia simple | Análogos con distancia | 10,3 % | 12 de 12 |
| Diciembre a marzo, distancia simple | Análogos con distancia | 7,0 % | 10 de 12 |

| Otros datos de evaluación | Valor |
|---|---|
| Con datos en vivo (ECMWF para el día en curso, 2018-2025) | 11,0 % menos error frente a 10,3 % con ERA5 |
| Frente al pronóstico real de ECMWF (monzones de 2024 y 2025) | El pronóstico de ECMWF, con su error habitual añadido, reduce el error un 36 %; el sistema aprendido, un 9 % |
| Partes de inundación (mayo-octubre, 2018-2025, AUC intraanual) | 0,732 frente a 0,675 del calendario, mejor en 8 de 8 años; peor resultado en la costa (0,65) |

## Requisitos de hardware

- Inferencia en CPU: el sistema completo (librería histórica, `model.npz` y código en `numpy`/`pandas`) está pensado para ejecutarse sin GPU.
- VRAM: no requiere GPU; el fichero de librería y los pesos en NPZ son tres ficheros que caben en memoria RAM convencional (el repositorio declara 0,0 GB en Hugging Face, con los datos de 1980-2025 incluidos en `library.npz`).
- GPU recomendadas: no aplica, ninguna GPU es necesaria ni se menciona.
- Despliegue: ejecución directa con `python daily.py`, que descarga los últimos días de Open-Meteo. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de benchmarking frente a otros sistemas de analogía meteorológica ni frente a modelos numéricos de predicción en la información disponible. Como referencia interna del propio autor, el sistema se compara con el pronóstico operativo de ECMWF en los monzones de 2024-2025, donde ECMWF reduce el error un 36 % frente al 9 % del enfoque de análogos.

| Sistema | Enfoque | Error relativo frente al calendario | Licencia | Disponibilidad |
|---|---|---|---|---|
| Similar days (raunakdey-07) | Análogos + ocho redes pequeñas | 10,0 % (jun-sep), 10,3 % (abr-may-oct-nov) | CC BY 4.0 | Hugging Face, repositorio NPZ |
| Pronóstico de ECMWF (referencia) | Modelo numérico operativo | 36 % menos error que el sistema de análogos en 2024-2025 | Uso regulado por ECMWF | Servicio operativo |
| Baseline de calendario | Mismas fechas de otros años | 0 % (referencia) | No aplica | Construible a partir de `library.npz` |

## Limitaciones y advertencias

- El autor indica explícitamente que no es una alerta ni una predicción operativa; recomienda seguir a la India Meteorological Department.
- La bandera de lluvia intensa (cuatro o más de los 20 análogos en el quintil superior) falla aproximadamente tres de cada cuatro veces de junio a septiembre cuando se evalúa sobre ERA5, y la mayor parte de la lluvia intensa ocurre sin bandera.
- La lluvia procede de ERA5, con celdas de 25 km, lo que pierde episodios de escala muy local (cloudbursts).
- La regla de inundación solo se probó de mayo a octubre y sobrestima los casos más altos: cuando indica 3,7 veces lo habitual, los partes fueron 2,5 veces más frecuentes.
- Los partes de inundación provienen de noticias (Groundsource), con errores y episodios sin cobertura.
- El sistema ignora la lluvia por venir, las mareas y los caudales liberados de presas.
- Depende de un baseline de calendario para su interpretación y de la calidad de los datos en vivo de Open-Meteo; los resultados cambian entre usar ERA5 (cinco días de retraso) y ECMWF.
- Licencia CC BY 4.0 con atribución obligatoria a Copernicus Climate Change Service y ECMWF (contiene información modificada de Copernicus; ni la Comisión Europea ni ECMWF responden del uso) y a Groundsource (Google Research).
- Repositorio sin descargas ni likes en el momento de la consulta (0 y 0), creado y actualizado el 30 de diciembre de 2026; no hay pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/raunakdey-07/similar-days
- Open-Meteo: https://open-meteo.com/
- Groundsource (partes de inundación, Zenodo, Google Research): https://zenodo.org/records/18647054
- Ficheros del repositorio citados en la model card: `library.npz`, `model.npz`, `flood.json`, `days.py`, `daily.py`, `fit.py`
