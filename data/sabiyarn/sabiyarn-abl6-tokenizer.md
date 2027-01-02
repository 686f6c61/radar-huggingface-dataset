# sabiyarn/sabiyarn-abl6-tokenizer

## Resumen

`sabiyarn-abl6-tokenizer` es un conjunto de tokenizadores byte-level BPE desarrollados por el usuario sabiyarn para la ablacion de datos traducidos frente a datos humanos ("translated-versus-human data ablation", diseno v6) del proyecto SabiYarn. No es un modelo de lenguaje con pesos entrenados, sino el componente de tokenizacion que alimenta los modelos de la ablacion: tres vocabularios derivados de los mismos datos (24.576, 32.768 y 49.152 piezas), con `tokenizer.json` como copia del de 32.768.

Cubre seis idiomas africanos: suajili (Swahili), somali, hausa, afrikaans, amharico y yoruba. Emplea normalizacion NFC, un pre-tokenizador ByteLevel sin prefijo de espacio, alfabeto completo de bytes y el token especial `<|endoftext|>` en el id 0. Su relevancia estriba en la eficiencia de tokenizacion: con 32.768 piezas logra una media de 1,67 tokens por palabra en FLORES+ devtest, frente a 1,98 de XLM-R (250k), 2,92 de BLOOM (250k) y 4,36 de GPT-2 (50k).

El entrenamiento se realizo exclusivamente con texto humano (sin texto traducido ni NLLB): 100 millones de caracteres por idioma, 600 millones en total, procedentes de FineWeb-2, HPLT 2.0 cleaned y Wikipedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (normalizador NFC, pre-tokenizador ByteLevel sin prefijo de espacio, alfabeto completo de bytes) |
| Parametros totales | No aplica (tokenizador, no modelo); no disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Suajili, somali, hausa, afrikaans, amharico, yoruba |
| Licencia | other (`see-data-licences`; datos derivados de ODC-By 1.0, HPLT 2.0 y CC BY-SA 4.0) |
| Formato de pesos | Tokenizadores en JSON de Hugging Face (`tokenizer.json` y variantes) |
| Tamano de vocabulario | 24.576, 32.768 y 49.152 piezas (`tokenizer.json` = 32.768) |
| Token especial | `<|endoftext|>` en el id 0 |

## Arquitectura y entrenamiento

El tokenizador sigue el esquema byte-level BPE estandar de la libreria `tokenizers`: normalizacion NFC, pre-tokenizacion ByteLevel sin prefijo de espacio y alfabeto completo de bytes para evitar tokens desconocidos. Se publican tres variantes con el mismo corpus de entrenamiento y distinto tamano de vocabulario (24.576, 32.768 y 49.152 piezas); `tokenizer.json` corresponde a la variante de 32.768.

Los datos son exclusivamente texto humano, sin traducciones ni NLLB. Por cada idioma se procesaron 100 millones de caracteres (600 millones en total): 45 % de FineWeb-2 (ODC-By 1.0), 40 % de HPLT 2.0 cleaned (solo documentos con probabilidad de idioma objetivo >= 0,85 y filtro `keep`) y 15 % de Wikipedia 20231101 (CC BY-SA 4.0), con compensacion desde FineWeb-2 y luego HPLT cuando alguna fuente quedaba corta. El filtro de calidad exige NFC, al menos 200 caracteres, al menos 80 % de letras o espacios, al menos 80 % de letras en el sistema de escritura del idioma y eliminacion de duplicados exactos. Los grupos de filas se barajaron con semilla 0 y cada vigesimo se reservo para evaluacion. El entrenamiento se ejecuto con `train_tok6.py` y los resultados se registran en `train_tok6.log` y `fertility.json`.

## Capacidades

- Tokenizacion y detokenizacion byte-level BPE sin tokens desconocidos gracias al alfabeto completo de bytes.
- Segmentacion eficiente en seis idiomas africanos: entre 1,34 y 1,99 tokens por palabra en FLORES+ devtest segun idioma y vocabulario.
- Tres tamanos de vocabulario intercambiables para ajustar el compromiso entre eficiencia de tokenizacion y tamano de la tabla de embeddings.
- Normalizacion NFC integrada en el pipeline.
- Token de fin de secuencia unico (`<|endoftext|>`, id 0).
- No ofrece generacion de texto, razonamiento, vision, tool calling ni capacidades de agente: es un componente de preprocesado, no un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje multilingues en idiomas africanos: el tokenizador reduce el coste de secuencia y el tamano de la tabla de embeddings; con embeddings ligados y anchura 512, la tabla ocupa 12,6 M, 16,8 M o 25,2 M de parametros segun el vocabulario elegido.
- Investigacion en eficiencia de tokenizacion: permite reproducir las tablas de tokens por palabra sobre FLORES+ devtest y texto web reservado (FineWeb-2, HPLT 2.0 y Wikipedia, unos 4,5 M de caracteres por idioma).
- Ablaciones controladas de datos traducidos frente a humanos: es el tokenizador de referencia del diseno v6 del proyecto SabiYarn para comparar pools de datos.
- Preprocesado de corpus para modelos encoder o decoder en suajili, somali, hausa, afrikaans, amharico y yoruba.
- Seleccion de vocabulario en funcion del presupuesto de parametros: pasar de 32.768 a 49.152 piezas reduce los tokens por palabra alrededor de un 10 % (de 32.768 a 24.576 ahorra un 4 %), a cambio de aumentar la tabla de embeddings.
- Evaluacion comparativa de tokenizadores multilingues frente a XLM-R, BLOOM y GPT-2 usando las metricas publicadas de fertilidad por idioma.

## Benchmarks y rendimiento

Tokens por palabra (menor es mejor), sin tokens especiales; palabra delimitada por espacios sobre texto NFC. FLORES+ devtest, 1.012 frases traducidas profesionalmente por idioma, independientes del texto de entrenamiento:

| Tokenizador | Suajili | Somali | Hausa | Afrikaans | Amharico | Yoruba | Media |
|---|---|---|---|---|---|---|---|
| Este repo, 24.576 | 1,64 | 1,76 | 1,45 | 1,69 | 1,99 | 1,92 | 1,74 |
| Este repo, 32.768 (`tokenizer.json`) | 1,57 | 1,69 | 1,40 | 1,62 | 1,88 | 1,85 | 1,67 |
| Este repo, 49.152 | 1,48 | 1,60 | 1,34 | 1,51 | 1,74 | 1,76 | 1,57 |
| Tokenizador de ablacion v5 (swh, yor, lug) | 1,47 | 2,64 | 2,10 | 2,43 | 5,12 | 1,80 | 2,59 |
| XLM-R (250k) | 1,67 | 1,84 | 1,69 | 1,59 | 2,33 | 2,77 | 1,98 |
| BLOOM (250k) | 1,60 | 2,40 | 1,92 | 2,00 | 7,91 | 1,70 | 2,92 |
| GPT-2 (50k) | 2,71 | 2,76 | 2,30 | 2,27 | 12,02 | 4,13 | 4,36 |

Texto web reservado (grupos de filas nunca usados en entrenamiento; unos 4,5 M de caracteres por idioma de FineWeb-2, HPLT 2.0 y Wikipedia):

| Tokenizador | Suajili | Somali | Hausa | Afrikaans | Amharico | Yoruba | Media |
|---|---|---|---|---|---|---|---|
| Este repo, 24.576 | 1,79 | 1,80 | 1,51 | 1,80 | 2,02 | 1,72 | 1,77 |
| Este repo, 32.768 (`tokenizer.json`) | 1,71 | 1,72 | 1,46 | 1,72 | 1,91 | 1,66 | 1,70 |
| Este repo, 49.152 | 1,62 | 1,62 | 1,40 | 1,62 | 1,77 | 1,59 | 1,60 |
| Tokenizador de ablacion v5 (swh, yor, lug) | 1,64 | 2,71 | 2,12 | 2,47 | 5,24 | 1,53 | 2,62 |
| XLM-R (250k) | 1,68 | 1,77 | 1,67 | 1,63 | 2,32 | 2,39 | 1,91 |
| BLOOM (250k) | 1,65 | 2,42 | 1,92 | 2,00 | 8,06 | 1,83 | 2,98 |
| GPT-2 (50k) | 2,68 | 2,80 | 2,31 | 2,28 | 12,25 | 3,31 | 4,27 |

Lectura de los datos: pasar de 24.576 a 32.768 piezas recorta los tokens por palabra cerca de un 4 %, y a 49.152 cerca de un 10 %. El tokenizador v5 solo supera a este en suajili porque reparte sus 24.576 piezas entre tres idiomas en lugar de seis; en somali, hausa, afrikaans y amharico necesita entre 1,5 y 5 veces mas tokens por palabra.

## Requisitos de hardware

- No requiere GPU: es un tokenizador en JSON y la tokenizacion se ejecuta en CPU junto a la libreria `tokenizers`.
- Impacto en memoria al entrenar: con embeddings ligados y anchura 512, la tabla de embeddings ocupa 12,6 M (24.576), 16,8 M (32.768) y 25,2 M (49.152) parametros; el modelo de ablacion de 50,9 M pasa a unos 55,1 M y 63,5 M respectivamente.
- Despliegue: compatible con la libreria `tokenizers` de Hugging Face y con `transformers` (`AutoTokenizer`), por lo que puede usarse en cualquier pipeline (vLLM, TGI, llama.cpp, Ollama) que cargue modelos entrenados con este vocabulario.
- Latencia y throughput: no disponibles; dependen del modelo y del hardware, no del tokenizador.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas cubiertos | Media FLORES+ devtest (tokens/palabra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sabiyarn-abl6-tokenizer` | 24.576 / 32.768 / 49.152 | 6 idiomas africanos | 1,74 / 1,67 / 1,57 | other (`see-data-licences`) | Hugging Face |
| Tokenizador de ablacion v5 | 24.576 | swh, yor, lug | 2,59 | no disponible | no disponible |
| XLM-R | 250k | multilingue amplio | 1,98 | no disponible en la informacion | Hugging Face |
| BLOOM | 250k | multilingue amplio | 2,92 | no disponible en la informacion | Hugging Face |
| GPT-2 | 50k | principalmente ingles | 4,36 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Fuente unica: solo derivados de Common Crawl (FineWeb-2, HPLT 2.0) mas Wikipedia; sin libros, hemerotecas ni transcripciones de voz.
- El filtro de calidad es aproximado; los pools usados en la ablacion reciben ademas el filtro estricto del proyecto, deduplicacion y descontaminacion.
- Los recuentos de tokens de los pools de ablacion con este tokenizador diferiran de los realizados con el tokenizador de 81.920 piezas del proyecto.
- Las wikipedias de yoruba y somali son pequenas: su cuota de Wikipedia queda por debajo del 15 % (11,7 M de caracteres en somali y 10,2 M en yoruba).
- La licencia es `other` con nombre `see-data-licences`: hay que revisar las condiciones de los datos subyacentes (ODC-By 1.0, HPLT 2.0 y CC BY-SA 4.0) antes de un uso comercial.
- No es un modelo de lenguaje: no genera texto ni razona; cualquier evaluacion de calidad de texto debe hacerse sobre los modelos entrenados con el.
- No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; solo metricas de fertilidad del tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl6-tokenizer
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- HPLT 2.0 cleaned: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- FLORES+ (mencionado como conjunto de evaluacion; sin enlace en la informacion disponible)
- Wikipedia 20231101 (mencionado como fuente; sin enlace en la informacion disponible)
