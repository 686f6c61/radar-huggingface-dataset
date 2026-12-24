# stanfordnlp/stanza-lij

## Resumen

Stanza-lij es el paquete de modelos de procesamiento linguistico de Stanza para el ligur (codigo ISO 639-3 `lij`), un idioma romanico minoritario hablado en Liguria (noroeste de Italia) y en comunidades como Monaco. Lo desarrolla el grupo Stanford NLP de la Universidad de Stanford y se distribuye como un repositorio autoempaquetado de la libreria Stanza, orientado a tareas de analisis linguistico sobre texto crudo.

El modelo cubre el pipeline clasico de Stanza: segmentacion de frases, tokenizacion, analisis morfologico (partes de la oracion y rasgos), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas, todo dentro de un mismo paquete de 2,6 GB. Su relevancia practica es que el ligur carece de herramientas NLP de calidad y Stanza ofrece una solucion mantenida, con versiones etiquetadas (la actual es 1.16.0) y licencia Apache 2.0.

La ficha se publica como `token-classification` en el Hub, pero el uso real es el pipeline completo de Stanza, que carga decenas de submodelos (uno por componente y por variedad linguistica) en lugar de una unica red de clasificacion de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales de Stanza: tokenizadores y etiquetadores secuenciales basados en BiLSTM con atencion (tokenization, POS, feats, lemma, depparse, NER) |
| Parametros totales | No disponible (el repositorio pesa 2,6 GB y agrupa multiples submodelos; no se publica el numero exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada por frase; no se especifica limite de tokens) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en el formato nativo de Stanza) |
| Idiomas soportados | Ligur (`lij`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Stanza (`.pt` PyTorch empaquetados en el repositorio del modelo) |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de analisis linguistico que, en su version neuronal actual, emplea una arquitectura de tipo BiLSTM con atencion y mecanismos de etiquetado secuencial condicional para cada tarea del pipeline. El paquete `stanza-lij` contiene los modelos entrenados especificamente para el ligur: tokenizacion, prediccion de partes de la oracion y rasgos morfologicos, lematizacion, analisis sintactico de dependencias y reconocimiento de entidades nombradas. Los componentes se entrenan por separado y se encadenan en tiempo de inferencia.

La model card no proporciona detalle sobre el corpus de entrenamiento (tamano, fuentes, composicion), el numero de tokens vistos ni si se emplearon tecnicas de ajuste adicional (por ejemplo RLHF o DPO), conceptos que, por otra parte, no aplican a este tipo de modelos linguisticos. La informacion disponible se limita a la version del paquete (1.16.0, etiquetada como `v1.16.0` en el repositorio) y a la fecha de actualizacion de la tarjeta (20 de diciembre de 2026), generada automaticamente mediante `hugging_stanza.py` desde el repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Segmentacion de frases y tokenizacion del texto en ligur.
- Etiquetado morfologico: partes de la oracion (POS) y rasgos morfologicos (genero, numero, tiempo, etc., segun lo contemplado para el idioma).
- Lematizacion de formas ligures a su lema.
- Analisis sintactico de dependencias (depparse) y relaciones entre tokens.
- Reconocimiento de entidades nombradas (NER), segun los submodelos incluidos en el paquete.
- Procesamiento de texto crudo de extremo a extremo a traves de la libreria Stanza.
- No es un modelo generativo: no realiza dialogo, resumen, traduccion ni tool calling.
- No soporta modo de pensamiento ni razonamiento multi-paso; es un analizador linguistico puramente predictivo.

## Casos de uso

- Analisis morfosintactico de corpus ligures en investigacion: el paquete permite etiquetar POS, rasgos y lemas de textos historicos o contemporaneos en ligur para estudios linguisticos y de variacion dialectal, tareas para las que apenas existen herramientas disponibles.
- Construccion de treebanks y anotacion asistida: los resultados de depparse y POS pueden usarse como preanotacion para revision humana en proyectos de corpus sintacticos de lenguas romanicas minoritarias.
- Procesamiento de documentos administrativos o locales en ligur: tokenizacion y analisis basico en aplicaciones de busqueda, indexacion y extraccion de informacion sobre textos en esta lengua.
- Extraccion de entidades en textos periodicos o literarios ligures: el componente NER ayuda a localizar personas, lugares y organizaciones en un idioma sin otros modelos publicos comparables.
- Aplicaciones educativas y de aprendizaje de idiomas: lematizacion y etiquetado morfologico para construir ejercicios de gramatica o glosarios automaticos de ligur.
- Integracion en pipelines multilingues con Stanza: al usar la misma API que el resto de idiomas de Stanza, se puede incorporar el ligur junto a italiano o frances en flujos de analisis comparado sobre textos de la region de Liguria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de precision, recall o F1 para POS, depparse o NER en ligur, ni comparaciones con otros sistemas. Tampoco se detallan tiempos de inferencia o throughput. Cualquier cifra de rendimiento requeriria evaluacion propia sobre un conjunto anotado de ligur.

## Requisitos de hardware

- El repositorio completo ocupa 2,6 GB en disco; la carga en memoria de todos los submodelos de Stanza puede situarse en un rango similar, aunque no se publica una cifra exacta de VRAM.
- La inferencia puede ejecutarse en CPU, dado el tamano moderado de cada submodelo BiLSTM, aunque los tiempos por frase seran mayores que en GPU.
- Cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; tambien en GPU de datacenter (A100, H100) sin aprovechar su capacidad, al no tratarse de un modelo de gran escala.
- Opciones de despliegue: la libreria Stanza (Python) es la via nativa. No hay versiones GGUF, llama.cpp, Ollama, vLLM ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| stanfordnlp/stanza-lij | Ligur (`lij`) | Pipeline linguistico Stanza (tokenizacion, POS, lemas, depparse, NER) | Apache 2.0 | Hugging Face, libreria Stanza | Paquete especifico para ligur, version 1.16.0 |
| Otros paquetes Stanza (por ejemplo `it`, `fr`) | Italiano, frances | Misma arquitectura Stanza | Apache 2.0 | Hugging Face, libreria Stanza | Mismo framework, distinto idioma; no son intercambiables para ligur |
| Modelos especificos de ligur en Universal Dependencies | Ligur | Anotacion de treebank, no modelo desplegable | Variable | Repositorios UD | No es un paquete de inferencia equivalente |
| Modelos generativos multilingues (por ejemplo de familias tipo BLOOM, Llama) | Multiples, con cobertura limitada del ligur | LLM generativos | Variable | Hugging Face | No realizan analisis morfosintactico comparable; no disponibles como alternativa directa de NLP linguistico para `lij` |

No se dispone de una comparativa numerica de rendimiento entre el paquete de ligur de Stanza y otras herramientas, ya que no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El ligur es una lengua minoritaria con recursos limitados; la cobertura y la calidad de los modelos dependen de los datos de entrenamiento disponibles, que no se detallan en la tarjeta.
- No es un modelo generativo: no debe usarse para preguntas y respuestas, generacion de texto, traduccion ni agentes.
- La etiqueta del Hub es `token-classification`, pero el paquete agrupa multiples submodelos; cargarlo requiere la libreria Stanza y sus dependencias.
- El repositorio se actualizo por ultima vez en diciembre de 2026 segun la tarjeta, pero la version del paquete es 1.16.0; conviene verificar la compatibilidad con la version instalada de Stanza.
- Los pesos estan en formato nativo PyTorch de Stanza; no hay cuantizaciones oficiales ni versiones optimizadas para despliegue ligero.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existen errores de etiquetado que pueden propagarse entre componentes del pipeline (por ejemplo, una tokenizacion incorrecta afecta a POS y depparse).
- La licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, siempre que se cumplan sus condiciones de aviso.
- No se han publicado sesgos conocidos ni advertencias especificas en la informacion disponible; en lenguas minoritarias es recomendable validar los resultados sobre datos del dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-lij
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
