# SlayerLab/tokenizatorex-2.2-32k-lossless

## Resumen

Tokenizatorex 2.2-32k-lossless es un tokenizador de nivel de byte (byte-level BPE) para polaco, desarrollado por SlayerLab, que se distribuye como variante sin pérdida del tokenizador Tokenizatorex 2.2-32k. Mantiene exactamente el mismo vocabulario de 32 000 tokens y las mismas 33 743 fusiones que la versión original, pero elimina por completo el normalizador, de modo que la operación de ida y vuelta `decode(encode(x)) == x` se cumple byte a byte sobre cualquier entrada.

El modelo resuelve un problema concreto: la versión original aplicaba normalización NFC y sustituía 16 caracteres Unicode de espacio (categoría Zs, como NBSP o espacio fino) por un espacio regular antes de tokenizar, lo que rompía la reconstrucción exacta del texto. Esta variante está pensada para modelos pequeños (Ogonek-150M y menores), entornos de teléfono o navegador, y para cualquier flujo que exija reconstruir el texto original sin alteraciones.

Es relevante ahora porque demuestra que es posible preservar la fidelidad byte a byte con un coste de compresión prácticamente nulo: la media ponderada pasa de 4,8088 a 4,8061 bytes por token (−0,058 %) y la tasa de ida y vuelta perfecta sube de 3 288/3 468 a 3 468/3 468 documentos medidos. No es un modelo de lenguaje, sino un componente de tokenización; no genera texto ni tiene parámetros entrenables en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador), normalizador desactivado (`normalizer: null`) |
| Parametros totales | no disponible (no es un modelo neuronal; 32 000 tokens de vocabulario) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (artefacto de tokenización, no hay pesos que cuantizar) |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 (los ficheros del tokenizador; el corpus de entrenamiento tiene licencia separada) |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); compatible con `AutoTokenizer` de Transformers |

## Arquitectura y entrenamiento

El tokenizador emplea BPE de nivel de byte con los 256 tokens de byte completos, un vocabulario de 32 000 tokens y 33 743 fusiones. La única diferencia respecto a la revisión `91a3e21` de Tokenizatorex 2.2-32k es la eliminación del normalizador: no se aplica NFC ni se sustituyen espacios Unicode Zs. El vocabulario y las fusiones son idénticos, por lo que los identificadores coinciden con los de la versión original.

El vocabulario se entrenó con el fichero HPLT p2 (`data/stability_train.txt`, 400 160 750 bytes, SHA-256 `b0e7447cf94f8e0fa03edfeb3f6f10a2e63c9e32037f086cf5a434709ae6e558`), procedente del conjunto polaco HPLT v3 (SlayerLab/hplt-v3-pl-cleaned). Se usaron 300 MB en la primera etapa y 100 MB en la segunda. Los corpus de evaluación (muestra BZP Ogonek y dominios PL) son disjuntos del fichero de entrenamiento. Esta variante no reentrena nada: solo reexporta el tokenizador sin normalizador. No hay RLHF, DPO ni decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Tokenización y detokenización byte a byte sin pérdida: `decode(encode(x)) == x` en el 100 % de los 3 468 documentos medidos, incluidos texto NFD, NBSP y todos los espacios Zs, tabuladores, emoji (ZWJ, banderas, tonos de piel) y puntos de código hasta U+10FFFF.
- Compresión de texto polaco con una media de 4,8061 bytes por token en los corpus de medición comunitaria.
- Compresión aceptable de inglés y código (2,707 B/token en EN sib200; 1,772 B/token en Python; 1,610 B/token en C).
- Soporte de un único token especial: `<|endoftext|>` (ID 31999).
- Integración con la librería `tokenizers` y con `AutoTokenizer` de Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: no es un modelo de lenguaje.

## Casos de uso

- Modelos pequeños en dispositivo (Ogonek-150M y menores): el tokenizador está dimensionado para vocabularios compactos y despliegue en teléfono o navegador, donde el coste de memoria del vocabulario importa.
- Pipelines que exigen reconstrucción exacta del texto: cualquier sistema que deba recuperar el input original byte a byte (registro de auditoría, comparación de cadenas, deduplicación) puede usar esta variante sin riesgo de alterar NBSP, tabuladores o formas NFD.
- Procesamiento de texto polaco con normalización Unicode heterogénea: corpus que mezclan NFC y NFD se tokenizan sin colapsar formas, preservando la información original.
- Preprocesado de corpus para entrenamiento de modelos pequeños en polaco: la compresión de 4,8061 B/token reduce la longitud de secuencia frente a tokenizadores genéricos en dominios como gov.pl (5,691 B/token) o transcripciones parlamentarias (5,081 B/token).
- Tokenización de código y texto mixto en herramientas de desarrollo: aunque el rendimiento en código es inferior al de tokenizadores mundiales, es suficiente para utilidades ligeras que necesiten ida y vuelta exacta.
- Evaluación y benchmarking de tokenizadores: sirve como referencia de variante sin pérdida para comparar el coste real de eliminar el normalizador en términos de bytes por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo generativo. Se incluyen las métricas de compresión medidas por el autor (bytes por token, mayor es mejor):

| Corpus | 2.2-32k | 2.2-32k-lossless | Cambio |
|---|---:|---:|---:|
| PL_dynaword_dziennik_ustaw | 4,145 | 4,069 | −1,850 % |
| PL_dynaword_eurlex | 3,732 | 3,696 | −0,981 % |
| PL_dynaword_global_voices | 4,274 | 4,274 | 0,000 % |
| PL_dynaword_govpl | 5,709 | 5,691 | −0,319 % |
| PL_dynaword_parliamentary | 5,081 | 5,081 | 0,000 % |
| PL_dynaword_plwiki_talk | 4,260 | 4,260 | 0,000 % |
| PL_dynaword_sejm_committee_transcripts | 5,636 | 5,636 | 0,000 % |
| PL_dynaword_wikinews | 5,260 | 5,259 | −0,025 % |
| PL_dynaword_wikipedia | 4,049 | 4,048 | −0,020 % |
| PL_dynaword_biblioteka_nauki | 3,700 | 3,689 | −0,281 % |
| PL_dynaword_wolne_lektury | 4,211 | 4,211 | 0,000 % |
| PL_dynaword_ted_pl | 5,067 | 5,067 | 0,000 % |
| PL_sib200 | 5,353 | 5,353 | 0,000 % |
| EN_sib200 | 2,707 | 2,707 | 0,000 % |
| KOD_python | 1,772 | 1,772 | 0,000 % |
| KOD_c | 1,610 | 1,610 | 0,000 % |
| BZP_800 | 5,004 | 5,002 | −0,036 % |
| **Todos los corpus** | **4,8088** | **4,8061** | **−0,058 %** |

Ida y vuelta por corpus: 3 288/3 468 → 3 468/3 468. El coste en NFD es de aproximadamente 1,73× más tokens que en texto compuesto (ratio 1,7253); para texto ya en NFC el coste es 0.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, se ejecuta en CPU.
- Huella de memoria mínima: vocabulario de 32 000 tokens y 33 743 fusiones, adecuado para teléfono y navegador.
- Despliegue mediante la librería `tokenizers` o mediante `AutoTokenizer` de Transformers.
- Latencia y throughput no disponibles en la información proporcionada; dependen del hardware y del tamaño del lote.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Ida y vuelta exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tokenizatorex 2.2-32k-lossless | 32 000 | pl, en | Sí (100 %) | Apache-2.0 | Hugging Face |
| Tokenizatorex 2.2-32k | 32 000 | pl, en | No (3 288/3 468) | Apache-2.0 | Hugging Face |
| Tokenizadores multilingües de propósito general | no disponible | muchos | no disponible | variable | variable |

No se dispone de datos de otros tokenizadores comparables en la información proporcionada para completar una comparativa numérica más amplia.

## Limitaciones y advertencias

- Vocabulario orientado al polaco: el inglés y el código se comprimen claramente peor que con tokenizadores mundiales (2,707 B/token en EN sib200, 1,772 B/token en Python).
- El texto en NFD o con espacios inusuales cuesta aproximadamente 1,73× más tokens que tras normalización, aunque se reconstruye byte a byte.
- Un único token especial (`<|endoftext|>`, ID 31999); no hay PAD, BOS, EOS ni MASK, y añadirlos exige redimensionar el embedding del modelo.
- Sin plegado de mayúsculas: el texto en mayúsculas cuesta más tokens.
- Tokens muertos en la unión de corpus de evaluación: 11,93 % (mismo vocabulario que 2.2-32k).
- No se midió la calidad del modelo (BPB o sondas) para esta familia; menos tokens no prueban un modelo mejor.
- La licencia Apache-2.0 cubre los ficheros del tokenizador; el corpus de entrenamiento tiene licencia separada y debe consultarse en la ficha del conjunto de datos de origen.
- Riesgo de alucinación y sesgos: no aplica, al no ser un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k-lossless
- Variante original: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
