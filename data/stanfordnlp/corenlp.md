# stanfordnlp/CoreNLP

## Resumen

CoreNLP es el repositorio de modelos del conjunto de herramientas CoreNLP de Stanford NLP Group, una librería escrita en Java para el procesamiento del lenguaje natural sobre textos en inglés. No se trata de un modelo generativo ni de una red neuronal única, sino de un paquete que agrupa anotadores y modelos estadísticos y basados en redes neuronales para tokenización, segmentación de frases, etiquetado morfosintáctico (POS), reconocimiento de entidades nombradas, normalización de valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, análisis de sentimiento, atribución de citas y extracción de relaciones.

El repositorio, alojado bajo el identificador `stanfordnlp/CoreNLP`, ocupa 17,8 GB e incluye pesos y recursos lingüísticos (gazetteers, modelos de percepción, modelos neuronales, embeddings auxiliares) que se cargan desde Java o desde los servicios y wrappers oficiales. Su relevancia actual radica en que sigue siendo una referencia consolidada para pipelines de anotación lingüística deterministas y ampliamente documentados en entornos académicos y de investigación, con una arquitectura modular que permite activar únicamente los anotadores necesarios.

La model card no proporciona datos sobre arquitectura concreta por anotador, número de parámetros ni longitud de contexto, por lo que esos campos se marcan como no disponibles. La licencia es GPL-2.0, lo que condiciona el uso comercial derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de anotadores y modelos estadisticos y neuronales independientes por tarea) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | GPL-2.0 |
| Formato de pesos | No disponible (repositorio de modelos y recursos Java; tamano del repo 17,8 GB) |

## Arquitectura y entrenamiento

CoreNLP no es un transformer ni un modelo generativo. Es un pipeline de anotación lingüística en Java compuesto por múltiples componentes: tokenizador, divisor de frases, etiquetador POS, reconocedor de entidades nombradas, normalizador de valores numéricos y temporales (timex), analizador de dependencias, analizador de constituyentes, resolvedor de correferencia, clasificador de sentimiento, atribuidor de citas y extractor de relaciones. Cada componente puede estar implementado con modelos estadísticos clásicos (perceptrón, CRF, modelos basados en reglas y gazetteers) o con modelos neuronales entrenados específicamente para su tarea.

La model card no detalla el volumen de datos de entrenamiento, la composición de los corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO; en este tipo de herramientas dichas técnicas no son de aplicación, ya que no se trata de un modelo generativo. Tampoco se documentan innovaciones técnicas específicas más allá de la modularidad de los anotadores y la posibilidad de ejecutar el pipeline de forma secuencial o distribuida.

## Capacidades

- Tokenización y segmentación de frases en texto en inglés.
- Etiquetado de partes de la oración (POS tagging).
- Reconocimiento de entidades nombradas (personas, organizaciones, localizaciones, etc.).
- Normalización de valores numéricos y expresiones temporales (timex).
- Análisis sintáctico de dependencias y de constituyentes.
- Resolución de correferencia.
- Análisis de sentimiento a nivel de frase y de documento.
- Atribución de citas (quote attribution).
- Extracción de relaciones entre entidades.
- Soporte de pipeline configurable en Java y acceso vía servidores y wrappers oficiales.
- No dispone de tool calling, modo agente, razonamiento multi-paso generativo ni capacidades multimodales, al no ser un modelo generativo.

## Casos de uso

- Anotación lingüística para investigación en PLN: el pipeline permite generar corpus anotados con POS, dependencias, constituyentes y correferencia de forma reproducible, lo que facilita experimentos comparables en estudios académicos.
- Extracción de entidades y relaciones en corpus documentales: útil para construir grafos de conocimiento a partir de textos en inglés, aprovechando los anotadores de NER y de relaciones incluidos.
- Análisis de sentimiento en reseñas y redes sociales: el clasificador de sentimiento permite procesar grandes volúmenes de texto en inglés y agregar polaridad por documento o por frase.
- Normalización temporal en documentos financieros o clínicos: el anotador de timex convierte expresiones como "el próximo trimestre" en rangos normalizados, lo que simplifica tareas de extracción estructurada.
- Análisis sintáctico para sistemas de extracción de información: las dependencias y los constituyentes sirven como base para reglas y modelos posteriores en pipelines de IE.
- Procesamiento por lotes en entornos Java empresariales: al estar implementado en Java y distribuirse como librería, se integra sin fricción en aplicaciones JVM existentes que necesiten anotación lingüística local.
- Resolución de correferencia en resúmenes y seguimiento de entidades: permite enlazar menciones de una misma entidad a lo largo de un documento, útil en tareas de resumen y de control de calidad documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no ser un modelo generativo con pesos cuantizables, el consumo depende del anotador activado y del tamaño de los modelos cargados en memoria (JVM).
- GPU recomendadas: no disponible. Muchos anotadores de CoreNLP funcionan en CPU; los modelos neuronales pueden aprovechar GPU, pero la model card no especifica requisitos.
- Cabe en consumer GPU: no disponible de forma explícita; el pipeline base puede ejecutarse en CPU en equipos de consumo, aunque el repositorio completo ocupa 17,8 GB en disco.
- Opciones de despliegue: ejecución directa en Java mediante la librería CoreNLP, servidores HTTP de CoreNLP y wrappers oficiales; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/CoreNLP | Pipeline de anotacion linguistica en Java | Ingles | GPL-2.0 | Hugging Face y GitHub |
| spaCy | Libreria de PLN con modelos neuronales | Multiples | MIT (libreria) | GitHub y PyPI |
| Stanza | Pipeline neuronal de Stanford NLP | Multiples | Apache 2.0 (libreria) | GitHub y PyPI |
| NLTK | Libreria educativa de PLN | Multiples | Apache 2.0 | GitHub y PyPI |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no está entrenado para otros idiomas.
- La licencia GPL-2.0 impone obligaciones de copyleft que pueden restringir su uso en productos comerciales propietarios; conviene revisar el cumplimiento legal antes de integrarlo en producción.
- Al tratarse de modelos estadísticos y neuronales específicos por tarea, puede producir errores sistemáticos en textos con dominio muy especializado, jerga o ruido.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; no se dispone de información sobre alucinación en el sentido de modelos generativos, pero sí sobre posibles errores de anotación.
- No hay datos públicos en la información disponible sobre longitud máxima de documento recomendada ni sobre rendimiento en textos muy largos.
- El repositorio ocupa 17,8 GB, lo que puede ser un coste relevante en entornos con almacenamiento limitado.
- La actualización del repositorio se realiza automáticamente mediante `hugging_corenlp.py`; conviene verificar la versión del pipeline antes de fijar dependencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/CoreNLP
- Web oficial: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub: https://github.com/stanfordnlp/CoreNLP
- Repositorio de preparación de modelos: https://github.com/stanfordnlp/huggingface-models
