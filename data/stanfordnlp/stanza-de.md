# stanfordnlp/stanza-de

## Resumen

Stanza-de es el paquete de modelos de análisis lingüístico de Stanza para el idioma alemán, desarrollado por el Stanford NLP Group. No es un modelo generativo único, sino un conjunto de modelos de etiquetado de tokens (token classification) que cubren el pipeline completo de procesamiento del lenguaje natural: tokenización, análisis morfológico, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas (NER). El paquete se distribuye como repositorio de la librería Stanza con licencia Apache 2.0 y está especializado exclusivamente en alemán.

Su relevancia radica en que ofrece un pipeline de análisis sintáctico y morfológico de referencia para alemán, mantenido y versionado (v1.16.0), que puede ejecutarse de forma local sin necesidad de GPU de gran tamaño. El repositorio ocupa 40,1 GB, lo que refleja la inclusión de múltiples modelos y recursos auxiliares (incluido un diccionario de lematización derivado de Wiktionary alemán).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de modelos de token classification basados en redes neuronales; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 (con componentes derivados de Wiktionary alemán bajo CC BY-SA 4.0) |
| Formato de pesos | Pesos de la librería Stanza (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento de los modelos que componen el paquete. Stanza se describe como una colección de herramientas de análisis lingüístico que abarca desde texto crudo hasta análisis sintáctico y reconocimiento de entidades, con modelos "state-of-the-art" para los idiomas soportados. El paquete está etiquetado como `token-classification` y se distribuye a través de la librería Stanza.

Como dato relevante de entrenamiento y recursos, el lematizador alemán incorpora entradas derivadas del Wiktionary alemán, licenciadas bajo CC BY-SA 4.0, con las modificaciones documentadas en la web de Stanza. La versión del modelo es la 1.16.0 (tag v1.16.0).

## Capacidades

- Tokenización de texto en alemán.
- Análisis morfológico y etiquetado de partes de la oración (POS tagging).
- Lematización, con diccionario auxiliar derivado de Wiktionary alemán.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo a análisis lingüístico completo dentro del pipeline de Stanza.
- Soporte exclusivo para alemán; no se indican capacidades multilingües en este paquete.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis sintáctico de corpus en alemán: el pipeline permite obtener árboles de dependencias y etiquetas POS para investigaciones lingüísticas o construcción de corpus anotados.
- Extracción de entidades nombradas en documentos alemanes: útil para indexar nombres de personas, organizaciones y lugares en bases documentales.
- Normalización y lematización para motores de búsqueda: reducir formas flexivas del alemán a su lema mejora la recuperación de información.
- Preprocesamiento para pipelines de NLP downstream: tokenización y POS tagging como paso previo a clasificación de texto o análisis de sentimiento en alemán.
- Anotación automática de datos para entrenamiento: generar etiquetas morfosintácticas preliminares que luego se revisan manualmente.
- Análisis de textos legales o administrativos en alemán: segmentación y análisis gramatical para tareas de extracción estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (40,1 GB) incluye múltiples componentes y recursos, no solo pesos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los modelos de token classification de Stanza suelen ejecutarse en CPU, pero no se confirma en la información disponible.
- Opciones de despliegue: librería Stanza (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-de (este modelo) | Alemán | Pipeline lingüístico completo (tokenización, POS, lematización, dependencias, NER) | Apache 2.0 (+ CC BY-SA 4.0 en componentes Wiktionary) | Hugging Face / librería Stanza |
| Modelos spaCy para alemán | Alemán | Pipeline lingüístico (tokenización, POS, dependencias, NER) | MIT / según modelo | Librería spaCy |
| Modelos de NER alemanes en Hugging Face (p. ej. basados en XLM-R) | Alemán | NER | Variable según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El paquete está especializado únicamente en alemán; no cubre otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al tratarse de modelos de etiquetado, los errores se manifiestan como etiquetas incorrectas, no como texto generado.
- La licencia Apache 2.0 permite uso comercial, pero los componentes del lematizador derivados de Wiktionary alemán están bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición bajo la misma licencia para esas entradas.
- El tamaño del repositorio (40,1 GB) puede ser elevado para entornos con almacenamiento limitado.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe validarse empíricamente.
- La model card no detalla la arquitectura ni los datos de entrenamiento, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-de
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Descripción de modelos combinados y Wiktionary alemán: https://stanfordnlp.github.io/stanza/combined_models.html#german-wiktionary
- Entradas convertidas de lemas alemanes: https://github.com/stanfordnlp/handparsed-treebank/tree/master/german-lemmas-wiki
- Wiktionary alemán: https://de.wiktionary.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
