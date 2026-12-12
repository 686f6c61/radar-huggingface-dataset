# PiotrSty/HIP-tokenizer

## Resumen

HIP-tokenizer es un tokenizador de vocabulario de 262 089 entradas desarrollado por PiotrSty, orientado principalmente al polaco pero con cobertura multilingue (ingles, aleman, espanol y frances), codigo y matematicas. No es un modelo de lenguaje completo, sino un componente de tokenizacion publicado como repositorio independiente bajo la libreria `transformers` y licencia Apache 2.0.

Su propuesta tecnica combina la construccion del vocabulario mediante SuperBPE en dos etapas (la segunda etapa incorpora tokens multi-palabra) con un decodificador de camino minimo basado en Unigram/Viterbi con puntuaciones uniformes, que equivale a minimizar el numero de tokens por secuencia. El autor reporta un round-trip sin perdidas del 100 por cien y una mejora de compresion de aproximadamente un 2 por cien frente a BPE voraz sobre el mismo vocabulario.

Es relevante para equipos que entrenan o ajustan modelos con fuerte presencia de polaco y codigo, ya que la composicion del corpus de entrenamiento esta explicitamente sesgada hacia esos dominios (41 por cien polaco, 19 por cien codigo, 9 por cien llamadas a herramientas en JSON sintetico). El repositorio no incluye pesos de modelo ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (2 etapas) con decodificador shortest-path (Unigram/Viterbi) |
| Parametros totales | no disponible (no es un modelo neuronal con pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | pl, en, de, es, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (compatible con la libreria `tokenizers` / `transformers`) |

| Parametro adicional | Valor |
|---|---|
| Tamano del vocabulario | 262 089 entradas |
| Metodo de decodificacion | Camino minimo (Viterbi) con puntuaciones uniformes |
| Round-trip | 100 por cien sin perdidas (segun el autor) |
| Composicion del corpus | PL 41 %, EN 20 %, codigo 19 %, agent/tool-call 9 %, DE/ES/FR 3 % cada uno, matematicas 2 % |
| Fuentes de datos | FineWeb-2 `pol_Latn`, Wikipedia polaca, FineWeb-Edu, code-search-net (permisivo), JSON sintetico, Wikipedia DE/ES/FR, open-web-math |

## Arquitectura y entrenamiento

El vocabulario se construye con SuperBPE en dos etapas: la primera aplica BPE convencional sobre el corpus y la segunda introduce tokens que abarcan varias palabras, lo que reduce el numero de tokens necesarios para secuencias frecuentes. El decodificador no usa BPE voraz, sino una busqueda de camino minimo sobre el grafo de segmentaciones posibles, resuelta con Viterbi sobre un modelo Unigram cuyas puntuaciones se fijan de forma uniforme. El efecto practico es que, entre todas las segmentaciones validas, se elige la de menor numero de tokens.

El corpus de entrenamiento esta desproporcionadamente centrado en polaco (41 por cien, con FineWeb-2 `pol_Latn` y Wikipedia), seguido de ingles (20 por cien, FineWeb-Edu), codigo permisivo de code-search-net (19 por cien), JSON sintetico de llamadas a herramientas y agentes (9 por cien), aleman, espanol y frances con un 3 por cien cada uno (Wikipedia) y matematicas de open-web-math (2 por cien). No se documentan fases de RLHF ni DPO, ya que no se trata de un modelo generativo. La innovacion destacable es la combinacion de tokens multi-palabra con decodificacion de camino minimo, que el autor cifra en una ganancia de compresion de en torno al 2 por cien respecto a BPE voraz con el mismo vocabulario.

## Capacidades

- Segmentacion de texto sin perdidas (round-trip verificado al 100 por cien) en polaco, ingles, aleman, espanol y frances.
- Tokenizacion optimizada para polaco, con vocabulario derivado mayoritariamente de corpus polacos.
- Cobertura reforzada de codigo fuente gracias al 19 por cien de code-search-net en el corpus.
- Soporte de estructuras JSON de llamadas a herramientas y agentes, por el 9 por cien de datos sinteticos de ese tipo.
- Cobertura de expresiones matematicas a partir de open-web-math.
- Compatibilidad con la libreria `transformers` y el ecosistema `tokenizers` (carga via `Tokenizer.from_file`).
- Minimizacion del numero de tokens por secuencia mediante decodificacion shortest-path.
- No incluye generacion de texto, razonamiento, vision, audio ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje centrados en polaco: el vocabulario, con un 41 por cien de corpus polaco, reduce la fragmentacion de palabras polacas y mejora la eficiencia por token en modelos nuevos o ajustados para ese idioma.
- Preentrenamiento de modelos de codigo con soporte multilingue: el 19 por cien de codigo permisivo en el corpus hace que identificadores y sintaxis se segmenten de forma mas compacta, lo que reduce el coste de secuencia en pipelines de entrenamiento.
- Formateo de datos para agentes y function calling: la presencia de JSON sintetico de llamadas a herramientas facilita que las claves y estructuras de tool calls se representen con menos tokens.
- Procesamiento de corpus multilingues europeos (PL/EN/DE/ES/FR): util para pipelines de ingestión y deduplicacion donde se requiere un tokenizador unico con cobertura en los cinco idiomas.
- Evaluacion comparativa de compresion: sirve como referencia para medir la eficiencia de tokenizacion (tokens por caracter) frente a tokenizadores BPE convencionales en corpus polacos y de codigo.
- Procesamiento de documentacion tecnica con formulas: la cuota de matematicas de open-web-math permite segmentar expresiones matematicas con menos fragmentacion en articulos cientificos y manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado por el autor es la mejora de compresion de aproximadamente un 2 por cien respecto a BPE voraz con el mismo vocabulario, y el round-trip sin perdidas del 100 por cien.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU para funcionar.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabe en cualquier consumer GPU o incluso en CPU: el fichero `tokenizer.json` con 262 089 entradas ocupa del orden de pocos megabytes.
- Opciones de despliegue: libreria `tokenizers` (Rust/Python), `transformers`, y cualquier servidor de inferencia que acepte un `tokenizer.json` (vLLM, TGI) como componente de tokenizacion de un modelo compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend, aunque la decodificacion shortest-path anade coste de busqueda frente a BPE voraz.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas principales | Metodo | Licencia |
|---|---|---|---|---|
| HIP-tokenizer (PiotrSty) | 262 089 | pl, en, de, es, fr, codigo, matematicas | SuperBPE + shortest-path | Apache 2.0 |
| Tokenizador de Llama 3 | 128 256 | multilingue (128k) | BPE | Llama 3 Community License |
| Tokenizador de Qwen2.5 | 151 643 | multilingue | BPE | Apache 2.0 |
| Tokenizador de Mistral (v3) | 131 072 | multilingue | BPE | Apache 2.0 |

Los datos de los tokenizadores comparados corresponden a informacion publica general y no a mediciones directas sobre este repositorio; no se dispone de comparativas de compresion publicadas entre HIP-tokenizer y esas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza inferencia; solo segmenta y reconstruye texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La composicion del corpus esta fuertemente sesgada hacia polaco (41 por cien); el rendimiento en espanol, aleman y frances depende solo de Wikipedia (3 por cien cada uno) y puede ser inferior al de tokenizadores con corpus mas equilibrados.
- La decodificacion shortest-path con puntuaciones uniformes prioriza la minima longitud de tokens, no la probabilidad linguistica; puede producir segmentaciones menos naturales en texto ambiguo.
- El coste computacional de la busqueda Viterbi es mayor que el de una tokenizacion BPE voraz, lo que puede afectar al throughput en preprocesamiento a gran escala.
- No se documentan evaluaciones de sesgo, robustez ni comportamiento con texto fuera de dominio (por ejemplo, idiomas no listados).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los corpus de entrenamiento (FineWeb-2, code-search-net permisivo, open-web-math) si se requiere trazabilidad legal completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-tokenizer
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
- Libreria `transformers`: https://github.com/huggingface/transformers
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
