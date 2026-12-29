# Sefaria/BERURIA-NEL

## Resumen

BERURIA-NEL es un modelo de enlazado de entidades (entity linking) desarrollado por Sefaria, la organizacion sin animo de lucro responsable de la biblioteca digital de textos judios del mismo nombre. Su tarea consiste en tomar una mencion en ingles de una persona, un lugar o un termino de la Tora y vincularla a su entrada correspondiente en la base de conocimiento de Sefaria (un tema de Sefaria o una entrada de glosario), o bien abstenerse cuando no hay correspondencia fiable.

El modelo no detecta menciones por si mismo: depende de Sefaria/BERURIA-NER, que extrae los spans y asigna etiquetas Person, Place o Term. BERURIA-NEL se situa despues en la cadena de procesamiento y resuelve cada span etiquetado. Esta construido sobre Sefaria/BERURIA (una variante de ModernBERT) y combina una etapa de generacion de candidatos con una etapa de reranking mediante tres cross-encoders.

Su relevancia radica en el dominio especializado: el texto talmudico contiene abundantes menciones ambiguas de rabinos homonimos, y el modelo alcanza un 95,1% de precision en los enlaces mostrados sobre un conjunto de test retenido de 1.096 menciones, con una cobertura del 91,3% de menciones que tienen entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (fine-tune de Sefaria/BERURIA); pipeline de dos etapas: lookup + bi-encoder para candidatos y tres cross-encoders para reranking |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens en el cross-encoder (ventana centrada en la mencion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

BERURIA-NEL opera en dos fases, ambas con fine-tuning desde Sefaria/BERURIA. La primera fase genera candidatos mediante tres vias: busqueda por nombre en kb.jsonl (8.441 entradas: 2.352 personas, 770 lugares y 5.319 terminos), con coincidencia exacta plegada y luego difusa hasta un maximo de 10; recuperacion de las 5 mejores entradas del mismo tipo que la mencion mediante un bi-encoder que calcula similitud coseno contra embeddings de entidad precalculados; y una opcion explicita de "ninguna de estas". La segunda fase usa tres cross-encoders (fold0 a fold2, entrenados sobre tres de cinco folds de entrenamiento) que puntuan cada par (mencion, candidato); sus logits se promedian.

La entrada del cross-encoder incluye la etiqueta del NER y la categoria del libro (por ejemplo, "Tag: Person. Category: Tanakh / Prophets."), la referencia del pasaje y una ventana del texto centrada en la mencion con un presupuesto de tokens repartido entre el texto anterior (que puede extenderse al segmento previo) y el posterior (hasta el siguiente), de modo que la mencion nunca queda truncada por el limite de 256 tokens. Cada candidato aporta su nombre, hasta tres alias y su descripcion. El umbral de enlace se fija en probabilidad >= 0,12, el valor mas bajo que produce 95% de precision sobre 10.599 menciones out-of-fold de la biblioteca. El modelo depende de la revision 65aa977acb (v2, 23 de diciembre de 2026) de BERURIA-NER; si el NER se reentrena, debe revisarse la precision antes de asumir el 95%.

## Capacidades

- Enlazado de entidades para menciones en ingles de personas, lugares y terminos de la Tora a entradas de Sefaria o de glosario.
- Abstencion explicita cuando ningun candidato supera el umbral de confianza.
- Resolucion de homonimias, en particular rabinos talmudicos con el mismo nombre, mediante etiqueta de tipo, categoria del libro, referencia y contexto centrado en la mencion.
- Integracion en pipeline tras Sefaria/BERURIA-NER, del que consume spans y etiquetas Person, Place y Term (los spans de tipo Citation no se enlazan).
- Entrada de una mencion cada vez mediante la clase Linker, con parametros ref, prev y next para el contexto del pasaje.
- No incluye capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.

## Casos de uso

- Anotacion automatica de la biblioteca de Sefaria: procesar los textos ingleses de Tanakh, Talmud, Mishnah y midrash a traves de BERURIA-NER y BERURIA-NEL para generar enlaces a temas y glosarios revisables por el equipo editorial.
- Estudio academico con referencias cruzadas: un investigador puede obtener las entidades enlazadas de un pasaje talmudico concreto (por ejemplo, Berakhot 2a) para navegar entre personas, lugares y terminos citados.
- Enriquecimiento de indexacion y busqueda: almacenar los enlaces generados como metadatos para permitir consultas por personaje o termino a traves de toda la biblioteca.
- Revision de enlaces existentes: dado que el modelo se compara con los enlaces propios de Sefaria, puede señalar menciones sin enlace o con enlace incorrecto, que el equipo editorial revisara manualmente.
- Sistemas de recomendacion de textos: usar las entidades enlazadas de un pasaje para sugerir otros textos que mencionen a las mismas personas, lugares o terminos.
- Evaluacion de calidad de pipelines NER/NEL en dominio religioso: el modelo sirve como referencia de precision medida (95,1%) para comparar implementaciones propias sobre textos talmudicos en ingles.
- Construccion de grafos de conocimiento: exportar las relaciones mencion-entidad como aristas para estudios de prosopografia rabinica o de geografia historica.

## Benchmarks y rendimiento

Conjunto de test retenido: 1.096 menciones de la biblioteca. Cobertura: toda mencion que tiene entrada, incluidas aquellas para las que la busqueda por nombre no encuentra nada. Etiquetas: dos jueces LLM (Claude Sonnet 5.5 y Gemini 3.1 Pro) con Claude Opus 5.5 dirimiendo desacuerdos, mas revision manual de la lista de entidades y de las etiquetas.

| Modelo | Precision de enlaces mostrados | Menciones con entrada enlazadas correctamente |
|---|---|---|
| Este modelo (3 folds, umbral 0,12) | 95,1% (IC bootstrap 95%: 93,6–96,5) | 91,3% (89,5–93,1) |
| Este modelo, 1 fold (`folds=1`) | 95,2% | 90,5% |
| `main` anterior (28 dic, 3 folds, umbral 0,29) | 95,3% (93,8–96,7) | 90,9% (89,0–92,8) |

Desglose por tipo (precision / enlazadas correctamente / numero de menciones):

| Tipo | Precision | Enlazadas correctamente | Menciones |
|---|---|---|---|
| Personas | 94,6% | 91,9% | 559 |
| Lugares | 95,7% | 89,3% | 90 |
| Terminos | 95,5% | 91,2% | 447 |

Subconjunto de rabinos talmudicos con nombre compartido, evaluado con el mismo criterio (media de tres folds, cada uno en su umbral out-of-fold):

| Conjunto | Este modelo | `main` anterior |
|---|---|---|
| Pool dificil: 4.635 menciones out-of-fold de Bavli, Yerushalmi y Mishnah de rabinos con el mismo nombre (etiquetas LLM) | 88,9% precision, 88,8% enlazadas | 87,8%, 85,6% |
| 392 menciones nuevas de Talmud de personas con el mismo nombre, corregidas a mano | 96,1%, 95,6% | 95,5%, 91,8% |
| Las 80 de esas menciones en las que el enlace propio de Sefaria falta o es incorrecto | 84,2%, 82,1% | 84,2%, 82,1% |

La mejora en el pool dificil es de +3,2 puntos en enlazadas (IC bootstrap emparejado 95%: +2,4 a +4,0). En las 80 menciones mas dificiles ambos modelos estan al mismo nivel y por debajo del umbral del 95%.

Cambios desde el 28 de diciembre:
- Ventana de mencion centrada por presupuesto de tokens, con lectura en el siguiente segmento; antes el pasaje se cortaba a un numero fijo de caracteres y se truncaba por el final, lo que eliminaba la mencion en aproximadamente el 7% de pasajes largos del Talmud, sobre todo en el Yerushalmi con notas al pie extensas.
- 3.043 menciones ambiguas de personas talmudicas reevaluadas por dos jueces LLM con un arbitro al que se mostraron generacion, maestros, discipulos y rabinos que los citan o responden cerca (349 etiquetas cambiaron). Las generaciones son borradores LLM usados solo para etiquetar.
- Correcciones en la lista: Rav Aha b. Rava tiene entrada propia (sus alias estaban en Rav Adda b. Natan); "Rav Asi"/"Rav Assi" dejan de ser alias de Rabbi Assi; Rabbi Simon se fusiona en Rabbi Shimon b. Pazzi (132 etiquetas movidas).
- Se publican tres folds en lugar de cinco.

Cambios desde el 24 de diciembre:
- Lista de entidades revisada: duplicados fusionados, personas que tambien son lugares separadas en una entrada de persona y otra de tierra y pueblo (Edom, Moab, las tribus), nuevas entradas para Jew, Yisrael (la casta no sacerdotal) y otras.
- Regla escrita para el pueblo de Israel: Jewish People cuando los judios actuan o reciben accion como un pueblo; Jew cuando la palabra designa a personas judias como categoria o a algunas de ellas; Yisrael para la casta junto a Kohanim y Levites.
- Menciones extra de entrenamiento minadas de la biblioteca: las 150 menciones mas dificiles de tribu o nacion frente a persona y 181 menciones de la casta israelita (solo entrenamiento; los conjuntos de evaluacion no cambian).

## Requisitos de hardware

- El tamano del repositorio es de 15,5 GB, por lo que la descarga y el almacenamiento exigen espacio en disco equivalente.
- No se indican cifras de VRAM para inferencia. Los datos disponibles no especifican parametros totales, por lo que no se puede calcular con precision la VRAM requerida para cada cuantizacion.
- El cross-encoder trabaja con un limite de contexto de 256 tokens, lo que mantiene la longitud de secuencia corta en la etapa de reranking y reduce la memoria de activaciones frente a modelos de contexto largo.
- El modelo carga con la libreria transformers y se usa como pipeline de token-classification para BERURIA-NER, con apoyo de la clase Linker (fichero link.py) que gestiona candidatos y reranking.
- No se proporcionan GPU recomendadas, ni si cabe en GPU de consumo, ni latencias o throughput estimados; no disponible.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; el unico despliegue documentado es mediante transformers y el codigo Linker.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos de enlazado de entidades. Las unicas referencias son los propios modelos de Sefaria:

| Modelo | Estado | Precision mostrada (test) | Enlazadas correctamente (test) |
|---|---|---|---|
| BERURIA-NEL (29 dic, 3 folds, umbral 0,12) | version actual | 95,1% | 91,3% |
| BERURIA-NEL `main` (28 dic, 3 folds, umbral 0,29) | version anterior | 95,3% | 90,9% |
| BERURIA-NEL (24 dic) | version anterior | no disponible | no disponible |
| BERURIA-NEL `one-pass` y `two-pass` (24 dic) | experimentos | no disponible | no disponible |

Modelos comparables de terceros para enlazado de entidades en dominio religioso o historico: no disponible.

## Limitaciones y advertencias

- Dependencia estricta de BERURIA-NER: el modelo no localiza menciones por si mismo. Si BERURIA-NER se reentrena o cambia, la precision del 95% puede degradarse y debe revisarse.
- Solo procesa menciones en ingles y spans de tipo Person, Place o Term; las menciones de tipo Citation no se enlazan.
- Umbral calibrado (0,12) para 95% de precision: si se ajusta a la baja la cobertura puede mejorar a costa de precision. Las menciones en las 80 mas dificiles de nombre compartido (84,2% precision, 82,1% enlazadas) quedan por debajo del umbral y requieren revision humana.
- Riesgo de alucinacion de enlaces: el modelo puede vincular una mencion a un candidato incorrecto cuando la lista de entidades no contiene la entrada adecuada o el contexto es insuficiente. La abstención esta integrada, pero los enlaces mostrados no son infalibles.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe comprobarse en el repositorio antes de desplegar.
- El modelo base y los datos (Sefaria/BERURIA y Sefaria/BERURIA-NEL-data) tienen sus propias condiciones; no se detallan en la informacion disponible.
- Las etiquetas de entrenamiento y evaluacion fueron producidas en parte por jueces LLM, lo que introduce el sesgo de esos anotadores; las generaciones rabinicas usadas para etiquetar son borradores LLM.
- La resolucion de homonimias rabinicas sigue siendo imperfecta: los pares de nombre compartido son el subconjunto con menor precision.
- El repositorio no registra descargas ni likes y se creo el 24 de diciembre de 2026, por lo que es un modelo reciente con poca validacion externa; debe considerarse en fase de maduracion.
- Parsing y trazabilidad: la revision del NER fijada para el entrenamiento es 65aa977acb (v2, 23 de diciembre de 2026); usar otra revision invalida la calibracion del umbral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA-NEL
- Modelo NER requerido: https://huggingface.co/Sefaria/BERURIA-NER
- Modelo base: Sefaria/BERURIA (no se dispone de URL directa en la informacion)
- Dataset de entrenamiento: Sefaria/BERURIA-NEL-data (no se dispone de URL directa en la informacion)
- Sitio de Sefaria: https://www.sefaria.org/
- Biblioteca Tanakh: https://www.sefaria.org/texts/Tanakh
- Traducciones al ingles: https://www.sefaria.org.il/translations/en?set-language-cookie
- Sefaria online: https://kehot.sefaria.org/
- Sheets de Sefaria: https://voices.sefaria.org/getstarted/
- Paper, blog o demo del modelo: no disponible
