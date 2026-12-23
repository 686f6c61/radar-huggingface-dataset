# tenzdelek/tsegment

## Resumen

Tsegment es un modelo de segmentación de palabras en tibetano desarrollado por el usuario TenzDelek. Aborda un problema específico del idioma tibetano: la escritura no separa palabras con espacios, sino que utiliza el tsek (་) como separador de sílabas, lo que hace necesaria la segmentación automática en palabras para tareas de PLN como análisis morfosintáctico, traducción automática o búsqueda.

El modelo es un BERT pequeño de 4 capas y anchura 256 (10,9 millones de parámetros, 44 MB) con cabeza de clasificación de tokens, entrenado mediante destilación de un modelo mayor (`KoichiYasuoka/bert-base-tibetan` ajustado, 434 MB, disponible en la revisión `large`). Etiqueta cada sílaba con cuatro posibles etiquetas (inicio de palabra, interior, e inicio/interior con partícula fusionada) y separa las partículas fusionadas (འི, ས, ར, འམ, འང, འོ). Se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse en CPU.

Su relevancia radica en que ofrece una segmentación con reglas documentadas y un rendimiento superior a alternativas como Botok o BERT-UPOS en su propio benchmark, con un modelo lo suficientemente pequeño para inferencia en CPU a alta velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de clasificación de tokens |
| Parametros totales | 10.933.508 (aprox. 10,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 tokens de entrada (ventanas sin solapamiento por encima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT reducido de 4 capas y anchura 256 con cabeza de token-classification. Cada sílaba tibetana recibe una de cuatro etiquetas: `B` (inicio de palabra), `I` (interior de palabra), `B+P` e `I+P` (sílaba que además porta una partícula fusionada, que se separa después). Las secuencias de dígitos y de letras no tibetanas se mantienen enteras por regla. El modelo pequeño se entrenó para imitar a un modelo mayor (el BERT base tibetano ajustado, revisión `large`), con un 70% de la pérdida procedente de las probabilidades del modelo grande y un 30% de las etiquetas del corpus; sus embeddings de sílaba se inicializan como proyección de los del modelo grande.

Los datos de entrenamiento proceden de tres fuentes: unos 550.000 fragmentos revisados por humanos de WeBuddhist/Bo-word-segmentation-data (comentario clásico y texto de diccionario moderno), unas 10.400 frases de noticias corregidas con listas de palabras y reglas, y 6.000 frases coloquiales construidas a partir de piezas cortadas a mano. El modelo pequeño se entrenó durante tres épocas (batch 64, learning rate 5e-4); el grande, una época (batch 32, learning rate 5e-5). Los datos de entrenamiento no son públicos.

## Capacidades

- Segmentación de palabras en tibetano clásico, moderno y coloquial.
- Etiquetado de sílabas con cuatro categorías (B, I, B+P, I+P).
- Separación de partículas fusionadas (འི, ས, ར, འམ, འང, འོ) del resto de la palabra.
- Preservación por regla de secuencias de dígitos y de letras no tibetanas.
- Inferencia en CPU.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- No es un modelo generativo: es un clasificador de tokens.

## Casos de uso

- Preprocesado para PLN en tibetano: segmentar texto antes de alimentar modelos de análisis morfosintáctico, NER o traducción automática, ya que el tibetano no separa palabras con espacios y estos sistemas necesitan límites de palabra.
- Indexación y búsqueda en corpus tibetanos: dividir documentos en palabras para construir índices invertidos o motores de búsqueda léxica sobre textos clásicos y modernos.
- Digitalización de textos budistas clásicos: procesar comentarios y textos canónicos para facilitar su consulta y análisis léxico, aprovechando el entrenamiento sobre el corpus de WeBuddhist.
- Análisis de prensa en tibetano moderno: segmentar noticias para estudios de frecuencia léxica, extracción de términos o seguimiento temático.
- Procesamiento de texto coloquial y transcripciones: segmentar conversaciones o transcripciones, aunque con la advertencia de que el rendimiento en habla real será inferior al del benchmark coloquial.
- Enriquecimiento de herramientas de escritura: integrar la segmentación en editores o correctores ortográficos tibetanos para resaltar límites de palabra y partículas.
- Pipelines de bajo coste en producción: al ejecutarse en CPU a unas 33.500 sílabas por segundo (en un Mac M3), es adecuado para procesar grandes volúmenes sin GPU.

## Benchmarks y rendimiento

F1 de fronteras en el benchmark Tsegment v1 (900 frases cortadas a mano, 300 de cada variedad):

| Segmentador | Clásico | Coloquial | Moderno | Total |
|---|---|---|---|---|
| Sílaba (corte en cada tsek) | 0.776 | 0.833 | 0.753 | 0.779 |
| BERT-UPOS (Yasuoka) | 0.902 | 0.926 | 0.889 | 0.902 |
| Botok 1.1.7 | 0.954 | 0.940 | 0.899 | 0.925 |
| Tsegment | 0.969 | 0.992 | 0.969 | 0.975 |
| Tsegment, versión large | 0.972 | 0.993 | 0.968 | 0.975 |

En las 100 emisiones de Moore & Li (2026), que siguen otras reglas, Tsegment obtiene 0.797 en palabras completas (versión large 0.801, Botok 0.704, BERT-UPOS 0.768).

Velocidad en CPU de un Mac M3: unas 33.500 sílabas por segundo, frente a unas 8.300 de Botok y 2.100 de la versión large.

Advertencias del propio autor: el benchmark sigue las reglas de Tsegment, por lo que parte de la diferencia con otras herramientas es de convención, no de error; la puntuación coloquial es la más favorable porque las frases coloquiales del benchmark y del entrenamiento las escribió el mismo autor; el benchmark no se usó para entrenar ni ajustar.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 44 MB en safetensors y está diseñado para CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, aunque no es necesario.
- Opciones de despliegue: paquete `tsegment` (recomendado por el autor, que gestiona la división en sílabas y la reconstrucción de palabras); no se recomienda usar directamente un pipeline de `transformers`.
- Rendimiento estimado: unas 33.500 sílabas por segundo en CPU de Mac M3; la versión large ronda las 2.100 sílabas por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | F1 total (benchmark Tsegment) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsegment | 10,9 M | BERT pequeño + reglas | 0.975 | Apache-2.0 | Hugging Face + paquete `tsegment` |
| Tsegment large | no disponible (434 MB) | BERT base tibetano ajustado | 0.975 | Apache-2.0 | Revisión `large` en el mismo repo |
| Botok 1.1.7 | no disponible | Segmentador basado en reglas/diccionarios | 0.925 | no disponible | Paquete Botok |
| BERT-UPOS (Yasuoka) | no disponible | BERT base tibetano con etiquetado UPOS | 0.902 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sigue un único conjunto de reglas; si se necesita la convención de Botok u otra, los cortes diferirán de forma sistemática.
- Los compuestos raros y los nombres extranjeros a veces se cortan en dos.
- No se han probado textos con muchas faltas de ortografía ni texto mixto tibetano-chino o tibetano-inglés.
- Las entradas de más de 510 tokens se dividen en ventanas sin solapamiento, por lo que una palabra en el borde de una ventana puede cortarse mal.
- La puntuación coloquial del benchmark está inflada porque el autor escribió tanto las frases de evaluación como las de entrenamiento; el habla real o transcrita rendirá peor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir segmentaciones incorrectas en dominios no vistos.
- El modelo base de la versión large (`KoichiYasuoka/bert-base-tibetan`) deriva de `Pagewood/Tibetan-BERT-wwm`, cuya model card no declara licencia; conviene revisar la procedencia si se usa comercialmente.
- El código y el modelo se publican bajo Apache-2.0, pero los datos de entrenamiento no son públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzdelek/tsegment
- Repositorio de código, benchmark y reglas: https://github.com/TenzDelek/Tsegment
- Reglas de segmentación: https://github.com/TenzDelek/Tsegment/blob/main/docs/rules.md
- Resultados completos: https://github.com/TenzDelek/Tsegment/blob/main/docs/results.md
- Corpus de entrenamiento: https://github.com/WeBuddhist/Bo-word-segmentation-data
- Modelo base: https://huggingface.co/KoichiYasuoka/bert-base-tibetan
- Modelo original de BERT tibetano: https://huggingface.co/Pagewood/Tibetan-BERT-wwm
