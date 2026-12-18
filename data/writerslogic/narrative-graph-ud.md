# Writerslogic/narrative-graph-ud

## Resumen

Narrative Graph Universal Dependencies (narrative-graph-ud) es un conjunto de modelos linguisticos para cinco idiomas (aleman, espanol, frances, italiano y portugues) desarrollado por Writerslogic. No es un modelo generativo de lenguaje, sino una bateria de herramientas de analisis morfosintactico: tokenizador, lematizador, etiquetador de categoria gramatical (POS) y rasgos morfologicos, y analizador de dependencias sintacticas. Cada idioma se distribuye como un archivo independiente en formato propietario `.ngud` (version 1 del formato de Narrative Graph).

El modelo esta implementado como un perceptron promediado con analizador arc-hybrid, escrito en Rust puro, y se integra en el ecosistema Narrative Graph (`narrative_graph::ud::UdModel`) y Narrative Lens. Su relevancia radica en ofrecer parsing de dependencias y etiquetado UD con licencia permisiva para uso comercial en idiomas distintos del ingles, un nicho habitualmente cubierto por librerias con modelos mas pesados o con restricciones de licencia.

El repositorio ocupa aproximadamente 0,2 GB en total, con archivos por idioma que van desde los 25 MB del italiano hasta los 64,7 MB del portugues. No requiere GPU: son modelos estadisticos ligeros pensados para ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron promediado con analizador de dependencias arc-hybrid |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frase) |
| Tipos de cuantizacion | no aplica (formato `.ngud` propietario) |
| Idiomas soportados | aleman (de), espanol (es), frances (fr), italiano (it), portugues (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.ngud` (formato Narrative Graph, version 1) |

Desglose por archivo:

| Archivo | Idioma | Tamano (bytes) |
|---|---|---:|
| `de.ngud` | Aleman | 37.413.144 |
| `es.ngud` | Espanol | 59.082.436 |
| `fr.ngud` | Frances | 36.524.012 |
| `it.ngud` | Italiano | 25.089.711 |
| `pt.ngud` | Portugues | 64.716.144 |

## Arquitectura y entrenamiento

Cada archivo `.ngud` contiene un tokenizador, un lematizador, un etiquetador de POS y rasgos morfologicos, y un analizador de dependencias. El motor es un perceptron promediado (averaged perceptron) con un parser arc-hybrid, implementado en Rust dentro del crate `narrative_graph::ud::UdModel`. Se trata de un enfoque estadistico clasico, no neuronal, lo que explica su ligereza y su capacidad de ejecucion en CPU.

Los modelos se entrenaron sobre treebanks de Universal Dependencies release 2.19, filtrando aquellos cuya licencia no permite uso comercial o impone clausulas no-derivatives. En concreto, se excluyeron los treebanks italianos ISDT, VIT, ParTUT y PoSTWITA. La composicion por idioma es la siguiente: aleman con German-GSD; espanol con Spanish-AnCora y Spanish-GSD; frances con French-GSD, French-Sequoia (LGPL-LR), French-Rhapsodie y French-ParisStories; italiano con Italian-MarkIT, Italian-TWITTIRO, Italian-ParlaMint e Italian-Old; y portugues con Portuguese-Bosque, Portuguese-GSD, Portuguese-PetroGold, Portuguese-Porttinari y Portuguese-DANTEStocks.

Cada archivo registra sus treebanks de origen y sus licencias, consultables mediante `UdModel::provenance`. No se menciona en la documentacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo coherente con la naturaleza no generativa de estos modelos.

## Capacidades

- Tokenizacion de texto en los cinco idiomas soportados, con F1 de tokens entre 97,9 y 99,9 segun idioma y treebank.
- Lematizacion: asignacion de lema a cada token.
- Etiquetado de categoria gramatical (UPOS) y de ocho rasgos morfologicos: Case, Gender, Mood, Number, Person, PronType, Tense y VerbForm.
- Analisis de dependencias sintacticas (UAS y LAS) mediante parser arc-hybrid.
- Procesamiento por frase: la API `model.parse("...")` devuelve la estructura analizada de una oracion.
- Integracion en dos productos del mismo autor: la libreria Rust Narrative Graph y la CLI/paquete Node de Narrative Lens (opcion `--parser-model es.ngud` y `new ManuscriptContext().loadParser("es.ngud")`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agentes.

## Casos de uso

- Analisis gramatical de manuscritos en Narrative Lens: el modelo se carga como parser (`--parser-model es.ngud`) para que las reglas gramaticales de Narrative Lens funcionen en idiomas distintos del ingles, aplicando correccion o diagnostico sobre textos en espanol, frances, aleman, italiano o portugues.
- Extraccion de estructuras sintacticas en pipelines de procesamiento de lenguaje natural: obtener arboles de dependencias y etiquetas UPOS/rasgos para alimentar tareas posteriores como extraccion de relaciones o analisis de estilo, con un coste de CPU bajo y sin GPU.
- Normalizacion y lematizacion de corpus multilingues: usar el lematizador para reducir variantes flexionadas a su lema en tareas de indexacion, busqueda o deduplicacion de terminos en los cinco idiomas.
- Preprocesamiento para sistemas de busqueda o analisis de opinion: segmentar y etiquetar frases para filtrar sustantivos, verbos o adjetivos con sus rasgos de genero, numero o tiempo verbal antes de alimentar un clasificador.
- Analisis estilistico y editorial en Rust: al estar implementado en Rust puro y exponerse como `UdModel::from_bytes`, puede incrustarse en herramientas de escritorio o servidores de baja latencia que necesiten analisis gramatical sin dependencias de Python.
- Enriquecimiento de datos de entrenamiento: generar anotaciones UD automaticas sobre texto nuevo para construir conjuntos de datos de etiquetado o para validar anotaciones manuales en un flujo de control de calidad.
- Aplicaciones educativas o de correccion gramatical: identificar categorias y dependencias para senalar construcciones en herramientas de aprendizaje de idiomas, siempre teniendo en cuenta las limitaciones de precision del parser.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos de test de UD r2.19 con tokenizacion gold. Feats cubre las ocho categorias predichas; LAS ignora subtipos de relacion (criterio CoNLL 2018); Tokens F1 se mide desde el texto de la frase.

| Modelo | Test set | UPOS | Feats | Lemma | UAS | LAS | Tokens F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Frances | GSD | 97,3 | 97,1 | 97,9 | 86,7 | 83,4 | 99,4 |
| Frances | Sequoia | 98,3 | 95,5 | 98,1 | 88,9 | 85,9 | 99,3 |
| Aleman | GSD | 94,5 | 82,5 | 96,2 | 78,3 | 73,2 | 97,9 |
| Espanol | AnCora | 97,8 | 97,4 | 98,7 | 85,5 | 81,4 | 99,9 |
| Espanol | GSD | 95,7 | 95,7 | 96,6 | 84,0 | 79,1 | 99,8 |
| Portugues | Bosque | 95,4 | 84,3 | 97,6 | 84,0 | 79,3 | 99,7 |
| Portugues | Porttinari | 96,9 | 85,7 | 98,6 | 86,9 | 82,2 | 99,7 |
| Italiano | MarkIT | 93,8 | 86,2 | 85,6 | 76,4 | 69,9 | 99,9 |
| Italiano | Valico | 93,2 | 84,5 | 86,0 | 80,1 | 72,9 | 99,7 |

## Requisitos de hardware

- Al ser un perceptron promediado en Rust puro, la inferencia se ejecuta en CPU; no requiere GPU ni VRAM dedicada.
- El modelo en memoria ocupa el tamano del archivo cargado: entre 25 MB (italiano) y 65 MB (portugues), mas el overhead de la estructura de datos en tiempo de ejecucion.
- Cabe en cualquier equipo de consumo actual, incluidos portatiles y dispositivos con poca RAM; no aplica la distincion entre GPU de consumo y GPU de centro de datos.
- Opciones de despliegue: incrustado en aplicaciones Rust mediante el crate Narrative Graph (`UdModel::from_bytes`), o a traves de la CLI y el paquete Node de Narrative Lens. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no se han publicado cifras en la informacion disponible. Al procesarse frase a frase con un modelo estadistico, se espera una latencia baja por frase en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. Como referencia cualitativa, estos modelos se situarian en la categoria de parsers estadisticos UD ligeros, frente a parsers neuronales (por ejemplo, basados en transformers o en redes como Stanza o spaCy) que suelen obtener UAS/LAS superiores pero requieren dependencias mas pesadas y, en ocasiones, licencias distintas. La model card reconoce explicitamente que "estos parsers son menos precisos que los parsers neuronales". No se dispone de datos de parametros, contexto ni licencia de esos alternativas en la informacion proporcionada, por lo que no se incluye tabla comparativa con cifras.

## Limitaciones y advertencias

- Precision inferior a la de parsers neuronales, segun reconoce el propio autor.
- Los treebanks de entrenamiento son mayoritariamente noticias, texto web, habla y redes sociales, no ficcion; el rendimiento en prosa literaria puede degradarse.
- El italiano es el idioma mas debil: los datos italianos con licencia comercial son escasos y el etiquetador confunde algunos adjetivos terminados en -o y gerundios terminados en -ndosi con verbos en primera persona.
- El aleman obtiene los valores mas bajos en rasgos morfologicos (82,5 de Feats) y en LAS (73,2 en GSD).
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes; su uso esta limitado al analisis morfosintactico.
- Licencia CC BY-SA 4.0: el uso comercial esta permitido, pero las obras derivadas deben compartirse bajo la misma licencia y es obligatorio atribuir el proyecto Universal Dependencies y los treebanks citados.
- El modelo frances incluye entrenamiento sobre French-Sequoia, distribuido bajo LGPL-LR, lo que anade una condicion adicional a tener en cuenta.
- El formato `.ngud` es propietario de Narrative Graph (version 1); no es compatible con safetensors, GGUF ni otras librerias estandar, por lo que la portabilidad fuera del ecosistema del autor es limitada.
- No se documentan sesgos especificos mas alla de los derivados de los corpus de entrenamiento; el riesgo de alucinacion no aplica al no ser generativo, pero si el riesgo de errores de etiquetado en dominios distintos de los de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Writerslogic/narrative-graph-ud
- Repositorio Narrative Graph (Rust): https://github.com/writerslogic/narrative-graph
- Repositorio Narrative Lens: https://github.com/writerslogic/narrative-lens
- Proyecto Universal Dependencies: https://universaldependencies.org/
