# sardabstory/hekiaa-videos

## Resumen

`sardabstory/hekiaa-videos` no es un modelo de inteligencia artificial, sino un repositorio de datos alojado en Hugging Face que contiene vídeos educativos en formato vertical (1080×1920) destinados a estudiantes de secundaria, pertenecientes a la serie «حكايات» (Hikayat). El autor es el usuario `sardabstory` y el repositorio se publicó el 26 de diciembre de 2026 bajo licencia MIT, con un tamaño aproximado de 0,9 GB.

El contenido se compone de archivos MP4 nombrados con el patrón `hek<numero>_<tipo>_<tamano>.mp4`, pensados para su visualización y distribución entre estudiantes en el contexto de la enseñanza de historia y otras materias educativas. Los metadatos incluyen las etiquetas `education`, `video`, `history`, `license:mit` y `region:us`.

Dado que se trata de un conjunto de vídeos y no de pesos de un modelo, no dispone de arquitectura, parámetros, ventana de contexto ni capacidades de inferencia. La ficha se estructura siguiendo el formato obligatorio, indicando «no disponible» en todos los campos técnicos propios de un modelo cuando no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio de vídeos MP4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido en árabe segun la model card, aunque el campo `language` no está declarado) |
| Licencia | MIT |
| Formato de pesos | no disponible (archivos de vídeo `.mp4`) |

## Arquitectura y entrenamiento

No aplica. El repositorio contiene ficheros de vídeo MP4 en resolución 1080×1920 (formato vertical) procedentes de una serie educativa denominada «حكايات». No existe información sobre proceso de entrenamiento, dataset, RLHF ni innovaciones técnicas, porque no hay un modelo subyacente.

El único dato estructural disponible es la convención de nombres de archivo (`hek<numero>_<tipo>_<tamano>.mp4`) y el tamaño total del repositorio (0,9 GB). La model card no especifica códecs, duración total, número de vídeos ni resolución de audio.

## Capacidades

- Repositorio de vídeos educativos en formato vertical 1080×1920, orientados a estudiantes de secundaria.
- Serie identificada como «حكايات» en la model card.
- Etiquetas temáticas declaradas: educación, vídeo e historia.
- No dispone de capacidad de generación de texto, razonamiento, código, matemáticas ni visión por computador asociada a un modelo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No hay información sobre capacidades multilingües declaradas en metadatos.

## Casos de uso

- Visualización directa en el aula: los vídeos en formato vertical 1080×1920 pueden proyectarse o mostrarse en dispositivos móviles durante clases de secundaria.
- Distribución a estudiantes mediante plataformas de vídeo corto o aplicaciones móviles, aprovechando el formato vertical nativo.
- Complemento de material curricular de historia: los archivos etiquetados como `history` pueden integrarse en unidades didácticas.
- Archivado educativo: el repositorio actúa como respaldo de la serie «حكايات» bajo licencia MIT, lo que permite su redistribución.
- Reutilización en plataformas LMS (Moodle, Google Classroom) siempre que se respete la licencia MIT.
- Creación de concatenaciones o ediciones para generar resúmenes de lecciones, dado que los archivos son MP4 estándar.
- Uso como material base para subtitulado o traducción por parte de terceros, aunque el repositorio no incluye pistas de subtítulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica al tratarse de un repositorio de vídeos y no de un modelo de IA.

## Requisitos de hardware

- No requiere GPU ni VRAM para su uso: los archivos son vídeos MP4 que se reproducen con cualquier reproductor multimedia.
- Almacenamiento estimado: unos 0,9 GB para el conjunto completo del repositorio.
- Reproducción viable en dispositivos móviles, ordenadores de consumo y navegadores web.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de modelo.
- No aplica estimación de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Tamaño | Licencia | Idiomas declarados |
|---|---|---|---|---|
| sardabstory/hekiaa-videos | Vídeos educativos MP4 | 0,9 GB | MIT | no disponible |
| Otros repositorios de modelos | Pesos de modelos de IA | no disponible | no disponible | no disponible |

Comparativa no disponible: no se dispone de repositorios equivalentes de la misma serie y categoría en la información proporcionada. El elemento no es comparable con modelos de IA por ser un conjunto de vídeos.

## Limitaciones y advertencias

- No es un modelo de inteligencia artificial; cualquier uso que requiera inferencia, generación de texto o razonamiento no es posible.
- El campo `language` no está declarado en los metadatos, aunque la model card indica contenido en árabe; los idiomas oficialmente soportados figuran como «no disponible».
- No se especifican códecs, duración total, número de vídeos ni pistas de audio o subtítulos.
- La model card no describe metodología pedagógica, nivel curricular exacto ni asignaturas cubiertas más allá de las etiquetas `education` e `history`.
- Licencia MIT: permite uso comercial y redistribución con atribución correspondiente; no obstante, el autor no ha documentado posibles derechos de terceros sobre el contenido audiovisual original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria documentada.
- No se han publicado evaluaciones de calidad, sesgos ni alucinaciones (no aplican a vídeos, pero tampoco hay auditoría de contenido).
- No hay garantía de actualización, mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sardabstory/hekiaa-videos
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
