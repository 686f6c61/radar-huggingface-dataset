# stanfordnlp/stanza-en

## Resumen

Stanza-en es el paquete de modelos de procesamiento del lenguaje natural para inglés del proyecto Stanza, desarrollado por el Stanford NLP Group. No se trata de un modelo generativo único, sino de una colección de modelos especializados que cubren la cadena completa de análisis lingüístico: tokenización, análisis morfológico, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas. El repositorio se publica con la etiqueta `token-classification` y se distribuye a través de la librería Stanza.

El modelo resuelve el problema del análisis lingüístico estructurado de texto en inglés: dado texto en bruto, produce representaciones anotadas (árboles de dependencias, lemas, etiquetas morfosintácticas y entidades). Es relevante para pipelines de NLP clásico donde se necesita precisión lingüística en lugar de generación de texto, como extracción de información, construcción de grafos de conocimiento o preprocesamiento para otros sistemas.

La versión documentada es la 1.16.0.2, publicada en diciembre de 2026, con licencia Apache 2.0. El repositorio ocupa 73 GB e incluye los pesos de todos los componentes del pipeline para inglés. La información disponible no detalla la arquitectura interna de cada componente ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (coleccion de modelos neuronales para tokenizacion, POS, lematizacion, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con terminos adicionales para el lexico SPECIALIST en el lematizador) |
| Formato de pesos | No disponible (distribuido via libreria Stanza; repositorio de 73 GB) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna de los componentes. Stanza es una coleccion de herramientas que combina modelos neuronales para cada etapa del analisis linguistico (tokenizacion, etiquetado POS, lematizacion, analisis de dependencias y reconocimiento de entidades). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Un detalle tecnico destacable es que el diccionario del lematizador de ingles incorpora entradas derivadas del SPECIALIST Lexicon (SPECIALIST NLP Tools, release 2026), un producto del Gobierno de Estados Unidos de la National Library of Medicine. Esas entradas estan sujetas a los terminos y condiciones de SPECIALIST NLP Tools, con una descripcion de las modificaciones disponible en la documentacion de Stanza.

## Capacidades

- Tokenizacion de texto en ingles.
- Analisis morfologico y lematizacion.
- Etiquetado de partes de la oracion (POS tagging).
- Analisis sintactico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en bruto hasta analisis sintactico y reconocimiento de entidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles en este paquete.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Preprocesamiento linguistico para pipelines de NLP: el modelo proporciona tokenizacion, POS y dependencias que sirven como entrada estructurada a sistemas posteriores de extraccion o clasificacion.
- Extraccion de informacion y entidades: el componente NER permite identificar personas, organizaciones y lugares en documentos en ingles para construir bases de datos o grafos de conocimiento.
- Construccion de grafos de dependencias sintacticas: util para analisis de relaciones entre terminos en textos tecnicos o cientificos.
- Lematizacion para motores de busqueda: normalizar formas verbales y plurales a su lema mejora la recuperacion de documentos en ingles.
- Analisis de sentimiento o clasificacion de textos: las etiquetas POS y dependencias sirven como caracteristicas para modelos downstream.
- Anotacion linguistica de corpus: generacion de corpus anotados con morfologia, sintaxis y entidades para investigacion en linguistica computacional.
- Enriquecimiento de datos para entrenamiento: producir anotaciones estructuradas que alimenten otros modelos o sistemas de reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria Stanza (Python) es el mecanismo de uso documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa fiable con alternativas como spaCy, NLTK o Stanford CoreNLP.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para otros idiomas sin usar el paquete correspondiente.
- El lematizador incorpora entradas del SPECIALIST Lexicon sujetas a terminos y condiciones adicionales, ademas de la licencia Apache 2.0 del repositorio.
- No es un modelo generativo: no produce texto libre ni responde a instrucciones.
- La informacion sobre sesgos, alucinacion y rendimiento en produccion no esta disponible en la model card.
- El repositorio es de gran tamano (73 GB), lo que puede complicar el despliegue en entornos con almacenamiento limitado.
- No se documentan requisitos de contexto maximo ni limites de longitud de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-en
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Documentacion sobre el lexico SPECIALIST y modificaciones: https://stanfordnlp.github.io/stanza/combined_models.html#specialist-lexicon
- SPECIALIST Lexicon (NLM): https://lhncbc.nlm.nih.gov/LSG/Projects/lexicon/current/web/release/2026.html
