# stanfordnlp/stanza-eu

## Resumen

Stanza-eu es el paquete de modelos de procesamiento del lenguaje natural para euskera (codigo ISO `eu`) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No se trata de un unico modelo generativo, sino de una coleccion de modelos especializados de analisis linguistico que cubren la cadena completa de procesamiento: tokenizacion, analisis morfologico, lematizacion, etiquetado de partes de la oracion (POS), analisis de dependencias y reconocimiento de entidades nombradas (NER). El repositorio se distribuye con la etiqueta `token-classification` y esta pensado para ser consumido a traves de la libreria Python `stanza`.

El modelo resuelve el problema del analisis gramatical y estructural de textos en euskera, una lengua aglutinante y de morfologia compleja para la que existen pocos recursos NLP de calidad. Su relevancia radica en que ofrece una pipeline preentrenada y lista para usar en una lengua de bajos recursos, con licencia Apache 2.0 que permite uso comercial sin restricciones. La version publicada corresponde a la release 1.16.0 del proyecto Stanza y el repositorio ocupa 4,1 GB, reflejando que contiene multiples submodelos y vocabularios.

A diferencia de los LLM generativos, Stanza-eu no produce texto libre: es un conjunto de clasificadores y etiquetadores entrenados para tareas linguisticas discretas. Esto lo hace adecuado para tareas de preprocesamiento, anotacion de corpus y construccion de pipelines de NLP clasico, no para generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales recurrentes (BiLSTM) con embeddings contextuales, segun la pipeline de Stanza; no disponible el detalle exacto por submodelo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Euskera (`eu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Stanza (`.pt`), cargados via libreria `stanza`; no disponible en safetensors ni GGUF |
| Tamano del repositorio | 4,1 GB |
| Version del modelo | 1.16.0 |
| Pipeline declarada | token-classification |
| Libreria | stanza |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que combina tokenizacion basada en reglas y modelos neuronales, seguida de una pipeline de etiquetado con redes BiLSTM y embeddings contextuales para las tareas de POS, morfologia, lematizacion, dependencias y NER. Cada tarea se entrena como un clasificador independiente sobre corpus anotados. El modelo para euskera se entrena sobre los treebanks y corpus disponibles en Universal Dependencies y otros recursos anotados para la lengua.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). La innovacion principal del proyecto es la integracion de una pipeline completa y multilingue con modelos especificos por idioma, mantenida de forma automatica mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenizacion de texto en euskera.
- Segmentacion en frases y oraciones.
- Analisis morfologico y etiquetado de partes de la oracion (POS tagging).
- Lematizacion.
- Analisis de dependencias sintacticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al euskera en este paquete concreto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion linguistica de corpus en euskera: util para investigadores que necesitan generar treebanks o corpus etiquetados con POS, lemas y dependencias de forma automatica antes de revision manual.
- Preprocesamiento para pipelines de NLP: servir como primer eslabon (tokenizacion, lematizacion, NER) en sistemas de busqueda, indexacion o analisis de texto en euskera.
- Extraccion de entidades nombradas en documentos: identificar personas, organizaciones y lugares en textos administrativos o periodisticos en euskera para tareas de enriquecimiento de datos.
- Analisis sintactico para educacion linguistica: generar arboles de dependencias que ayuden a estudiantes o docentes a visualizar la estructura gramatical de oraciones en euskera.
- Normalizacion y lematizacion en motores de busqueda: reducir variantes morfologicas del euskera a su lema para mejorar la recuperacion de documentos.
- Construccion de datasets supervisados: usar las etiquetas del modelo como preetiquetado (weak supervision) para acelerar el entrenamiento de modelos propios en euskera.
- Analisis de opinion o mineria de textos: combinar POS y NER con reglas para extraer sujetos y objetos en resenas o noticias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio de 4,1 GB incluye todos los submodelos, pero la carga en memoria de la pipeline completa suele requerir del orden de varios GB de RAM.
- GPU recomendadas: no disponible; el modelo puede ejecutarse en CPU para volumenes moderados y en GPU consumer (por ejemplo, RTX 3060 o superiores) si se procesan lotes grandes.
- Cabe en GPU consumer: si, siempre que se disponga de RAM/VRAM suficiente para cargar los submodelos; no se especifica el minimo exacto.
- Opciones de despliegue: libreria Python `stanza` (unico metodo documentado); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-eu | Euskera | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Pesos Stanza (`.pt`) | Hugging Face |
| spaCy (modelos `xx` o especificos) | Multiples, cobertura de euskera limitada | Tokenizacion, POS, dependencias, NER | MIT (libreria) / modelos con licencias propias | Propietario spaCy | pip / web |
| UDPipe (modelos Universal Dependencies) | Multiples, incluye euskera | Tokenizacion, POS, lemas, dependencias | Modelos derivados de UD (varia) | Propietario UDPipe | Web / descarga |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a cobertura, licencia y formato.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni responde preguntas; usarlo para generacion produciria resultados invalidos.
- Cobertura limitada al euskera; no procesa otras lenguas.
- Posibles sesgos heredados de los corpus de entrenamiento (Universal Dependencies y otros), con dominio y genero no documentados.
- Riesgo de errores en textos ruidosos, dominios especializados o lenguaje informal no representado en el corpus de entrenamiento.
- Sin datos publicos de benchmarks que permitan estimar su precision en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- El repositorio es grande (4,1 GB) y la carga de la pipeline completa puede ser costosa en entornos con poca memoria.
- La fecha de actualizacion del repositorio (2026) no implica necesariamente reentrenamiento; el versionado corresponde a la release de Stanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-eu
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
- Universal Dependencies (corpus de referencia): https://universaldependencies.org
