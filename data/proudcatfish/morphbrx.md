# proudcatfish/MorphBRX

## Resumen

MorphBRX es un analizador morfológico para el idioma bodo (boro, código ISO 639-3 `brx`), una lengua tibeto-birmana hablada principalmente en Assam (India). Lo desarrolla el usuario `proudcatfish` y combina un lexicón de unas 33.000 palabras base con 325 sufijos etiquetados, un módulo de desambiguación contextual aprendido del treebank UD_Bodo-BDT y una gramática de restricciones (Constraint Grammar) de 141 reglas. A diferencia de un modelo neuronal, es un sistema determinista basado en transductores de estados finitos (HFST) y Python.

El problema que resuelve es concreto: en bodo los verbos y sustantivos encadenan múltiples sufijos, por lo que un simple diccionario de palabras no cubre la mayoría de las formas reales escritas. MorphBRX descompone cada forma en palabra base, categoría gramatical y sufijos, ordenando las lecturas por probabilidad y aplicando contexto de frase para elegir la más probable. Es relevante porque el bodo es una lengua de bajos recursos con muy pocas herramientas de procesamiento morfológico y ninguna de calidad comparable.

El modelo no publica descargas ni "likes" (0 y 0 en el momento de crear la ficha) y el repositorio ocupa 0,0 GB según la plataforma, pero el contenido descrito incluye el código, los léxicos y los recursos FST/Constraint Grammar. Se distribuye bajo doble licencia MIT y CC BY-SA 4.0 según el componente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Analizador morfológico determinista: lexicón + reglas de sufijos + Constraint Grammar + transductor de estados finitos (HFST) |
| Parametros totales | No aplicable (herramienta no neuronal); léxico de ~33.000 palabras base y 325 sufijos |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica; procesa palabra a palabra o frase a frase mediante reglas y desambiguador contextual |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Bodo (brx) en escritura devanagari; entrada romanizada en Standard Roman para palabras individuales |
| Licencia | MIT y CC BY-SA 4.0 (según componente: código MIT, datos y léxicos CC BY-SA 4.0) |
| Formato de pesos | JSON (`core.json`, `weights.json`), archivos `.hfstol` (HFST) y scripts Python |
| Etiquetas de análisis | N, PROPN, V, ADJ, ADV, PRO, NUM, ADP, CONJ, PART, INTJ, SFX, X; sufijos en estilo UniMorph (`ACC`, `GEN`, `ESS`, `PL`, `PROG`, `PST`, `NMLZ`, `MOD`, `ELEV`) |
| Requisitos de ejecución | Python 3.8 o superior; opcionalmente `vislcg3` (Constraint Grammar) y HFST para los módulos `cg/` y `fst/` |

## Arquitectura y entrenamiento

MorphBRX no es una red neuronal: es un pipeline de análisis morfológico. La pieza central es un lexicón (`core.json`) con aproximadamente 33.000 palabras base y 325 sufijos dotados de etiquetas y restricciones de posición, de modo que el analizador pueda encadenar sufijos en el orden correcto. A partir de ahí, `weights.json` contiene pesos aprendidos que puntúan las lecturas (menor coste = mayor probabilidad), y el módulo `context/` elige la lectura que mejor encaja con la frase completa, aprendido a partir del treebank UD_Bodo-BDT.

La innovación técnica está en la combinación de tres capas: ordenación probabilística de lecturas mediante costes, desambiguación contextual a partir de un corpus anotado y una Constraint Grammar de 141 reglas escritas a mano para corregir los casos que la puntuación no resuelve bien. Además, el mismo analizador está compilado con HFST en archivos `.hfstol`, y hay un generador de formas verbales y una variante con etiquetas estilo Apertium. Los datos de entrenamiento provienen del propio lexicón del autor (con apoyo en Bihung, CC BY-SA 4.0), del diccionario Bodo-Roman de Moniram Mochari (1985), del Bodo-English-Hindi Dictionary de Bodo Sahitya Sabha (4.ª ed., 2022), de UniMorph Bodo para la construcción de palabras derivadas y de la partición de entrenamiento de UD_Bodo-BDT (cuyas frases provienen de IN22 de AI4Bharat, CC BY 4.0). No se emplea RLHF ni DPO; no hay aprendizaje profundo en el flujo.

## Capacidades

- Análisis morfológico de palabras bodo: separa base, categoría gramatical y sufijos con etiquetas UniMorph.
- Lematización: devuelve la forma base de cada palabra.
- Etiquetado gramatical (POS tagging) con 13 categorías: N, PROPN, V, ADJ, ADV, PRO, NUM, ADP, CONJ, PART, INTJ, SFX y X.
- Desambiguación contextual: selecciona una lectura por palabra a partir de la frase, no solo de la palabra aislada.
- Reglas de gramática de restricciones para corregir lecturas erróneas.
- Generación de formas: el componente HFST incluye un generador que reconstruye palabras a partir de sus etiquetas.
- Entrada en escritura devanagari a nivel de frase y en Standard Roman (y su variante simplificada) para palabras individuales.
- Salida con marcado de calidad: `spelling` cuando la lectura se resolvió mediante una variante ortográfica distinta y `guess` cuando la base no está en el léxico.
- Funcionamiento offline, sin dependencias de red ni GPU, adecuado para entornos de bajos recursos.
- Interfaz web incluida en `page/` para probar el analizador en el navegador.

## Casos de uso

- Normalización lingüística y construcción de corpus: descomponer texto bodo en devanagari en palabra base y morfemas para crear corpus anotados morfológicamente. El análisis exhaustivo con `analyser.py` permite generar etiquetado automático a gran escala sin coste computacional.
- Herramientas educativas de bodo: un sitio o aplicación que, al escribir una forma verbal compleja, muestre la raíz y cada sufijo con su etiqueta (por ejemplo, `NMLZ`, `PROG`, `PST`). El modelo marca la lectura más probable y sirve como ayuda pedagógica.
- Procesamiento de lengua de bajos recursos en pipelines NLP: insertar MorphBRX como fase previa de lematización y POS tagging para un parser downstream o para un sistema de búsqueda léxica, aprovechando su tasa de lectura alta sobre texto real (93,3 % en FLORES+, 97 % en IndicVoices-R espontáneo).
- Atención al servicio de búsqueda de texto: indexar documentos por lema en lugar de por forma superficial, de modo que las búsquedas sobre formas flexionadas encuentren el artículo correcto. El léxico de 33.000 palabras cubre préstamos, nombres y variantes ortográficas.
- Investigación en morfología tibeto-birmana: comparar el comportamiento de sufijos encadenados y validar hipótesis con la Constraint Grammar y la versión Apertium. El proyecto incluye scripts para repetir puntuaciones contra el UD_Bodo-BDT.
- Evaluación y benchmarking de otros sistemas: usar los archivos de puntuación (`score.py`, `ud_map.py`) como base para comparar modelos neuronales de bodo frente a este analizador determinista en tareas de lematización y POS tagging.
- Despliegue aislado en servidor ligero: el analizador no requiere GPU ni grandes dependencias; con Python 3.8 y el paquete de reglas puede ejecutarse en un contenedor pequeño o incluso en un portátil para procesar texto bodo sin red.

## Benchmarks y rendimiento

Resultados publicados contra el conjunto de test de UD_Bodo-BDT (8.676 palabras, sin puntuación, dígitos, palabras extranjeras ni errores tipográficos). La primera lectura es la lectura ordenada en primer lugar; "base" acierta la forma base, "base + clase" añade la categoría gramatical, y "base + clase + gramática" considera las reglas.

| Configuracion | Base | Base + clase | Base + clase + gramatica |
|---|---|---|---|
| Palabra aislada | 94,4 % | 90,1 % | 89,0 % |
| Con la frase | 94,8 % | 91,0 % | 90,3 % |
| Con la frase y las reglas | 94,8 % | 91,2 % | 90,4 % |

Recall oracle (la lectura correcta aparece en cualquier posición de la lista): 93,2 % de las palabras.

Cobertura sobre texto sin anotaciones (porcentaje de palabras en ejecución leíbles, excluyendo puntuación, dígitos y letras latinas); no es exactitud:

| Texto | Palabras | Desde el lexico | Conjeturada | Sin lectura |
|---|---|---|---|---|
| FLORES+ (dev y devtest) | 36.316 | 93,3 % | 6,5 % | 0,2 % |
| IndicVoices-R, habla espontanea | 1.036.624 | 97,0 % | 2,4 % | 0,6 % |
| IndicVoices-R, lectura en voz alta | 11.773 | 93,6 % | 5,1 % | 1,2 % |

No se han publicado resultados de benchmarks comparativos con modelos neuronales de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada: ninguna. No hay pesos neuronales; la inferencia se basa en JSON y scripts Python.
- GPU recomendadas: no aplica; el sistema no usa aceleración gráfica.
- Cabe en cualquier ordenador: funciona en CPU, desde un portátil hasta un servidor sin GPU.
- Memoria RAM: no especificada explícitamente, pero un léxico de ~33.000 palabras y 325 sufijos en JSON es de pocos megabytes.
- Despliegue: ejecución directa con Python 3.8+ (`analyser.py`, `context/disambiguate.py`, `cg/cg.py`), servidor web local con `python3 -m http.server -d page`. Los módulos `cg/` y `fst/` requieren herramientas externas (`vislcg3` y HFST, respectivamente). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos neuronales.
- Latencia y throughput: no se especifican medidas. Al ser análisis determinista en CPU, es adecuado para procesar hasta ~1 millón de palabras (caso IndicVoices-R reportado) sin requisitos gráficos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño / recursos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MorphBRX | Analizador morfológico determinista (lexicón + CG + HFST) | Bodo (brx) | ~33.000 palabras, 325 sufijos, 141 reglas CG | MIT / CC BY-SA 4.0 | Hugging Face y código en GitHub |
| UniMorph Bodo | Léxico de inflexión/derivación morfológica | Bodo (brx) | Base de patrones de derivación | Indicada en el repositorio original (no confirmada en la información disponible) | GitHub |
| UD_Bodo-BDT | Treebank anotado (datos, no modelo) | Bodo (brx) | Conjunto de dependencias anotado | CC BY-SA 4.0 | GitHub de Universal Dependencies |
| Sistemas FST genéricos para lenguas baja recursos | Transductores de estados finitos | Diversas | Variable | Variable | Variable |

Los tres primeros son centros de recursos, no modelos comparables en rendimiento: MorphBRX es una herramienta lista para inferir, UniMorph Bodo aporta patrones morfológicos y UD_Bodo-BDT aporta datos de evaluación. No se dispone de datos publicados de un analizador morfológico neuronal comparable para bodo en la información proporcionada.

## Limitaciones y advertencias

- Cobertura de reglas limitada: la Constraint Grammar solo contiene reglas para palabras que aparecieron en las frases de entrenamiento de UD_Bodo-BDT y en una comprobación sobre otro texto; se esperan más errores en habla transcrita sin puntuación.
- Palabras fuera del léxico: reciben una lectura "conjeturada" marcada como `guess`, con menor fiabilidad.
- Entrada romanizada restringida: acepta Standard Roman y su escritura simplificada (sin la `h` extra), pero no todas las grafías usadas en chat. Para esas variantes el autor remite al Bodo Roman Lexicon.
- Sin glosas semánticas: el léxico está pensado para análisis de texto, por lo que incluye préstamos, nombres y variantes ortográficas, pero no ofrece significados.
- Reproducibilidad incompleta: los scripts que aprendieron `weights.json` y `context.json` no se incluyen en la release, por lo que no se pueden reentrenar los pesos sin el corpus y el léxico originales.
- Licencia dual y obligaciones de atribución: el código es MIT, pero los datos (`core.json`, `weights.json`, `context.json`, `bodo.cg3` y los archivos `.hfstol`) son CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición de obras derivadas si se redistribuyen esos recursos.
- Tamaño del repositorio: en la ficha de Hugging Face aparece 0,0 GB, pero el contenido descrito es sustancial; conviene verificar el peso real del repositorio antes de integrarlo en un pipeline.
- Sin métricas publicadas de comparación con modelos neuronales y sin descargas ni validación comunitaria en el momento de redactar esta ficha.
- El autor advierte de que algunas palabras que faltaban en los textos de evaluación se han ido añadiendo al léxico, por lo que texto completamente nuevo podría obtener puntuaciones ligeramente más bajas que las reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proudcatfish/MorphBRX
- Demostración web (Space): https://huggingface.co/spaces/proudcatfish/MorphBRX
- Repositorio en GitHub: https://github.com/dhrubajgayary-blip/MorphBRX
- Treebank de referencia UD_Bodo-BDT: https://github.com/UniversalDependencies/UD_Bodo-BDT
- UniMorph Bodo: https://github.com/unimorph/brx
- Bodo Roman Lexicon (DOI): https://doi.org/10.5281/zenodo.25650991
- Bihung: https://bihung.org
