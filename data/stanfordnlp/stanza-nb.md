# stanfordnlp/stanza-nb

## Resumen

Stanza-nb es el paquete de modelos lingüísticos de Stanza para noruego bokmål (código ISO `nb`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico de dependencias y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para multitud de idiomas. Este repositorio concreto contiene los pesos y la configuración necesarios para procesar texto en noruego bokmål dentro del pipeline de Stanza.

El modelo se publica bajo la etiqueta `token-classification` y la librería `stanza`, versión 1.16.0 (tag `v1.16.0`). No se trata de un modelo generativo ni de un LLM conversacional, sino de un conjunto de componentes de etiquetado y análisis morfosintáctico: segmentación de frases y palabras, lematización, etiquetado POS, análisis de dependencias y NER. Es relevante para investigadores y desarrolladores que necesiten procesar corpus en noruego con herramientas de código abierto y licencia permisiva.

El repositorio ocupa 9,1 GB, lo que refleja que agrupa varios modelos (tokenizador, tagger, lematizador, parser y NER) más vocabularios y embeddings. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo convierte en una opción práctica para pipelines de PLN en producción sobre texto noruego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (BiLSTM/transformer para tokenización, POS, lematización, dependencias y NER) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Noruego bokmål (`nb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (`.pt`), cargados mediante la librería `stanza`; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza combina varios componentes neuronales en un pipeline secuencial: un tokenizador y segmentador de frases, un etiquetador morfosintáctico (POS/UPOS), un lematizador, un parser de dependencias y un reconocedor de entidades nombradas. Cada componente se entrena de forma independiente sobre corpus anotados (habitualmente treebanks de Universal Dependencies y datasets de NER como NorNE para el noruego). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovación principal del paquete es la integración de todos estos componentes en una única interfaz Python (`stanza.Pipeline`) con modelos preentrenados y versionados. El modelo se distribuye como artefactos binarios de PyTorch junto con vocabularios y embeddings, y se actualiza mediante tags de versión (en este caso `v1.16.0`).

## Capacidades

- Segmentación de frases y tokenización de texto en noruego bokmål.
- Etiquetado morfosintáctico (POS y rasgos morfológicos).
- Lematización de formas superficiales.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes mediante la API de Stanza.
- No incluye generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.
- Capacidad multilingüe limitada al noruego bokmål en este repositorio (Stanza ofrece otros paquetes por idioma).

## Casos de uso

- Análisis de corpus lingüísticos en noruego: investigadores pueden aplicar el pipeline completo (tokenización, POS, lematización y dependencias) sobre textos académicos o literarios para estudios morfosintácticos.
- Extracción de entidades en noticias noruegas: el componente NER permite identificar personas, organizaciones y lugares en artículos periodísticos para sistemas de monitorización o archivado.
- Preprocesamiento para búsqueda y recuperación: la lematización y el etiquetado POS mejoran la normalización de índices en motores de búsqueda sobre contenido en noruego.
- Construcción de treebanks y anotación asistida: el parser de dependencias sirve como preanotador para proyectos de anotación lingüística que luego revisan anotadores humanos.
- Análisis de sentimiento y minería de opiniones: las etiquetas POS y de dependencias alimentan modelos posteriores de análisis de opiniones en reseñas o redes sociales noruegas.
- Enriquecimiento de datos para pipelines de NLP downstream: la salida estructurada (tokens, lemas, dependencias, entidades) se integra en sistemas de resumen, traducción o clasificación que requieran análisis lingüístico previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de modelos de tamaño moderado (no generativos), la inferencia puede ejecutarse en CPU, aunque la GPU acelera el procesamiento por lotes.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo, RTX 3090, RTX 4090, A100) para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, dado que no es un LLM de gran tamaño.
- Opciones de despliegue: librería `stanza` (Python/PyTorch); no está pensado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-nb | Noruego bokmål | Pipeline PLN completo (tokenización, POS, dependencias, NER) | no disponible | Apache 2.0 | Hugging Face, librería Stanza |
| spaCy (modelos noruegos) | Noruego | Tokenización, POS, dependencias, NER | no disponible | MIT (librería); modelos con licencias variables | pip, GitHub |
| UDPipe (modelos UD) | Multilingüe (incluye noruego) | Tokenización, POS, dependencias | no disponible | MPL 2.0 / CC BY-NC-SA según modelo | LINDAT, GitHub |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para noruego bokmål; no cubre nynorsk ni otros idiomas.
- Al ser un pipeline discriminativo, puede heredar sesgos de los corpus de entrenamiento (por ejemplo, en la detección de entidades o en la lematización de nombres propios).
- Riesgo de errores en textos informales, dominios especializados o variedades dialectales no representadas en los datos de entrenamiento.
- No es un modelo generativo: no produce texto ni responde a instrucciones; su uso está limitado al análisis lingüístico.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus subyacentes usados para entrenar cada componente.
- El tamaño del repositorio (9,1 GB) implica requisitos de almacenamiento y tiempos de descarga considerables.
- No se documentan en la model card los datos de entrenamiento ni las métricas de evaluación, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-nb
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
