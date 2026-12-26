# saturngod/shan_spelling_checker

## Resumen

Shan Spelling Checker es un corrector ortografico para el idioma shan (တႆး, en Unicode de Myanmar) desarrollado por el usuario saturngod. A diferencia de un corrector basado en un modelo neuronal, combina dos componentes clasicos: un indice de frecuencias de silabas gestionado con SymSpell para proponer candidatos de correccion y un modelo de lenguaje de n-gramas de silabas (KenLM, orden 5) para elegir la frase mas probable. Este diseno le permite corregir no solo palabras desconocidas sino tambien errores de palabra real, como marcas de tono o asats ausentes, usando el contexto de la frase.

El modelo se entrena con aproximadamente 2,6 millones de silabas de shan (106.000 frases) extraidas de Wikipedia y Wikibooks en shan, tras un filtrado para eliminar duplicados, texto solo en birmano y plantillas repetidas. El repositorio ocupa 0,2 GB e incluye tres variantes: el modelo completo de 5-gramas (118 MB), una version podada y cuantizada a 8 bits (6,6 MB) y un modelo de desarrollo para ajuste de hiperparametros. El proyecto es relevante porque cubre un idioma de bajos recursos con una solucion ligera, ejecutable en CPU y con licencia Apache 2.0, que expone ademas una demo publica y el codigo de inferencia en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Corrector estadistico: SymSpell (diccionario de frecuencias de silabas) + KenLM 5-gram sobre silabas, con busqueda por haz |
| Parametros totales | No aplica (modelo de n-gramas; no hay parametros neuronales); tamano de artefactos: 118 MB (`final`), 6,6 MB (`final_small`), 108 MB (`dev`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica como ventana fija; el modelo puntua frases completas con un 5-grama de silabas (dependencia efectiva de 5 silabas en la puntuacion) |
| Tipos de cuantizacion | `final_small` usa poda y cuantizacion a 8 bits del LM; el binario KenLM es `lm.bin` |
| Idiomas soportados | Shan (codigo `shn`), en Unicode de Myanmar |
| Licencia | Apache 2.0 |
| Formato de pesos | `lm.bin` (KenLM, ARPA/binario), `syllable_freq.txt` (diccionario de frecuencias para SymSpell), `params.json` (parametros del decodificador) |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, el texto se segmenta en frases y estas en silabas shan mediante `myseg.py`. Despues, SymSpell busca candidatos de correccion en un diccionario de unas 10.800 silabas, con distancia de edicion 1 para silabas conocidas y 2 para desconocidas, y considera tambien fusiones de dos silabas. Finalmente, un modelo de lenguaje KenLM de 5-gramas de silabas puntua cada frase candidata y una busqueda por haz selecciona la secuencia que maximiza la puntuacion del modelo menos un coste de edicion ponderado. Las confusiones tipicas del shan tienen coste menor: marcas de tono ausentes (ႇ ႈ ႉ ႊ း), asat (်) y letras birmanas escritas por su equivalente visual en shan (န/ၼ, က/ၵ, စ/ၸ, ဟ/ႁ).

El corpus de entrenamiento es de unos 2,6 millones de silabas (106.000 frases) procedentes de Wikipedia y Wikibooks en shan. Se eliminaron frases duplicadas, frases sin letras especificas del shan, lineas muy cortas y lineas mayoritariamente no shan, y se limito a 300 las frases generadas por una misma plantilla para que los esbozos de articulos no dominasen el modelo. Los hiperparametros del decodificador (`params.json`) se ajustaron con busqueda en rejilla sobre el conjunto de desarrollo con errores sinteticos; los tres modelos comparten esos ajustes.

## Capacidades

- Correccion ortografica de texto shan en Unicode de Myanmar, incluyendo errores de palabra real mediante contexto de frase (5-gramas de silabas).
- Deteccion y propuesta de correcciones por distancia de edicion sobre silabas, con fusiones de dos silabas.
- Correccion de confusiones tipicas: marcas de tono o asats ausentes y letras birmanas por sus homologas visuales shan.
- Salida de la lista de cambios (`return_changes=True` en Python) ademas del texto corregido.
- Procesado de texto multilinea linea a linea y de capitulos o libros completos, con proteccion para pares de silabas desconocidas repetidos (por ejemplo, nombres propios).
- Interfaz de linea de comandos (`corrector.py`) y API de Python.
- Demo web publica en spellcheck.myanmars.app (seleccionar Shan).
- No soporta vision, audio, tool calling ni agentes: no es un modelo generativo de proposito general.

## Casos de uso

- Correccion de articulos para Wikipedia y Wikibooks en shan: el modelo se entreno con ese dominio y puede aplicarse en un paso posterior a la edicion para detectar marcas de tono y asats ausentes antes de publicar.
- Edicion editorial de libros y capitulos completos: el pipeline acepta el texto completo de un capitulo o libro, corrige linea a linea y protege nombres repetidos, por lo que encaja en un flujo de revision previa a la maquetacion.
- Aplicacion web o movil para usuarios de shan: la variante `final_small` (6,6 MB, podada y a 8 bits) permite empaquetar el corrector en un cliente ligero o ejecutarlo en servidor sin GPU.
- Preprocesado de corpus shan para entrenamiento de modelos: normalizar erratas antes de construir un dataset reduce ruido en el vocabulario y mejora la calidad de corpus de bajos recursos.
- Correctores integrados en editores de texto y teclados: la API `Corrector.correct()` y la lista de cambios permiten subrayar y ofrecer la sustituracion concreta por silaba.
- Verificacion automatica en tuberias de datos o CMS: `corrector.py --model final < input.txt > output.txt` con la lista de cambios en stderr permite integrar el chequeo en scripts por lotes y revisar los cambios en un log.
- Transliteracion o transcripcion asistida de textos en Unicode de Myanmar: al normalizar silabas shan se detectan confusiones frecuentes entre letras birmanas y shan antes de analisis posteriores.

## Benchmarks y rendimiento

Resultados sobre conjuntos retenidos de unas 1300 frases por dominio (1300 de Wikipedia, 1289 de Wikibooks), con un 60 % aproximadamente de frases con 1 o 2 errores sinteticos. La precision de frase es el porcentaje de frases de salida exactamente correctas; "sin corregir" es la precision sin aplicar correccion; "corregidas" es la proporcion de frases con ruido totalmente corregidas; "falsas alarmas" es la proporcion de frases limpias modificadas por error.

| Modelo | Test set | Precision de frase | Sin corregir | Corregidas | Falsas alarmas |
|---|---|---|---|---|---|
| `dev` | Wikibooks | 0,777 | 0,403 | 68,0 % | 8,1 % |
| `dev` | Wikipedia | 0,778 | 0,381 | 69,9 % | 9,5 % |
| `final` | Wikibooks | 0,952* | 0,403 | 92,1 %* | 0,2 %* |
| `final` | Wikipedia | 0,938* | 0,381 | 90,8 %* | 1,2 %* |
| `final_small` | Wikibooks | 0,876* | 0,403 | 80,5 %* | 1,9 %* |
| `final_small` | Wikipedia | 0,866* | 0,381 | 80,2 %* | 3,0 %* |

*Los modelos `final` y `final_small` se entrenaron con todo el texto, incluidas las frases de estos conjuntos de test, por lo que sus cifras son optimistas. `dev` no vio esas frases: sus resultados son la estimacion honesta para texto nuevo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje generativo.

## Requisitos de hardware

- No requiere GPU: es un corrector estadistico con binario KenLM y diccionario SymSpell.
- Memoria en RAM: el modelo `final` (118 MB de `lm.bin`) y el diccionario de unas 10.800 silabas caben sin problema en equipos de escritorio; `final_small` (6,6 MB) reduce el consumo y es adecuado para moviles y entornos con poca memoria.
- CPU: la carga de `lm.bin` en KenLM es el principal coste de arranque; la correccion por frase es rapida por tratarse de busqueda por haz sobre n-gramas.
- Despliegue: API de Python (`huggingface_hub.snapshot_download` + `corrector.py`), linea de comandos (`python corrector.py --model final_small "..."` o `python corrector.py --model final < input.txt > output.txt`) y demo web publica en spellcheck.myanmars.app.
- Latencia y throughput estimados: no disponibles (no se publican medidas).
- No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, porque no hay pesos neuronales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saturngod/shan_spelling_checker` | SymSpell + KenLM 5-gram | 118 MB (`final`), 6,6 MB (`final_small`) | Shan (`shn`) | Apache 2.0 | Hugging Face + demo web |
| `saturngod/myanmar_spelling_checker` | SymSpell + KenLM (birmano) | No disponible en la informacion proporcionada | Birmano | No disponible en la informacion proporcionada | Hugging Face |
| Otros correctores shan comparables | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El corpus de entrenamiento es pequeno (2,6 millones de silabas frente a unos 32 millones del modelo birmano) y procede solo de Wikipedia y Wikibooks; en otros dominios habra mas errores no corregidos y mas falsas alarmas.
- El modelo `dev` modifico entre el 8 % y el 10 % de las frases limpias, por lo que conviene revisar los cambios antes de aceptarlos, especialmente con `final_small` (1,9 %–3,0 % de falsas alarmas en test, cifras optimistas).
- Las silabas raras se conservan en el diccionario, asi que una errata presente en el texto de entrenamiento puede tratarse como silaba conocida.
- Los n-gramas de silabas no siempre distinguen errores de palabra real de nombres propios.
- Las pruebas de error son sinteticas; no hay evaluacion con errores reales etiquetados por humanos, por lo que la precision en texto real puede ser inferior.
- La entrada debe estar en Unicode de Myanmar; no admite Zawgyi ni fuentes antiguas no Unicode del shan.
- Las cifras de `final` y `final_small` estan contaminadas por incluir los conjuntos de test en el entrenamiento; no deben usarse como estimacion de rendimiento general.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; el codigo (`corrector.py`, `myseg.py`) se distribuye en el mismo repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saturngod/shan_spelling_checker
- Demo web (seleccionar Shan): https://spellcheck.myanmars.app/
- Corrector hermano para birmano: https://huggingface.co/saturngod/myanmar_spelling_checker
- KenLM (dependencia, repositorio GitHub): https://github.com/kpu/kenlm
