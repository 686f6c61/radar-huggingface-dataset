# sevenc-nanashi/yomikata-onnx

## Resumen

yomikata-onnx es una exportación al formato ONNX del modelo utilizado por yomikata, una biblioteca de código abierto orientada a la desambiguación de la lectura de kanji en japonés (lectura de palabras japonesas en contexto). El modelo ha sido publicado por el desarrollador sevenc-nanashi en Hugging Face bajo licencia MIT, con un tamaño de repositorio de aproximadamente 1,0 GB.

No se trata de un modelo de lenguaje generativo de propósito general, sino de un componente especializado en una tarea lingüística concreta: dado un texto en japonés y una palabra escrita en kanji, determinar su lectura correcta (en hiragana o romaji) en función del contexto. Esta tarea es relevante porque el japonés presenta una gran ambigüedad de lectura: un mismo kanji puede tener múltiples lecturas (on'yomi y kun'yomi), y solo el contexto permite desambiguarlas correctamente.

La información disponible en la model card es mínima: se limita a indicar que es un modelo ONNX para yomikata, que el código de exportación está en el repositorio de GitHub del autor y que la licencia es MIT. No se especifican arquitectura, número de parámetros, longitud de contexto, idiomas soportados ni resultados de benchmarks. Por tanto, varios campos de esta ficha se marcarán como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones aplicables no documentadas) |
| Idiomas soportados | no disponible (la tarea es específica de japonés, según la naturaleza de yomikata) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna del modelo (transformer, red recurrente, modelo basado en caracteres, etc.), el número de parámetros, el volumen de datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros). Lo único que se indica es que se trata de una exportación a ONNX del modelo empleado por la biblioteca yomikata, y que el código de exportación está disponible en el repositorio de GitHub del autor.

Por el contexto de la tarea (desambiguación de lectura de kanji en contexto), es razonable inferir que el modelo original opera a nivel de palabra o de secuencia corta y que ha sido entrenado con corpus anotados de lectura japonesa, pero esta inferencia no está confirmada en la información proporcionada. Cualquier detalle adicional sobre tokenización, datos o innovaciones técnicas debe consultarse en el repositorio de yomikata y en el repositorio de exportación del autor.

## Capacidades

- Desambiguación de la lectura de palabras japonesas escritas en kanji en función del contexto.
- Conversión de texto japonés a su lectura en hiragana o romaji, presumiblemente como parte del pipeline de yomikata.
- Ejecución mediante runtime ONNX, lo que permite despliegue en entornos sin dependencia de frameworks de deep learning de alto nivel.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No consta soporte multilingüe más allá del japonés.
- No consta soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación de lectura en textos japoneses: el modelo puede utilizarse para generar furigana automático sobre palabras con kanji ambiguos, integrándose en pipelines de procesamiento de texto japonés.
- Lectores de pantalla y accesibilidad: permite convertir texto japonés a lectura en hiragana o romaji para usuarios con dificultades de lectura o para síntesis de voz en japonés.
- Procesamiento de lenguaje natural en japonés: sirve como componente de preprocesamiento para normalizar lecturas antes de tareas de búsqueda, indexación o análisis morfológico.
- Aplicaciones de aprendizaje de japonés: puede alimentar herramientas que muestren la lectura correcta de una palabra según la frase en la que aparece, ayudando a estudiantes a distinguir lecturas on'yomi y kun'yomi.
- Integración en entornos de producción con ONNX Runtime: al ser un modelo ONNX, puede desplegarse en servidores, aplicaciones de escritorio o dispositivos con runtime ONNX, sin necesidad de GPU dedicada si el modelo lo permite.
- Transcripción y subtitulado de contenido japonés: puede asistir en la generación de transcripciones con lectura anotada para vídeos, podcasts o documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 1,0 GB de repositorio, es plausible que quepa en memoria de CPU, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que podría ejecutarse en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (principal opción, dado el formato); otras opciones no documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea de desambiguación de lectura de kanji es específica y no se han identificado alternativas con datos verificables en este contexto. Se indica "no disponible".

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta arquitectura, datos de entrenamiento, parámetros ni evaluación, lo que dificulta valorar su calidad y adecuación para producción.
- No se especifican los idiomas soportados; aunque la tarea es propia del japonés, no se confirma oficialmente.
- Riesgo de errores en la desambiguación de lecturas en contextos ambiguos o poco frecuentes; no se han publicado métricas de precisión.
- No consta que el modelo gestione texto fuera de la tarea de lectura de kanji; no debe emplearse como modelo generativo general.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y consultar el LICENSE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser una exportación ONNX, la compatibilidad depende de la versión de ONNX Runtime y del grafo exportado; no se documentan requisitos de versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevenc-nanashi/yomikata-onnx
- Repositorio de exportación ONNX: https://github.com/sevenc-nanashi/yomikata
- Biblioteca yomikata original: https://github.com/passaglia/yomikata
