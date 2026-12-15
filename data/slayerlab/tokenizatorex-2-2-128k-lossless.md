# SlayerLab/tokenizatorex-2.2-128k-lossless

## Resumen

TOKENIZATOREX 2.2-128k-lossless es un tokenizador de tipo byte-level BPE desarrollado por SlayerLab, especializado en polaco y con soporte secundario de ingles. Se trata de la variante sin normalizador del tokenizador TKX-22-XL de 131.072 tokens, disenada para garantizar que `decode(encode(x)) == x` byte a byte en cualquier entrada, incluyendo texto en NFD, espacios Unicode de categoria Zs, tabuladores, emoji con ZWJ y puntos de codigo por encima de U+100000.

El modelo resuelve un problema concreto: el tokenizador original aplica normalizacion NFC y sustituye 16 caracteres de espacio Unicode por espacios regulares, lo que impide la reconstruccion exacta del texto original. Esta variante elimina el normalizador manteniendo el mismo vocabulario (131.072 tokens, 132.815 merges) y una compresion practicamente identica (−0.078% bytes/token en el conjunto de corpus evaluados).

Es relevante para pipelines que requieren fidelidad byte a byte en la tokenizacion, como procesamiento de documentos legales, indexacion de texto con espacios especiales o sistemas donde la reconstruccion exacta es un requisito. No es un modelo generativo: es un componente de tokenizacion para modelos pequenos en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador, no modelo generativo) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (principal), ingles (secundario) |
| Licencia | Apache-2.0 (archivos del tokenizador; el corpus de entrenamiento tiene licencia separada) |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), compatible con `transformers` |
| Vocabulario | 131.072 tokens, 132.815 merges, 256 tokens de byte |
| Normalizador | Ninguno (`normalizer: null`) |
| Tokens especiales | Solo `<|endoftext|>` (ID 131071) |
| Dataset de entrenamiento | SlayerLab/hplt-v3-pl-cleaned (HPLT p2, 400.160.750 bytes) |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE con los 256 tokens de byte completos, un vocabulario de 131.072 tokens y 132.815 merges. La receta de entrenamiento es la misma que la del tokenizador 2.2 a 128k (familia TKX-22-XL), con una unica diferencia: se elimina el normalizador. Esto implica que no se aplica NFC ni se sustituyen espacios Unicode de categoria Zs antes de tokenizar.

El vocabulario se entreno sobre el archivo HPLT p2 (`data/stability_train.txt`, 400.160.750 bytes, SHA-256 `b0e7447cf94f8e0fa03edfeb3f6f10a2e63c9e32037f086cf5a434709ae6e558`), procedente del pool polaco de HPLT v3. El uso fue de 300 MB en la etapa 1 y 100 MB en la etapa 2, con transicion a la etapa 2 en 20.000. Los corpus de evaluacion (muestra BZP Ogonek y dominios PL) no forman parte del archivo de entrenamiento. No se aplico RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Tokenizacion y detokenizacion byte-level BPE con round-trip exacto (`decode(encode(x)) == x`) en el 100% de los 3.468 documentos medidos.
- Soporte de texto en NFD sin perdida de bytes (1.233/1.233 documentos NFD con round-trip exacto).
- Manejo de espacios Unicode de categoria Zs (NBSP, thin space, narrow NBSP, ideographic space), tabuladores, emoji con ZWJ, banderas, tonos de piel y puntos de codigo hasta U+10FFFF.
- Compresion en polaco: primera posicion de 27 en la clase 128K en PL dynaword y PL FLORES (medicion de la comunidad).
- Integracion con `transformers.AutoTokenizer` y con la libreria de bajo nivel `tokenizers`.
- No incluye tokens especiales de PAD, BOS, EOS o MASK mas alla de `<|endoftext|>`.
- No aplica case folding: el texto en mayusculas consume mas tokens.

## Casos de uso

- Procesamiento de documentos legales y administrativos en polaco: el round-trip exacto permite indexar y reconstruir textos con espacios especiales (NBSP en referencias normativas, tabuladores en tablas) sin alterar el contenido original, algo critico en entornos donde la fidelidad del texto es requisito legal.
- Tokenizacion para modelos pequenos en CPU: el tokenizador esta etiquetado para `small-models` y `cpu`, y su compresion en polaco (4,2-7,4 bytes/token segun dominio) reduce el coste computacional en inferencia de modelos ligeros desplegados sin GPU.
- Pipelines de busqueda y recuperacion (RAG) sobre corpus polacos: la compresion superior en dominios como gov.pl (7,357 B/token) y transcripciones parlamentarias (6,838 B/token) permite representar mas texto por ventana de contexto en sistemas de recuperacion documental.
- Preprocesamiento de texto cientifico y literario polaco: con 4,234 B/token en biblioteka_nauki y 5,034 B/token en wolne_lektury, el tokenizador es adecuado para corpus de libros y publicaciones academicas donde se prioriza la eficiencia en polaco.
- Sistemas de anonimizacion o redaccion que requieren reconstruccion exacta: al garantizar `decode(encode(x)) == x`, se puede tokenizar, procesar y reconstruir el texto sin introducir cambios de normalizacion Unicode que alterarian identificadores o datos sensibles.
- Evaluacion comparativa de tokenizadores: la tabla de bytes/token por corpus (18 corpus medidos) y el round-trip por corpus permiten usar este tokenizador como referencia en benchmarks de compresion para polaco en la clase 128K.

## Benchmarks y rendimiento

Datos de compresion (bytes/token, mayor es mejor) medidos con el procedimiento de la comunidad (`pomiar.py`, HF encode, `add_special_tokens=False`):

| Corpus | 2.2-128k | 2.2-128k-lossless | Cambio |
|---|---:|---:|---:|
| PL_dynaword_dziennik_ustaw | 4,679 | 4,582 | −2,084% |
| PL_dynaword_eurlex | 4,306 | 4,259 | −1,101% |
| PL_dynaword_global_voices | 5,158 | 5,158 | +0,000% |
| PL_dynaword_govpl | 7,386 | 7,357 | −0,383% |
| PL_dynaword_parliamentary | 6,234 | 6,234 | +0,000% |
| PL_dynaword_plwiki_talk | 5,334 | 5,334 | +0,000% |
| PL_dynaword_sejm_committee_transcripts | 6,838 | 6,838 | +0,000% |
| PL_dynaword_wikinews | 6,732 | 6,729 | −0,042% |
| PL_dynaword_wikipedia | 4,959 | 4,957 | −0,042% |
| PL_dynaword_biblioteka_nauki | 4,245 | 4,234 | −0,261% |
| PL_dynaword_wolne_lektury | 5,034 | 5,034 | +0,000% |
| PL_dynaword_ted_pl | 6,416 | 6,416 | +0,000% |
| PL_sib200 | 6,879 | 6,879 | +0,000% |
| EN_sib200 | 3,323 | 3,323 | +0,000% |
| KOD_python | 1,984 | 1,984 | +0,000% |
| KOD_c | 1,796 | 1,796 | +0,000% |
| BZP_800 | 6,698 | 6,695 | −0,052% |
| **Todos los corpus** | **6,3217** | **6,3168** | **−0,078%** |

Round-trip por corpus: 3.288/3.468 en el original frente a 3.468/3.468 en esta variante. Coste de NFD: ratio 1,8451 (aproximadamente 1,85x mas tokens que el texto compuesto). Clasificacion en leaderboard de la comunidad: 1.o de 27 en PL dynaword y 1.o de 27 en PL FLORES en la clase 128K; en ingles, 26.o de 27, y en codigo, ultimo de la clase.

## Requisitos de hardware

- VRAM: no aplica; es un tokenizador que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU por diseno (etiquetas `cpu` y `small-models`).
- Cabe en cualquier equipo: el archivo `tokenizer.json` con 131.072 tokens y 132.815 merges ocupa del orden de unos pocos MB en disco y memoria.
- Opciones de despliegue: libreria `tokenizers` (`Tokenizer.from_file`), `transformers.AutoTokenizer`, y cualquier runtime que consuma `tokenizer.json` (por ejemplo, servidores de inferencia que carguen tokenizadores compatibles con Hugging Face).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Normalizador | Round-trip exacto | Licencia | Enfoque |
|---|---:|---|---|---|---|
| SlayerLab/tokenizatorex-2.2-128k-lossless | 131.072 | Ninguno | 3.468/3.468 (100%) | Apache-2.0 | Polaco (lossless) |
| SlayerLab/tokenizatorex-2.2-128k (original) | 131.072 | NFC + sustitucion de espacios Zs | 3.288/3.468 | Apache-2.0 | Polaco (con normalizacion) |
| SlayerLab/tokenizatorex-2.2-32k | 32.768 (segun nombre) | No disponible | No disponible | Apache-2.0 | Polaco, vocabulario menor |

No se dispone de datos comparativos con tokenizadores de proposito general (por ejemplo, los de familias multilingues) en la informacion proporcionada, salvo la referencia cualitativa de que el rendimiento en ingles y codigo queda en la parte baja de la clase 128K.

## Limitaciones y advertencias

- Vocabulario orientado al polaco: la compresion en ingles (3,323 B/token en EN sib200) y en codigo (1,984 B/token en Python, 1,796 B/token en C) es claramente inferior a la de tokenizadores multilingues de proposito general; ocupa el puesto 26 de 27 en ingles y el ultimo en codigo dentro de la clase 128K.
- Texto en NFD o con espacios inusuales consume aproximadamente 1,85x mas tokens que el texto normalizado; a cambio, el round-trip es byte a byte.
- Un unico token especial (`<|endoftext|>`, ID 131071); no hay PAD, BOS, EOS ni MASK, y anadirlos requiere redimensionar el embedding del modelo que lo use.
- Sin case folding: el texto en mayusculas consume mas tokens.
- Tokens muertos en la union de corpus de evaluacion: 46,6% (61.056 de 131.071), el mismo vocabulario que el original.
- No se ha medido la calidad del modelo (BPB o sondas) para esta familia; menos tokens no implican un modelo mejor.
- La licencia Apache-2.0 cubre los archivos del tokenizador; la licencia del corpus de entrenamiento es independiente y debe consultarse en la ficha del dataset de origen.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision; solo tokeniza y detokeniza.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-128k-lossless
- Tokenizador 32k de la misma familia: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio de codigo, paper o demo: no disponible en la informacion proporcionada.
