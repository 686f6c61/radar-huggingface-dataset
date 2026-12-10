# stanfordnlp/stanza-es

## Resumen

Stanza-es es el paquete de modelos linguisticos de Stanza para el espanol, desarrollado por el Stanford NLP Group. No se trata de un unico modelo generativo, sino de una coleccion de modelos de analisis linguistico (tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades nombradas) entrenados especificamente para el castellano. Forma parte del ecosistema Stanza, una libreria de procesamiento del lenguaje natural que ofrece pipelines de analisis linguistico completos para mas de 70 idiomas.

El paquete se distribuye como un repositorio de 43,2 GB que contiene los pesos de los distintos componentes del pipeline. Cada componente es una red neuronal (tipicamente BiLSTM con embeddings contextuales) entrenada sobre corpus anotados de espanol. La version actual es la 1.16.0, con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en que proporciona un pipeline de analisis linguistico listo para produccion en espanol, con componentes que cubren desde la segmentacion de oraciones hasta la extraccion de entidades, todo ello bajo una API unificada y con pesos abiertos. Es especialmente util para tareas de procesamiento estructurado de texto donde no se necesita un modelo generativo sino anotaciones linguisticas precisas y deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales (BiLSTM con embeddings contextuales) por componente: tokenizacion, POS, lematizacion, dependencias y NER |
| Parametros totales | no disponible (repositorio de 43,2 GB con multiples componentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propietarios de Stanza (no safetensors ni GGUF; se cargan via la libreria stanza) |

## Arquitectura y entrenamiento

Stanza combina varios modelos neuronales en un pipeline secuencial. El texto bruto pasa primero por un tokenizador y segmentador de oraciones, despues por un etiquetador de POS y lematizador, y finalmente por un analizador de dependencias y un reconocimiento de entidades nombradas. Cada componente se entrena de forma independiente sobre corpus anotados (como Universal Dependencies y OntoNotes para el espanol) y se serializa por separado dentro del repositorio.

Los modelos utilizan arquitecturas BiLSTM con embeddings de palabras y caracteres, y en versiones recientes incorporan representaciones contextuales. El entrenamiento se realiza sobre los treebanks y corpus de NER disponibles para el espanol en el ecosistema Stanza. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que no son tecnicas aplicables a este tipo de modelos de etiquetado.

## Capacidades

- Tokenizacion y segmentacion de oraciones en espanol.
- Etiquetado morfosintactico (POS tagging) con etiquetas Universal Dependencies.
- Lematizacion de formas verbales, nominales y adjetivales.
- Analisis de dependencias sintacticas (parse trees).
- Reconocimiento de entidades nombradas (NER): personas, organizaciones, lugares y otras categorias.
- Procesamiento por lotes de grandes volumenes de texto.
- Integracion con la API de Stanza y con spaCy mediante el wrapper correspondiente.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos: el componente NER identifica personas, organismos y localizaciones en contratos y expedientes, permitiendo indexar y clasificar documentacion de forma automatica.
- Analisis sintactico para investigacion linguistica: los arboles de dependencias generados permiten estudiar estructuras gramaticales en corpus de espanol a gran escala.
- Normalizacion y preprocesamiento de texto para pipelines de NLP: la tokenizacion y lematizacion sirven como paso previo a tareas de clasificacion, busqueda o clustering sobre texto en castellano.
- Construccion de indices de busqueda morfologica: la lematizacion permite que una busqueda por "corriendo" encuentre documentos que contengan "correr", mejorando la recuperacion de informacion.
- Anonimizacion de datos personales: el NER detecta nombres de personas y organizaciones en textos para su posterior enmascaramiento, util en cumplimiento de RGPD.
- Analisis de sentimiento y opinion a nivel de aspecto: el etiquetado POS y las dependencias ayudan a identificar sujetos y modificadores en resenas de productos o servicios.
- Enriquecimiento de corpus para entrenamiento de otros modelos: las anotaciones linguisticas generadas pueden usarse como caracteristicas adicionales o como datos debilmente etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa 43,2 GB en disco, aunque en inferencia solo se cargan los componentes necesarios para el pipeline configurado.
- La inferencia es ligera en VRAM: los modelos BiLSTM son pequenos comparados con LLMs; es viable ejecutarlos en CPU para volumenes moderados.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para procesamiento por lotes; una RTX 3060 o superior acelera notablemente el throughput.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (CPU-only).
- Opciones de despliegue: la libreria `stanza` de Python es la via principal; tambien puede integrarse mediante el wrapper de spaCy. No soporta vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- La latencia depende del componente y del hardware; en CPU se procesan decenas de frases por segundo, y en GPU el throughput escala con el tamano del lote.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| stanfordnlp/stanza-es | Pipeline linguistico (tokenizacion, POS, NER, dependencias) | es | Apache 2.0 | Pesos Stanza | no aplica |
| spaCy es_core_news_lg | Pipeline linguistico (POS, NER, dependencias) | es | MIT | Pesos spaCy | no aplica |
| Freeling | Analizador linguistico | Multiples (incl. es) | AGPL / comercial | Binario | no aplica |
| UDPipe | Pipeline linguistico | Multiples (incl. es) | CC BY-NC-SA (modelos) | Pesos UDPipe | no aplica |

Stanza-es se distingue por su integracion con el ecosistema Stanford NLP y por ofrecer un pipeline completo bajo licencia Apache 2.0, lo que facilita su uso comercial frente a alternativas con licencias mas restrictivas como UDPipe.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre, responder preguntas ni mantener conversaciones.
- El rendimiento depende de la calidad y el dominio de los corpus de entrenamiento; puede degradarse en textos muy informales, jerga o dominios especializados.
- El NER puede fallar en entidades poco frecuentes o en textos con ortografia no estandar.
- Solo soporta espanol; no es multilingue.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las licencias de los corpus subyacentes utilizados en el entrenamiento.
- El repositorio es grande (43,2 GB); la descarga y el almacenamiento requieren planificacion en entornos con recursos limitados.
- No dispone de mecanismos de calibracion de confianza documentados en la informacion disponible, por lo que las predicciones deben validarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-es
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
