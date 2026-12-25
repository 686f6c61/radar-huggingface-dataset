# stanfordnlp/stanza-nn

## Resumen
Stanza es una colección de herramientas de análisis lingüístico para multitud de idiomas desarrollada por el grupo Stanford NLP. Este repositorio en concreto, `stanfordnlp/stanza-nn`, contiene los modelos de Stanza para el noruego nynorsk (código de idioma `nn`), empaquetados con la librería `stanza` y etiquetados como `token-classification`. El paquete cubre la cadena clásica de procesamiento lingüístico: tokenización, análisis morfológico, lematización, análisis sintáctico de dependencias y reconocimiento de entidades nombradas.

El modelo se distribuye bajo licencia Apache 2.0 y se publica como un repositorio de 6,0 GB, coherente con un conjunto de modelos (no un único fichero de pesos) que incluye varios componentes de la pipeline. Es relevante para desarrolladores que necesitan un procesador de lenguaje natural en noruego nynorsk listo para producción, integrado en la librería Stanza y mantenido con versiones etiquetadas (versión 1.16.0, con fecha de actualización 2026-12-20).

No se trata de un modelo generativo ni de un LLM: es un conjunto de modelos especializados de clasificación de tokens y análisis sintáctico, por lo que su equivalencia más directa son otras herramientas de PLN lingüístico como spaCy o UDPipe, no modelos de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelos de la pipeline de Stanza para tokenización, POS, lematización, dependencias y NER) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa frases; típicamente limitado por la longitud de frase del tokenizador) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Noruego nynorsk (`nn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio de la librería `stanza` (no se especifica formato de pesos como safetensors o GGUF) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna ni los datos de entrenamiento, y el repositorio se limita a indicar que se trata de un modelo de Stanza para noruego nynorsk empaquetado con la librería homónima. Stanza es un conjunto de modelos entrenados para análisis lingüístico (tokenización, etiquetado POS, lematización, parsing de dependencias y NER), distribuidos en versiones de pipeline (aquí la 1.16.0). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas como RLHF o DPO; dado que no es un modelo generativo, técnicas de alineación como RLHF no son de aplicación habitual.

No se describen innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la model card. El repositorio se prepara automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión está etiquetada como `v1.16.0`.

## Capacidades
- Tokenización y promoción de texto a unidades léxicas para noruego nynorsk.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización de palabras.
- Análisis sintáctico de dependencias (parsing).
- Reconocimiento de entidades nombradas (NER), etiquetado como `token-classification`.
- Procesamiento multi-componente integrado mediante la librería `stanza`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión, al no ser un modelo generativo.
- No dispone de tool calling, uso de agentes ni modo de razonamiento explícito.
- Cobertura monolingüe: noruego nynorsk (`nn`).

## Casos de uso
- Construcción de la pipeline de PLN para textos en noruego nynorsk: el modelo cubre desde tokenización hasta análisis sintáctico y NER en una única pipeline integrada con la librería Stanza, adecuado para proyectos que necesitan análisis lingüístico estructural.
- Indexación semántica y búsqueda léxica: la lematización y el etiquetado POS permiten normalizar documentos noruegos antes de indexar, útil en motores de búsqueda internos sobre corpus en nynorsk.
- Extracción de entidades en documentos administrativos o editoriales noruegos: el componente NER identifica personas, lugares y organizaciones en textos que usan nynorsk, aplicable a archivística y gestión documental.
- Análisis sintáctico para sistemas de corrección gramatical o de estilo: la salida de dependencias permite verificar estructuras oracionales y concordancia en herramientas de apoyo a la escritura en nynorsk.
- Investigación lingüística y corpus: extracción masiva de anotaciones morfosintácticas para estudios sobre noruego nynorsk, usando la versión etiquetada 1.16.0 del modelo.
- Enriquecimiento de datasets para entrenar otros sistemas de ML: las anotaciones de POS, dependencias y NER sirven como features o etiquetas para tareas posteriores con texto noruego.
- Preprocesado de textos en pipelines de NLU: normalización léxica y morfológica antes de clasificación de documentos o análisis de sentimiento en nynorsk.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: el repositorio ocupa 6,0 GB, por lo que se requiere ese espacio en disco para descargar el paquete completo.
- VRAM para inferencia: no disponible en la información proporcionada; al no ser un modelo generativo de gran tamaño, es razonable esperar inferencia en CPU o GPU modestas, pero el dato concreto no está publicado.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se especifica; en general los modelos de Stanza suelen ejecutarse en CPU, pero no hay confirmación en la información disponible.
- Opciones de despliegue: librería `stanza` (la opción oficial indicada por el autor); el uso de vLLM, llama.cpp, Ollama o TGI no está soportado ni documentado para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-nn (este) | Pipeline de PLN (tokenización, POS, dependencias, NER) | Noruego nynorsk (nn) | No disponible | No disponible | Apache 2.0 | Hugging Face, librería `stanza` |
| spaCy (modelos para noruego) | Pipeline de PLN | Noruego (bokmål y parcialmente nynorsk) | No disponible | No disponible | MIT / licencias por modelo | Paquetes de spaCy |
| UDPipe / Universal Dependencies | Pipeline de PLN (tokenización, POS, dependencias) | Noruego y multitud de idiomas | No disponible | No disponible | Según modelo/corpus | Proyecto UD |

No se dispone en la información proporcionada de resultados de benchmarks que permitan comparar el rendimiento cuantitativo frente a estas alternativas.

## Limitaciones y advertencias
- Modelo monolingüe: solo cubre noruego nynorsk (`nn`); no debe esperarse un funcionamiento fiable en bokmål, sueco u otros idiomas.
- Al ser un modelo de anotación y no generativo, no puede responder preguntas ni generar texto.
- Riesgo de errores en tokenización, POS, dependencias y NER, especialmente en dominios especializados o texto informal; no hay métricas publicadas que permitan acotar esta tasa en la información disponible.
- La model card no documenta sesgos conocidos del modelo.
- La licencia Apache 2.0 permite uso comercial; no obstante, conviene verificar la licencia de los datos subyacentes de Stanza por separado, ya que no se detalla en la información disponible.
- El repositorio ocupa 6,0 GB, lo que implica un coste relevante de descarga y almacenamiento en comparación con modelos individuales de tokenización.
- Se trata de una versión etiquetada (1.16.0); es recomendable fijar la versión para evitar cambios de comportamiento en producción.

## Enlaces
- Hugging Face: https://huggingface.co/stanfordnlp/stanza-nn
- Sitio oficial de Stanza: https://stanfordlabs.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de preparación de modelos para Hugging Face: `stanfordnlp/huggingface-models` (referenciado en la model card)
