# stanfordnlp/stanza-bg

## Resumen

Stanza-bg es el paquete de modelos de procesamiento lingüístico de Stanza para el búlgaro (código ISO `bg`), publicado por el Stanford NLP Group. Stanza es una biblioteca de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para búlgaro, etiquetados como `token-classification` en el Hub.

El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como `v1.16.0`, y se actualiza de forma automática mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. El tamaño del repositorio es de 9,8 GB, lo que refleja que agrupa varios componentes (tokenizador, etiquetador POS, lematizador, parser de dependencias y reconocedor de entidades) en lugar de un único modelo neuronal.

Es relevante para pipelines de NLP en búlgaro que necesiten análisis morfosintáctico y extracción de entidades con una licencia permisiva (Apache 2.0) y una integración directa con la librería Stanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos neuronales de la librería Stanza; la model card no detalla arquitecturas por componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Búlgaro (`bg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos gestionados por la librería Stanza; el repositorio ocupa 9,8 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes del paquete. Stanza es una colección de herramientas de análisis lingüístico que, según la propia descripción del autor, cubre el análisis sintáctico y el reconocimiento de entidades a partir de texto bruto. El repositorio se presenta como un paquete de modelos para búlgaro dentro de la librería Stanza, con la etiqueta de pipeline `token-classification`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El repositorio se genera y actualiza automáticamente mediante `hugging_stanza.py` en el repositorio `stanfordnlp/huggingface-models`, y la versión actual es la 1.16.0.

## Capacidades

- Análisis lingüístico de texto en búlgaro: tokenización, etiquetado morfosintáctico (POS), lematización y análisis sintáctico de dependencias, según el alcance general de Stanza descrito en la model card.
- Reconocimiento de entidades nombradas (NER), coherente con la etiqueta `token-classification` del repositorio.
- Procesamiento de texto bruto como entrada, según la descripción del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al búlgaro en este repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Extracción de entidades en corpus búlgaros: usar el componente NER del paquete para identificar personas, organizaciones y lugares en noticias o documentos, aprovechando la etiqueta `token-classification` del repositorio.
- Análisis morfosintáctico para motores de búsqueda: aplicar POS y lematización a consultas y documentos en búlgaro para normalizar términos y mejorar la recuperación.
- Preprocesamiento para pipelines de NLP: tokenizar y analizar sintácticamente texto búlgaro antes de alimentar modelos posteriores de clasificación o resumen.
- Construcción de corpus anotados: generar anotaciones automáticas de dependencias y entidades para entrenar o validar modelos propios en búlgaro.
- Análisis de opiniones y reseñas: combinar POS y NER para segmentar y etiquetar reseñas de productos en búlgaro.
- Investigación lingüística computacional: estudiar estructuras sintácticas del búlgaro mediante el parser de dependencias incluido en el paquete.
- Integración en aplicaciones de procesamiento documental: extraer entidades y estructura gramatical de contratos o formularios en búlgaro con una licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 9,8 GB en disco, lo que da una cota superior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (instalación vía pip y carga del paquete `bg`); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-bg | Búlgaro | Paquete de análisis lingüístico (Stanza) | Apache 2.0 | Hugging Face, 425 descargas |
| Otros paquetes Stanza por idioma | Distintos idiomas | Paquete de análisis lingüístico (Stanza) | Apache 2.0 | Hugging Face |
| Modelos NER multilingües (p. ej. de la familia XLM-R) | Multilingüe | Token classification | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística restringida al búlgaro; no debe usarse para otros idiomas sin un paquete específico.
- La model card no documenta sesgos, tasas de alucinación ni métricas de precisión, por lo que no es posible evaluar su fiabilidad cuantitativa.
- No se especifican limitaciones de longitud de contexto; el comportamiento con textos muy largos no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de integrarlo en producción.
- El repositorio se actualiza automáticamente; fijar la versión `v1.16.0` si se requiere reproducibilidad.
- El tamaño del repositorio (9,8 GB) implica requisitos de almacenamiento considerables para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-bg
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
