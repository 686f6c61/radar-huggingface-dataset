# Skywalker0410/Skydive-Neo-evallog

## Resumen

Skydive-Neo-evallog es un repositorio de registros de evaluación (evaluation logs) publicado por el usuario Skywalker0410 en Hugging Face, no un modelo de lenguaje en sí. Contiene los resultados obtenidos por el modelo Skydive-Neo y sus baselines en la evaluación OSWorld-Verified, una prueba centrada en tareas de interfaz gráfica (GUI only), con seis configuraciones y ocho ejecuciones por configuración. El paquete incluye un índice de ejecuciones (`index.json`), puntuaciones por tarea (`scores.csv`), resultados desglosados por dominio (`RESULTS.md`) y la documentación del formato de los logs (`DATA.md`).

El interés de este repositorio es de tipo metodológico y de reproducibilidad: permite auditar cómo se comporta Skydive-Neo frente a sus modelos de referencia en un benchmark de agentes que operan interfaces gráficas, un área donde la evaluación rigurosa es escasa. Al estar publicado bajo CC0 1.0, los logs pueden reutilizarse y citarse sin restricciones, aunque el propio benchmark OSWorld-Verified y los modelos evaluados mantienen sus condiciones originales.

No se dispone de información sobre arquitectura, tamaño, contexto ni parámetros del modelo Skydive-Neo en los datos proporcionados; el repositorio analizado es únicamente el conjunto de logs de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene logs de evaluación, no pesos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC0 1.0 para las contribuciones originales de los autores; el benchmark, los modelos evaluados y materiales de terceros mantienen sus propios términos |
| Formato de pesos | no disponible (el repositorio contiene JSON, CSV y Markdown; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el proceso de entrenamiento de Skydive-Neo. Su contenido son artefactos de evaluación: un índice de ejecuciones en JSON, un CSV con puntuaciones por tarea, un Markdown con resultados agregados por dominio y un documento que especifica el formato de los logs. La evaluación se realizó sobre OSWorld-Verified en modalidad GUI only, con seis configuraciones y ocho ejecuciones por configuración, lo que sugiere un diseño experimental orientado a medir variabilidad entre ejecuciones además del rendimiento medio.

No se indica en la información disponible qué tipo de modelo es Skydive-Neo (transformer, MoE, híbrido u otro), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- El repositorio no documenta capacidades del modelo; solo publica resultados de evaluación en tareas GUI.
- Los logs permiten analizar el comportamiento de Skydive-Neo y sus baselines en OSWorld-Verified, un benchmark de agentes que interactúan con interfaces gráficas.
- El desglose por dominio (`RESULTS.md`) facilita comparar el rendimiento en distintas categorías de tareas.
- El índice de ejecuciones (`index.json`) y el formato documentado (`DATA.md`) permiten reproducir y auditar cada ejecución individual.
- No hay información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües, visión, audio o modo de razonamiento.

## Casos de uso

- Auditoría de resultados de agentes GUI: un investigador puede descargar `scores.csv` y `RESULTS.md` para verificar las puntuaciones de Skydive-Neo frente a sus baselines en OSWorld-Verified y comprobar la consistencia entre las ocho ejecuciones de cada configuración.
- Reproducción de experimentos: el formato documentado en `DATA.md` y el índice `index.json` permiten reconstruir qué configuración produjo cada log y replicar el análisis con las mismas condiciones.
- Comparación de configuraciones: las seis configuraciones evaluadas permiten estudiar cómo varía el rendimiento de un agente GUI según los parámetros de ejecución, útil para elegir ajustes en un pipeline de agentes.
- Análisis de variabilidad: al disponer de ocho ejecuciones por configuración, es posible calcular desviaciones y detectar tareas con comportamiento inestable, información relevante antes de desplegar un agente en producción.
- Publicación de resultados en artículos o informes: la licencia CC0 1.0 de las contribuciones originales facilita reutilizar tablas y cifras en publicaciones académicas o técnicas, respetando los términos del benchmark y de los modelos evaluados.
- Referencia para el desarrollo de benchmarks propios: el formato de logs y la estructura de resultados por dominio sirven como plantilla para diseñar evaluaciones de agentes GUI con trazabilidad completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene los logs de la evaluación en OSWorld-Verified (GUI only, seis configuraciones, ocho ejecuciones), pero las puntuaciones concretas no se han incluido en los datos proporcionados; deben consultarse en `scores.csv` y `RESULTS.md` dentro del propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable al repositorio de logs; dependerá del modelo Skydive-Neo, cuyos requisitos no se documentan aquí.
- Opciones de despliegue: no aplicable; el contenido son ficheros JSON, CSV y Markdown que se consultan directamente o se procesan con herramientas de análisis de datos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El objeto analizado es un repositorio de logs de evaluación, no un modelo con parámetros, contexto o licencia comparables a los de otros modelos de lenguaje o agentes GUI. La única referencia comparativa interna son los baselines incluidos en la propia evaluación de OSWorld-Verified, cuyos nombres y resultados no se detallan en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene el modelo Skydive-Neo, sino únicamente sus logs de evaluación; no puede usarse para inferencia.
- No se documentan sesgos conocidos del modelo evaluado.
- No hay información sobre riesgo de alucinación ni sobre el comportamiento del modelo fuera de las tareas GUI de OSWorld-Verified.
- La evaluación se restringe a la modalidad GUI only de OSWorld-Verified; los resultados no son extrapolables a otras tareas o dominios.
- La licencia CC0 1.0 cubre solo las contribuciones originales de los autores; el benchmark OSWorld-Verified, los modelos evaluados y materiales de terceros conservan sus propios términos, que deben respetarse al reutilizar los datos.
- No se especifican los idiomas ni la longitud de contexto del modelo evaluado, por lo que no puede evaluarse su idoneidad multilingüe a partir de este repositorio.
- La fecha de creación registrada (2026-12-28) y la ausencia de descargas o likes indican un repositorio reciente y sin validación comunitaria; conviene verificar la integridad de los ficheros antes de citarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog
- Modelo evaluado (Skydive-Neo): https://huggingface.co/Skywalker0410/Skydive-Neo
- Índice de ejecuciones: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/index.json
- Puntuaciones por tarea: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/scores.csv
- Resultados por dominio: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/RESULTS.md
- Formato de los logs: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/DATA.md
- Licencia CC0 1.0: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/LICENSE
