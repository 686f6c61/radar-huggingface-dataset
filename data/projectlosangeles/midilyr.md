# projectlosangeles/midilyr

## Resumen

MIDILyR es un modelo de generación de texto publicado por Project Los Angeles bajo el paraguas de su iniciativa Tegridy Code 2026, orientado específicamente al trabajo con letras de canciones en inglés. El repositorio incluye un encoder enmascarado pequeño (masked encoder) y un decoder auto-regresivo, ambos de tipo "tiny", diseñados para generar y representar embeddings de letras sincronizadas o asociadas a datos MIDI. La pipeline declarada en Hugging Face es text-generation y el repositorio ocupa 1,5 GB.

El proyecto cubre la intersección entre música y procesamiento de lenguaje natural: etiquetas como MIDI, lyrics, lyrics-generation, lyrics-embeddings y music indican que el modelo está pensado para tareas de generación de letras y manipulación de representaciones de letras, no para generación musical completa. Los datasets citados son dos colecciones de letras de Genius (sebastiandizon/genius-song-lyrics y anantg/genius-song-lyrics), lo que acota el dominio de entrenamiento al corpus lírico en inglés.

Es relevante para desarrolladores que construyen herramientas creativas o de análisis musical (sugerencia de letras, alineación con MIDI, exploración de embeddings de letras) y necesitan un modelo ligero con licencia Apache 2.0, sin restricciones de uso comercial. El modelo se publicó en diciembre de 2026 y cuenta con apenas una interacción en Hugging Face, lo que sugiere una adopción muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked encoder y decoder auto-regresivo ("tiny"); detalles de capas no disponibles |
| Parametros totales | No disponible (el repo pesa 1,5 GB, sin desglose publicado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La model card describe el modelo como un "tiny masked encoder" junto a un "auto-regressive decoder" para trabajar con letras en inglés. El uso de un encoder enmascarado sugiere objetivos de modelado tipo BERT/MLM para aprender representaciones (embeddings) de letras, mientras que el decoder auto-regresivo cubre la generación de texto (pipeline text-generation). No se detallan en la información disponible el número de capas, dimensión oculta, cabeceras de atención ni el tamaño exacto de vocabulario.

El entrenamiento se asocia a dos datasets de letras de Genius: `sebastiandizon/genius-song-lyrics` y `anantg/genius-song-lyrics`. La métrica declarada es accuracy, sin valores publicados. No hay información sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF/DPO ni técnicas de optimización (atención lineal, decodificación especulativa, etc.). La etiqueta MIDI del repositorio indica que el modelo se integra o se ha diseñado en el contexto de datos MIDI, pero la model card no describe el mecanismo de integración.

## Capacidades

- Generación de texto en inglés orientada al dominio de letras de canciones.
- Producción de embeddings de letras (etiqueta lyrics-embeddings) mediante el encoder enmascarado.
- Trabajo con datos MIDI como dominio asociado (etiqueta MIDI), aunque no se especifica la interfaz concreta.
- Generación de texto auto-regresiva (pipeline text-generation declarado).
- Evaluación mediante accuracy (métrica declarada, sin resultados publicados).
- No consta soporte de tool calling, function calling, agentes, visión, audio, modo pensamiento ni capacidades multilingües más allá del inglés.

## Casos de uso

- Sugerencia de letras para compositores: el decoder puede generar borradores de estrofas o estribillos en inglés a partir de un prompt textual; es adecuado porque el corpus de entrenamiento son letras reales de Genius.
- Búsqueda semántica de letras: los embeddings del encoder permiten indexar un catálogo de canciones y recuperar fragmentos similares por similitud vectorial; el modelo ligero facilita desplegar el índice en hardware modesto.
- Clasificación o etiquetado de letras: usar las representaciones del encoder como características de entrada para clasificar género, temática o estructura de canciones.
- Prototipado de herramientas DAW/MIDI: al estar etiquetado para MIDI, el modelo puede integrarse en prototipos que asocien segmentos MIDI con bloques de texto para exploración creativa.
- Generación aumentada en aplicaciones de karaoke o letras sincronizadas: combinar el encoder y el decoder para completar o reformular líneas en función del contexto previo.
- Investigación en PLN musical: servir como línea base pequeña y de licencia permisiva para experimentos de modelado de lenguaje aplicado a letras, comparando contra modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara únicamente la métrica `accuracy`, sin cifras ni conjuntos de evaluación asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo de 1,5 GB sugiere que el modelo cabe con holgura en GPUs de consumo, pero no se especifica el tamaño de parámetros ni las precisión/cuantización.
- GPU recomendadas: no disponible. Por tamaño reducido ("tiny") es previsible que funcione en RTX 3060/4060 o superiores, sin confirmación oficial.
- Cabe en GPU de consumo: probable por el peso del repo, aunque no está documentado.
- Opciones de despliegue: no se listan; al ser un modelo de transformers con pipeline text-generation, es compatible con librerías estándar (transformers, Text Generation Inference) siempre que se disponga del formato de pesos adecuado, que no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de generación de letras o de embeddings líricos con los que contrastar parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDILyR (projectlosangeles) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay declaración de capacidades multilingües.
- Riesgo de alucinación y de reproducción literal de material con derechos de autor: los datasets de entrenamiento son colecciones de letras de Genius, lo que exige precaución legal al generar o reproducir fragmentos extensos.
- Sesgos: al entrenar con un corpus lírico específico (pop, rock, etc. según las colecciones de Genius), el estilo generado estará sesgado hacia esas convenciones y vocabulario.
- Licencia Apache 2.0 permite uso comercial, pero no cubre los derechos de las letras de entrenamiento ni de las salidas generadas que reproduzcan obra protegida.
- No se documenta longitud de contexto, cuantizaciones ni formato de pesos, lo que dificulta la planificación de despliegue en producción.
- Adopción muy baja (1 like, 0 descargas en el momento de la ficha) y documentación mínima: no hay garantías de mantenimiento ni de soporte.
- No consta soporte de tool calling, agentes ni razonamiento multi-paso; no es adecuado como modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/projectlosangeles/midilyr
- Dataset sebastiandizon/genius-song-lyrics: https://huggingface.co/datasets/sebastiandizon/genius-song-lyrics
- Dataset anantg/genius-song-lyrics: https://huggingface.co/datasets/anantg/genius-song-lyrics
