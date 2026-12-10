# stanfordnlp/stanza-ps

## Resumen

Stanza-ps es el paquete de modelos lingüísticos de Stanza para el pastún (código ISO `ps`), desarrollado por el Stanford NLP Group. Stanza es un conjunto de herramientas de código abierto para el análisis lingüístico de más de 70 idiomas que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio concreto contiene los pesos del pipeline entrenado para pastún, empaquetados para su uso con la librería `stanza`.

El modelo no es un modelo generativo ni un LLM conversacional: es un conjunto de modelos de etiquetado de secuencias (token classification) basados en arquitecturas neuronales profundas, orientados a tareas de procesamiento del lenguaje natural clásico como el etiquetado morfosintáctico (POS), la lematización, la morfología y la dependencia sintáctica. Resuelve el problema del análisis lingüístico automático de alta precisión para un idioma de bajos recursos como el pastún, hablado por decenas de millones de personas en Afganistán y Pakistán.

Su relevancia radica en que ofrece un pipeline completo y listo para producción para un idioma escasamente cubierto por las herramientas comerciales, con licencia Apache 2.0 y un tamaño de repositorio reducido (0,2 GB), lo que facilita su despliegue en entornos con recursos limitados. La versión empaquetada corresponde a la 1.16.0 de Stanza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de etiquetado de secuencias (token classification); pipeline Stanza con componentes de tokenización, POS, lematización, morfología y dependencias |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frase/oración) |
| Tipos de cuantización | no disponible (pesos en precisión completa dentro del paquete Stanza) |
| Idiomas soportados | pastún (`ps`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch empaquetados para la librería `stanza` (repo de 0,2 GB) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada componente (tokenización, segmentación de frases, etiquetado POS, lematización, rasgos morfológicos y análisis de dependencias) se implementa como un modelo de etiquetado de secuencias basado en redes neuronales profundas, típicamente con representaciones contextuales de palabras y capas recurrentes o de atención. El pipeline está diseñado para encadenar estos componentes de forma que la salida de uno alimenta al siguiente.

Los detalles concretos del entrenamiento para el pastún (número de tokens, composición del corpus, uso de anotaciones del Universal Dependencies, técnicas de ajuste fino o regularización) no están disponibles en la información proporcionada. El modelo se distribuye como parte del ecosistema Stanza, cuyo código y metodología son públicos en el repositorio de GitHub del proyecto.

## Capacidades

- Tokenización y segmentación de frases en texto en pastún.
- Etiquetado morfosintáctico (POS) con inventario de etiquetas Universal Dependencies.
- Lematización de formas superficiales.
- Predicción de rasgos morfológicos (número, caso, género, persona, etc., según el esquema UD).
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas, si el pipeline para pastún incluye el componente NER (no confirmado en la información disponible).
- Procesamiento por lotes y en CPU/GPU mediante la librería `stanza`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo conversacional.

## Casos de uso

- Análisis lingüístico de corpus en pastún: investigadores pueden procesar grandes volúmenes de texto y obtener anotaciones POS, lemas y dependencias para estudios morfosintácticos.
- Construcción de árboles de dependencias para lingüística computacional: el pipeline permite generar bancos de árboles anotados automáticamente para idiomas de bajos recursos.
- Preprocesamiento para sistemas de recuperación de información: la tokenización y lematización mejoran la normalización de texto en buscadores sobre contenido en pastún.
- Enriquecimiento de diccionarios y lexicografía: la lematización y los rasgos morfológicos facilitan la agrupación de formas flexivas bajo sus lemas.
- Análisis de sentimiento o clasificación de textos en pastún: las etiquetas POS y los lemas sirven como características para modelos posteriores de clasificación.
- Investigación en traducción automática: las anotaciones sintácticas y morfológicas pueden emplearse como señales auxiliares en sistemas de traducción para pastún.
- Educación y herramientas de aprendizaje de idiomas: la anotación automática permite generar materiales didácticos con análisis gramatical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; el repositorio completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; para procesamiento por lotes a gran escala se recomiendan A100, H100 o RTX 4090, aunque no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3060, etc.), y también en CPU.
- Opciones de despliegue: librería `stanza` (Python) con soporte para CPU y GPU; no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependen del tamaño del lote y del hardware, pero al tratarse de modelos pequeños la latencia por frase es baja.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-ps | Pastún | Pipeline de etiquetado de secuencias | Apache 2.0 | Hugging Face, librería stanza |
| spaCy (modelos para idiomas de bajos recursos) | Variable | Pipeline NLP | MIT (código); modelos con licencias variables | GitHub, pip |
| UDPipe | Multilingüe (incluye pastún vía UD) | Pipeline de tokenización, POS y dependencias | MPL 2.0 / modelos con licencias variables | GitHub, LINDAT |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en análisis lingüístico; no genera texto ni mantiene conversaciones.
- La cobertura y calidad para pastún depende del corpus de entrenamiento disponible, que suele ser limitado en idiomas de bajos recursos; puede haber sesgos derivados de la composición del corpus.
- Riesgo de errores en textos con ortografía no estándar, variantes dialectales o dominio muy distinto al de entrenamiento.
- El rendimiento del pipeline puede degradarse en textos con code-switching o mezcla con otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- No se han publicado métricas de evaluación en la información disponible; se recomienda validar el modelo en el dominio objetivo antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no implica falta de calidad pero sí ausencia de validación comunitaria visible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ps
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
