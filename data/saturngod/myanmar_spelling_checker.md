# saturngod/myanmar_spelling_checker

## Resumen

Myanmar Spelling Checker es un corrector ortografico para birmano (Myanmar Unicode) desarrollado por el usuario saturngod. No es un modelo de lenguaje neuronal generativo, sino un sistema hibrido compuesto por un diccionario de frecuencias de silabas con busqueda de candidatos mediante SymSpell y un modelo de lenguaje de n-gramas (KenLM, 5-gramas a nivel de silaba) que puntua frases completas para elegir la correccion mas probable segun el contexto.

El sistema divide el texto en silabas, genera candidatos de correccion con distancia de edicion 1 para silabas conocidas y 2 para desconocidas (ademas de fusiones de dos silabas), y selecciona la frase candidata con mejor puntuacion del modelo de lenguaje menos un coste de edicion ponderado. Esto le permite corregir errores de palabra real (real-word errors) que un corrector basado solo en diccionario no detectaria.

Su relevancia radica en que cubre un nicho poco atendido: la correccion ortografica del birmano, un idioma con segmentacion de silabas no trivial y practicamente sin herramientas open source de calidad. El repositorio ocupa 3,0 GB e incluye tres variantes del modelo (completa, pequena cuantizada y de desarrollo), codigo Python y un demo web publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema hibrido: SymSpell (diccionario de frecuencias de silabas) + KenLM 5-gramas a nivel de silaba con busqueda beam |
| Parametros totales | No disponible (no es un modelo neuronal; el modelo completo `final/` ocupa 714 MB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo puntua frases; el texto multilinea se procesa linea a linea) |
| Tipos de cuantizacion | `final_small/` usa modelo podado y cuantizado a 8 bits (46 MB); `final/` sin cuantizar (714 MB) |
| Idiomas soportados | Birmano (Myanmar Unicode, codigo `my`); texto en Zawgyi no soportado |
| Licencia | MIT |
| Formato de pesos | `lm.bin` (KenLM), `syllable_freq.txt` (diccionario SymSpell), `params.json` (ajustes del decodificador) |

## Arquitectura y entrenamiento

El sistema combina dos componentes. Primero, SymSpell con un diccionario de frecuencias de silabas (`syllable_freq.txt`) del que se eliminan las silabas vistas menos de 5 veces para filtrar errores tipograficos; genera candidatos a distancia de edicion 1 para silabas conocidas y 2 para desconocidas, mas fusiones de dos silabas. Segundo, un modelo de lenguaje KenLM de 5-gramas a nivel de silaba (`lm.bin`) que puntua frases completas; una busqueda beam elige la frase candidata con mejor puntuacion del modelo menos un coste de edicion ponderado, donde confusiones frecuentes del birmano (falta de `ှ ့ း ်`, confusiones `ျ/ြ` o `ိ/ီ`) tienen coste menor.

El entrenamiento se realizo sobre aproximadamente 32 millones de silabas de texto birmano procedente de 26 libros y de Wikipedia en birmano. Se eliminaron encabezados, lineas mayoritariamente en ingles y todo el texto codificado en Zawgyi (tanto ficheros completos como lineas con palabras escritas en Zawgyi), de modo que el modelo solo aprende Myanmar Unicode. Los ajustes del decodificador (`params.json`) se obtuvieron mediante busqueda en rejilla sobre frases reservadas con errores sinteticos y se validaron contra correcciones etiquetadas por humanos de errores OCR reales.

## Capacidades

- Correccion ortografica de texto en birmano (Myanmar Unicode) a nivel de silaba y de frase.
- Correccion de errores de palabra real (real-word errors) gracias al modelo de lenguaje de 5-gramas con contexto.
- Segmentacion de texto birmano en silabas (modulo `myseg.py`).
- Procesamiento de texto multilinea linea a linea y de capitulos o libros completos; los pares de silabas desconocidas repetidos (habitualmente nombres propios) se protegen para que no se "corrijan".
- Salida con lista de cambios realizados (`return_changes=True`) para auditar cada correccion.
- Uso como libreria Python (`corrector.py`) y como herramienta de linea de comandos con entrada y salida por fichero.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Correccion de libros digitalizados tras OCR: el modelo se entrena y evalua precisamente con errores OCR de un libro birmano; en la prueba real alcanza un 92,5 % de precision y un 94,1 % de recall con la variante `final`, por lo que es adecuado para limpiar digitalizaciones antes de publicarlas.
- Edicion y publicacion de contenido en birmano: escritores y correctores pueden pasar capitulos completos por la linea de comandos (`corrector.py --model final < input.txt > output.txt`) para detectar erratas de tecleo y confusiones tipicas (`ျ/ြ`, `ိ/ီ`, signos faltantes).
- Integracion en un editor de texto o formulario web: la variante `final_small` (46 MB) esta pensada para aplicaciones; se puede invocar `Corrector.correct()` sobre cada linea introducida por el usuario y mostrar los cambios con `return_changes=True`.
- Normalizacion de corpus para entrenamiento de modelos: antes de entrenar un modelo de lenguaje o un traductor en birmano, se puede pasar el corpus por el corrector para reducir ruido ortografico y descartar texto en Zawgyi.
- Verificacion de articulos en Wikipedia en birmano: el modelo se entreno con parte de Wikipedia y la variante `dev` obtiene un 84,6 % de precision de frase en ese dominio, lo que lo hace util como asistente de revision en la comunidad de editores.
- Herramienta de escritorio o servicio web de correccion: el demo publico `spellcheck.myanmars.app` demuestra el despliegue como servicio; la licencia MIT permite integrarlo en productos comerciales sin restricciones.
- Proteccion de nombres propios en textos largos: al procesar un libro completo, el sistema detecta pares de silabas desconocidas repetidos y evita corregirlos, lo que reduce falsos positivos en novelas y textos con nombres propios.

## Benchmarks y rendimiento

Conjuntos de prueba sinteticos (1300 frases reservadas por conjunto, aproximadamente el 60 % con 1-2 errores sinteticos). Precision de frase = frase de salida exactamente correcta; corregidas = porcentaje de frases con ruido totalmente corregidas; falsas alarmas = porcentaje de frases limpias modificadas erroneamente.

| Modelo | Conjunto | Precision de frase | Sin corregir | Corregidas | Falsas alarmas |
|---|---|---|---|---|---|
| `dev` | libros | 0,813 | 0,408 | 71,7 % | 4,7 % |
| `dev` | Wikipedia | 0,846 | 0,406 | 77,1 % | 4,4 % |
| `final` | libros | 0,896* | 0,408 | 82,4 %* | 0,0 %* |
| `final` | Wikipedia | 0,918* | 0,406 | 86,1 %* | 0,0 %* |
| `final_small` | libros | 0,852* | 0,408 | 77,0 %* | 2,8 %* |
| `final_small` | Wikipedia | 0,877* | 0,406 | 81,1 %* | 2,7 %* |

\* `final` y `final_small` se entrenaron con todo el texto, incluidas estas frases de prueba, por lo que sus cifras son optimistas. `dev` nunca vio esas frases y debe usarse como estimacion honesta para texto nuevo.

Errores OCR reales (448 correcciones etiquetadas por humanos: 406 correctas, 42 incorrectas, de un libro birmano digitalizado por OCR). Precision = porcentaje de cambios del modelo que son correctos; recall = porcentaje de las 406 correcciones correctas que el modelo realiza.

| Modelo | beta | Cambios aplicados (correctos / incorrectos) | Precision | Recall |
|---|---|---|---|---|
| `dev` | 2,0 | 282 / 5 | 98,3 % | 69,5 % |
| `final` | 1,5 | 382 / 31 | 92,5 % | 94,1 % |
| `final_small` | 1,5 | 326 / 22 | 93,7 % | 80,3 % |

Las etiquetas se hicieron sobre cambios propuestos por una version anterior del modelo, por lo que los errores que nunca sugirio no se contabilizan y el recall es relativo a esos cambios.

## Requisitos de hardware

- VRAM: no aplica GPU; el sistema es CPU-only (SymSpell + KenLM).
- Memoria RAM estimada: 46 MB para `final_small` y 714 MB para `final` en disco; el consumo en ejecucion es del orden del tamano del modelo cargado, mas el del diccionario de silabas.
- GPU recomendadas: ninguna; funciona en cualquier CPU.
- Cabe en cualquier equipo, incluidos portatiles y dispositivos de gama baja con la variante `final_small`.
- Opciones de despliegue: libreria Python con `huggingface_hub`, `symspellpy` y KenLM (compilado desde el repositorio de kpu/kenlm); linea de comandos con `corrector.py`; servicio web propio (el autor mantiene un demo publico).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado alternativas comparables documentadas en la informacion disponible. El sistema es un corrector ortografico especifico para birmano basado en n-gramas y no un modelo de lenguaje generativo, por lo que no es directamente comparable con modelos tipo LLM multilingues. Como referencia de categoria, los correctores ortograficos open source habituales (Hunspell, LanguageTool) no incluyen soporte de birmano basado en segmentacion de silabas y modelo de n-gramas de 5-gramas; no se dispone de datos de rendimiento de esas herramientas en birmano para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los n-gramas de silabas no siempre distinguen errores de palabra real de nombres propios.
- El texto en Pali esta fuera de dominio; las terminaciones en Pali pueden "corregirse" erroneamente.
- Los errores de los conjuntos de prueba son sinteticos, por lo que la precision sobre texto real sera inferior a la reportada en esas tablas.
- La entrada debe estar en Myanmar Unicode, no en Zawgyi; el modelo no procesa texto Zawgyi.
- Las cifras de `final` y `final_small` en los conjuntos sinteticos son optimistas porque esos modelos se entrenaron con las frases de prueba; la estimacion honesta para texto nuevo es la de `dev`.
- La evaluacion de errores OCR reales se hizo sobre cambios propuestos por una version anterior, por lo que el recall es relativo a esos cambios y no mide correcciones que el modelo nunca sugirio.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantia de exactitud; en produccion conviene auditar los cambios con `return_changes=True` y considerar un umbral de confianza (parametro beta) mas conservador.
- El repositorio ocupa 3,0 GB, aunque las descargas parciales con `allow_patterns` permiten bajar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/myanmar_spelling_checker
- Demo web: https://spellcheck.myanmars.app/
- KenLM (dependencia): https://github.com/kpu/kenlm/archive/master.zip
- SymSpell (dependencia): https://pypi.org/project/symspellpy/
