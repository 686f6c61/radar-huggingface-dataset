# uxitanq/grammardb_fst

## Resumen

`uxitanq/grammardb_fst` no es un modelo neuronal, sino un diccionario morfologico compacto para el bielorruso implementado como un automata finito deterministico (DAWG, *directed acyclic word graph*). Dada una forma superficial, devuelve todas sus lecturas posibles: el lema y una etiqueta morfologica con formato `PARADIGMA/FORMA` (por ejemplo, `NCIINF3/GS` para genitivo singular de un sustantivo femenino de tercera declinacion). Esta construido a partir de GrammarDB, el lexico morfologico del corpus nacional bielorruso (bnkorpus.info).

El recurso resuelve un problema concreto y poco cubierto: la lematizacion y el analisis morfologico del bielorruso sin depender de un modelo grande ni de una GPU. El artefacto principal, `fst_full.bin`, ocupa unos 6,3 MB y se consulta en memoria con Python puro, sin dependencias de aprendizaje profundo. Es relevante para quien construye pipelines de procesamiento de lengua bielorrusa de bajo coste, para preprocesado de corpus o para experimentos de morfologia computacional.

El recurso es *context-free* por diseno: enumera todas las lecturas de una forma y delega la desambiguacion en quien lo invoca (por frecuencia, por un etiquetador POS, etc.). El autor reporta un 88,5 % de precision de lema sobre la parte de test de UD Belarusian-HSE, con unas 41.000 palabras por segundo, y advierte de que parte de la brecha frente a etiquetadores contextuales se debe a diferencias de convencion entre GrammarDB y Universal Dependencies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Automata finito deterministico aciclico (DAWG) con reglas de lematizacion codificadas; no es una red neuronal |
| Parametros totales | no disponible (no aplica; recurso lexico, no modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (analisis por forma, sin contexto) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | bielorruso (`be`), ortografia oficial |
| Licencia | CC BY-SA 4.0 (datos derivados de GrammarDB); licencia del codigo sin especificar (marcador "FILL IN" en la model card) |
| Formato de pesos | binario propio (`fst_full.bin`, ~6,3 MB); codigo Python auxiliar (`automata.py`, `lemmatize.py`, `bench.py`, `tags.py`, `normalize.py`) |

## Arquitectura y entrenamiento

El recurso no se entrena: se compila. Cada fila de GrammarDB (forma, lema, etiqueta de paradigma, etiqueta de forma) se transforma en una cadena `forma SEP regla END etiqueta`, donde el lema no se almacena como texto sino como una regla del tipo "recorta *k* letras de la forma y anade un sufijo". Las formas con terminaciones similares comparten reglas y, por tanto, caminos en el automata. Las cadenas se insertan en orden y se fusionan los sufijos iguales para producir un automata aciclico minimo, que se congela en un array binario compacto (`fst_full.bin`). La consulta recorre las letras de la forma hasta el separador, enumera todas las continuaciones y decodifica cada regla para reconstruir el lema mediante `decode_rule(form, rule)`.

El sistema de etiquetas es `PARADIGMA/FORMA`: el paradigma codifica categoria, animacidad, genero y declinacion (por ejemplo `NCIINF3`), y la forma codifica caso, numero, tiempo, modo, etc. (por ejemplo `GS`). El modulo `tags.py` expande estas etiquetas a rasgos legibles con nombres estilo Universal Dependencies, pero el autor advierte de que el esquema se reconstruyo a partir de los datos y sus estadisticas de frecuencia, no de documentacion oficial, por lo que las posiciones marcadas como inciertas pueden ser erroneas. La version o commit de GrammarDB usado y el recuento de entradas, estados y arcos aparecen como "FILL IN" en la model card.

## Capacidades

- Lematizacion del bielorruso: devuelve el lema de una forma dada, con reglas de recorte y sufijo.
- Analisis morfologico completo: devuelve todas las lecturas de una forma con etiqueta de paradigma y de forma.
- Analisis sin contexto: enumera todas las lecturas de formas ambiguas, sin elegir una.
- Desambiguacion opcional por frecuencia: el autor menciona una estrategia de eleccion de lectura por frecuencia entre las disponibles.
- Normalizacion de formas: `normalize.norm_form` trata variantes de apostrofo y letras latinas visualmente identicas antes de la consulta.
- Expansion de etiquetas a rasgos legibles mediante `tags.describe`.
- Sin tool calling, sin agentes, sin vision, sin audio y sin modo de razonamiento: no son capacidades de este recurso.
- Procesamiento por lotes de alta velocidad: unas 41.000 palabras por segundo en la evaluacion reportada.

## Casos de uso

- Preprocesado de corpus bielorrusos: lematizar y etiquetar morfologicamente grandes volumenes de texto antes de indexar en un motor de busqueda o de construir un modelo de lenguaje; la velocidad de 41.000 palabras por segundo y los 6,3 MB de memoria lo hacen viable en cualquier maquina.
- Busqueda y recuperacion de informacion: reducir consultas y documentos a lemas para que la busqueda por "сталі" recupere tambien las formas de "сталь" y "стаць", con el etiquetado morfologico como filtro adicional.
- Analisis linguistico y morfologia computacional: obtener todas las lecturas de una forma para estudiar ambiguedad, homonimia y paradigmas flexivos en bielorruso.
- Enriquecimiento de anotaciones para NLP: servir como capa de lematizacion determinista y rapida junto a un etiquetador contextual (UDPipe, Stanza) o como componente de respaldo cuando no se dispone de GPU.
- Construccion de recursos derivados: generar listas de lemas, paradigmas o pares forma-lema para entrenar o evaluar otros sistemas, dado que el formato binario y el codigo de construccion son abiertos.
- Ensenanza y lexicografia: consultar todas las lecturas de una forma con su descripcion de rasgos para materiales didacticos o revision de entradas lexicas.
- Desambiguacion en pipelines de bajo coste: combinar la eleccion por frecuencia con un etiquetador POS ligero para tareas donde no se justifica un modelo neuronal grande.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre la parte de test de UD Belarusian-HSE (12.357 palabras, ortografia oficial, tokenizacion gold, insensible a mayusculas, palabras desconocidas contadas como error):

| Sistema | Precision de lema | Notas |
|---|---|---|
| Diccionario FST con eleccion por frecuencia | 88,5 % | ~41.000 palabras/s; sigue convenciones de GrammarDB |
| UDPipe 1 | 93,9 % | Entrenado en ese corpus con sus convenciones de lema |
| Stanza | ~96 % | Entrenado en ese corpus con sus convenciones de lema |

El autor advierte de que la brecha se explica en buena parte por el desajuste de convenciones entre GrammarDB y UD (por ejemplo `яны`/`іх`, `таго`/`тое`, participios) y por un 5,8 % de palabras desconocidas, y que el 88,5 % no debe interpretarse como la precision intrinseca del diccionario. En una prueba manual de 51 contextos homonimos (12 formas como `сталі`, `ката`, `мыла`, con un diccionario pequeno derivado de corpus, no con este fichero), la eleccion por frecuencia acerto en torno al 47 % de los contextos.

## Requisitos de hardware

- VRAM: no requiere GPU; el recurso se carga en memoria principal.
- Memoria RAM: aproximadamente 6,3 MB para `fst_full.bin`, mas el overhead del interprete de Python.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: funciona en portatiles, Raspberry Pi y contenedores pequenos.
- Despliegue: Python puro con los modulos incluidos (`automata.py`, `lemmatize.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un recurso lexico.
- Latencia y throughput: unas 41.000 palabras por segundo en la evaluacion reportada, con precision de lema del 88,5 % en el test de UD Belarusian-HSE.

## Comparativa con modelos similares

| Recurso | Tipo | Cobertura | Precision de lema | Contexto | Licencia |
|---|---|---|---|---|---|
| `uxitanq/grammardb_fst` | FST/DAWG lexico | GrammarDB (5,8 % OOV en test UD) | 88,5 % (UD Belarusian-HSE) | No | CC BY-SA 4.0 (datos) |
| UDPipe 1 | Etiquetador neuronal | Entrenado en UD Belarusian-HSE | 93,9 % | Si | no disponible en la informacion |
| Stanza | Etiquetador neuronal | Entrenado en UD Belarusian-HSE | ~96 % | Si | no disponible en la informacion |

La comparacion es asimetrica: los dos etiquetadores son modelos neuronales contextuales entrenados sobre el mismo corpus de evaluacion y sus convenciones de lema, mientras que el FST es un recurso lexico determinista que sigue las convenciones de GrammarDB. El FST gana en coste, velocidad, tamano y reproducibilidad; los etiquetadores ganan en precision y en desambiguacion contextual. No se dispone de datos sobre otros lematizadores bielorrusos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin contexto: las formas ambiguas devuelven varias lecturas y la eleccion queda en manos de quien invoca; la desambiguacion por frecuencia acerto en torno al 47 % en la prueba manual de 51 contextos homonimos.
- Cobertura limitada a GrammarDB: un 5,8 % de tokens del test de UD eran desconocidos (lista vacia como resultado OOV).
- Disenado y evaluado para la ortografia oficial del bielorruso; otras variantes ortograficas no estan cubiertas.
- El esquema de etiquetas se reconstruyo a partir de los datos y sus estadisticas, no de documentacion oficial; algunas posiciones pueden ser erroneas.
- Diferencias de convencion de lema frente a Universal Dependencies (por ejemplo `яны`/`іх`, `таго`/`тое`, participios) que afectan a la comparacion con otros sistemas.
- La model card deja como "FILL IN" la version o commit de GrammarDB, el recuento de entradas, estados y arcos, y la licencia del codigo; conviene resolverlo antes de un uso en produccion.
- La licencia CC BY-SA 4.0 de los datos impone atribucion y compartir igual: los productos derivados de `fst_full.bin` deben distribuirse bajo la misma licencia, lo que puede ser incompatible con usos comerciales cerrados.
- No hay datos publicados sobre sesgos ni sobre riesgo de alucinacion porque no es un modelo generativo; el riesgo equivalente es devolver lecturas incorrectas o vacias para formas fuera de cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/uxitanq/grammardb_fst
- GrammarDB (repositorio): https://github.com/Belarus/GrammarDB
- Sitio del proyecto GrammarDB: https://bnkorpus.info
- UD Belarusian-HSE (corpus de evaluacion): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
