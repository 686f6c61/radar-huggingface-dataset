# stanfordnlp/stanza-sdh

## Resumen

Stanza es un conjunto de herramientas de código abierto desarrollado por el grupo Stanford NLP para el análisis lingüístico de múltiples idiomas. Este repositorio en concreto contiene el paquete de modelos de Stanza para el kurdo meridional (Southern Kurdish, código ISO 639-3 `sdh`), una variedad lingüística de la familia irania hablada principalmente en el oeste de Irán e Irak.

El paquete se distribuye bajo la etiqueta `token-classification` y la librería `stanza`, e incluye los componentes de anotación lingüística disponibles para este idioma (segmentación de tokens, análisis morfológico y reconocimiento de entidades, según la cobertura que el proyecto haya podido entrenar para `sdh`). El repositorio ocupa aproximadamente 0,4 GB y corresponde a la versión 1.16.0 de Stanza, publicada de forma automática mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

Su relevancia radica en que el kurdo meridional está escasamente cubierto por herramientas NLP modernas; disponer de un paquete oficial de Stanza con licencia Apache 2.0 permite incorporar análisis lingüístico para este idioma en pipelines de investigación y aplicaciones de procesamiento de texto con muy pocos recursos disponibles en la actualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos Stanza: tokenización, etiquetado y reconocimiento de entidades; detalles de red no publicados en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kurdo meridional (`sdh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (paquete Stanza; el repositorio ocupa 0,4 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los modelos incluidos en el paquete. Stanza, como framework, combina modelos neuronales (habitualmente redes recurrentes o transformadores según el componente y la versión) para tareas de tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades nombradas. Para `sdh`, el repositorio expone la tarea `token-classification`, lo que indica que al menos los componentes de segmentación y etiquetado por token están disponibles.

No se proporciona información sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de técnicas de ajuste fino supervisado o preferencias, ni innovaciones técnicas específicas. La model card indica únicamente que el paquete corresponde a la versión 1.16.0 de Stanza y que fue generado automáticamente por el script `hugging_stanza.py`.

## Capacidades

- Tokenización y segmentación de texto en kurdo meridional (`sdh`).
- Etiquetado a nivel de token (token classification), que en Stanza cubre habitualmente POS tagging y reconocimiento de entidades nombradas cuando existen modelos entrenados para el idioma.
- Análisis lingüístico integrado en el pipeline de Stanza, con API en Python.
- Procesamiento por lotes de documentos de texto.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; el paquete es exclusivamente de análisis lingüístico.
- Capacidad multilingüe limitada al idioma `sdh` en este repositorio (Stanza como proyecto soporta muchos otros idiomas en repositorios separados).

## Casos de uso

- Análisis de corpus en kurdo meridional para investigación lingüística: usar el pipeline de Stanza para tokenizar y etiquetar textos recopilados en estudios de lingüística irania, obteniendo anotaciones morfosintácticas de forma reproducible.
- Construcción de corpus anotados para entrenamiento futuro: emplear las salidas de token classification como etiquetas preliminares que luego se revisan manualmente, acelerando la creación de datasets para `sdh`.
- Indexación y búsqueda de texto en kurdo meridional: aplicar tokenización y etiquetado para normalizar y enriquecer documentos antes de indexarlos en motores de búsqueda o sistemas de recuperación de información.
- Extracción de entidades nombradas en documentos administrativos o periodísticos en `sdh`: identificar nombres de personas, lugares y organizaciones para tareas de archivado y catalogación.
- Preprocesamiento en pipelines de PLN para aplicaciones de bajo recurso: integrar Stanza como primer paso de análisis antes de tareas posteriores (clasificación de documentos, análisis de sentimiento) en un idioma con pocas herramientas disponibles.
- Docencia y demostraciones de PLN multilingüe: utilizar el paquete en cursos o talleres para ilustrar el análisis lingüístico automático en una lengua minoritaria con soporte oficial en Stanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB, por lo que el almacenamiento en disco necesario es reducido.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del paquete, es previsible que pueda ejecutarse en CPU para cargas moderadas, aunque no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del paquete sugiere que no debería requerir hardware de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: librería `stanza` (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza `sdh` (este repositorio) | Kurdo meridional | Token classification | Apache 2.0 | Hugging Face, librería Stanza |
| Stanza `ckb` (kurdo central) | Kurdo central | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face, repositorio `stanfordnlp` |
| Stanza `kmr` (kurdo septentrional) | Kurdo septentrional | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face, repositorio `stanfordnlp` |

No se dispone de datos de rendimiento comparativo entre estos paquetes en la información proporcionada. Las alternativas de la misma categoría (paquetes Stanza para otras variedades del kurdo) comparten framework, licencia y método de distribución, por lo que la comparación relevante es la cobertura de componentes disponible para cada variedad, dato que no se detalla en esta model card.

## Limitaciones y advertencias

- El alcance del paquete se limita al kurdo meridional (`sdh`); no debe esperarse buen rendimiento en otras variedades del kurdo ni en idiomas relacionados sin usar el paquete correspondiente.
- La model card no documenta la cobertura exacta de componentes (POS, dependencias, NER) para este idioma, por lo que conviene verificar qué tareas están realmente entrenadas antes de usarlo en producción.
- Al tratarse de un idioma de bajos recursos, es probable que existan sesgos derivados de la composición del corpus de entrenamiento, aunque no se detallan en la información disponible.
- Riesgo de errores de etiquetado en textos con ortografía no estándar, variantes dialectales o mezcla de escrituras, dado el limitado soporte lingüístico del idioma; no hay evaluación publicada que lo cuantifique.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto Stanza y citar adecuadamente el software en publicaciones.
- El repositorio se actualiza automáticamente con cada versión de Stanza; fijar la versión (v1.16.0) es recomendable para reproducibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stanfordnlp/stanza-sdh
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
