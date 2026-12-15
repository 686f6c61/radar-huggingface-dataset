# PiotrSty/HIP-indic-256k

## Resumen

HIP-indic-256k es un tokenizador byte-level SuperBPE sin pérdida (lossless) desarrollado por PiotrSty para 22 lenguas programadas de la India más inglés, entrenado sobre el corpus Sangraha de AI4Bharat junto con FineWeb-2 y FineWeb-Edu. No es un modelo de lenguaje, sino un componente de tokenización con vocabulario de 262 144 tokens pensado para reducir el "impuesto de tokens" que los tokenizadores centrados en inglés imponen a las escrituras índicas (devanagari, tamil, bengalí, etc.).

Su relevancia radica en que aborda un cuello de botella medible: los tokenizadores entrenados principalmente en inglés asignan entre 2 y 4 veces más tokens a texto índico que a inglés equivalente. HIP-indic-256k reporta una paridad de 1,116 en hindi y 1,447 en tamil frente a 1,292 y 1,538 de Havon v4, con una mejora del 4,4 % al 13,6 % según la lengua. Además, el autor documenta un hallazgo técnico relevante: la decodificación greedy BPE supera a la decodificación shortest-path tipo Unigram en lenguas aglutinantes como las dravídicas.

El repositorio ocupa 0,2 GB y contiene fundamentalmente el archivo `tokenizer.json`. La licencia es Apache-2.0 y el proyecto se presenta como independiente de Havon y Sarvam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (ByteLevel pretokenizer → BPE etapa 1 → merges cross-word SuperBPE etapa 2) |
| Parametros totales | No aplica (no es un modelo de lenguaje; vocabulario de 262 144 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto propia) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 22 lenguas programadas de la India + inglés: hi, bn, ta, te, ml, mr, or, en, gu, kn, pa, ur, as, ne, ks, sd, sat, mni, brx, doi, mai, npi |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers` de Hugging Face) |

## Arquitectura y entrenamiento

El tokenizador sigue un pipeline de dos etapas sobre un pretokenizador ByteLevel al estilo GPT-2. La etapa 1 aplica BPE hasta alcanzar 196 000 subtokens; la etapa 2 añade merges cross-word de SuperBPE que incorporan 98 000 tokens multi-palabra adicionales, lo que supone un 37,5 % del vocabulario final. No se aplica normalización de texto, de modo que la tokenización es exacta a nivel de byte y reversible (round-trip del 100 % sobre las muestras índicas de FLORES-200 con el alfabeto completo de 256 bytes).

El corpus de entrenamiento combina Sangraha (22 lenguas índicas, AI4Bharat), FineWeb-2 para devanagari y FineWeb-Edu para inglés, con aproximadamente 840 millones de caracteres. Hindi y bengalí se sobremuestrean por un factor de 2 al ser las poblaciones índicas más grandes. El decodificador es greedy BPE de forma deliberada: el autor mide que en lenguas aglutinantes como tamil, telugu y malayalam, un decodificador Unigram shortest-path sobre el mismo vocabulario produce 94 300 tokens frente a 58 500 de greedy BPE en FLORES-200 tamil, una penalización del 38 %, porque el Viterbi uniforme sobre-segmenta palabras aglutinantes largas y el pruning tipo MinGram elimina precisamente los tokens dravídicos largos.

## Capacidades

- Tokenización byte-level sin pérdida con round-trip completo (100 % en las muestras índicas de FLORES-200).
- Cobertura de 22 lenguas programadas de la India más inglés, con vocabulario proporcional al uso real de cada escritura.
- Merges cross-word (SuperBPE) que capturan unidades multi-palabra y reducen el número de tokens en texto natural.
- Decodificación greedy BPE optimizada para lenguas aglutinantes (dravídicas).
- Compatibilidad con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_file("tokenizer.json")`.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Entrenamiento de modelos de lenguaje para lenguas índicas: sustituir el tokenizador inglés-céntrico de un LLM base por HIP-indic-256k reduce el número de tokens por documento en hindi, bengalí o tamil, lo que disminuye el coste de preentrenamiento y amplía el contexto efectivo por secuencia.
- Reducción de coste de inferencia en APIs multilingües: al bajar la paridad de tokens entre lenguas índicas e inglés, las peticiones en hindi o marathi consumen menos tokens de contexto y de salida, con el consiguiente ahorro en facturación por token.
- Sistemas de búsqueda y recuperación (RAG) sobre corpus índicos: un tokenizador con menor paridad permite indexar más documentos dentro de la misma ventana de contexto y mejora la granularidad de los embeddings de chunks.
- Traducción automática y evaluación multilingüe: la paridad baja y el round-trip sin pérdida facilitan pipelines de traducción que necesitan reconstruir exactamente el texto original, incluidos saltos de línea y caracteres no ASCII.
- Procesamiento de texto en escrituras abugida con matras: al asignar vocabulario específico a devanagari y escrituras dravídicas, se evita la inflación de 2 a 4 veces en el recuento de tokens que sufren los tokenizadores entrenados en inglés.
- Investigación sobre tokenización multilingüe: el repositorio incluye metodología y números comparativos frente a Havon v4 y Sarvam-30B, útil como referencia para experimentos de paridad y pérdida de información.
- Preprocesamiento de corpus para modelos pequeños en lenguas índicas: con un vocabulario de 262 144 tokens y merges cross-word, se pueden construir modelos compactos con mejor cobertura léxica por parámetro.

## Benchmarks y rendimiento

Evaluación sobre subconjunto de FLORES-200 con el mismo texto y el mismo recuento de bytes por tokenizador (`add_special_tokens=False`, bytes UTF-8 por token). La paridad se define como tokens(idioma) ÷ tokens(inglés); menor es mejor (1,0 = sin impuesto de tokens frente al inglés).

| Idioma | Tokens HIP-indic-256k | Paridad HIP | Tokens Havon v4 | Paridad Havon | Delta |
|---|---|---|---|---|---|
| Hindi | 50 395 | 1,116 | 61 000 | 1,292 | −13,6 % |
| Bengalí | 57 113 | 1,265 | 65 100 | 1,379 | −8,3 % |
| Tamil | 65 323 | 1,447 | 72 600 | 1,538 | −5,9 % |
| Telugu | 63 596 | 1,409 | 71 300 | 1,511 | −6,7 % |
| Malayalam | 67 984 | 1,506 | 78 400 | 1,661 | −9,3 % |
| Marathi | 55 632 | 1,232 | 63 100 | 1,337 | −7,8 % |
| Odia | 64 212 | 1,422 | 71 100 | 1,506 | −5,6 % |
| Inglés | 45 143 | — | 47 200 | — | −4,4 % |

Round-trip sin pérdida: HIP-indic-256k reconstruye 8 de 8 muestras de FLORES-200; Havon v4 reconstruye 2 de 8 (pierde saltos de línea y casos límite no ASCII). Sarvam-30B reporta una paridad de aproximadamente 1,41 a 1,53 en lenguas índicas, superior (peor) que la de HIP-indic-256k. En FLORES-200 tamil, la comparación de decodificadores sobre el mismo vocabulario semilla da 94 300 tokens con Unigram shortest-path frente a 58 500 con greedy BPE.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador es una librería CPU. El archivo `tokenizer.json` ocupa parte de los 0,2 GB del repositorio.
- GPU recomendadas: no aplica; la tokenización se ejecuta en CPU y puede paralelizarse con los hilos de Rust de la librería `tokenizers`.
- GPU de consumo: no aplica; no requiere GPU.
- Opciones de despliegue: librería `tokenizers` de Hugging Face (Rust/Python), integrable en pipelines de `transformers`, vLLM, TGI y llama.cpp siempre que el formato del tokenizador sea compatible con el runtime del modelo que lo use.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Paridad hindi | Paridad tamil | Round-trip FLORES | Licencia |
|---|---|---|---|---|---|---|
| HIP-indic-256k | 262 144 | 22 índicas + inglés | 1,116 | 1,447 | 8/8 | Apache-2.0 |
| Havon v4 | no disponible | índicas + inglés | 1,292 | 1,538 | 2/8 | no disponible |
| Sarvam-30B (tokenizador) | no disponible | índicas + inglés | 1,41–1,53 (rango reportado) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento, código o visión; solo tokeniza y detokeniza.
- La evaluación se limita a un subconjunto de FLORES-200 y a ocho lenguas índicas más inglés; no hay datos publicados para las demás lenguas del listado (as, ne, ks, sd, sat, mni, brx, doi, mai, npi).
- El script completo de evaluación no está en el repositorio: el autor indica que está disponible bajo petición, lo que dificulta reproducir los números de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción ni de revisión por terceros.
- El decodificador greedy BPE es una decisión deliberada del autor; en lenguas flexivas no aglutinantes podría no ser óptimo frente a decodificadores shortest-path tipo Unigram.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento (Sangraha, FineWeb-2, FineWeb-Edu) tiene sus propias condiciones que conviene verificar antes de redistribuir derivados.
- No se han publicado resultados de benchmarks de modelos de lenguaje asociados a este tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-indic-256k
- Corpus Sangraha (AI4Bharat): no disponible en la información proporcionada
- Paper o blog de SuperBPE: no disponible en la información proporcionada
- Repositorio de código o script de evaluación: no disponible (el autor indica que se facilita bajo petición)
