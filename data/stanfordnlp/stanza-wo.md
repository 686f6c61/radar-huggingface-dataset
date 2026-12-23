# stanfordnlp/stanza-wo

## Resumen

Stanza-wo es el paquete de modelos de procesamiento del lenguaje natural de Stanza para el idioma wolof (codigo ISO `wo`), desarrollado por el Stanford NLP Group. Stanza es una biblioteca y coleccion de modelos entrenados para el analisis linguistico completo de texto crudo: tokenizacion, etiquetado morfosintactico (POS), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas (NER). Este repositorio concreto corresponde a la version 1.16.0 del modelo y expone la tarea de token-classification en el pipeline de Hugging Face.

El modelo resuelve la necesidad de herramientas linguisticas de calidad para el wolof, una lengua de la familia nigerocongolesa hablada principalmente en Senegal, Gambia y Mauritania, con escasos recursos computacionales en comparacion con idiomas de alta disponibilidad. Al estar integrado en la libreria Stanza, se puede usar directamente mediante su API de Python para construir pipelines de anotacion linguistica sin entrenamiento adicional.

Es relevante porque ofrece una solucion lista para produccion bajo licencia Apache 2.0 para un idioma de bajos recursos, lo que facilita la investigacion en linguistica computacional, la construccion de corpus anotados y el desarrollo de aplicaciones de procesamiento de texto en wolof.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales profundas especificas de Stanza (BiLSTM y modelos basados en transformers segun el componente); arquitectura exacta por componente no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los modelos Stanza se distribuyen en precision completa en formato PyTorch) |
| Idiomas soportados | wolof (`wo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (`.pt`) gestionados por la libreria Stanza |
| Tamano del repositorio | 2.8 GB |
| Version del modelo | 1.16.0 (tag `v1.16.0`) |
| Tarea en Hugging Face | token-classification |
| Libreria | stanza |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que combina tokenizacion, etiquetado POS, lematizacion, analisis de dependencias y NER en un pipeline modular. Cada componente se entrena de forma independiente con redes neuronales (historicamente BiLSTM con embeddings de palabras y caracteres, y en versiones recientes componentes basados en transformers). El modelo `stanza-wo` agrupa los modelos entrenados para wolof dentro de esta arquitectura.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La informacion disponible se limita a la version (1.16.0), el idioma y la licencia. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica que el contenido se sincroniza periodicamente con las versiones de Stanza.

## Capacidades

- Tokenizacion de texto en wolof.
- Etiquetado morfosintactico (POS tagging) y analisis morfologico.
- Lematizacion.
- Analisis de dependencias sintacticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- Integracion con la API de Python de Stanza y con el pipeline de Hugging Face para token-classification.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Anotacion linguistica de corpus en wolof: usar el pipeline de Stanza para generar automaticamente etiquetas POS, lemas y arboles de dependencias sobre textos en wolof, acelerando la creacion de corpus anotados para investigacion.
- Extraccion de entidades nombradas en documentos en wolof: aplicar el componente NER para identificar personas, organizaciones y lugares en noticias, documentos administrativos o redes sociales.
- Investigacion en linguistica computacional de bajos recursos: emplear el modelo como linea base para estudiar el comportamiento de tecnicas de NLP en una lengua con pocos datos, comparando resultados con otros idiomas.
- Preprocesamiento para busqueda y recuperacion de informacion: tokenizar y lematizar texto en wolof para normalizar consultas y documentos antes de indexarlos en un motor de busqueda.
- Analisis de dependencias para estudios sintacticos: utilizar el parser para obtener estructuras sintacticas y analizar patrones gramaticales del wolof en corpus academicos.
- Construccion de herramientas educativas de wolof: integrar el analisis morfologico y sintactico en aplicaciones de aprendizaje de idioma que muestren la estructura gramatical de frases.
- Enriquecimiento de datos para entrenamiento de modelos mayores: generar anotaciones automaticas en wolof que sirvan como datos debilmente supervisados para otros modelos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2.8 GB, por lo que se recomienda al menos 4 GB de RAM para cargar todos los componentes en memoria durante la inferencia.
- Inferencia en CPU viable para procesamiento por lotes de volumen moderado; no requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) acelera la inferencia, aunque no es imprescindible.
- Cabe en GPU de consumo (cualquier RTX o GTX con suficiente VRAM) y en entornos sin GPU.
- Opciones de despliegue: libreria Stanza en Python (metodo principal), pipeline de Hugging Face para token-classification. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-wo | Wolof | Pipeline linguistico completo (tokenizacion, POS, lemas, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| spaCy para wolof | Wolof | Pipeline linguistico (POS, dependencias, NER) | MIT (libreria) | No hay modelo oficial de wolof en spaCy; no disponible |
| UDPipe para wolof | Wolof | Tokenizacion, POS, lemas, dependencias | Apache 2.0 / modelos UD | Repositorio Universal Dependencies (disponibilidad de modelo wolof no confirmada) |
| Modelos NER especificos para wolof en Hugging Face | Wolof | NER | Variable | Busqueda en Hugging Face; no disponible comparativa concreta |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para wolof; no debe esperarse buen rendimiento en otros idiomas.
- Al ser un modelo de bajos recursos, la cobertura y precision pueden ser inferiores a las de idiomas con mas datos de entrenamiento.
- Riesgo de errores en tokenizacion, POS y NER sobre texto informal, dialectos o dominios alejados del corpus de entrenamiento.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de Stanza y los datos de entrenamiento subyacentes.
- El repositorio se actualiza automaticamente; fijar la version (`v1.16.0`) para reproducibilidad en produccion.
- No se documentan sesgos especificos, pero como todo modelo entrenado con datos reales puede reflejar sesgos del corpus utilizado.
- El tamano del repositorio (2.8 GB) puede ser elevado para entornos con restricciones de almacenamiento o memoria.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-wo
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
