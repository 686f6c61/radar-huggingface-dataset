# stanfordnlp/stanza-hu

## Resumen

Stanza para húngaro (stanza-hu) es el paquete de modelos lingüísticos que el proyecto Stanza de la Universidad de Stanford publica para el procesamiento del húngaro. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio concreto contiene los pesos correspondientes al pipeline de húngaro en su versión 1.16.0.

El modelo no es un modelo generativo ni un LLM: es un conjunto de modelos especializados de etiquetado de tokens (token-classification) entrenados para tareas concretas de PNL clásica sobre húngaro, como lematización, etiquetado morfosintáctico (POS), análisis de dependencias y NER. Se distribuye a través de la librería Stanza y se integra en su API de Python, que encadena estos componentes en un pipeline de anotación.

Es relevante para quien necesite procesar texto en húngaro con precisión lingüística dentro de aplicaciones de análisis, indexación o extracción de información, y para investigadores que quieran una base reproducible y de licencia permisiva (Apache 2.0) para tareas de PNL sobre este idioma. El repositorio ocupa 5,4 GB, lo que refleja que agrupa varios modelos y recursos (incluidos embeddings) para el pipeline completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de etiquetado de tokens del pipeline Stanza; la model card no detalla la arquitectura interna) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Húngaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (se consume mediante la librería Stanza; el repositorio ocupa 5,4 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna ni sobre los datos de entrenamiento. Stanza, como proyecto, agrupa modelos neuronales de análisis lingüístico (tokenización, lematización, POS, dependencias y NER) que se encadenan en un pipeline, pero el repositorio de húngaro no documenta en su card ni el número de tokens de entrenamiento, ni la composición del corpus, ni si hubo ajuste fino con RLHF o DPO (no aplicable en este tipo de modelos).

La información disponible se limita a la versión del modelo (1.16.0, etiquetada como v1.16.0 en el repositorio) y a que la card se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. Cualquier detalle adicional sobre capas, dimensiones o innovaciones técnicas debe consultarse en la documentación del proyecto Stanza, no en esta ficha.

## Capacidades

- Anotación lingüística de texto en húngaro: tokenización, segmentación de frases y lematización.
- Etiquetado morfosintáctico (POS) y rasgos morfológicos del húngaro.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), coherente con la tarea `token-classification` declarada en el repositorio.
- Integración con la librería Stanza para construir pipelines de anotación encadenados.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al húngaro en este repositorio (existen paquetes equivalentes para otros idiomas dentro del proyecto).

## Casos de uso

- Análisis lingüístico de corpus en húngaro: procesar grandes volúmenes de texto con el pipeline de Stanza para obtener lemas, etiquetas POS y árboles de dependencias que alimenten estudios lingüísticos o corpus anotados.
- Extracción de entidades en documentos húngaros: usar el componente NER para identificar personas, organizaciones y lugares en noticias, contratos o informes, y volcarlos a una base de datos estructurada.
- Indexación y búsqueda semántica en húngaro: la lematización y el etiquetado POS permiten normalizar términos y mejorar la recuperación en motores de búsqueda sobre contenido en este idioma.
- Preprocesamiento para otros modelos: generar anotaciones lingüísticas que sirvan como entrada o característica adicional en pipelines de clasificación, resumen o traducción que trabajen con húngaro.
- Enriquecimiento de datos para entrenamiento: producir corpus anotados con POS, dependencias y NER que se usen para entrenar o evaluar modelos supervisados en húngaro.
- Análisis de opiniones y monitorización de medios: segmentar y analizar sintácticamente textos de redes sociales o prensa húngara para extraer sujetos, predicados y entidades relevantes en estudios de tendencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de modelos de etiquetado de tokens de tamaño moderado, es habitual que quepan en GPU de consumo, pero la información proporcionada no permite dar cifras concretas.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible con datos de esta ficha; el repositorio de 5,4 GB incluye recursos que no necesariamente se cargan todos en memoria a la vez.
- Opciones de despliegue: la vía prevista es la librería Stanza (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-hu | Húngaro | Pipeline lingüístico (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face, librería Stanza |
| Paquetes Stanza de otros idiomas (mismo proyecto) | Distintos idiomas | Mismo tipo de pipeline | Apache 2.0 | Hugging Face, librería Stanza |
| Otros toolkits de PNL para húngaro (p. ej. spaCy o UDPipe) | Húngaro | Anotación lingüística | Varía según proyecto | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado sobre corpus lingüísticos, puede heredar sesgos presentes en los datos de anotación, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir anotaciones erróneas en textos con ortografía atípica, dominios muy especializados o ruido.
- Limitación de idioma: el repositorio está entrenado exclusivamente para húngaro; no debe usarse con otros idiomas.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; debe consultarse la documentación de Stanza.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones de los recursos de terceros que puedan incluirse en el repositorio.
- Para producción: verificar la versión del modelo (1.16.0) y la compatibilidad con la versión de la librería Stanza instalada, ya que la card se actualiza automáticamente y puede haber cambios entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-hu
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
