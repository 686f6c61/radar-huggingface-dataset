# stanfordnlp/stanza-hu

## Resumen

Stanza-hu es el paquete de modelos de procesamiento del lenguaje natural para hungaro del proyecto Stanza, desarrollado por el grupo Stanford NLP de la Universidad de Stanford. No es un modelo generativo de lenguaje, sino un conjunto de modelos de etiquetado de tokens (token-classification) que cubren tareas de la tuberia linguistica clasica: segmentacion de frases, tokenizacion, lematizacion, etiquetado morfosintactico (POS y rasgos morfologicos), analisis de dependencias y reconocimiento de entidades nombradas (NER).

La relevancia de este paquete radica en que ofrece una tuberia completa y lista para usar en hungaro, un idioma de la familia ugrofinesa con morfologia aglutinante compleja, mediante la libreria Stanza (construida sobre PyTorch). El repositorio ocupa 5,5 GB, lo que refleja la inclusion de multiples modelos neuronales y recursos linguisticos para las distintas capas del analisis. La version documentada es la 1.16.0.1 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales profundas para etiquetado de tokens y analisis de dependencias (tuberia Stanza sobre PyTorch); arquitectura concreta por tarea no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases; depende de la configuracion de la tuberia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hungaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de la libreria Stanza (PyTorch); no disponible el detalle de ficheros concretos |

## Arquitectura y entrenamiento

Stanza es una coleccion de herramientas de analisis linguistico que encadena modelos neuronales para transformar texto crudo en analisis sintactico y reconocimiento de entidades. En el caso de hungaro, el paquete incluye modelos especializados para tokenizacion, segmentacion de frases, lematizacion, etiquetado POS y morfologico, analisis de dependencias y NER. La libreria se apoya en PyTorch y los modelos se sirven a traves de la propia libreria Stanza.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion de los corpus utilizados, ni si se emplearon tecnicas de ajuste como RLHF o DPO (en cualquier caso, no aplicables a un modelo discriminativo de etiquetado). Tampoco se documentan innovaciones tecnicas especificas en la informacion disponible. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la version 1.16.0.1 esta etiquetada en el propio repositorio.

## Capacidades

- Tokenizacion y segmentacion de frases en hungaro.
- Lematizacion de palabras.
- Etiquetado morfosintactico (POS) y de rasgos morfologicos.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo a analisis linguistico completo mediante la tuberia de Stanza.
- Soporte multilingue limitado al hungaro en este paquete concreto (Stanza como proyecto cubre muchos idiomas, pero este repositorio es solo para hu).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Analisis linguistico de corpus en hungaro: el paquete permite procesar textos en hungaro para obtener POS, lemas y arboles de dependencias, util en investigacion linguistica y corpus annotation.
- Extraccion de entidades nombradas en documentos hungaros: mediante el modulo NER se pueden identificar personas, organizaciones y lugares en textos administrativos o periodisticos.
- Normalizacion y preprocesado para busqueda y recuperacion: la lematizacion y el etiquetado POS permiten construir indices y consultas mas robustas en motores de busqueda para hungaro.
- Analisis de sentimiento y clasificacion de textos: las caracteristicas linguisticas extraidas (POS, lemas, dependencias) sirven como entrada para clasificadores posteriores en tareas de mineria de opiniones.
- Construccion de arboles sintacticos para sistemas de traduccion o resumen: el analisis de dependencias facilita el preprocesado de pipelines de traduccion automatica o resumen extractivo en hungaro.
- Anotacion asistida de corpus para entrenamiento de modelos: el paquete puede generar anotaciones automaticas que luego se revisan manualmente, acelerando la creacion de datasets etiquetados en hungaro.
- Analisis de documentos legales o administrativos: la segmentacion de frases y el etiquetado morfologico ayudan a estructurar y analizar textos largos en hungaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio (5,5 GB) incluye todos los modelos y recursos del paquete, pero la memoria en tiempo de ejecucion depende de la tarea y del modelo concreto cargado.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU con PyTorch; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible la confirmacion explicita; al ser modelos de etiquetado de tokens de tamano moderado, es habitual que quepan en GPU de consumo, pero no se aporta dato concreto.
- Opciones de despliegue: libreria Stanza (PyTorch). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanza-hu | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (stanfordnlp/stanza-hu) |
| Modelos alternativos de NLP para hungaro (p. ej. spaCy hu, UDPipe) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus linguisticos, puede heredar sesgos de las fuentes utilizadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los modelos de etiquetado pueden producir anotaciones erroneas en texto ambiguo o fuera de dominio.
- Limitaciones de contexto o idioma: el paquete esta restringido al hungaro; no cubre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveats para produccion: el repositorio ocupa 5,5 GB y se actualiza automaticamente; conviene fijar la version (v1.16.0.1) para reproducibilidad. La model card no detalla el rendimiento por tarea ni los requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hu
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
