# stanfordnlp/stanza-qpm

## Resumen

Stanza-qpm es el paquete de modelos lingüísticos de Stanza para el pomaco (código ISO 639-3 `qpm`), una lengua eslava meridional hablada en comunidades de Bulgaria y Grecia. Lo desarrolla el Stanford NLP Group (organización `stanfordnlp` en Hugging Face) dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio en concreto se expone con el pipeline `token-classification` y la librería `stanza`.

El modelo resuelve el procesamiento linguístico automático de un idioma de recursos escasos: tokenización, análisis morfológico y etiquetado de secuencias en pomaco, tareas para las que la mayoría de modelos multilingües no ofrecen cobertura fiable. Es relevante para investigadores en lingüística computacional de lenguas minoritarias de los Balcanes y para desarrolladores que necesitan pipelines de PNL reproducibles en idiomas sin grandes corpus. El repositorio ocupa 1,8 GB y corresponde a la versión 1.16.0 de Stanza, etiquetada como `v1.16.0` y actualizada el 20 de diciembre de 2026.

No se dispone de información sobre la arquitectura interna concreta, el número de parámetros ni la longitud de contexto en la model card proporcionada; el tamaño del repositorio (1,8 GB) incluye pesos y recursos auxiliares del pipeline de Stanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de Stanza para token-classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pomaco (`qpm`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de Stanza; tamano 1,8 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura ni los datos de entrenamiento. Indica únicamente que el repositorio contiene el modelo de Stanza para pomaco, con la etiqueta `token-classification`, la librería `stanza`, la versión 1.16.0 (`v1.16.0`) y preparación automática mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se indica si el paquete incluye varios componentes (tokenizador, etiquetador de secuencias) además del modelo de token-classification.

## Capacidades

- Etiquetado de secuencias (token-classification) sobre texto en pomaco.
- Análisis lingüístico de pomaco a través del pipeline de Stanza: la model card enmarca el modelo en herramientas que van de la tokenización al análisis sintáctico y el reconocimiento de entidades.
- Integración con la librería `stanza` mediante la descarga desde Huohing Face o desde la web oficial del proyecto.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Cobertura multilingüe limitada al pomaco (`qpm`); no hay indicación de transferencia a otros idiomas.

## Casos de uso

- Análisis de corpus en pomaco: procesar colecciones de textos de comunidades pomaquen mediante Stanza para obtener tokenización y etiquetado de secuencias, algo difícil de conseguir con modelos multilingües generales.
- Investigación en lingüística computacional de lenguas minoritarias: usar el modelo como base para estudios morfológicos o de anotación de secuencias en un idioma con recursos escasos.
- Construcción de lexicones y glosarios digitales: aplicar token-classification sobre textos transcritos para extraer segmentos etiquetados que alimenten bases de datos léxicas.
- Preservación documental: anotar transcripciones de habla o textos escritos de pomaco dentro de proyectos de archivo lingüístico, con la ventaja de disponer de un modelo con licencia Apache 2.0.
- Pipelines de anotación asistida: integrar el modelo en flujos de anotación semiautomática donde humanas revisan las salidas del etiquetador de secuencias.
- Evaluación comparativa de herramientas de PNL para lenguas eslavas del sur: usar el paquete como referencia frente a modelos genéricos, dado que Stanza mantiene versiones independientes por idioma.
- Reproducibilidad en investigación: fijar la versión `1.16.0` del repositorio para garantizar resultados reproducibles en experimentos con pomaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,8 GB, lo que da un orden de magnitud del espacio en disco necesario, pero no se desglosa en pesos del modelo y recursos auxiliares.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio es plausible que quepa en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: la librería `stanza` (instalación desde Python); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos lingüísticos para pomaco ni sobre benchmarks comparativos en la información proporcionada. Como referencia estructural, Stanza publica repositorios independientes por idioma bajo la misma licencia Apache 2.0 y el mismo esquema de versionado, pero no hay datos concretos para comparar.

| Modelo | Idioma | Licencia | Formato de despliegue |
|---|---|---|---|
| stanfordnlp/stanza-qpm | pomaco (`qpm`) | Apache 2.0 | Stanza (Python) |
| Otros paquetes Stanza por idioma | varios | Apache 2.0 | Stanza (Python) |
| Modelos multilingües generales | múltiples | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo cubre exclusivamente pomaco (`qpm`); no está pensado para otros idiomas.
- No hay datos publicados de exactitud, tasas de error ni evaluación por tarea en la información disponible, por lo que no se puede garantizar su calidad en producción.
- Al tratarse de un modelo de etiquetado de secuencias de un idioma de recursos escasos, el riesgo de errores de anotación en dominios no vistos es relevante.
- El repositorio no documenta la composición del corpus de entrenamiento, por lo que se desconocen posibles sesgos de dominio o de variante dialectal.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- El repositorio se actualiza automáticamente; fijar la versión `1.16.0` para evitar cambios inesperados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stanfordnlp/stanza-qpm
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de scripts de conversión a Hugging Face: `stanfordnlp/huggingface-models` (citado en la model card, sin URL directa en la información proporcionada)
