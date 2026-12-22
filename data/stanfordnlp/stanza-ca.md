# stanfordnlp/stanza-ca

## Resumen

Stanza-ca es el paquete de modelos de procesamiento del lenguaje natural para catalan desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No es un unico modelo, sino una coleccion de modelos neuronales que cubren toda la cadena de analisis linguistica: tokenizacion, etiquetado de partes de la oracion (POS), lematizacion, analisis morfologico, analisis de dependencias y reconocimiento de entidades nombradas (NER). La version empaquetada en este repositorio es la 1.16.0.

El pipeline expuesto en Hugging Face es `token-classification` y el modelo esta entrenado exclusivamente para catalan (`ca`). Su relevancia radica en que ofrece un analizador linguistico completo, listo para produccion, con licencia Apache 2.0 y una API de Python sencilla, lo que lo hace adecuado tanto para investigacion linguistica como para sistemas de extraccion de informacion y procesamiento de texto en catalan.

El repositorio ocupa 5.4 GB, lo que refleja que contiene los pesos de todos los componentes del pipeline (no solo un clasificador de tokens). El modelo se publica bajo licencia Apache 2.0 y se distribuye a traves de la libreria `stanza`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal multi-componente de Stanza (tokenizador, POS tagger, lematizador, dependency parser, NER) basado en redes neuronales; la arquitectura concreta de cada componente no se detalla en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Catalan (`ca`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos nativos de Stanza (no se indica safetensors ni GGUF en la informacion disponible) |

## Arquitectura y entrenamiento

Stanza es una coleccion de herramientas neuronales para analisis linguistico. El paquete `stanza-ca` agrupa los modelos especificos para catalan que cubren la cadena completa de procesamiento: segmentacion de frases y palabras, etiquetado POS, analisis morfologico, lematizacion, analisis de dependencias sintacticas y reconocimiento de entidades nombradas. Cada componente es un modelo neuronal independiente entrenado sobre corpus anotados en catalan.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia arquitectura de Stanza. El modelo se versiona como 1.16.0 y se actualiza periodicamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenizacion y segmentacion de texto en catalan.
- Etiquetado de partes de la oracion (POS tagging).
- Lematizacion y analisis morfologico.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en catalan exclusivamente.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de entidades en documentos catalanes: el componente NER permite identificar personas, organizaciones y lugares en contratos, noticias o informes administrativos en catalan.
- Analisis sintactico para investigacion linguistica: el dependency parser facilita el estudio de estructuras gramaticales en corpus catalanes.
- Normalizacion y lematizacion en pipelines de busqueda: el lematizador permite indexar documentos catalanes reduciendo variantes morfologicas a su lema.
- Etiquetado POS para corpus anotados: util para construir o ampliar corpus de entrenamiento en catalan con anotacion automatica.
- Preprocesamiento para modelos downstream: la tokenizacion y segmentacion de Stanza sirven como paso previo a sistemas de clasificacion o traduccion automatica en catalan.
- Analisis de opinion o mineria de texto en catalan: combinando POS y dependencias se pueden extraer patrones sintacticos para tareas de extraccion de aspectos y opiniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 5.4 GB en disco, lo que da una referencia del espacio necesario para almacenar los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: la libreria `stanza` de Python (instalacion via pip) es el metodo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, Stanza compite con otras herramientas de analisis linguistico para catalan como spaCy (con modelos en catalan) o UDPipe, pero no se aportan cifras de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para catalan; no soporta otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion, aunque al ser un analizador linguistico discriminativo el riesgo de alucinacion generativa no aplica del mismo modo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes, no detalladas en la informacion disponible.
- No se especifican limitaciones de longitud de contexto; el comportamiento en textos muy largos no esta documentado.
- El repositorio es grande (5.4 GB), lo que puede suponer un coste de almacenamiento y descarga relevante en despliegues con recursos limitados.
- La arquitectura y los parametros exactos de cada componente no estan detallados en la informacion disponible, lo que dificulta estimar requisitos de computo con precision.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ca
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
