# Skywalker0410/Skydive-Neo-evallog

## Resumen

Skydive-Neo-evallog no es un modelo de lenguaje, sino un repositorio de registros de evaluacion (evaluation logs) publicado por el usuario Skywalker0410 en Hugging Face el 28 de diciembre de 2026. Su contenido documenta los resultados obtenidos por el modelo Skydive-Neo y sus lineas base sobre el benchmark OSWorld-Verified, en su variante GUI only, con un total de 6 configuraciones y 8 ejecuciones por configuracion.

El repositorio se distribuye con el tag `evaluation-logs` y la marca `inference: false`, lo que confirma que no contiene pesos ni codigo de inferencia: solo artefactos de evaluacion, como un indice de ejecuciones (`index.json`), puntuaciones por tarea (`scores.csv`), resultados agregados por dominio (`RESULTS.md`), documentacion del formato de logs (`DATA.md`) y un indice de ficheros (`meta.yaml`).

Su relevancia radica en que permite reproducir y auditar las cifras reportadas para Skydive-Neo en tareas de automatizacion de escritorio, un ambito donde la trazabilidad de los logs es tan importante como las puntuaciones finales. Al no aportar datos tecnicos del modelo subyacente (arquitectura, parametros, contexto), esta ficha debe entenderse como una descripcion del artefacto de evaluacion y no como una ficha de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de logs de evaluacion, no de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Obras originales de los autores bajo CC0 1.0; benchmark, modelos evaluados y materiales de terceros mantienen sus propios terminos |
| Formato de pesos | No disponible (sin pesos; contiene JSON, CSV, Markdown y YAML) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no contiene un modelo entrenado, sino los logs de evaluacion de otro modelo (Skydive-Neo, enlazado en la model card) y de sus lineas base. La evaluacion se realizo sobre OSWorld-Verified en modalidad GUI only, con 6 configuraciones distintas y 8 ejecuciones por configuracion, lo que suma 48 ejecuciones en total.

La organizacion interna del artefacto es: `index.json` como indice de ejecuciones, `scores.csv` con puntuaciones por tarea, `RESULTS.md` con resultados agregados por dominio, `DATA.md` con la especificacion del formato de log y `meta.yaml` con el indice de ficheros para descargar el archivo completo. No se documenta en la informacion disponible el modelo base, los datos de entrenamiento, ni tecnicas como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Almacenamiento y trazabilidad de evaluaciones de modelos sobre OSWorld-Verified (GUI only).
- Organizacion de resultados por tarea (`scores.csv`) y por dominio (`RESULTS.md`).
- Indexacion de ejecuciones y configuraciones mediante `index.json`.
- Documentacion del formato de los logs en `DATA.md` para su reutilizacion.
- Descarga reproducible mediante el comando `hf download Skywalker0410/Skydive-Neo-evallog --local-dir Skydive-Neo-evallog`.
- No ofrece inferencia, generacion de texto ni cualquier otra capacidad generativa: el propio repositorio declara `inference: false`.
- No se documentan capacidades multilingues, tool calling, agentes, vision ni audio.

## Casos de uso

- Auditoria de resultados de benchmarking: descargar el archivo completo e inspeccionar `scores.csv` junto con `index.json` para reconstruir las puntuaciones de las 6 configuraciones y las 8 ejecuciones de OSWorld-Verified (GUI only).
- Reproduccion de evaluaciones en agentes de escritorio: usar `DATA.md` como referencia de esquema para generar logs compatibles en evaluaciones propias con el mismo benchmark.
- Analisis comparativo entre configuraciones: agrupar `scores.csv` por configuracion para identificar discrepancias entre las 8 ejecuciones y detectar varianza experimental.
- Estudio de rendimiento por dominio: consultar `RESULTS.md` para localizar dominios donde Skydive-Neo y sus lineas base divergen.
- Integracion en pipelines de evaluacion continua: cargar `index.json` y `scores.csv` en un script de CI para comparar nuevas ejecuciones frente a la linea base almacenada.
- Verificacion editorial y revisiones tecnicas: citar las puntuaciones agregadas del repositorio como fuente primaria en informes o articulos sobre Skydive-Neo, sin depender de resumenes intermedios.
- Gestion de datos y archivado: empaquetar los logs con `meta.yaml` como manifiesto para archivos en un repositorio interno o en un data lake.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el repositorio contiene resultados de OSWorld-Verified (GUI only) para Skydive-Neo y sus lineas base, pero las puntuaciones concretas residen en los ficheros `scores.csv` y `RESULTS.md`, cuyos valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni ejecuta inferencia (`inference: false`).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no hay despliegue de modelo; el acceso se realiza mediante el cliente de Hugging Face CLI (`hf download Skywalker0410/Skydive-Neo-evallog --local-dir Skydive-Neo-evallog`).
- Almacenamiento: espacio en disco suficiente para el archivo de evaluacion completo, cuyo tamano no se especifica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se conocen repositorios comparables de logs de evaluacion de Skydive-Neo o de sus lineas base en la informacion suministrada. La comparacion tecnica pertinente corresponde al modelo evaluado (Skydive-Neo), no a este artefacto de logs.

| Artefacto | Tipo | Modelo evaluado | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skydive-Neo-evallog | Logs de evaluacion | Skydive-Neo y lineas base | OSWorld-Verified (GUI only) | CC0 1.0 (obras originales) | Hugging Face (11 descargas, 1 like) |
| Skydive-Neo | Modelo | Skydive-Neo | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable: cualquier evaluacion de utilidad debe remitirse al modelo Skydive-Neo enlazado en la model card.
- Las cifras concretas de OSWorld-Verified no se muestran en la informacion disponible; hay que descargar `scores.csv` y `RESULTS.md` para consultarlas.
- Cobertura limitada al benchmark OSWorld-Verified en modalidad GUI only, con 6 configuraciones y 8 ejecuciones; no hay datos de otros benchmarks ni de tareas no GUI.
- La licencia CC0 1.0 cubre solo las contribuciones originales de los autores; el benchmark, los modelos evaluados y los materiales de terceros mantienen sus propios terminos, que deben verificarse antes de un uso comercial o de redistribucion.
- El campo de licencia a nivel de repositorio no aparece informado en los metadatos de Hugging Face ("no disponible"); la referencia legal esta en el fichero `LICENSE`.
- No se aporta informacion sobre sesgos, riesgo de alucinacion, limitaciones idiomaticas ni requisitos de produccion, dado que el artefacto no es un modelo generativo.
- La fecha de actualizacion (30 de diciembre de 2026) es reciente y el numero de descargas (11) es bajo, por lo que el repositorio puede sufrir cambios sin aviso.
- No se indica tamano del archivo de evaluacion ni requisitos de almacenamiento, por lo que conviene revisar `meta.yaml` antes de descargarlo en entornos con cuota.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog
- Modelo evaluado (Skydive-Neo): https://huggingface.co/Skywalker0410/Skydive-Neo
- Indice de ejecuciones: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/index.json
- Puntuaciones por tarea: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/scores.csv
- Resultados por dominio: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/RESULTS.md
- Formato de los logs: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/DATA.md
- Indice de ficheros: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/meta.yaml
- Licencia: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog/blob/main/LICENSE
