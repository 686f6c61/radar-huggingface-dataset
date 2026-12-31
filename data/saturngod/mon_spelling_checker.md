# saturngod/mon_spelling_checker

## Resumen

`saturngod/mon_spelling_checker` es un corrector ortografico para el idioma mon (ဘာသာမန်, codigo ISO `mnw`) en Unicode de Myanmar, publicado por el usuario saturngod. No es una red neuronal generativa: combina un diccionario de silabas con busqueda de candidatos por distancia de edicion (SymSpell) y un modelo de lenguaje de silabas KenLM de 5-gramas que puntua frases completas. La combinacion permite corregir silabas que, siendo validas por si mismas, son incorrectas en su contexto.

El repositorio (0,5 GB) incluye tres variantes: `final/` (258 MB, 5-gramas completo), `final_small/` (18 MB, podado y cuantizado a 8 bits, pensado para aplicaciones) y `dev/` (237 MB, modelo de evaluacion entrenado sin el texto de test, no apto para produccion). Junto a los pesos se distribuyen el diccionario de SymSpell (`syllable_freq.txt`, 1 MB), los parametros del decodificador y el codigo Python (`corrector.py`, `myseg.py`).

Su relevancia es practica: el mon es una lengua de bajos recursos con escasa cobertura de herramientas ortograficas, y este paquete ofrece un corrector ejecutable en CPU con licencia Apache 2.0, costes de confusion especificos del idioma (letras mon confundidas con homografos birmanos, mediales ausentes, signos `ှ` y `်` omitidos) y evaluacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadistico KenLM de 5-gramas sobre silabas, combinado con busqueda de candidatos SymSpell y beam search |
| Parametros totales | no disponible (los ficheros `lm.bin` son tablas de n-gramas, no pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 5 silabas (ventana del 5-grama) |
| Tipos de cuantizacion | Entero de 8 bits en la variante `final_small` (podada y cuantizada); `final` y `dev` sin cuantizar |
| Idiomas soportados | Mon (`mnw`) en Unicode de Myanmar |
| Licencia | Apache 2.0 |
| Formato de pesos | `lm.bin` (KenLM binario), `syllable_freq.txt` (diccionario SymSpell), `params.json` |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, el texto se segmenta en silabas. Despues, SymSpell busca candidatos sobre un diccionario de unas 40.000 silabas: distancia de edicion 1 para silabas conocidas, distancia 2 para desconocidas, mas fusiones de dos silabas. Por ultimo, el KenLM de 5-gramas puntua frases candidatas y un beam search elige la frase que maximiza la puntuacion del modelo menos un coste de edicion ponderado.

Los costes de edicion estan adaptados al mon: confusiones frecuentes penalizan menos, como una letra mon escrita con su equivalente visual birmano (`ၚ/င`, `ဳ/ီ`, `ဴ/ူ`, `ၜ/ဗ`), un medial ausente (`ၞ`, `ၟ`, `ၠ`) o la omision de `ှ` o `်`. Los ajustes del decodificador se seleccionaron sobre frases de Wikipedia reservadas con errores sinteticos.

Datos de entrenamiento: aproximadamente 8,7 millones de tokens de silaba. La fuente principal es la Wikipedia en mon (mnw.wikipedia.org), con unas 221.000 frases tras eliminar encabezados, lineas mayoritariamente en ingles y frases en shan o birmano, y limitar plantillas repetidas. Se anaden 1.877 frases y 4.494 palabras y expresiones del libro *Let's Study Mon Language* de Nai Sac Lun, sin respelling de pronunciacion, tablas de silabas ni ejemplos en birmano. No se emplean RLHF ni DPO; es un modelo puramente estadistico.

## Capacidades

- Correccion ortografica de texto mon en Unicode de Myanmar, con segmentacion previa en silabas.
- Correccion dependiente de contexto: al puntuar la frase completa, puede arreglar una silaba que es valida de forma aislada pero erronea en su posicion.
- Deteccion de confusiones tipicas del mon con caracteres birmanos visualmente similares y de mediales o signos diacriticos ausentes.
- Fusion de silabas (merges de 2 silabas) ademas de sustituciones.
- Modo linea por linea para texto multilinea.
- Proteccion de nombres propios: en textos largos, las parejas de silabas desconocidas repetidas se dejan sin "corregir".
- Devolucion opcional de la lista de cambios (`return_changes=True`) con pares erroneo -> correcto.
- Interfaz de linea de comandos: texto corregido por stdout y lista de cambios por stderr.
- No ofrece generacion de texto, razonamiento, codigo, vision, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Correccion asistida de articulos de Wikipedia en mon: pasar el wikitexto completo y revisar las sugerencias antes de publicar, aprovechando la proteccion de nombres repetidos en textos largos.
- Edicion de libros y material didactico: la variante `final` (258 MB) corregida por lotes con `python corrector.py --model final < input.txt > output.txt` para manuscritos de estilo literario, revisando las listas de cambios generadas.
- Integracion en editores de texto o apps moviles: `final_small` (18 MB, 8 bits) cabe en el paquete de una aplicacion y marca sugerencias en tiempo real sin GPU.
- Sistemas de teclado o entrada de texto: deteccion de letras mon tecleadas como homografos birmanos (`ၚ/င`, `ၳ/ီ`) y de mediales omitidos, que son los errores de teclado mas habituales segun los costes configurados.
- Limpieza de corpus para proyectos de NLP en mon: normalizar errores de transcripcion antes de entrenar modelos o construir conjuntos de evaluacion, dejando registro de cada cambio.
- Control de calidad en digitalizacion de documentos: filtrar textos introducidos manualmente en Unicode de Myanmar antes de subirlos a un repositorio digital, usando el recuento de falsos positivos como umbral de revision humana.
- Ensenanza de la ortografia mon: generar listas de confusiones frecuentes (por ejemplo `မိင် -> မိၚ်`) a partir de textos de alumnos para ejercicios de clase.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo `dev` (entrenado sin el texto de test) y siguen el siguiente protocolo: cerca del 60 % de los textos llevan 1 o 2 errores sinteticos; **acierta** significa salida exactamente correcta; **corregido** es la fraccion de textos con errores corregidos del todo; **falsas alarmas** es la fraccion de textos correctos modificados indebidamente.

| Modelo | Conjunto de test | Acierta | Sin corregir | Corregido | Falsas alarmas |
|---|---|---|---|---|---|
| `dev` | Wikipedia | 0,794 | 0,395 | 69,9 % | 6,0 % |
| `dev` | Libro | 0,746 | 0,397 | 59,8 % | 3,1 % |
| `dev`, podado | Wikipedia | 0,787 | 0,395 | 68,8 % | 6,0 % |
| `dev`, podado | Libro | 0,741 | 0,397 | 59,1 % | 3,1 % |

- Wikipedia: 5.000 frases reservadas. Libro: 271 textos de capitulos reservados, promediados sobre 20 rondas de errores aleatorios.
- `dev`, podado es el equivalente para `final_small` y no se ha publicado.
- `final` y `final_small` se entrenaron con todo el texto, incluidos estos conjuntos de test, por lo que no se puntuan.
- No hay comparacion con otros correctores de mon en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; KenLM y SymSpell son cargas en memoria de tablas y diccionarios.
- Memoria aproximada por variante: `final` ~258 MB de modelo mas el diccionario de 1 MB; `final_small` ~18 MB; `dev` ~237 MB (solo evaluacion).
- GPU: no aplica; no se especifica aceleracion por GPU. Cabe en cualquier GPU consumer, aunque no la aprovecha.
- Despliegue: como biblioteca Python (`huggingface_hub` + `symspellpy` + KenLM) o como script de linea de comandos. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, al no ser un transformer.
- Entorno: Python 3.11 o 3.12; KenLM no compila en 3.13 o superior y necesita un compilador de C++.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros correctores ortograficos para el idioma mon en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

| Modelo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mon_spelling_checker (`final`/`final_small`) | SymSpell + KenLM 5-gramas | 5 silabas | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| Otros correctores para `mnw` | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los errores de test son sinteticos: el rendimiento sobre faltas reales sera menor y no ha sido revisado por especialistas en mon.
- Aproximadamente 1 de cada 17 frases correctas de Wikipedia se modifica indebidamente (6,0 % de falsas alarmas); se recomienda mostrar sugerencias en lugar de aplicar cambios automaticamente.
- El entrenamiento se basa mayoritariamente en Wikipedia, por lo que hereda sus convenciones y errores; estilos literarios o conversacionales estan menos cubiertos.
- Nombres propios, palabras raras, texto en pali y birmano pueden corregirse de forma incorrecta (se mitiga parcialmente con la proteccion de parejas desconocidas repetidas en textos largos).
- La entrada debe estar en Unicode de Myanmar; no admite codificaciones de fuentes mon antiguas ni Zawgyi.
- Requiere Python 3.11 o 3.12 y compilador de C++ para KenLM.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantias de calidad sobre dominio especifico.
- `final` y `final_small` no tienen metricas honestas publicadas, al haberse entrenado con los conjuntos de test; las cifras de `dev` son la mejor estimacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/mon_spelling_checker
- Wikipedia en mon (fuente de entrenamiento): https://mnw.wikipedia.org/
- KenLM: https://github.com/kpu/kenlm
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la informacion disponible.
