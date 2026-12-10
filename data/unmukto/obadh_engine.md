# unmukto/obadh_engine

## Resumen

Obadh engine es un conjunto de artefactos de datos, no un modelo de lenguaje neuronal al uso, publicado por el desarrollador unmukto bajo el identificador unmukto/obadh_engine en Hugging Face. Su funcion es permitir la escritura de bangla (bengali) usando un teclado latino: el motor Obadh carga estos ficheros como un bloque unico para convertir secuencias de teclas romanas en palabras bangla correctas, con correccion y ordenacion de candidatos. El repositorio incluye un lexico bangla de 845.461 palabras con frecuencias de corpus, un diccionario de prestamos del ingles al bangla (1.891 pares), un canal de transliteracion romanizacion-bangla entrenado y un ranker de correccion.

El componente de aprendizaje automatico es el canal de transliteracion (`translit.bin`) y el ranker (`ranker.obrank`); el resto son estructuras de datos deterministas (automatas de estados finitos) construidas a partir de listas de palabras. El modelo de lenguaje asociado, obadh-lm, vive en un repositorio separado (unmukto/obadh-lm) y esta fijado por version en el manifiesto y en el lock del motor. El repositorio tiene 0.0 GB de tamano declarado, 0 descargas y 0 likes en el momento de la consulta, y fue creado el 10 de diciembre de 2026.

La relevancia de este conjunto es concreta: resuelve el problema de la entrada de texto bangla en dispositivos con teclado latino, con metricas de evaluacion publicadas sobre conjuntos de test independientes (mensajes de chat y frases de Wikipedia) y con un esquema de versionado criptografico (SHA-256 por fichero) pensado para despliegues en aplicaciones y en la libreria npm `obadh`. No es un modelo generativo de proposito general y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de artefactos: automatas de estados finitos (FST) para lexico y prestamos, canal de transliteracion entrenado (`translit.bin`) y ranker de correccion (`ranker.obrank`); el LM asociado (obadh-lm) esta en repositorio aparte |
| Parametros totales | No disponible (no es un modelo neuronal con parametros declarados; el ranker y el canal no publican recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera a nivel de palabra y de frase corta en la barra de sugerencias) |
| Tipos de cuantizacion | No disponible (ficheros binarios propietarios del motor: `.fst`, `.bin`, `.obrank`) |
| Idiomas soportados | Bangla (bn); entrada en alfabeto latino (romanizacion) |
| Licencia | MIT |
| Formato de pesos | `bn.fst`, `en_bn_loanwords.fst`, `translit.bin`, `ranker.obrank`, mas `manifest.json` con tamanos y SHA-256 |

## Arquitectura y entrenamiento

El lexico `bn.fst` y el diccionario de prestamos `en_bn_loanwords.fst` son automatas de estados finitos construidos por la herramienta `obadh-autocorrect` a partir de las listas de palabras del Obadh autocorrect dataset; segun la model card, se reconstruyen byte a byte desde esas listas. El canal de transliteracion `translit.bin` se entrena con `tools/autocorrect/translit/train.sh` sobre AI4Bharat Aksharantar (parte bangla de train, excluyendo las filas de Dakshina) y BanglaTLit (train, excluyendo frases presentes en validacion o test). El ranker `ranker.obrank` se entrena con `tools/eval/rank` sobre las particiones train y select del benchmark de romanizacion del propio motor y se calibra en la particion calib; la particion test se reserva exclusivamente para medir.

La innovacion tecnica destacable no esta en la arquitectura neuronal sino en el diseno del sistema: separacion estricta entre datos de entrenamiento y evaluacion, calibracion explicita del ranker, verificacion de integridad por SHA-256 de cada fichero en `manifest.json`, y fijado de una unica confirmacion (commit) tanto de este repositorio como de obadh-lm en el fichero `models.lock` del repositorio del motor. Las aplicaciones Obadh y la libreria npm `obadh` descargan exactamente esos ficheros y comprueban cada hash antes de usarlos.

## Capacidades

- Transliteracion de secuencias de teclas latinas a palabras bangla, con un lexico de 845.461 palabras y frecuencias de corpus.
- Manejo de prestamos del ingles al bangla: 1.891 pares bajo 1.852 claves inglesas.
- Correccion y ordenacion de candidatos en la barra de sugerencias (2 candidatos en movil, 5 en tableta u ordenador).
- Tolerancia a errores de mecanografiado: evaluado con "slips" que reescriben cada letra como un toque disperso 9 pt alrededor de su tecla, mas un 0,4% de toques espurios, produciendo entre un 11% y un 16% de palabras mal escritas.
- Calibracion de confianza: el ranker estima la probabilidad de que ninguno de los candidatos mostrados sea correcto (5,0% predicho frente a 4,8% observado sobre 313.856 palabras).
- Integracion determinista en produccion mediante manifiesto y bloqueo de versiones.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no es un modelo generativo de texto libre.

## Casos de uso

- Teclados moviles en bangla: el motor carga el conjunto y ofrece dos candidatos por palabra; en el conjunto de chat con errores de mecanografiado la barra 2 pasa del 81,24% al 84,14% de acierto con el ranker, lo que se traduce directamente en menos correcciones manuales para el usuario.
- Teclados de tableta y escritorio: con barra de 5 candidatos, el acierto en Wikipedia con errores de mecanografiado sube del 87,87% al 91,23%, adecuado para aplicaciones de productividad y edicion de textos largos.
- Entrada de texto en aplicaciones web y moviles via la libreria npm `obadh`: la comprobacion de SHA-256 de cada fichero permite distribuir el motor con garantias de integridad y reproducibilidad entre versiones.
- Procesamiento de mensajes de chat en bangla romanizado: el sistema esta medido especificamente sobre 21.507 palabras de mensajes de chat (BanglaTLit test, 2.481 mensajes), por lo que encaja en herramientas de mensajeria y redes sociales.
- Normalizacion de texto romanizado en pipelines de datos: el canal de transliteracion y el lexico con frecuencias permiten convertir corpus romanizados a grafia bangla antes de indexar o analizar.
- Correccion ortografica asistida en entornos educativos o editoriales: el ranker calibrado puede señalar cuando ningun candidato es fiable (probabilidad de fallo conjunto cercana al 5%), lo que permite pedir confirmacion al usuario en lugar de autocorregir a ciegas.
- Investigacion en transliteracion: las particiones train/select/calib/test del benchmark de romanizacion y las fuentes documentadas (Aksharantar, BanglaTLit, Dakshina) permiten reproducir y comparar metodos de ranking.

## Benchmarks y rendimiento

Resultados medidos en la particion test del benchmark del motor, no usada para entrenar, ajustar ni seleccionar nada. "Bar 2" muestra la transliteracion y una alternativa; "Bar 5", la transliteracion y cuatro alternativas. "Slips" simula toques dispersos 9 pt alrededor de la tecla mas un 0,4% de toques espurios. Los corchetes son intervalos de confianza al 95% por bootstrap sobre frases.

| Conjunto de test | Mecanografiado | Bar 2 sin ranker | Bar 2 con ranker | Ganancia | Bar 5 sin ranker | Bar 5 con ranker | Ganancia |
|---|---|---:|---:|---:|---:|---:|---:|
| Chat | tal cual | 88,24% | 89,27% | +1,03 [0,78; 1,28] | 94,69% | 95,22% | +0,53 [0,40; 0,65] |
| Chat | con slips | 81,24% | 84,14% | +2,90 [2,60; 3,19] | 88,27% | 90,77% | +2,50 [2,29; 2,70] |
| Wikipedia | tal cual | 91,43% | 92,60% | +1,17 [1,04; 1,31] | 96,35% | 96,74% | +0,39 [0,32; 0,47] |
| Wikipedia | con slips | 81,89% | 86,10% | +4,21 [4,00; 4,41] | 87,87% | 91,23% | +3,36 [3,20; 3,52] |

La ganancia es positiva en todos los conjuntos, variantes de mecanografiado y contextos medidos. La calibracion de la probabilidad de que ningun candidato mostrado sea correcto es ajustada (5,0% predicho frente a 4,8% observado sobre 313.856 palabras). En chat, la confianza del ranker en su primera opcion es conservadora en la zona media de la escala: cuando declara un 65%, acierta aproximadamente el 56% de las veces.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU: el conjunto son ficheros de datos (FST, binarios del canal y del ranker) y el coste de inferencia es de CPU, no de acelerador.
- El tamano declarado del repositorio es de 0,0 GB, aunque el lexico contiene 845.461 palabras; el peso real de los ficheros figura en `manifest.json` con tamano y SHA-256 por fichero.
- No cabe plantear despliegue en vLLM, llama.cpp, Ollama o TGI: no es un modelo de pesos neuronales en safetensors ni GGUF, sino un conjunto consumido por el motor Obadh.
- El despliegue previsto es mediante las aplicaciones Obadh y la libreria npm `obadh`, que descargan los ficheros fijados en `models.lock` y verifican cada SHA-256.
- Latencia y throughput no disponibles en la informacion proporcionada.
- El modelo de lenguaje asociado obadh-lm, que el ranker referencia, esta en un repositorio separado y sus requisitos no se detallan aqui.

## Comparativa con modelos similares

| Sistema | Tipo | Cobertura lexica | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obadh engine (unmukto/obadh_engine) | FST + canal de transliteracion + ranker | 845.461 palabras bangla; 1.891 prestamos | Si: chat y Wikipedia, con y sin slips, barra 2 y 5 | MIT | Hugging Face, npm `obadh`, apps Obadh |
| Google Dakshina | Dataset de romanizacion | No aplica (corpus) | No aplica | CC BY-SA 4.0 | GitHub |
| AI4Bharat Aksharantar | Dataset de transliteracion | No aplica (corpus) | No aplica | CC BY 4.0 / CC0 | Hugging Face Datasets |
| BanglaTLit | Dataset de romanizacion bangla | No aplica (corpus) | No aplica | MIT | GitHub |

No se dispone de informacion sobre otros motores de teclado bangla comparables con metricas publicadas en la documentacion consultada; esa comparacion figura como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no admite prompts, tool calling, agentes ni razonamiento multi-paso; usarlo fuera de su proposito de entrada de texto dara resultados invalidos.
- El alcance linguistico se limita al bangla con entrada romanizada; no cubre otros idiomas ni otras escrituras.
- El ranker esta vinculado a los ficheros exactos de este conjunto y a una version fijada de obadh-lm; sustituir o mezclar versiones sin respetar `models.lock` invalida la calibracion y las metricas publicadas.
- La confianza del ranker en chat es conservadora en la zona media de la escala (65% declarado, ~56% de acierto real), por lo que no debe interpretarse como probabilidad exacta en ese rango.
- El rendimiento cae de forma notable con errores de mecanografiado: sin ranker, el acierto en barra 2 baja al 81,24% en chat y al 81,89% en Wikipedia, frente a mas del 88% y 91% con texto tal cual.
- Riesgo de sesgo derivado de las fuentes: el lexico combina libros bangla, Wikipedia (CC BY-SA 4.0) y texto de noticias, lo que puede infrarrepresentar registros orales, dialectales o vocabulario reciente.
- Los prestamos del ingles estan limitados a 1.891 pares revisados; neologismos y prestamos no auditados pueden no resolverse correctamente.
- Licencia MIT para los ficheros, pero las fuentes conservan sus propias licencias (CC BY-SA 4.0 en Wikipedia y Dakshina, CC BY 4.0/CC0 en Aksharantar, MIT en BanglaTLit); la redistribucion debe respetar esas condiciones.
- El repositorio presenta 0 descargas y 0 likes en la fecha de consulta y fue creado el 10 de diciembre de 2026, por lo que no existe validacion independiente de terceros sobre las metricas declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unmukto/obadh_engine
- Modelo de lenguaje asociado: https://huggingface.co/unmukto/obadh-lm
- Repositorio del motor: https://github.com/unmukto-org/obadh_engine
- Dataset de autocorreccion Obadh: https://github.com/unmukto-org/obadh_autocorrect_dataset
- AI4Bharat Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- BanglaTLit: https://github.com/farhanishmam/BanglaTLit
- Google Dakshina: https://github.com/google-research-datasets/dakshina
