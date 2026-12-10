# stanfordnlp/stanza-sa

## Resumen

Stanza para sánscrito (sa) es un paquete de modelos de procesamiento del lenguaje natural distribuido por el Stanford NLP Group dentro del proyecto Stanza, una coleccion de herramientas para el analisis linguistico de multiples idiomas. Este repositorio concreto contiene los modelos entrenados para el sánscrito, empaquetados con la libreria `stanza` y orientados a tareas de etiquetado a nivel de token (token classification) como el etiquetado morfosintactico, la lematizacion y el reconocimiento de entidades.

El modelo no es un LLM generativo ni un transformer de gran escala al uso, sino un conjunto de modelos especializados (tokenizacion, POS tagging, analisis de dependencias y NER) que se ejecutan a traves del pipeline de Stanza. Su relevancia radica en que ofrece un analisis linguistico completo y listo para produccion para una lengua clasica con recursos limitados, el sánscrito, con una licencia permisiva Apache 2.0 y una integracion sencilla mediante una unica API de Python.

La version empaquetada en este repositorio es la 1.16.0 (etiquetada `v1.16.0`), con un tamano de repositorio de 4,4 GB que incluye los pesos de todos los componentes del pipeline para el sánscrito. La model card fue generada automaticamente mediante `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de etiquetado a nivel de token dentro del pipeline Stanza (tokenizacion, POS, lematizacion, dependencias, NER); no es un transformer generativo unico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch estandar de Stanza) |
| Idiomas soportados | sánscrito (sa) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch empaquetados para la libreria `stanza` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza combina, para cada tarea linguistica, modelos neuronales especializados que se encadenan en un pipeline: tokenizacion y segmentacion de frases, etiquetado POS y de rasgos morfologicos, lematizacion, analisis de dependencias sintacticas y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente; en el caso del sánscrito, sobre los treebanks y recursos anotados disponibles en el ecosistema Stanza/Universal Dependencies.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelos de etiquetado). La model card indica unicamente la version (1.16.0) y el proceso automatico de empaquetado, sin desglosar hiperparametros ni innovaciones tecnicas especificas.

## Capacidades

- Tokenizacion y segmentacion de frases en texto en sánscrito.
- Etiquetado morfosintactico (POS) y de rasgos morfologicos.
- Lematizacion de tokens.
- Analisis de dependencias sintacticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes mediante la API de Stanza en Python.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas exclusivamente al sánscrito en este repositorio.

## Casos de uso

- Analisis filologico de textos clasicos: procesar corpus sánscritos para obtener lemas, categorias gramaticales y estructura sintactica, facilitando la anotacion y el estudio linguistico a gran escala.
- Construccion de treebanks y corpus anotados: usar el pipeline para preanotar textos y acelerar la creacion de recursos anotados para investigacion en linguistica computacional.
- Busqueda y recuperacion de informacion en textos sánscritos: la lematizacion y el POS permiten indexar y buscar por forma base en lugar de por cadena literal.
- Extraccion de entidades en documentos historicos: el componente NER permite identificar nombres propios, lugares y entidades en textos clasicos digitalizados.
- Ensenanza y aprendizaje asistido: integrar el pipeline en herramientas educativas que muestren analisis gramatical y dependencias de frases sánscritas.
- Digitalizacion de manuscritos y pipelines OCR posteriores: aplicar tokenizacion y analisis linguistico a texto extraido por OCR para normalizar y estructurar el contenido.
- Preprocesamiento para tareas downstream: generar caracteristicas linguisticas (POS, lemas, dependencias) que alimenten modelos o sistemas de analisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de modelos de etiquetado (no un LLM generativo), el consumo es muy inferior al de un transformer de gran escala y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: la libreria `stanza` de Python (unica via oficial documentada); no se contemplan vLLM, llama.cpp, Ollama ni TGI para este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-sa | sánscrito (sa) | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, libreria `stanza` |
| Otros paquetes Stanza por idioma (por ejemplo, stanza-en, stanza-es) | Ingles, espanol, etc. | Mismo conjunto de tareas | Apache 2.0 | Hugging Face, libreria `stanza` |
| Modelos de Universal Dependencies (por ejemplo, UDPipe) | Multiples idiomas | Tokenizacion, POS, lemas, dependencias | Varía segun modelo | Repositorios UD, UDPipe |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para sánscrito; no debe esperarse un comportamiento correcto en otros idiomas.
- Al ser modelos supervisados de etiquetado, pueden producir errores en textos muy alejados de la distribucion de entrenamiento (variantes dialectales, ortografias no normalizadas, texto con ruido OCR).
- No es un modelo generativo: no responde a preguntas ni produce texto libre; cualquier expectativa de ese tipo es inadecuada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los corpus de entrenamiento subyacentes si se redistribuyen derivados.
- La model card fue generada automaticamente y no documenta limitaciones especificas ni sesgos conocidos.
- El repositorio es de gran tamano (4,4 GB), lo que puede dificultar su descarga en entornos con ancho de banda limitado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplicable) ni metricas de calidad en la informacion proporcionada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/stanfordnlp/stanza-sa)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
- [Repositorio de empaquetado huggingface-models](https://github.com/stanfordnlp/huggingface-models)
