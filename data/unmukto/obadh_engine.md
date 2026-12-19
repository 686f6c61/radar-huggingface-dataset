# unmukto/obadh_engine

## Resumen

Obadh engine model files es el conjunto de artefactos de datos que consume el motor Obadh, desarrollado por la organizacion unmukto, para permitir escribir en bengala (bangla) sobre un teclado de alfabeto latino (romano). No se trata de un modelo de lenguaje generativo autonomo, sino de un paquete de ficheros que combina un lexico de 845.461 palabras con frecuencias de corpus, un diccionario de prestamos ingleses en bengala (1.891 pares), un canal de transliteracion romanizado-bengala entrenado, un ranker de correccion y un mapa de emoji para palabras y frases bengalies.

El conjunto es relevante porque resuelve un problema concreto de entrada de texto: la transliteracion de romano a bengala es ambigua y los teclados moviles necesitan ordenar sugerencias con precision. El ranker incluido se evalua sobre un benchmark propio de romanizacion con 21.507 palabras de mensajes de chat y 56.957 palabras de frases de Wikipedia, con mejoras medibles en la tasa de acierto de la barra de sugerencias.

Los ficheros se publican bajo licencia MIT y el repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que indica que el peso real de los artefactos es reducido. El modelo de lenguaje asociado, obadh-lm, se distribuye por separado en el repositorio unmukto/obadh-lm y es el que el ranker tiene fijado en su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal generativa: conjunto de artefactos de datos (automatas de estados finitos FST, canal de transliteracion binario, ranker y mapa de emoji) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica; el ranker usa como contexto las palabras previas de la frase) |
| Tipos de cuantizacion | No disponible (no aplica; ficheros binarios y FST) |
| Idiomas soportados | Bengala (bn) como idioma principal; entrada en alfabeto latino (romano) y prestamos ingleses en bengala |
| Licencia | MIT |
| Formato de pesos | Ficheros propios del motor: `bn.fst`, `en_bn_loanwords.fst`, `translit.bin`, `ranker.obrank`, `bn_emoji.bin`, mas `manifest.json` con tamanos y SHA-256 |

## Arquitectura y entrenamiento

El conjunto no sigue una arquitectura de transformer ni de modelo de lenguaje: es un sistema de componentes especializados para la entrada de texto. `bn.fst` y `en_bn_loanwords.fst` son automatas de estados finitos construidos por la herramienta `obadh-autocorrect` a partir de las listas de palabras del dataset de autocorreccion de Obadh, y se reconstruyen byte a byte desde ellas. `translit.bin` es el canal de transliteracion romano-bengala, entrenado con el script `tools/autocorrect/translit/train.sh` sobre AI4Bharat Aksharantar (parte de bengala de entrenamiento, sin las filas de Dakshina) y BanglaTLit (entrenamiento, excluyendo frases de validacion y test).

`ranker.obrank` es el ranker de correccion, entrenado con `tools/eval/rank` sobre las particiones de entrenamiento y seleccion del benchmark de romanizacion del propio motor y calibrado sobre su particion de calibracion; la particion de test solo se emplea para medir. Esta ligado a los ficheros exactos de este conjunto y al obadh-lm fijado en `manifest.json`. `bn_emoji.bin` se construye con `tools/emoji/build.py` a partir del mapa revisado de palabras y frases (`data/emoji/map.tsv`), con candidatos procedentes de las anotaciones en bengali de Unicode CLDR 48.2.3 y validacion de cada emoji contra la lista Unicode Emoji 17.0.

## Capacidades

- Transliteracion de romano a bengala mediante un canal aprendido a partir de corpus paralelos de transliteracion.
- Autocorreccion y sugerencia de palabras bengalies con un lexico de 845.461 entradas y frecuencias de corpus.
- Manejo de prestamos ingleses en bengala: 1.891 pares bajo 1.852 claves inglesas.
- Ranking de candidatos de correccion condicionado por el contexto de palabras previas de la frase.
- Sugerencia de emoji para palabras y frases bengalies: 3.075 entradas, 323 de ellas frases de dos o tres palabras, con hasta tres emoji por entrada ordenados de mejor a peor.
- Integracion verificable: `manifest.json` registra tamanos y SHA-256 de cada fichero, y el repositorio del motor fija un commit concreto mediante `models.lock`.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: no es un modelo de lenguaje generativo.

## Casos de uso

- Teclados moviles en bengala sobre alfabeto latino: el motor usa `translit.bin` para generar candidatos y `ranker.obrank` para ordenarlos en la barra de sugerencias (2 o 5 posiciones), con mejoras medidas de hasta +4,21 puntos en escenarios con errores de pulsacion.
- Aplicaciones de mensajeria con autocorreccion: el lexico `bn.fst` y el ranker corrigen palabras mal escritas en conversaciones de chat, donde el benchmark reporta un 89,27% de acierto en barra de 2 con el ranker frente al 88,24% sin el.
- Procesamiento de texto de Wikipedia en bengala: la combinacion de lexico y ranker alcanza un 92,60% de acierto en barra de 2 sobre frases romanizadas de Wikipedia, util en herramientas de edicion o busqueda.
- Insercion rapida de emoji en redes sociales: `bn_emoji.bin` permite sugerir hasta tres emoji por palabra o frase bengali, con 3.075 entradas revisadas contra CLDR y la lista Unicode Emoji 17.0.
- Normalizacion de prestamos ingleses: `en_bn_loanwords.fst` resuelve la escritura en bengala de terminos ingleses frecuentes (1.891 pares) en formularios y entradas de datos.
- Integracion en bibliotecas y aplicaciones web: la libreria npm `obadh-engine` descarga exactamente los ficheros fijados por `models.lock` y verifica cada SHA-256, lo que permite despliegues reproducibles en clientes.
- Evaluacion de sistemas de transliteracion: el benchmark propio del motor (chat y Wikipedia, con y sin errores de pulsacion) sirve como referencia para comparar canales de transliteracion romano-bengala.

## Benchmarks y rendimiento

Resultados medidos sobre la particion de test del benchmark del motor (nada de ella se usa para entrenar, ajustar o seleccionar). Bar 2 corresponde a la barra de sugerencias de un movil (transliteracion y una alternativa); Bar 5, a la de tableta u ordenador (transliteracion y cuatro alternativas). "Slips" simula pulsaciones dispersas 9 pt alrededor de la tecla mas un 0,4% de pulsaciones erroneas, con un 11-16% de palabras mal escritas. Los intervalos son del 95% por bootstrap sobre frases.

| Conjunto de test | Escritura | Bar 2 sin ranker | Bar 2 con ranker | Ganancia | Bar 5 sin ranker | Bar 5 con ranker | Ganancia |
|---|---|---:|---:|---:|---:|---:|---:|
| Chat | tal cual | 88,24% | 89,27% | +1,03 [0,78; 1,28] | 94,69% | 95,22% | +0,53 [0,40; 0,65] |
| Chat | slips | 81,24% | 84,14% | +2,90 [2,60; 3,19] | 88,27% | 90,77% | +2,50 [2,29; 2,70] |
| Wikipedia | tal cual | 91,43% | 92,60% | +1,17 [1,04; 1,31] | 96,35% | 96,74% | +0,39 [0,32; 0,47] |
| Wikipedia | slips | 81,89% | 86,10% | +4,21 [4,00; 4,41] | 87,87% | 91,23% | +3,36 [3,20; 3,52] |

La ganancia es positiva en todos los conjuntos, variantes de escritura y contextos medidos. La probabilidad predicha por el ranker de que ninguna palabra mostrada sea correcta coincide con lo observado: 5,0% predicho frente a 4,8% observado sobre 313.856 palabras. En chat, la confianza en la primera opcion es alta en la zona media de la escala: cuando indica un 65%, acierta aproximadamente un 56% de las veces. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo neuronal; el conjunto son ficheros de datos (FST, binarios y ranker) de tamano reducido segun los metadatos (0,0 GB en el repo). No se dispone de cifras exactas por fichero en la informacion proporcionada, aunque `manifest.json` las registra.
- GPU recomendadas: no disponibles; el motor no requiere GPU para su funcionamiento descrito.
- Cabe en GPU consumer: si, en la practica no necesita GPU; el despliegue previsto es en aplicaciones y librerias cliente (apps de Obadh y la libreria npm `obadh-engine`).
- Opciones de despliegue: motor Obadh y libreria npm `obadh-engine`, que descargan los ficheros fijados por `models.lock` y verifican cada SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Obadh engine model files | Conjunto de datos para transliteracion y autocorreccion romano-bengala | Bengala (bn), 845.461 palabras, 1.891 prestamos, 3.075 entradas de emoji | MIT | Hugging Face (unmukto/obadh_engine) y GitHub (unmukto-org/obadh_engine) |
| obadh-lm | Modelo de lenguaje asociado al motor | Bengala | No disponible en la informacion proporcionada | Hugging Face (unmukto/obadh-lm) |
| Sistemas de transliteracion genericos (Aksharantar, Dakshina como fuentes) | Datasets de entrenamiento y evaluacion | Multiples idiomas indios | CC BY 4.0 / CC0 / CC BY-SA 4.0 segun la parte | Hugging Face y GitHub |

No se dispone de datos comparativos de rendimiento frente a otros motores de teclado o sistemas de transliteracion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas; cualquier uso fuera de transliteracion, autocorreccion y sugerencia de emoji en bengala queda fuera de su proposito.
- El ranker esta ligado a los ficheros exactos de este conjunto y al obadh-lm fijado; sustituir o actualizar uno de ellos sin actualizar el otro puede invalidar la calibracion.
- La confianza del ranker en chat es alta en la zona media de la escala (un 65% declarado corresponde a un 56% de acierto aproximado), por lo que no conviene interpretar sus probabilidades como calibradas en ese rango.
- El lexico y los prestamos provienen de libros en bengala, Wikipedia (CC BY-SA 4.0) y texto de noticias; pueden estar sesgados hacia el bengala escrito y no cubrir igual de bien variantes dialectales o coloquiales.
- El mapa de emoji se reviso contra el bengala bangladesi cotidiano; otros usos regionales del bengala pueden no estar representados.
- Las fuentes mantienen sus propias licencias (CC BY-SA 4.0, CC BY 4.0, CC0, MIT, Unicode License v3); aunque los ficheros se publican bajo MIT, su redistribucion debe respetar las condiciones de atribucion de las fuentes.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de adopcion ni de incidencias en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unmukto/obadh_engine
- Modelo de lenguaje asociado: https://huggingface.co/unmukto/obadh-lm
- Repositorio del motor: https://github.com/unmukto-org/obadh_engine
- Dataset de autocorreccion de Obadh: https://github.com/unmukto-org/obadh_autocorrect_dataset
- AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- BanglaTLit: https://github.com/farhanishmam/BanglaTLit
- Google Dakshina: https://github.com/google-research-datasets/dakshina
- Unicode CLDR: https://cldr.unicode.org
- Licencia Unicode: https://www.unicode.org/license.txt
