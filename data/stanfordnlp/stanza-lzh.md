# stanfordnlp/stanza-lzh

## Resumen

Stanza-lzh es el paquete de modelos lingüísticos de Stanza para chino clásico (código ISO 639-3 `lzh`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, con modelos entrenados específicamente para cada idioma. En este caso, el repositorio proporciona los modelos necesarios para procesar texto en chino clásico.

El repositorio se publica bajo licencia Apache 2.0 y se distribuye a través de la librería Stanza, con un tamaño aproximado de 3,0 GB. La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio. El pipeline declarado en Hugging Face es `token-classification`, aunque el paquete Stanza completo incluye habitualmente múltiples componentes (tokenización, lematización, POS tagging, dependencias y NER) que se descargan y ejecutan de forma conjunta.

La relevancia de este modelo radica en que el chino clásico es un idioma con muy pocos recursos NLP de calidad en comparación con el chino moderno o el inglés. Stanza ofrece una alternativa mantenida y reproducible para investigadores que trabajan con corpus históricos, filológicos o de humanidades digitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos Stanza; habitualmente redes neuronales recurrentes/transformer según el componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino clásico (`lzh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribución vía librería Stanza; tamaño del repo 3,0 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento. Stanza, como framework, emplea tradicionalmente modelos neuronales por componente (tokenizador, etiquetador POS, parser de dependencias, reconocedor de entidades) entrenados sobre corpus anotados específicos de cada idioma. Para el chino clásico, los datos de entrenamiento procederían de corpus anotados del idioma, pero no se especifica su composición, tamaño ni si se aplicaron técnicas de ajuste como RLHF o DPO.

No se documenta ninguna innovación técnica destacable en la información disponible. El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica que el contenido sigue el formato estándar de exportación de Stanza a Hugging Face.

## Capacidades

- Análisis lingüístico de texto en chino clásico: tokenización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas, según los componentes incluidos en el paquete Stanza.
- Procesamiento de texto plano en `lzh` como entrada.
- Integración con la librería Stanza para pipelines de análisis lingüístico.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multimodales (visión, audio) ni generación de texto.
- Capacidad multilingüe limitada al chino clásico en este repositorio concreto.

## Casos de uso

- Filología y humanidades digitales: procesar corpus de textos clásicos chinos para obtener tokenización, etiquetas POS y árboles de dependencias que faciliten el estudio lingüístico y la anotación automática de ediciones críticas.
- Construcción de corpus anotados: generar anotaciones lingüísticas preliminares sobre grandes volúmenes de texto clásico para su posterior revisión humana, reduciendo el coste de anotación manual.
- Búsqueda y recuperación de información en textos históricos: usar las anotaciones (lemas, POS, entidades) para indexar y consultar corpus clásicos con criterios lingüísticos.
- Análisis de entidades nombradas en textos históricos: identificar nombres de personas, lugares y organizaciones en documentos clásicos para estudios prosopográficos o geográficos.
- Enseñanza e investigación del chino clásico: proporcionar análisis gramatical automatizado como apoyo a estudiantes e investigadores que necesitan desambiguar estructuras sintácticas.
- Integración en pipelines de NLP histórico: combinar la salida de Stanza con otras herramientas (por ejemplo, alineamiento de textos o análisis de evolución léxica) para estudios diacrónicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 3,0 GB, lo que da una cota superior aproximada del espacio en disco necesario para los pesos; la VRAM dependerá de los componentes cargados y del tamaño de lote.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; no se especifican modelos concretos.
- Cabe en GPU de consumo: no se especifica, aunque el tamaño del paquete (3,0 GB) sugiere que puede cargarse en GPUs de consumo con suficiente memoria, sin datos confirmados.
- Opciones de despliegue: librería Stanza (Python). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-lzh | Chino clásico (`lzh`) | Paquete de análisis lingüístico (token-classification) | Apache 2.0 | No disponible | Hugging Face / Stanza |
| Otros paquetes Stanza por idioma | Distintos idiomas | Paquete de análisis lingüístico | Apache 2.0 | No disponible | Hugging Face / Stanza |
| Modelos NLP para chino clásico alternativos | `lzh` | Variables | Variables | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo entrenado sobre corpus anotados de chino clásico, puede reflejar los sesgos de dichos corpus.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero las anotaciones automáticas pueden contener errores, especialmente en textos con ortografía o variantes poco representadas.
- Limitaciones de contexto o idioma: el modelo está especializado exclusivamente en chino clásico (`lzh`); no se documenta su comportamiento en chino moderno ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio se actualiza automáticamente y la versión debe fijarse explícitamente (`v1.16.0`) para garantizar reproducibilidad. El tamaño del paquete (3,0 GB) implica requisitos de almacenamiento y tiempos de descarga considerables. No se documentan métricas de calidad ni benchmarks que permitan evaluar su idoneidad en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lzh
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
