# PiotrSty/HIP-korean-128k

## Resumen

HIP-korean-128k es un tokenizador BPE (Byte-Pair Encoding) a nivel de byte disenado especificamente para coreano, con un vocabulario de 128 000 tokens. Lo desarrolla PiotrSty (Piotr Styla) y se publica bajo licencia Apache 2.0 en Hugging Face. No es un modelo de lenguaje: es el componente de tokenizacion que convierte texto en secuencias de identificadores y viceversa, y que determina la eficiencia con la que cualquier modelo puede procesar coreano.

El problema que resuelve es concreto: el coreano es una lengua aglutinante escrita en Hangul, un silabario con unos 2 350 bloques silabicos de uso moderno. Los tokenizadores genericos (cl100k_base de GPT-4, o200k_base de GPT-4o) descomponen las silabas en jamo o las fragmentan en piezas mas pequenas, lo que infla el numero de tokens por silaba y reduce el contexto efectivo. Este tokenizador mantiene las silabas completas: el 68,5 % del vocabulario son tokens de silaba completa y solo el 0,14 % son jamo descompuestos.

La relevancia ahora es de eficiencia: segun las mediciones del autor sobre texto coreano retenido (Wikipedia coreana y subconjunto C4 en coreano), HIP-korean-128k produce 0,601 tokens por silaba en Wikipedia y 0,700 en C4-ko, frente a 0,886 y 1,106 de klue/roberta-large, 0,950 y 0,991 de kanana-2-30b-a3b, o 1,227 y 1,206 de o200k_base. Es decir, entre un 32 % y un 51 % menos de tokens que las alternativas, lo que se traduce directamente en menos coste por token procesado y mas contenido dentro de la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE) con pre-tokenizacion por espacios; sin normalizacion Unicode (`normalizer = null`) |
| Parametros totales | No aplica (tokenizador); vocabulario de 128 000 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (especifico de un modelo de lenguaje, no del tokenizador); el "-128k" del nombre hace referencia al tamano de vocabulario, no a contexto |
| Tipos de cuantizacion | No aplica (los tokenizadores no se cuantizan) |
| Idiomas soportados | Coreano (`ko`) como idioma principal; incluye 40 096 tokens no Hangul (31,3 % del vocabulario) procedentes de datos en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la informacion proporcionada; el uso mostrado es mediante la libreria `tokenizers` de Hugging Face (`Tokenizer.from_pretrained`) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con pre-tokenizacion por espacios, `byte_fallback = true`, `unk_token = null` (sin token de desconocido), sin tokens especiales (no hay BOS, EOS ni PAD) y sin normalizacion Unicode. Al desactivar la normalizacion, el Hangul permanece en forma de silaba precompuesta en lugar de descomponerse en jamo; el autor reporta una penalizacion NFD del 0 %. El `byte_fallback` garantiza que cualquier secuencia de bytes, incluidos bytes crudos y emoji, pueda codificarse y decodificarse sin perdidas; el autor indica una verificacion de ida y vuelta sin perdidas en 4 de 4 muestras mas una prueba con bytes latin-1 crudos.

La composicion del vocabulario confirma el sesgo hacia el coreano: 87 904 tokens contienen Hangul (68,7 %), de los cuales 87 737 son de silaba completa (68,5 %) y 1 377 son silabas individuales distintas, lo que cubre el 58,6 % de las 2 350 silabas modernas. Solo hay 100 tokens de par jamo (0,1 %) y 43 de jamo individual (0,0 %).

El corpus de entrenamiento totalizo 389 millones de caracteres: Wikipedia coreana (267 MB, CC BY-SA 4.0), subconjunto C4 en coreano (81 MB, ODC-BY) y subconjunto C4 en ingles (40 MB, ODC-BY). El entrenamiento se ejecuto en una sola CPU en aproximadamente 53 minutos. El repositorio incluye el script `train_ko.py` para reproducir el proceso.

## Capacidades

- Codificacion y decodificacion sin perdidas de texto coreano en Hangul, incluyendo silabas precompuestas y terminaciones gramaticales de varias silabas.
- `byte_fallback` activo: cubre cualquier secuencia de bytes, texto en latin-1, simbolos y emoji, sin necesidad de token de desconocido.
- Sin tokens especiales: el integrador debe anadir manualmente BOS, EOS, PAD o tokens de chat si el modelo que use el tokenizador los requiere.
- Compresion de texto coreano: 0,601 tokens por silaba en Wikipedia coreana y 0,700 en C4-ko.
- Tokenizacion de texto no coreano: el 31,3 % del vocabulario no contiene Hangul, por lo que hay cierta cobertura de ingles y de otros alfabetos latinos a nivel de byte.
- No tiene capacidades de generacion, razonamiento, codigo, vision ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en coreano desde cero: el tokenizador reduce entre un 32 % y un 51 % los tokens por silaba frente a alternativas, lo que disminuye el coste de entrenamiento y permite que mas contenido coreano quepa en la misma longitud de contexto.
- Extension del contexto efectivo en modelos existentes: al reentrenar o adaptar un modelo con este vocabulario, una ventana de 8 192 tokens alberga mas texto coreano que con cl100k_base, lo que mejora la cobertura de documentos largos sin cambiar la arquitectura.
- Reduccion de costes de API e inferencia: en servicios de atencion al cliente o procesamiento de documentos coreanos, cada peticion consume menos tokens, lo que se traduce en menor facturacion por parte de proveedores que cobran por token.
- Preprocesamiento de corpus para investigacion linguistica o NLP en coreano: la preservacion de silabas completas (0 % de penalizacion NFD) evita artefactos de fragmentacion que sesgan estadisticas de frecuencia de silabas y morfemas.
- Indexacion y busqueda incremental en coreano: un tokenizador con menos tokens por silaba reduce el tamano de los indices invertidos y acelera el analisis de consultas en motores de busqueda orientados a Hangul.
- Integracion en pipelines propios de Hugging Face `tokenizers`: la API `Tokenizer.from_pretrained("PiotrSty/HIP-korean-128k")` permite sustituir el tokenizador de un modelo coreano existente o usarlo en tokenizacion offline con Rust, ya que la libreria `tokenizers` esta escrita en Rust y expone bindings para Python.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de eficiencia de tokenizacion (tokens por silaba Hangul, menor es mejor), medidos sobre texto coreano retenido con el mismo metodo para todos los tokenizadores:

| Tokenizador | Vocabulario | ko-wiki | c4-ko |
|---|---:|---:|---:|
| HIP-korean-128k | 128 000 | 0,601 | 0,700 |
| klue/roberta-large | 32 000 | 0,886 | 1,106 |
| kanana-2-30b-a3b (Kakao) | 128 256 | 0,950 | 0,991 |
| SOLAR-Open2-250B (Upstage) | 196 608 | 1,008 | 1,008 |
| K-EXAONE-236B (LG) | 153 600 | 1,025 | 0,983 |
| HyperCLOVAX-SEED-32B (Naver) | 128 256 | 1,071 | 1,096 |
| EXAONE-4.0-32B (LG) | 102 400 | 1,159 | 1,181 |
| kanana-1.5-8b (Kakao) | 128 259 | 1,211 | 1,239 |
| o200k_base (GPT-4o) | 200 019 | 1,227 | 1,206 |
| Mistral-Small-24B | 131 072 | 1,256 | 1,297 |
| DeepSeek-V3 | 128 815 | 1,345 | 1,389 |
| Qwen3-8B | 151 669 | 1,458 | 1,409 |
| cl100k_base (GPT-4) | 100 277 | 1,823 | 1,836 |

El autor resume las diferencias como un 32 % menos de tokens frente al mejor tokenizador de referencia (klue/roberta), un 37-41 % menos frente a los tokenizadores de los modelos insignia de Kakao, LG y Upstage, y un 51 % menos frente a GPT-4o.

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el objeto evaluado es unicamente el tokenizador.

## Requisitos de hardware

- VRAM: no aplica. Es un tokenizador de 128 000 entradas; el fichero de vocabulario ocupa unos pocos megabytes y reside en memoria RAM, no en VRAM.
- GPU recomendadas: ninguna. El entrenamiento del autor se ejecuto en una sola CPU en aproximadamente 53 minutos, y la inferencia de tokenizacion es una operacion de CPU.
- Consumer GPU: no requiere GPU; funciona en cualquier maquina con Python y la libreria `tokenizers`.
- Despliegue: libreria `tokenizers` de Hugging Face (Rust con bindings de Python), `transformers` si se asocia a un modelo, o cualquier pipeline que consuma un `tokenizer.json` de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. El despliegue en Rust ofrece procesamiento por lotes paralelizable entre hilos de CPU.

## Comparativa con modelos similares

Comparativa con tokenizadores de la misma categoria (coreano, BPE), segun los datos publicados por el autor:

| Tokenizador | Vocabulario | ko-wiki (tokens/silaba) | c4-ko (tokens/silaba) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-korean-128k | 128 000 | 0,601 | 0,700 | Apache 2.0 | Hugging Face, repo de 0,0 GB, 0 descargas, 0 likes (creado el 2026-12-31) |
| klue/roberta-large | 32 000 | 0,886 | 1,106 | No disponible en la informacion proporcionada | Disponible en Hugging Face (referencia de la comunidad KLUE) |
| kanana-2-30b-a3b (Kakao) | 128 256 | 0,950 | 0,991 | No disponible en la informacion proporcionada | Disponible junto al modelo kanana-2-30b-a3b |
| o200k_base (GPT-4o) | 200 019 | 1,227 | 1,206 | No disponible en la informacion proporcionada | Tokenizador no abierto de OpenAI |
| cl100k_base (GPT-4) | 100 277 | 1,823 | 1,836 | No disponible en la informacion proporcionada | Tokenizador no abierto de OpenAI |

Las comparativas de licencia y disponibilidad de los tokenizadores de terceros no se detallan en la model card; solo se confirma la licencia Apache 2.0 de HIP-korean-128k.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas; cualquier evaluacion de calidad linguistica depende del modelo de lenguaje al que se asocie.
- Vocabulario orientado al coreano: el 68,7 % de los tokens contiene Hangul; aunque hay 40 096 tokens no Hangul, el rendimiento en otros idiomas (excepto cierta cobertura de ingles) no esta medido ni garantizado.
- Sin tokens especiales: no incluye BOS, EOS, PAD ni tokens de chat. Integrarlo en un modelo que los espere requiere definirlos manualmente y, en su caso, ampliar el vocabulario, lo que invalida la reproducibilidad directa del entrenamiento.
- Sin normalizacion Unicode: textos en forma NFD o con caracteres combinantes no se normalizan a NFC, por lo que la tokenizacion puede diferir entre representaciones equivalentes del mismo texto. Esto es una decision deliberada (penalizacion NFD del 0 %) pero obliga al usuario a normalizar aguas arriba si su corpus no esta en NFC.
- Corpus de entrenamiento limitado a tres fuentes publicas (Wikipedia coreana, C4 coreano y C4 ingles, 389 M caracteres en total): puede existir sesgo hacia el registro enciclopedico y web de esas fuentes, con menor cobertura de jerga, dialectos o coreano informal.
- Sin datos de benchmarks de tarea ni de calidad de tokenizacion en dominios especializados (legal, medico, tecnico) mas alla de los dos conjuntos reportados.
- Repositorio recien creado (0 descargas, 0 likes en la informacion disponible): no hay validacion independiente por parte de terceros.
- Riesgo de alucinacion: no aplica al tokenizador en si; cualquier alucinacion provendra del modelo de lenguaje que lo use.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no hay clausulas de uso restringido conocidas en la informacion disponible.
- El sufijo "-128k" del nombre puede confundirse con una ventana de contexto de 128 000 tokens; hace referencia al tamano de vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-128k
- Fabryka AI (agradecimientos y proyecto Slayer): https://fabryka.ai/
- Repositorio de Hugging Face `tokenizers`: https://github.com/huggingface/tokenizers
