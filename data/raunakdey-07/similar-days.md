# raunakdey-07/similar-days

## Resumen

Similar days es un conjunto de artefactos de analisis meteorologico publicado por raunakdey-07 que, dado un dia concreto, identifica los 20 dias historicos mas parecidos desde 1980 y muestra la lluvia que siguio a cada uno en los tres dias posteriores, en cinco areas de Bengala Occidental. Ademas, estima el incremento de probabilidad de partes de inundacion en los 23 distritos de la region a partir de la lluvia ya caida. No es un modelo de lenguaje ni una red neuronal generativa: es un sistema estadistico de analogos meteorologicos compuesto por ficheros de datos comprimidos (`library.npz`, `model.npz`, `flood.json`) y codigo Python (`days.py`, `daily.py`, `fit.py`).

El sistema se ejecuta una vez al dia para el observatorio Ground Truth, un atlas de riesgos de Bengala Occidental. Utiliza reanalisis ERA5 para construir una biblioteca diaria de 1980 a 2025 con lluvia en 73 puntos y presion, viento y punto de rocio en siete, y se apoya en datos en vivo de ECMWF/Open-Meteo porque ERA5 llega con cinco dias de retraso.

Su relevancia actual es metodologica: demuestra que una busqueda de analogos bien calibrada, con una red pequena para la estacion del monzon, reduce el error CRPS frente al calendario historico en 12 de 12 anos evaluados (2014-2025) en la estacion humeda, aunque sigue lejos de la prediccion operativa de ECMWF. Es util como referencia reproducible para investigacion en analogos climaticos y comunicacion de riesgo, no como sistema de alerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de busqueda de analogos meteorologicos con redes neuronales pequenas (8 redes) para junio-septiembre y distancia euclidea simple en el resto de estaciones |
| Parametros totales | No disponible (el README no reporta numero de parametros; las redes se describen como "eight small networks") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); ventana historica de busqueda: 1980-2025, restringida a otros anos dentro de 45 dias de la fecha (30 dias en distancia simple) |
| Tipos de cuantizacion | No aplica; los datos se almacenan en ficheros `.npz` comprimidos y `flood.json` |
| Idiomas soportados | en (la documentacion y el codigo estan en ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.npz` (NumPy comprimido) y `.json`; no hay pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada dia se representa mediante la lluvia sobre India acumulada en 1, 3 y 10 dias hasta las 08:30, junto con las condiciones atmosfericas alrededor de la bahia de Bengala del dia anterior. Cada variable se normaliza como anomalia respecto al valor tipico de esa fecha del calendario. En los meses de junio a septiembre, una red neuronal pequena proyecta los dias en un espacio donde quedan mas cerca aquellos que fueron seguidos por lluvia similar; el resto del ano se emplea distancia euclidea simple sobre las variables normalizadas, porque la red no supero su test fuera del monzon.

El entrenamiento cubre 1980-2013; la evaluacion se hace sobre 2014-2025, sin solapamiento. Los emparejamientos se restringen a anos distintos del consultado y a fechas dentro de una ventana de 45 dias (30 en el caso de distancia simple) para evitar analogos triviales del mismo ano. La regla de riesgo de inundacion (`flood.json`) se entrena con el dataset `flood-reports-23-districts`, derivado de Groundsource (Google Research), y solo se ha validado de mayo a octubre.

## Capacidades

- Busqueda de los 20 dias historicos mas analogos a un dia dado desde 1980, con la lluvia observada en los tres dias siguientes en cinco areas de Bengala Occidental.
- Estimacion del incremento de probabilidad de partes de inundacion en los 23 distritos de Bengala Occidental a partir de la lluvia acumulada.
- Ejecucion diaria automatizada (`python daily.py`) leyendo datos en vivo de Open-Meteo (ECMWF) y combinando con la biblioteca ERA5.
- Evaluacion estacional diferenciada: red neuronal en junio-septiembre y distancia euclidea en el resto del ano.
- Generacion de una bandera de lluvia intensa (4 o mas de los 20 analogos en el quintil superior), aunque el propio autor advierte de su baja fiabilidad.
- Explicabilidad por analogos: la salida se puede interpretar dia a dia en lugar de ser una prediccion opaca.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento agente.

## Casos de uso

- Analisis retrospectivo de episodios de lluvia: dado un dia de monzon, recuperar los 20 analogos historicos y su lluvia posterior para contextualizar un evento en curso frente a lo que ocurrio en anos anteriores.
- Investigacion en analogos climaticos: el codigo `fit.py` permite reproducir el entrenamiento y comparar la red de junio-septiembre con la distancia simple, util para validar metodologias de busqueda de analogos en otras regiones.
- Comunicacion de riesgo en el atlas Ground Truth: alimentar la capa de "dias similares" del observatorio de riesgos de Bengala Occidental con datos actualizados a diario via Open-Meteo.
- Estudios de inundabilidad distrital: usar la curva de puntuacion del distrito (AUC 0.732 en 2018-2025 de mayo a octubre) como senal complementaria en analisis historicos de partes de inundacion.
- Docencia y divulgacion: ilustrar por que el calendario no basta para describir la lluvia de un dia concreto y como una anomalia persistente de lluvia puede correlacionarse con dias pasados similares.
- Benchmarking metodologico: comparar frente a la prediccion operativa de ECMWF (36% menos error CRPS en monzones de 2024-2025 frente al 9% del analogo aprendido) para situar el techo practico de los analogos.
- Validacion de reglas de inundacion para proteccion civil: aunque no es una alerta operativa, el valor 3.7x de razon estimada frente a 2.5x observada sirve para calibrar umbrales en sistemas de comunicacion de riesgo.

## Benchmarks y rendimiento

Evaluacion sobre 2014-2025 (sin solapamiento con entrenamiento), con error CRPS para la lluvia a tres dias frente a las mismas fechas de todos los demas anos.

| Escenario | Menor error que el calendario | Anos por delante |
|---|---|---|
| Junio-septiembre, emparejamiento aprendido | 10.0% | 12 de 12 |
| Junio-septiembre, distancia simple | 7.1% | 12 de 12 |
| Abril, mayo, octubre, noviembre, distancia simple | 10.3% | 12 de 12 |
| Diciembre-marzo, distancia simple | 7.0% | 10 de 12 |

Otros resultados reportados:

| Prueba | Resultado |
|---|---|
| Con datos en vivo (ECMWF en lugar de ERA5), 2018-2025 | 11.0% menos error (frente al 10.3% con ERA5) |
| Frente a la prediccion de ECMWF para la misma ventana de tres dias, monzones 2024 y 2025 | ECMWF: 36% menos error; analogo aprendido: 9% menos error |
| Partes de inundacion (mayo-octubre, 2018-2025), AUC dentro de cada ano | 0.732 frente a 0.675 del calendario; mejor en 8 de 8 anos; peor en la costa, 0.65 |

## Requisitos de hardware

- No requiere GPU: las operaciones son busquedas sobre matrices NumPy y evaluacion de redes pequenas. Un portatil convencional es suficiente.
- Dependencias: `numpy` y `pandas` (segun el propio README).
- Almacenamiento: el repositorio ocupa 0.0 GB reportado (ficheros `.npz` comprimidos con la biblioteca diaria 1980-2025); el espacio efectivo en disco es pequeno, aunque inferior a 1 MB no es posible confirmarlo por el redondeo del dato.
- Despliegue: ejecucion directa con Python (`python daily.py`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el README no reporta tiempos de ejecucion.
- Conectividad: requiere acceso a Open-Meteo para leer los ultimos dias en el modo diario.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. El sistema se asemeja a otros enfoques de analogos climaticos o de analisis de inundaciones, pero no se ha facilitado ningun paper, repositorio o artefacto equivalente con el que comparar directamente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Similar days (este) | No disponible | Ventana historica 1980-2025 | CRPS 7-10.3% menor que el calendario, 9% vs ECMWF en monzon 2024-2025 | CC BY 4.0 | Hugging Face |
| Alternativas de analogos climaticos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es una prediccion meteorologica ni una alerta de inundacion; el propio autor remite a la India Meteorological Department como referencia oficial.
- La bandera de lluvia intensa de junio a septiembre (4 o mas analogos en el quintil superior) falla aproximadamente tres veces de cada cuatro cuando se evalua contra ERA5 y cuatro de cada cinco contra pluviometros; la mayoria de lluvias fuertes no llevan bandera.
- La lluvia proviene de ERA5, un modelo reanalitico de celdas de 25 km que pierde eventos convectivos locales (cloudbursts).
- La regla de inundacion solo se ha probado de mayo a octubre y sobrestima el extremo superior: donde predice 3.7 veces la frecuencia habitual, las observaciones muestran 2.5 veces.
- Los partes de inundacion provienen de noticias (Groundsource): hay partes erroneas y faltan inundaciones no cubiertas en prensa.
- El sistema no conoce la lluvia por venir, las mareas ni las descargas de embalses.
- ERA5 llega con cinco dias de retraso; en modo en vivo se sustituye por ECMWF, pero el sistema nunca hace una prediccion real a futuro.
- No dispone de soporte para otros idiomas ni para otras regiones geograficas: esta construido especificamente para India y Bengala Occidental.
- Republicacion y redistribucion: licencia CC BY 4.0 con atribucion obligatoria; el reanalisis ERA5 tambien exige atender a la aviso de Copernicus/ECMWF ("Neither the European Commission nor ECMWF is responsible for any use").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raunakdey-07/similar-days
- Dataset de partes de inundacion (23 distritos): https://huggingface.co/datasets/raunakdey-07/flood-reports-23-districts
- Observatorio Ground Truth (atlas de riesgos de Bengala Occidental): https://ground-truth.raunak-dey.workers.dev
- Groundsource (fuente de los partes de inundacion): https://zenodo.org/records/18647054
- Open-Meteo (acceso a ERA5 y ECMWF): https://open-meteo.com/
