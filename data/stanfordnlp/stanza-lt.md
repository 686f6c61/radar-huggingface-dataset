# stanfordnlp/stanza-lt

## Resumen

Stanza-lt es el paquete de modelos de procesamiento del lenguaje natural para lituano del proyecto Stanza, desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas de analisis linguistico que cubre desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades, y este repositorio concreto contiene los pesos entrenados especificamente para el lituano (codigo de idioma `lt`).

El modelo se distribuye como un pipeline de token-classification dentro de la libreria Stanza y esta pensado para tareas de anotacion linguistica: segmentacion de frases y palabras, lematizacion, etiquetado morfosintactico (POS), analisis de dependencias y reconocimiento de entidades nombradas. No es un modelo generativo ni un LLM, sino un conjunto de modelos especializados que se ejecutan de forma encadenada.

Es relevante para investigadores y desarrolladores que necesiten procesar corpus en lituano con anotaciones linguisticas de calidad, un idioma de bajos recursos para el que las alternativas comerciales son escasas. La licencia Apache 2.0 y su integracion en el ecosistema Stanza lo hacen adecuado tanto para investigacion como para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias, NER) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada etapa (tokenizacion, etiquetado POS, lematizacion, analisis de dependencias y NER) se resuelve con modelos neuronales independientes que se encadenan. La libreria esta disenada para ofrecer analisis linguistico de extremo a extremo partiendo de texto crudo, y los modelos se entrenan sobre treebanks y corpus anotados del idioma correspondiente.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que indica que los pesos se empaquetan de forma estandarizada a partir del modelo oficial de Stanza para lituano.

## Capacidades

- Segmentacion de texto en frases y palabras (tokenizacion).
- Etiquetado morfosintactico (POS tagging) para lituano.
- Lematizacion de formas superficiales.
- Analisis sintactico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multimodales.
- No soporta tool calling ni razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas al lituano en este repositorio.

## Casos de uso

- Anotacion de corpus linguisticos en lituano: el pipeline permite generar arboles de dependencias y etiquetas POS para corpus de investigacion de forma automatizada.
- Construccion de pipelines de NLP para lituano: sirve como capa de preprocesamiento (tokenizacion, lematizacion) antes de tareas posteriores como clasificacion o busqueda.
- Extraccion de entidades en documentos lituanos: el modulo NER identifica personas, organizaciones y lugares en textos administrativos o periodisticos.
- Analisis morfologico para diccionarios y herramientas lexicograficas: la lematizacion y el POS tagging facilitan la construccion de indices y concordancias.
- Enriquecimiento de motores de busqueda en lituano: la lematizacion mejora la coincidencia entre consultas y documentos al normalizar formas flexionadas.
- Investigacion en linguistica computacional: permite comparar el rendimiento de modelos neuronales de analisis sintactico en un idioma de bajos recursos.
- Preprocesamiento para sistemas de traduccion o resumen: la segmentacion y el analisis sintactico aportan estructura a pipelines que trabajan con lituano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de los modelos neuronales del pipeline, que la model card no detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el pipeline de Stanza puede ejecutarse en CPU, aunque el rendimiento en GPU no esta documentado en la informacion disponible.
- Opciones de despliegue: libreria Stanza (Python) y su integracion con Hugging Face; no se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-lt | lituano | Pipeline linguistico (POS, dependencias, NER) | Apache 2.0 | Hugging Face (stanfordnlp) |
| Otros paquetes Stanza por idioma | multi-idioma | Pipeline linguistico | Apache 2.0 | Hugging Face (stanfordnlp) |
| Modelos especificos de lituano (p. ej. variantes de spaCy o UDPipe) | lituano | Pipeline linguistico | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en lituano; no cubre otros idiomas.
- No es un modelo generativo: no puede responder preguntas ni producir texto libre.
- Posibles sesgos derivados de los corpus de entrenamiento, cuya composicion no se detalla.
- Riesgo de errores en textos con ortografia no estandar, jerga o dominios alejados del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes si se redistribuyen los pesos.
- El repositorio ocupa 8,6 GB, lo que puede complicar su despliegue en entornos con almacenamiento limitado.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lt
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
