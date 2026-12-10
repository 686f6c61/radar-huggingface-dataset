# stanfordnlp/stanza-say

## Resumen

Stanza-say es el paquete de modelos lingüísticos de Stanza para el zaar (código ISO `say`), una lengua chádica hablada principalmente en Nigeria. Lo desarrolla el Stanford NLP Group dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El modelo se publica como un pipeline de `token-classification` integrado en la librería Stanza, no como un modelo de lenguaje generativo.

La relevancia de este artefacto es acotada pero clara: ofrece procesamiento lingüístico preentrenado para una lengua de bajos recursos que rara vez aparece en las suites de NLP comerciales. El repositorio ocupa 0,2 GB y corresponde a la versión 1.16.0 del proyecto, con licencia Apache 2.0, lo que facilita su uso tanto en investigación como en productos derivados.

No se trata de un transformer generativo con parámetros y contexto comparables a los LLM, sino de una colección de modelos supervisados empaquetados por Stanza para una lengua concreta. Por eso, las filas de la tabla de especificaciones que asumen un LLM (parámetros totales, contexto, cuantización) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza de tokenización, etiquetado y análisis (modelos neuronales empaquetados; detalle por componente no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos por Stanza; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | zaar (`say`) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos propios de Stanza (repositorio de 0,2 GB); no se documentan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo forma parte de la familia Stanza, que encadena componentes de procesamiento lingüístico: segmentación de frases y tokens, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades. Cada componente se entrena de forma supervisada sobre corpus anotados, y el paquete `stanza-say` agrupa los correspondientes al zaar. La model card no detalla la arquitectura interna de cada componente, el volumen de tokens de entrenamiento ni la composición del corpus.

Tampoco se documentan en la información disponible fases de RLHF, DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El artefacto se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica una publicación estandarizada y reproducible de los modelos del proyecto.

## Capacidades

- Análisis lingüístico del zaar: tokenización, segmentación de frases y etiquetado gramatical.
- Análisis sintáctico de dependencias y, previsiblemente, reconocimiento de entidades, según los componentes incluidos en el pipeline Stanza para esta lengua.
- Procesamiento por lotes de texto en zaar dentro de pipelines de NLP.
- Integración con la librería Stanza y su API de Python.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al zaar en este paquete concreto.

## Casos de uso

- Anotación lingüística de corpus en zaar: el pipeline permite etiquetar automáticamente textos recopilados y acelerar la creación de corpus anotados para investigación sobre lenguas chádicas.
- Documentación y preservación de lenguas de bajos recursos: el modelo facilita el análisis morfosintáctico de materiales transcritos, útil en proyectos de revitalización lingüística.
- Búsqueda y recuperación de información en zaar: la tokenización y el etiquetado permiten indexar y filtrar documentos en esta lengua dentro de un sistema de búsqueda.
- Extracción de entidades en textos periodísticos o administrativos: el componente de reconocimiento de entidades puede identificar nombres de personas, lugares y organizaciones en documentos en zaar.
- Preprocesamiento para pipelines de traducción: el análisis de dependencias y el etiquetado gramatical sirven como etapa previa en sistemas de traducción automática hacia o desde el zaar.
- Investigación comparativa en tipología lingüística: los resultados del analizador permiten contrastar estructuras sintácticas del zaar con otras lenguas chádicas dentro de estudios académicos.
- Enseñanza asistida de la lengua: herramientas educativas pueden usar el etiquetado para mostrar la estructura gramatical de frases a estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 0,2 GB sugiere un consumo de memoria moderado, compatible con CPU.
- GPU recomendadas: no se documentan; por el tamaño del paquete, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no hay cifras oficiales.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del artefacto, aunque no se confirma en la documentación.
- Opciones de despliegue: librería Stanza (Python) como vía principal; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-say | zaar (`say`) | Pipeline Stanza de token-classification | Apache 2.0 | Hugging Face, 26 descargas |
| stanza-hau | hausa | Pipeline Stanza | Apache 2.0 | Hugging Face |
| stanza-ibo | igbo | Pipeline Stanza | Apache 2.0 | Hugging Face |
| spaCy (modelos multilingües) | varias | Pipeline de NLP | MIT | Hugging Face y web |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a idioma, tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Cobertura limitada a una sola lengua (zaar), sin capacidades multilingües.
- El rendimiento depende de la calidad y cantidad de corpus anotados disponibles para una lengua de bajos recursos; puede degradarse en dominios o registros alejados del entrenamiento.
- Riesgo de errores en la tokenización y el etiquetado de textos con ortografía no estandarizada o con variantes dialectales.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento o respuesta a preguntas.
- No se documentan sesgos específicos, pero los modelos entrenados en corpus limitados pueden reflejar sesgos de las fuentes utilizadas.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.
- La model card se genera automáticamente; conviene verificar la versión (1.16.0) y el repositorio de origen antes de integrarlo en producción.
- El número de descargas (26) y la ausencia de likes sugieren una adopción muy baja, con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-say
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de publicación de modelos: https://github.com/stanfordnlp/huggingface-models
