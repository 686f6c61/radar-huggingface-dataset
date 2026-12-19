# tenzdelek/tsegment

## Resumen

Tsegment es un modelo de segmentación de palabras para tibetano desarrollado por el usuario de Hugging Face tenzdelek. Se trata de un fine-tuning de `KoichiYasuoka/bert-base-tibetan` (BERT base, 108,4 millones de parámetros) con una cabeza de clasificación de tokens, entrenado para resolver un problema específico del tibetano: la escritura no separa palabras con espacios, sino con el signo tsek (་), por lo que dividir automáticamente un texto en palabras requiere un modelo dedicado.

El modelo etiqueta cada sílaba con cuatro posibles etiquetas (`B`, `I`, `B+P`, `I+P`), donde el sufijo `+P` marca partículas fusionadas (འི, ས, ར, འམ, འང, འོ) que deben separarse de la palabra a la que se adhieren. Está diseñado para texto tibetano clásico, moderno y coloquial, y se distribuye con un paquete Python (`tsegment`) que gestiona el preprocesado por sílabas y la reconstrucción de palabras.

Su relevancia radica en que mejora de forma clara a las alternativas publicadas (Botok 1.1.7, BERT-UPOS de Yasuoka y un segmentador por sílabas) en el benchmark propio del autor, con un F1 de fronteras de 0,975 en el conjunto agregado, y en que funciona en CPU sin necesidad de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) con cabeza de clasificación de tokens |
| Parámetros totales | 108.377.860 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 510 tokens (el paquete trocea entradas mayores en ventanas sin solapamiento) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión completa; el paquete no documenta cuantizaciones) |
| Idiomas soportados | Tibetano (código `bo`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | KoichiYasuoka/bert-base-tibetan |
| Tarea (pipeline) | token-classification |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `KoichiYasuoka/bert-base-tibetan`, un BERT base adaptado al tibetano, y le añade una cabeza de clasificación de tokens con cuatro etiquetas: `B` (inicio de palabra), `I` (interior de palabra), `B+P` e `I+P` (sílaba que además lleva una partícula fusionada). El paquete `tsegment` divide primero el texto en sílabas, las introduce en el modelo y convierte las etiquetas resultantes en palabras; las secuencias de dígitos y de letras no tibetanas se mantienen enteras por regla. Las partículas fusionadas se separan después: por ejemplo, བདེ་བའི་ se convierte en བདེ་བ + འི་.

El entrenamiento se realizó durante una época, con tamaño de lote 32 y tasa de aprendizaje 5e-5, sobre tres fuentes: aproximadamente 550.000 fragmentos revisados por humanos procedentes de WeBuddhist/Bo-word-segmentation-data (comentario clásico y texto de diccionario moderno), convertidos a las reglas de Tsegment y homogeneizados; unas 10.400 frases de noticias segmentadas por un modelo anterior y corregidas con listas de palabras y reglas; y 6.000 frases coloquiales construidas a partir de piezas segmentadas a mano. Los datos de entrenamiento no se han publicado.

## Capacidades

- Segmentación de palabras en texto tibetano clásico, moderno y coloquial, con detección y separación de partículas fusionadas (འི, ས, ར, འམ, འང, འོ).
- Clasificación de tokens por sílaba con cuatro etiquetas (`B`, `I`, `B+P`, `I+P`).
- Tratamiento por regla de secuencias de dígitos y de letras no tibetanas, que se conservan enteras.
- Ejecución en CPU sin GPU.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo exclusivamente de etiquetado de tokens.
- Capacidad multilingüe: limitada al tibetano (`bo`); el texto mixto tibetano-chino o tibetano-inglés no se ha probado.

## Casos de uso

- Digitalización de canon budista y comentarios clásicos: el modelo segmenta texto tibetano clásico con un F1 de fronteras de 0,972 en el benchmark del autor, lo que permite indexar y buscar palabras en corpus de comentario que originalmente no tienen separación por palabras.
- Construcción de diccionarios y concordancias: al separar partículas fusionadas, se obtienen lemas limpios (por ejemplo, བདེ་བ a partir de བདེ་བའི་) que se pueden agrupar en entradas de diccionario sin postprocesado manual.
- Procesamiento de noticias tibetanas: entrenado con unas 10.400 frases de noticias corregidas, es adecuado para pipelines de análisis de prensa digital en tibetano moderno (F1 de 0,968 en la categoría modern).
- Transcripción y análisis de habla coloquial: con F1 de 0,993 en la categoría coloquial del benchmark, sirve para segmentar transcripciones de conversaciones, aunque el propio autor advierte que el dato está sesgado porque las frases de prueba y las de entrenamiento las escribió la misma persona.
- Preprocesado para otros modelos de PLN en tibetano: la segmentación en palabras es un paso previo habitual para POS tagging, NER o traducción automática; Tsegment puede alimentar esos pipelines con entradas correctamente tokenizadas.
- Herramientas de escritura y corrección: integrado mediante el paquete `tsegment` en un editor o corrector, puede señalar cortes de palabra incorrectos o partículas mal adheridas en texto introducido por usuarios.
- Procesamiento por lotes en servidores sin GPU: al funcionar en CPU, es viable para digitalizar grandes volúmenes de texto tibetano en infraestructura convencional.

## Benchmarks y rendimiento

F1 de fronteras en Tsegment benchmark v1 (900 frases segmentadas a mano, 300 de cada variedad: clásico, coloquial y moderno):

| Segmentador | Clásico | Coloquial | Moderno | Todos |
|---|---|---|---|---|
| Sílabas (corte en cada tsek) | 0,776 | 0,833 | 0,753 | 0,779 |
| BERT-UPOS (Yasuoka) | 0,902 | 0,926 | 0,889 | 0,902 |
| Botok 1.1.7 | 0,954 | 0,940 | 0,899 | 0,925 |
| Tsegment | 0,972 | 0,993 | 0,968 | 0,975 |

En las 100 emisiones de Moore & Li (2026), que siguen otras reglas de segmentación, Tsegment obtiene 0,801 en palabras completas, frente a 0,704 de Botok y 0,768 de BERT-UPOS.

Advertencias del propio autor sobre estas cifras: el benchmark sigue las reglas de Tsegment, por lo que parte de la diferencia con otras herramientas es una diferencia de convenciones y no un error de ellas; la puntuación coloquial es la más favorable porque las frases de prueba y de entrenamiento coloquiales las escribió el mismo autor; y el benchmark no se usó para entrenar ni ajustar, y se evaluó una sola vez.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 108,4 millones de parámetros (unos 0,43 GB en fp32 y unos 0,22 GB en fp16); el paquete está pensado para ejecutarse en CPU, por lo que no requiere VRAM.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de memoria puede alojar el modelo en fp16, y una GPU consumer como una RTX 3060 o superior es más que suficiente si se quiere acelerar.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: paquete `tsegment` (instalado con `pip install git+https://github.com/TenzDelek/Tsegment`); el autor indica explícitamente que no se use mediante un pipeline estándar de `transformers`, porque el paquete se encarga de dividir en sílabas y reconstruir palabras. No hay información sobre integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | F1 (todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tsegment | BERT base + cabeza de clasificación de tokens | 108,4 M | 510 tokens | 0,975 | Apache-2.0 | Hugging Face + paquete Python |
| Botok 1.1.7 | Segmentador basado en reglas/diccionarios | No aplica | No aplica | 0,925 | No disponible en la información | Paquete Python |
| BERT-UPOS (Yasuoka) | BERT base tibetano con etiquetado UPOS | No disponible | No disponible | 0,902 | No disponible en la información | No disponible en la información |
| Segmentador por sílabas | Corte en cada tsek | No aplica | No aplica | 0,779 | No aplica | Regla trivial |

La comparación debe leerse con la cautela indicada por el autor: el benchmark sigue las reglas de Tsegment, de modo que la ventaja sobre Botok y BERT-UPOS incluye diferencias de convención. En el conjunto externo de Moore & Li (2026), con otras reglas, la ventaja se reduce a 0,801 frente a 0,768 de BERT-UPOS y 0,704 de Botok.

## Limitaciones y advertencias

- Sigue un único conjunto de reglas de segmentación; si se necesita la convención de Botok u otra, los cortes diferirán de forma sistemática.
- Los compuestos poco frecuentes y los nombres extranjeros a veces se cortan en dos.
- El texto con muchas faltas de ortografía y el texto mixto tibetano-chino o tibetano-inglés no se han probado.
- Las entradas de más de 510 tokens se dividen en ventanas sin solapamiento, por lo que una palabra en el borde de una ventana puede cortarse incorrectamente.
- La puntuación coloquial del benchmark está sesgada al alza: las frases de prueba y de entrenamiento coloquiales son del mismo autor, y el rendimiento en chat real o habla transcrita será inferior.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo no genera texto; el riesgo equivalente es una segmentación incorrecta en palabras raras o mal escritas.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la dependencia de las reglas y de la distribución de los datos de entrenamiento (comentario clásico, diccionario, noticias y coloquial).
- Restricciones de licencia: el código y el modelo ajustado se publican bajo Apache-2.0, lo que permite uso comercial. El modelo base `KoichiYasuoka/bert-base-tibetan` es Apache-2.0 y deriva de `Pagewood/Tibetan-BERT-wwm` (Universidad Normal de Qinghai y Universidad de Lanzhou), cuya model card no declara licencia; conviene revisar la procedencia antes de un uso comercial estricto.
- Los datos de entrenamiento no se han publicado, lo que dificulta auditar su composición.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenzdelek/tsegment
- Repositorio de código, benchmark y reglas: https://github.com/TenzDelek/Tsegment
- Reglas de segmentación: https://github.com/TenzDelek/Tsegment/blob/main/docs/rules.md
- Tablas completas de resultados: https://github.com/TenzDelek/Tsegment/blob/main/docs/results.md
- Datos de segmentación de palabras en tibetano: https://github.com/WeBuddhist/Bo-word-segmentation-data
- Modelo base: https://huggingface.co/KoichiYasuoka/bert-base-tibetan
- Modelo del que deriva el base: https://huggingface.co/Pagewood/Tibetan-BERT-wwm
