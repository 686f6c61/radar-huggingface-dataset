# PiotrSty/HIP-polish-unigram-32k

## Resumen

HIP-polish-unigram-32k es un tokenizador Unigram al estilo SentencePiece para polaco, con un vocabulario de 32.000 tokens, desarrollado por PiotrSty (firma en la cita como Styla, Piotr) y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: es el componente de tokenizacion que se situa por delante de un LM y que divide el texto en unidades que el modelo consume. Emplea normalizacion NFKC y pre-tokenizacion Metaspace (marcador de frontera de palabra `▁`), con un token `<unk>` para vocabulario fuera de cobertura.

El tokenizador se entrena con 350 millones de caracteres procedentes de 11 fuentes polacas con licencia abierta: transcripciones del Sejm y de comisiones, paginas de discusion de Wikipedia, avisos TED, Nonsa, decisiones de UZP y UOKiK, entre otras. Pertenece a la familia HIP Polish, donde convive con variantes byte-level Unigram y BPE de 64k, 128k y 256k, ademas de un hermano "superbpe". Este es la variante centrada en calidad con presupuesto pequeno de vocabulario: la model card la compara con la receta usada por `allegro/plt5-base` y con los tokenizadores de la familia T5.

Es relevante porque permite fijar una tabla de embeddings pequena (32.000 entradas frente a 50.000 de `plt5`/`herbert` o 200.000 de `o200k`) manteniendo un tokenizador especificamente polaco: en la evaluacion de fertilidad publicada por el autor, este Unigram de 32k obtiene 2,0064 tokens por palabra frente a 1,6451 de `allegro/plt5-base` (50k) y 2,4190 de `o200k`, y nuevamente el compromiso es calidad aguas abajo frente a compresion. El modelo se publico el 31 de diciembre de 2026 y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece) con normalizacion NFKC y pre-tokenizacion Metaspace |
| Parametros totales | No aplica (tokenizador; no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no definida por el tokenizador; depende del LM que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Vocabulary/weights de SentencePiece implicitos y `tokenizer.json` (libreria `tokenizers` de Hugging Face) |

Otros datos relevantes del tokenizador: tamano de vocabulario de 32.000 tokens, token OOV `<unk>`, y una evaluacion de fertilidad sobre `eval_pl_wiki.txt` (8.018.068 caracteres y 1.085.412 palabras extraidos de `wikimedia/wikipedia` 20231101.pl) que arroja 3,68 caracteres por token y 3,89 bytes por token.

## Arquitectura y entrenamiento

El tokenizador implementa un modelo de lenguaje Unigram tal como lo define SentencePiece: se learn una distribucion de probabilidad sobre piezas de vocabulario y se segmenta cada texto mediante la secuencia de piezas mas probable, podando iterativamente el vocabulario inicial hasta el tamano final. El pipeline es concatenar normalizacion NFKC y pre-tokenizacion Metaspace (donde los espacios se representan con el caracter `▁` en lugar de como token separado), y el vocabulario queda anclado en 32.000 piezas con un token `<unk>` para entradas no cubiertas.

Los datos de entrenamiento suman 350 millones de caracteres de texto polaco con licencia abierta, distribuidos en 11 fuentes que incluyen discursos y transcripciones de comisiones del Sejm, paginas de discusion de Wikipedia, avisos del TED, Nonsa, y decisiones de la UZP y la UOKiK. No hay informacion sobre algoritmo de optimizacion, numero de iteraciones, hiperparametros concretos, ni tampoco de tecnicas como decodificacion especulativa o atencion lineal, al no ser un modelo generativo. La innovacion declarada es la receta (Unigram + NFKC + Metaspace con vocabulario de 32k, la misma configuracion que segun el autor supero a un baseline `klue/roberta-large` en coreano) orientada a calidad aguas abajo mas que a compresion.

## Capacidades

- Tokenizacion y detokenizacion de texto polaco con el modelo Unigram de SentencePiece.
- Normalizacion NFKC del texto de entrada antes de la segmentacion.
- Representacion de fronteras de palabra mediante el marcador Metaspace `▁`.
- Token `<unk>` para caracteres o secuencias no cubiertas.
- Vocabulario de 32.000 tokens disenado para mantener pequena la tabla de embeddings del LM que lo utilice.
- Integracion con la libreria `tokenizers` de Hugging Face (`Tokenizer.from_file` y `encode`/`decode`).
- No proporciona generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni razonamiento multi-paso: esas capacidades dependen del modelo de lenguaje sobre el que se aplique.

## Casos de uso

- Entrenamiento de un modelo de lenguaje polaco propio con tabla de embeddings compacta: el vocabulario de 32.000 tokens reduce la matriz de embeddings a 32k filas y permite reutilizar arquitecturas pequenas (por ejemplo, del orden de 100-200 millones de parametros) sin inflar la primera capa; la model card apunta a esta receta como la usada por `allegro/plt5-base`, por lo que es un punto de partida comparable.
- Fine-tuning sobre corpus polacos especializados (derecho administrativo, actas parlamentarias, contenido regulatorio): los datos de entrenamiento cubren decisiones de UZP y UOKiK y transcripciones del Sejm, de modo que los dominios de procedencia tienen buena cobertura de subpalabras y se pierden menos caracteres en `<unk>`.
- Evaluacion comparativa de tokenizadores en un pipeline de investigacion: el autor publica una tabla de fertilidad sobre Wikipedia polaca retenida que permite comparar este tokenizador con `allegro/plt5-base`, `allegro/herbert-base-cased`, `o200k` y las variantes HIP de 64k, 128k y 256k mediante el mismo script.
- Procesado de documentos largos con restriccion de memoria en el embedding: en despliegues sobre GPU de consumo, un vocabulario de 32k reduce los parametros dedicados a embeddings frente a un vocabulario de 50k y deja mas presupuesto de VRAM para capas del transformer.
- Normalizacion de texto para tareas de recuperacion de informacion y busqueda en polaco: al aplicar NFKC y Metaspace antes de segmentar, dos cadenas que difieren en caracteres de compatibilidad se indexan de manera coherente, util en bases documentales polacas.
- Prototipado de pipelines de analisis lexico y estadisticas de corpus en polaco (conteo de piezas, fertilidad, longitud efectiva de prompts en tokens), para estimar coste de contexto y de entrenamiento antes de lanzar un preentrenamiento.
- Uso como dependencia de otros proyectos de la familia HIP Polish: el autor publica variantes byte-level y BPE de 64k, 128k y 256k, y mantener el mismo formato (`tokenizer.json`, libreria `tokenizers`) facilita intercambiar tokenizadores en pruebas A/B.

## Benchmarks y rendimiento

La model card publica una medicion de fertilidad (tokens por palabra; menor es mejor) sobre `eval_pl_wiki.txt`: 8.018.068 caracteres y 1.085.412 palabras de `wikimedia/wikipedia` 20231101.pl. No se publican resultados de benchmarks de modelos linguisticos (MMLU, HumanEval, GSM8K u otros), porque el artefacto es un tokenizador.

| Tokenizador | Vocabulario | Fertilidad | Caracteres/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-tokenizer (Unigram 256k) | 262.105 | 1,2622 | 5,85 | 6,19 |
| HIP-BEAT-256k (Unigram 256k) | 262.144 | 1,2760 | 5,79 | 6,12 |
| HIP-polish-superbpe-256k | 262.105 | 1,2891 | 5,73 | 6,06 |
| HIP-BEAT (Unigram 128k) | 131.072 | 1,3690 | 5,40 | 5,70 |
| HIP-tokenizer-128k (Unigram 128k) | 131.033 | 1,4010 | 5,27 | 5,57 |
| HIP-polish-superbpe-128k | 131.033 | 1,4354 | 5,15 | 5,44 |
| allegro/plt5-base (SentencePiece 50k) | 50.000 | 1,6451 | 4,49 | 4,75 |
| allegro/herbert-base-cased (WordPiece 50k) | 50.000 | 1,6447 | 4,49 | 4,75 |
| HIP-polish-superbpe-64k | 63.982 | 1,6204 | 4,56 | 4,82 |
| HIP-polish-superbpe-32k | 32.750 | 1,8410 | 4,01 | 4,24 |
| HIP-polish-unigram-32k | 32.000 | 2,0064 | 3,68 | 3,89 |
| o200k (GPT-4o) | 200.019 | 2,4190 | 3,05 | 3,23 |

Lectura de los datos segun el propio autor: a igual presupuesto de 32k, este Unigram pierde un 9 % de fertilidad frente a `HIP-polish-superbpe-32k` (que fusiona a traves de fronteras) y mejora un 17 % frente a `o200k`, pese a tener un vocabulario 6,25 veces menor. La model card advierte explicitamente de que la compresion no es el objetivo de esta variante, sino la calidad del modelo aguas abajo, que no se reporta.

## Requisitos de hardware

- VRAM para el tokenizador: no aplica; la carga de `tokenizer.json` y de las estadisticas Unigram ocupa del orden de megabytes en RAM y se ejecuta en CPU.
- GPU recomendadas: no aplica al tokenizador. El requisito de GPU vendra del modelo de lenguaje que lo utilice.
- Cabe en GPU de consumo: si, el tokenizador funciona en cualquier CPU moderna y no necesita GPU. El LM asociado, con embeddings de 32.000 entradas, suele caber en GPU de consumo si se elige un tamano de modelo pequeno y una cuantizacion adecuada, pero no hay datos publicados en la informacion disponible.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (ejemplo oficial con `Tokenizer.from_file("PiotrSty/HIP-polish-unigram-32k/tokenizer.json")`), y en general cualquier stack compatible con vocabularios SentencePiece/Unigram; no se documentan recetas concretas de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica medidas de velocidad de segmentacion ni de detokenizacion.

## Comparativa con modelos similares

Comparativa con tokenizadores para polaco o de uso general, segun los datos de fertilidad publicados en la propia model card:

| Tokenizador | Vocabulario | Tipo | Fertilidad (wiki pl) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| HIP-polish-unigram-32k | 32.000 | Unigram, NFKC + Metaspace | 2,0064 | Apache 2.0 | Hugging Face |
| HIP-polish-superbpe-32k | 32.750 | BPE sobre fronteras | 1,8410 | no disponible en la informacion | Hugging Face |
| allegro/plt5-base | 50.000 | SentencePiece (T5) | 1,6451 | no disponible en la informacion | Hugging Face |
| allegro/herbert-base-cased | 50.000 | WordPiece | 1,6447 | no disponible en la informacion | Hugging Face |
| o200k (GPT-4o) | 200.019 | BPE multilingue | 2,4190 | propietaria | uso via API |

No hay datos publicados de calidad aguas abajo (perplejidad, exactitud en tareas) para este tokenizador en comparacion con las alternativas, ni resultados de velocidad. Tampoco se publican en la informacion disponible comparativas con otros tokenizadores polacos como `allegro/herbert-large-cased` o variantes de `speakleash`.

## Limitaciones y advertencias

- La normalizacion NFKC no es estrictamente sin perdidas: los caracteres de compatibilidad pueden transformarse, un compromiso que el autor declara explicito (el mismo de SentencePiece y de los tokenizadores klue).
- La fertilidad empeora respecto a `HIP-polish-superbpe-32k` en un 9 % y respecto a `allegro/plt5-base` en un 22 % aproximadamente, lo que se traduce en mas tokens por el mismo texto y, por tanto, mayor coste de contexto y de calculo a igualdad de longitud de documento.
- Vocabulario limitado a 32.000 piezas: previsiblemente mayor frecuencia de fragmentacion en palabras poco frecuentes, terminologia juridica especializada o nombres propios no representados en los 350 millones de caracteres de entrenamiento.
- Cobertura monolingue polaca: aunque un vocabulario Unigram puede codificar texto de otros idiomas mediante fragmentos, no hay datos publicados sobre su rendimiento fuera del polaco y no se recomienda como tokenizador multilingue.
- No se ha evaluado (ni publicado) la calidad del modelo aguas abajo: la afirmacion de que la receta de 32k "supera" a baselines corresponde a resultados reportados para coreano con `klue/roberta-large` en la model card, no a una verificacion propia en polaco.
- El repositorio registra 0 descargas y 0 "likes" en la fecha de la ficha, y no consta versionado de revisiones ni una comunidad que lo haya validado en produccion.
- Licencia: los pesos/estadisticas del tokenizador se distribuyen bajo la licencia indicada en `LICENSE` y el autor declara Apache 2.0; los datos de entrenamiento conservan sus propias licencias abiertas, atribuidas en `NOTICE`. Antes de uso comercial conviene verificar que esas licencias de origen son compatibles con el producto previsto.
- Al ser un artefacto de tokenizacion, no existen riesgos de alucinacion propios, pero si los del LM que lo use; no se han estudiado sesgos en el vocabulario ni en la distribucion de piezas.
- No se documentan hiperparametros, versiones de SentencePiece, ni el listado completo y detallado de las 11 fuentes, lo que dificulta reproducir el entrenamiento con exactitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-unigram-32k
- Organizacion / perfil del autor: https://huggingface.co/PiotrSty
- Fabryka AI, proyecto Slayer y benchmarks de tokenizadores citados en agradecimientos: https://fabryka.ai/
- Dataset de evaluacion citado (`wikimedia/wikipedia`, configuracion 20231101.pl): https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador comparado `allegro/plt5-base`: https://huggingface.co/allegro/plt5-base
- Tokenizador comparado `allegro/herbert-base-cased`: https://huggingface.co/allegro/herbert-base-cased
