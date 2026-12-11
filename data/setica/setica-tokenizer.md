# setica/setica-tokenizer

## Resumen

Setica tokenizer es un tokenizador byte-level BPE con un vocabulario de 100.352 tokens, desarrollado por Setica para su modelo de lenguaje de 3B parametros entrenado desde cero. A diferencia de un modelo generativo completo, este repositorio contiene unicamente el tokenizador, disenado especificamente para cubrir 10 lenguas indias (hindi, bengali, telugu, tamil, marathi, gujarati, kannada, malayalam, odia y punyabi), ingles, codigo y matematicas, manteniendo un vocabulario lo bastante compacto como para un modelo de clase 3B.

El problema que aborda es la eficiencia de tokenizacion en lenguas no latinas: los tokenizadores de modelos frontier, con vocabularios de 200k a 262k tokens, suelen fragmentar en exceso el texto indic, encareciendo cada palabra en tokens y reduciendo la ventana efectiva. Setica publica una evaluacion reproducible de fertilidad (tokens por palabra separada por espacios, menor es mejor) sobre FLORES+ devtest, HumanEvalPack, the-stack-smol, GSM8K y MATH-500, comparandose con 28 tokenizadores distintos.

En esa comparativa, Setica ocupa el puesto 2 de 28 en puntuacion equilibrada (2,05), solo por detras de EKA-1 (2,16 con vocabulario de 256k), y es el primero entre los 10 tokenizadores con vocabulario igual o inferior a 131k. Destaca especialmente en lenguas indias (puesto 5 global, primero en malayalam, segundo en telugu y tamil), aunque queda rezagado en ingles (puesto 24), codigo (14) y matematicas (15) frente a vocabularios mucho mayores. Es relevante ahora porque demuestra que un vocabulario de ~100k bien construido puede competir con alternativas de 256k en cobertura multilingue indic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador, no modelo generativo) |
| Parametros totales | no disponible (es un tokenizador; el modelo asociado es de 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | en, hi, bn, te, ta, mr, gu, kn, ml, or, pa, de, es, fr, pt, id |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json (formato Hugging Face Tokenizers) |
| Vocabulario | 100.352 tokens |
| Tokens especiales | 256 ids reservados en total |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE, lo que implica que nunca necesita fallback a bytes y puede representar cualquier secuencia de entrada sin tokens desconocidos. El vocabulario de 100.352 tokens incluye 256 ids reservados para tokens especiales: `<|endoftext|>` (0), `<|pad|>` (1), `<|bos|>` (2), `<|im_start|>`/`<|im_end|>` (3/4), etiquetas think (5/6), los cuatro tokens FIM `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>` y `<|fim_pad|>` (11-14), `<|file_sep|>` (15) y `<|repo_name|>` (16).

La presencia de tokens FIM (fill-in-the-middle) y de separadores de fichero y repositorio indica que el tokenizador esta preparado para tareas de completado de codigo y contextos de repositorio. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del corpus, mas alla de que cubre 10 lenguas indias, ingles, codigo y matematicas. La evaluacion publicada se realizo sobre textos publicos: FLORES+ devtest (1.012 frases por idioma), HumanEvalPack en seis lenguajes, the-stack-smol (300 ficheros reales por lenguaje) y los conjuntos de test de GSM8K y MATH-500.

## Capacidades

- Tokenizacion multilingue eficiente para 10 lenguas indias mas ingles, aleman, espanol, frances, portugues e indonesio.
- Segmentacion optimizada para codigo en Python, JavaScript, Java, Go, C++, Rust, TypeScript, HTML, Shell y SQL.
- Soporte de tokens FIM para tareas de completado de codigo (fill-in-the-middle).
- Tokens especiales para conversacion con rol (`<|im_start|>`/`<|im_end|>`) y para modo de razonamiento con etiquetas think.
- Separadores de fichero y repositorio (`<|file_sep|>`, `<|repo_name|>`) utiles en contextos de agentes de codigo.
- Ausencia de fallback a bytes: representacion garantizada de cualquier entrada.
- Integracion directa con la libreria `transformers` mediante `AutoTokenizer`.
- No incluye capacidades generativas propias: es un componente de un modelo de 3B.

## Casos de uso

- Entrenamiento de modelos multilingues indic: el tokenizador reduce el coste en tokens por palabra en hindi, telugu, tamil y malayalam, lo que permite aprovechar mejor la ventana de contexto de un modelo de 3B en estas lenguas.
- Modelos de completado de codigo: los tokens FIM y los separadores de repositorio permiten construir pipelines de autocompletado en IDE con contexto de fichero y repositorio.
- Procesamiento de documentacion tecnica multilingue: cobertura conjunta de ingles, lenguas indias y lenguajes de programacion en un unico vocabulario, util para indices de busqueda y RAG sobre repositorios y manuales.
- Sistemas de atencion al cliente en India: la tokenizacion eficiente de 10 lenguas indias reduce el coste por conversacion y mejora el ajuste dentro de la ventana de contexto del modelo asociado.
- Evaluacion comparativa de tokenizadores: el repositorio incluye el script `eval/fertility_eval.py` y los resultados en `eval/results_flores_devtest.md`, reutilizables para medir fertilidad de otros tokenizadores sobre los mismos conjuntos.
- Investigacion en eficiencia de vocabulario: sirve como referencia de que un vocabulario de ~100k puede igualar o superar en cobertura indic a vocabularios de 200k-262k, util para estudios de scaling de vocabulario.
- Traduccion automatica y resumen en lenguas indias: al reducir la fragmentacion, se disminuye el numero de tokens necesarios para representar el mismo texto, lo que abarata el entrenamiento y la inferencia.

## Benchmarks y rendimiento

Resultados de fertilidad (tokens por palabra separada por espacios; menor es mejor) publicados en la model card, sobre FLORES+ devtest, HumanEvalPack, the-stack-smol, GSM8K y MATH-500:

| Tokenizador | Vocabulario | Media indic | Media codigo | Media matematicas | Ingles | Equilibrada |
|---|---|---|---|---|---|---|
| EKA-1 (Soket) | 256.000 | 2,16 | 2,43 | 1,77 | 1,33 | 1,92 |
| Setica (este) | 100.352 | 2,21 | 2,60 | 2,12 | 1,28 | 2,05 |
| Mistral Large 4 | 204.800 | 2,57 | 2,51 | 1,95 | 1,27 | 2,08 |
| Sarvam 30B / 105B | 262.144 | 2,08 | 2,86 | 2,16 | 1,24 | 2,08 |
| Param-2 (BharatGen) | 128.000 | 2,20 | 2,78 | 2,26 | 1,49 | 2,18 |
| OpenAI o200k (gpt-oss) | 200.019 | 3,14 | 2,46 | 2,00 | 1,23 | 2,21 |
| Gemma 3 | 262.145 | 2,70 | 2,85 | 2,16 | 1,24 | 2,24 |
| Llama 4 | 201.135 | 4,51 | 2,45 | 1,93 | 1,24 | 2,53 |
| Qwen3.8 27B / Qwen3.5 9B | 248.077 | 4,19 | 2,71 | 2,20 | 1,26 | 2,59 |
| SmolLM3 3B | 128.256 | 10,66 | 2,45 | 1,99 | 1,24 | 4,09 |
| Granite4.2 3B | 100.352 | 11,68 | 2,87 | 2,06 | 1,25 | 4,46 |

Posiciones declaradas por el autor: puesto 2 de 28 en puntuacion equilibrada; puesto 1 de 10 entre tokenizadores con vocabulario igual o inferior a 131k; puesto 5 de 28 en media de las 10 lenguas indias; primero en malayalam, segundo en telugu y tamil, tercero en kannada. Puntos debiles: ingles (puesto 24), codigo (14) y matematicas (15). No se han publicado resultados de calidad de modelo (MMLU, HumanEval, GSM8K) porque el repositorio solo contiene el tokenizador.

## Requisitos de hardware

- Un tokenizador no requiere GPU: la tokenizacion se ejecuta en CPU con la libreria `tokenizers` o `transformers`, con latencia del orden de microsegundos a milisegundos por frase.
- No aplican estimaciones de VRAM ni cuantizacion para el tokenizador en si; el modelo de 3B asociado no se distribuye en este repositorio.
- Despliegue: cualquier entorno Python con `transformers` o `tokenizers`; compatible con pipelines de vLLM, TGI o llama.cpp en la medida en que estos acepten un `tokenizer.json` externo, aunque no se documenta soporte explicito.
- Para reproducir la evaluacion se requiere `tokenizers`, `tiktoken`, `huggingface_hub` y `pyarrow`, ademas de aceptar los terminos de `openlanguagedata/flores_plus` y `bigcode/the-stack-smol`.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Media indic | Equilibrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Setica | 100.352 | 2,21 | 2,05 | Apache-2.0 | Hugging Face |
| EKA-1 (Soket) | 256.000 | 2,16 | 1,92 | no disponible | no disponible |
| Sarvam 30B / 105B | 262.144 | 2,08 | 2,08 | no disponible | no disponible |
| Param-2 (BharatGen) | 128.000 | 2,20 | 2,18 | no disponible | Hugging Face (gated) |
| OpenAI o200k | 200.019 | 3,14 | 2,21 | propietaria | via tiktoken |

Frente a Sarvam y EKA-1, Setica logra una media indic comparable con menos de la mitad de vocabulario, a costa de peor rendimiento en codigo y matematicas. Frente a Param-2, mejora la media indic y equilibrada con un vocabulario menor.

## Limitaciones y advertencias

- Solo es un tokenizador: no genera texto ni resuelve tareas por si mismo; requiere un modelo entrenado con este vocabulario.
- Rendimiento flojo en ingles (puesto 24 de 28), codigo (14) y matematicas (15) frente a vocabularios de 200k-262k; para cargas centradas en codigo o matematicas en ingles puede no ser la mejor opcion.
- La fertilidad mide solo eficiencia de tokenizacion, no calidad del modelo resultante; un buen tokenizador no garantiza un buen modelo.
- El recuento de palabras por espacios es una unidad aproximada y variable entre sistemas de escritura, aunque la comparacion se hace sobre texto identico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se documenta el corpus de entrenamiento ni el proceso de construccion del vocabulario, lo que limita la auditoria de sesgos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo de 3B asociado, que no se distribuye en este repositorio.
- Resultados declarados por el autor con fecha de diciembre de 2026; no hay replicacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/setica/setica-tokenizer
- Resultados por idioma: https://huggingface.co/setica/setica-tokenizer/blob/main/eval/results_flores_devtest.md
- Script de evaluacion: https://huggingface.co/setica/setica-tokenizer/blob/main/eval/fertility_eval.py
- FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- the-stack-smol: https://huggingface.co/datasets/bigcode/the-stack-smol
- HumanEvalPack: no disponible enlace directo en la informacion proporcionada
