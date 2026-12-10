# stanfordnlp/stanza-sme

## Resumen

Stanza-sme es el paquete de modelos linguisticos de Stanza para el sami septentrional (North Sami, codigo ISO 639-3 `sme`), una lengua urálica hablada por unas 20.000-25.000 personas en el norte de Noruega, Suecia y Finlandia. Lo desarrolla el grupo Stanford NLP y forma parte de la suite Stanza, una coleccion de herramientas de analisis linguistico (tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades) que cubre mas de 70 idiomas.

El repositorio contiene los pesos del pipeline de procesamiento para esta lengua concreta, etiquetado en Hugging Face como `token-classification` y pensado para usarse a traves de la libreria `stanza` (version 1.16.0). No es un modelo generativo ni un LLM: es un conjunto de modelos discriminativos especializados en anotacion linguistica, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que el sami septentrional es una lengua de bajos recursos con pocas herramientas NLP disponibles. Stanza ofrece un pipeline preentrenado y reproducible para esta lengua, lo que facilita tareas de preservacion linguistica, investigacion academica y construccion de corpus anotados. El tamano del repositorio (2,5 GB) refleja que incluye varios modelos (tokenizador, etiquetador, lematizador, parser y NER) empaquetados conjuntamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza basado en redes neuronales (BiLSTM y/o transformers segun el componente del pipeline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sami septentrional (`sme`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch empaquetados para la libreria `stanza` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura modular: cada tarea del pipeline (segmentacion de frases, tokenizacion, lematizacion, etiquetado POS, morfologia, dependencias y NER) se resuelve con un modelo neuronal independiente. Historicamente Stanza combino capas BiLSTM con embeddings de palabras y caracteres, y en versiones recientes incorpora modelos basados en transformers multilingues para lenguas con pocos datos. La model card no detalla la configuracion exacta de cada componente para `sme`.

El entrenamiento se realiza sobre treebanks y corpus anotados disponibles para el sami septentrional, principalmente los del proyecto Universal Dependencies (treebank GiellaLT/UDPipe para sami) y recursos de NER cuando existen. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. El paquete se regenera automaticamente con `hugging_stanza.py` en el repositorio `stanfordnlp/huggingface-models`, lo que garantiza reproducibilidad de la version (v1.16.0).

## Capacidades

- Tokenizacion y segmentacion de frases en texto en sami septentrional.
- Etiquetado gramatical (POS) y rasgos morfologicos.
- Lematizacion.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER), cuando el modelo correspondiente esta incluido en el paquete.
- Procesamiento por lotes sobre grandes volumenes de texto mediante la API de Stanza.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un pipeline de anotacion linguistica.

## Casos de uso

- Construccion de corpus anotados para investigacion linguistica del sami septentrional: el pipeline permite generar anotaciones POS, morfologicas y sintacticas de forma automatica sobre textos nuevos, acelerando la creacion de recursos para una lengua de bajos recursos.
- Preservacion y documentacion linguistica: digitalizacion y anotacion de textos historicos o literatura en sami, facilitando su consulta y estudio con metadatos gramaticales.
- Busqueda y extraccion de informacion en textos en sami: el analisis de dependencias y el NER permiten indexar entidades y relaciones en colecciones documentales.
- Ensenanza de la lengua: generacion de analisis gramaticales automaticos para materiales didacticos o herramientas de aprendizaje asistido.
- Preprocesamiento para pipelines de traduccion automatica: la lematizacion y el etiquetado POS sirven como etapa previa en sistemas de traduccion entre sami y otras lenguas.
- Investigacion comparativa urálica: uso del pipeline como referencia estandarizada para estudios tipologicos y comparativos entre lenguas de la familia.
- Analisis de sentimiento o topicos en redes sociales y prensa en sami: como paso previo de normalizacion y anotacion linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de modelos discriminativos de tamano moderado, la inferencia puede ejecutarse en CPU, aunque no se especifican cifras.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA y suficiente memoria para el modelo seleccionado deberia funcionar.
- Cabe en GPU de consumo: probablemente si, dado el caracter no generativo del pipeline, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: libreria `stanza` (Python), con soporte opcional de GPU via PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-sme | sami septentrional | Pipeline de anotacion (Stanza) | Apache 2.0 | no disponible | Hugging Face, libreria stanza |
| GiellaLT / UDPipe | sami septentrional | Pipeline de anotacion | Varía (GPL/LGPL en muchos componentes) | no disponible | Repositorios GiellaLT, UDPipe |
| spaCy (modelos multilingues) | Multiples (no incluye sami de serie) | Pipeline de anotacion | MIT | no disponible | spaCy |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (`sme`); no es un modelo multilingue.
- Es un pipeline de anotacion, no un modelo generativo: no puede responder preguntas, generar texto ni razonar.
- El rendimiento depende de la calidad y cantidad de datos anotados disponibles para el sami septentrional, una lengua de bajos recursos; la precision puede ser inferior a la de lenguas con mas corpus.
- Riesgo de errores en la lematizacion y el etiquetado morfologico en variedades dialectales o textos con ortografia no estandar.
- La model card no documenta sesgos especificos ni evaluaciones de robustez.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero requiere mantener el aviso de licencia y no ofrece garantias.
- El repositorio (2,5 GB) incluye varios componentes; conviene verificar que el paquete descargado corresponde a la version 1.16.0 para reproducibilidad.
- No hay soporte documentado para formatos de cuantizacion ni para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-sme
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
- Universal Dependencies (treebanks para sami): https://universaldependencies.org
- GiellaLT (recursos linguisticos sami): https://giellalt.github.io
