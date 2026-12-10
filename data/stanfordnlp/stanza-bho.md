# stanfordnlp/stanza-bho

## Resumen

Stanza-bho es el paquete de modelos lingüísticos de Stanza para el bhojpuri (código ISO `bho`), una lengua indoaria hablada principalmente en el este de Uttar Pradesh y zonas de Bihar (India), así como en Nepal, Mauricio y comunidades de la diáspora. Lo desarrolla el Stanford NLP Group dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El repositorio se publica bajo licencia Apache 2.0 y está pensado para su uso a través de la librería Python `stanza`.

El modelo no es un LLM generativo, sino un conjunto de modelos de etiquetado de tokens (token-classification) entrenados específicamente para el pipeline de procesamiento del bhojpuri: segmentación de frases, tokenización, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas. Su relevancia radica en que proporciona herramientas de análisis morfosintáctico para una lengua de bajos recursos, donde los modelos multilingües genéricos suelen rendir peor.

La versión publicada corresponde a Stanza 1.16.0. El repositorio ocupa 0,6 GB y acumula un uso muy reducido (28 descargas, 0 likes), lo que refleja su carácter de recurso especializado para investigación lingüística más que de modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos neuronales de etiquetado de tokens y análisis de dependencias del pipeline Stanza (tokenización, POS, lematización, NER, dependencias); arquitectura interna concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/documento según el pipeline Stanza) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bhojpuri (`bho`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de Stanza (formato propio de la librería); no disponible en safetensors ni GGUF |
| Version del modelo | Stanza 1.16.0 (tag `v1.16.0`) |
| Tamano del repositorio | 0,6 GB |
| Pipeline HF | token-classification |
| Libreria | stanza |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico que encadena varios modelos neuronales especializados: un segmentador de frases, un tokenizador, un etiquetador de POS y rasgos morfológicos, un lematizador, un analizador de dependencias y un reconocedor de entidades. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente. La arquitectura interna concreta de cada componente (tipo de red, dimensiones, número de capas) no se detalla en la información disponible.

No se especifican en la model card el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica una publicación estandarizada de los artefactos del pipeline Stanza para cada idioma soportado.

## Capacidades

- Segmentación de frases y tokenización de texto en bhojpuri.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización de formas superficiales.
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento integrado mediante la API de la librería `stanza` en Python.
- No incluye generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni razonamiento multi-paso por agentes.
- Capacidad multilingüe limitada a `bho` (cada idioma tiene su propio paquete en Stanza).

## Casos de uso

- Análisis morfosintáctico de corpus en bhojpuri: investigadores en lingüística indoaria pueden obtener árboles de dependencias y etiquetas POS para estudios descriptivos y comparativos, aprovechando que el modelo está entrenado específicamente para esta lengua.
- Construcción de corpus anotados: el pipeline permite anotar automáticamente grandes volúmenes de texto en bhojpuri (POS, lemas, dependencias, entidades) como paso previo a la anotación manual o al entrenamiento de otros modelos.
- Extracción de entidades nombradas: identificación de personas, lugares y organizaciones en textos periodísticos o documentos en bhojpuri, útil para sistemas de indexación y búsqueda.
- Preprocesamiento para búsqueda y recuperación de información: la tokenización y lematización específicas del idioma mejoran la normalización de consultas y documentos frente a tokenizadores genéricos.
- Digitalización y análisis de patrimonio documental: procesamiento de textos históricos o literarios en bhojpuri para su catalogación lingüística.
- Investigación en lenguas de bajos recursos: uso como línea base para comparar el rendimiento de modelos multilingües frente a modelos específicos de idioma en tareas de etiquetado.
- Enseñanza y aprendizaje asistido: generación de análisis gramaticales para materiales didácticos de bhojpuri.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que la inferencia completa cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM, e incluso puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060 o superior ofrece margen amplio.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM (estimación basada en el tamaño del repositorio, no confirmada por el autor).
- Opciones de despliegue: librería Python `stanza` (vía `stanza.Pipeline`); no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-bho | bhojpuri | Pipeline Stanza (token-classification) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-hi | hindi | Pipeline Stanza | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos NER multilingües (p. ej. XLM-R base) | multilingüe | Transformer encoder | ~278 M | 512 tokens | MIT / varias | Hugging Face |

La comparación directa es limitada: Stanza ofrece paquetes por idioma con componentes acoplados al pipeline, mientras que los modelos multilingües tipo XLM-R ofrecen cobertura amplia pero menor especialización en lenguas de bajos recursos como el bhojpuri. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de análisis lingüístico, no un modelo generativo: no puede emplearse para chat, generación de texto ni razonamiento.
- Solo cubre el bhojpuri; no procesa otros idiomas.
- El rendimiento depende de la calidad y el dominio del corpus de entrenamiento, no documentado en la model card.
- Riesgo de errores en textos con ortografía no estándar, ruido o dominios alejados del corpus de entrenamiento (no cuantificado).
- Sesgos potenciales derivados de los corpus anotados utilizados; no documentados por el autor.
- El repositorio tiene un uso muy bajo (28 descargas), por lo que la validación comunitaria es escasa.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías de exactitud para aplicaciones en producción.
- No se especifican limitaciones de longitud de contexto; el procesamiento es por frases según el pipeline.
- Formato de pesos propietario de Stanza, no interoperable con runtimes de LLM habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-bho
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
