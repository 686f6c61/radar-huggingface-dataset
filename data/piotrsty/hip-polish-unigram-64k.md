# PiotrSty/HIP-polish-unigram-64k

## Resumen

HIP-polish-unigram-64k es un tokenizador de tipo Unigram (estilo SentencePiece) para polaco, con un vocabulario de 64.000 piezas y desarrollado por PiotrSty dentro de la familia de recursos HIP Polish. No es un modelo generativo: es el componente de tokenizacion que convierte texto polaco en secuencias de identificadores enteros, y su interes reside en que define el alfabeto de entrada (y de salida) de cualquier modelo de lenguaje posterior.

El tokenizador se entrena sobre 350 millones de caracteres de 11 fuentes polacas con licencias abiertas (discursos y transcripciones de comisiones del Sejm, paginas de discusion de Wikipedia, avisos de TED, Nonsa, resoluciones de UZP y UOKiK, entre otras). Aplica normalizacion NFKC y pre-tokenizacion Metaspace con el prefijo `▁` para marcar fronteras de palabra, y resuelve los simbolos fuera de vocabulario con `<unk>`.

Su relevancia ahora es comparativa dentro de una linea de trabajo centrada en calidad aguas abajo en lugar de compresion bruta: es la variante de 64k de una familia con variantes de 32k y 256k, y el autor la plantea como punto intermedio para modelos polacos propios. Publicado el 31 de diciembre de 2026, en el momento de la consulta registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece-style), normalizacion NFKC + pre-tokenizacion Metaspace (`▁`) |
| Parametros totales | No disponible (no es un modelo neural; se compone de vocabulario y pesos Unigram aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (un tokenizador no tiene contexto; depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica (no hay pesos de red neuronal que cuantizar) |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); el autor menciona receta SentencePiece, no se detalla un fichero `spm.model` |
| Tamano de vocabulario | 64.000 piezas |
| Token de OOV | `<unk>` |
| Datos de entrenamiento | 350M caracteres de 11 fuentes polacas abiertas |
| Nombre de la familia | HIP Polish (variantes unigram 32k/64k y superbpe 32k/64k/128k/256k) |

## Arquitectura y entrenamiento

Es un tokenizador Unigram: un modelo de lenguaje unario sobre segmentaciones del texto, entrenado para asignar probabilidades a piezas de vocabulario y seleccionar la segmentacion mas probable (tipicamente con un algoritmo de Viterbi sobre la segmentacion de cada palabra). La tuberia es la habitual de SentencePiece: normalizacion NFKC, pre-tokenizacion Metaspace que transforma los espacios en `▁` y mantiene la informacion de frontera de palabra, y un vocabulario de 64.000 piezas con `<unk>` como token de desconocido.

Los datos de entrenamiento son 350 millones de caracteres procedentes de 11 fuentes polacas abiertas: discursos y transcripciones de comisiones del Sejm, paginas de discusion de Wikipedia, avisos de TED (Tenders Electronic Daily), Nonsa, decisiones de la UZP y de la UOKiK, y otras fuentes no enumeradas en la model card. No hay fase de RLHF ni de DPO porque no existe un modelo de lenguaje entrenado aqui; el proceso es puramente estadistico sobre texto.

El autor destaca explicitamente que la compresion no es el objetivo de esta variante: en el conjunto de evaluacion `eval_pl_wiki.txt` (8.018.068 caracteres y 1.085.412 palabras de `wikimedia/wikipedia` 20231101.pl) la fertility es de 1,7865 tokens por palabra, un 10 % peor que `HIP-polish-superbpe-64k` (1,6204) y un 8,6 % peor que `allegro/plt5-base` (1,6451). La justificacion es la calidad del modelo de lenguaje aguas abajo: en el equivalente de 32k, el val_loss fue 0,965 frente a 1,528 de `allegro/plt5-base` y 1,184 de `HIP-polish-superbpe-32k`. La fila de 64k para val_loss esta pendiente segun la propia model card.

## Capacidades

- Segmentacion y codificacion de texto polaco en identificadores enteros, con `encode` y `decode` mediante la libreria `tokenizers`.
- Normalizacion NFKC de caracteres de compatibilidad antes de la segmentacion.
- Marcado de fronteras de palabra con Metaspace (`▁`), lo que permite reconstruir espacios al decodificar.
- Gestion de vocabulario fuera de lista mediante `<unk>`.
- Reutilizable como tokenizador de entrada/salida para modelos de lenguaje, modelos de clasificacion o sistemas de recuperacion en polaco.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni modo de razonamiento: es exclusivamente un componente de tokenizacion.
- Multilingue: no; la ficha declara unicamente `pl`. El comportamiento con texto en otros idiomas no esta documentado mas alla de lo que implicaria la cobertura de piezas del vocabulario.

## Casos de uso

- Entrenamiento de un modelo de lenguaje polaco desde cero: el tokenizador fija el vocabulario de entrada y salida; su receta NFKC + Metaspace y su vocabulario de 64k estan pensados para modelos de parametros moderados que necesitan equilibrio entre tamano de embedding y longitud de secuencia.
- Ajuste fino de modelos existentes que requieran un vocabulario polaco especifico: permite reemplazar un tokenizador multilingue generico (por ejemplo, uno de 200k piezas) por uno mas compacto y orientado al polaco, reduciendo el tamano de la matriz de embeddings.
- Analisis y preprocesado de corpus institucionales polacos (Sejm, UZP, UOKiK): al haberse entrenado sobre ese tipo de texto, la segmentacion de terminologia administrativa y juridica resulta mas predecible que con tokenizadores entrenados en generico.
- Sistemas de recuperacion y busqueda sobre documentos polacos: la tokenizacion consistente con fronteras de palabra Metaspace permite construir indices y calcular solapamiento de tokens de forma estable entre consulta y documento.
- Clasificacion de documentos y filtrado de contenido: modelos ligeros tipo transformer pequeno con vocabulario de 64k pueden cubrir tareas de etiquetado en polaco con un presupuesto de secuencia menor que con tokenizadores de 256k.
- Investigacion de tokenizacion comparada: sirve como punto de referencia en estudios de fertility y de calidad aguas abajo frente a BPE (`superbpe`) y a tokenizadores de terceros (`allegro/plt5-base`, `allegro/herbert-base-cased`, `o200k`), todos ellos con cifras publicadas en la model card.
- Evaluacion de longitud de contexto efectiva: al conocer la fertility (1,7865 tokens por palabra), se puede estimar con precision cuantas palabras polacas caben en una ventana dada de un modelo que use este tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible; se trata de un tokenizador. Las metricas publicadas son de compresion sobre `eval_pl_wiki.txt` (8.018.068 caracteres, 1.085.412 palabras, `wikimedia/wikipedia` 20231101.pl). Fertility = tokens / palabras separadas por espacios (menor es mejor).

| Tokenizador | Vocab | Fertility | Chars/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-tokenizer (Unigram 256k, propio) | 262.105 | 1,2622 | 5,85 | 6,19 |
| HIP-BEAT-256k (Unigram 256k, propio) | 262.144 | 1,2760 | 5,79 | 6,12 |
| HIP-polish-superbpe-256k | 262.105 | 1,2891 | 5,73 | 6,06 |
| HIP-BEAT (Unigram 128k, propio) | 131.072 | 1,3690 | 5,40 | 5,70 |
| HIP-tokenizer-128k (Unigram 128k, propio) | 131.033 | 1,4010 | 5,27 | 5,57 |
| HIP-polish-superbpe-128k | 131.033 | 1,4354 | 5,15 | 5,44 |
| allegro/plt5-base (SentencePiece 50k) | 50.000 | 1,6451 | 4,49 | 4,75 |
| allegro/herbert-base-cased (WordPiece 50k) | 50.000 | 1,6447 | 4,49 | 4,75 |
| HIP-polish-superbpe-64k | 63.982 | 1,6204 | 4,56 | 4,82 |
| **HIP-polish-unigram-64k** | **64.000** | **1,7865** | **4,14** | **4,37** |
| HIP-polish-unigram-32k | 32.000 | 2,0064 | 3,68 | 3,89 |
| HIP-polish-superbpe-32k | 32.750 | 1,8410 | 4,01 | 4,24 |
| o200k (GPT-4o) | 200.019 | 2,4190 | 3,05 | 3,23 |

Calidad aguas abajo (medida solo para la variante de 32k con la misma receta, segun la model card): val_loss 0,965 para `HIP-polish-unigram-32k`, frente a 1,528 de `allegro/plt5-base` (parametros aproximadamente equivalentes) y 1,184 de `HIP-polish-superbpe-32k`. La fila de val_loss para la variante de 64k esta pendiente de publicacion.

## Requisitos de hardware

- VRAM para inferencia: el tokenizador en si no requiere GPU; el fichero `tokenizer.json` de un vocabulario de 64.000 piezas ocupa del orden de unos pocos megabytes en CPU y puede cargarse en memoria de sistema. El coste real de VRAM lo determina el modelo de lenguaje que utilice este tokenizador.
- GPU recomendadas: no aplica al tokenizador. Para los modelos que lo consuman, la eleccion dependera de su numero de parametros, no documentado aqui.
- Cabe en GPU de consumo: si, el tokenizador se ejecuta en CPU; no hay requisito de GPU de consumo ni de datacenter.
- Opciones de despliegue: la model card documenta el uso con la libreria `tokenizers` (`Tokenizer.from_file("PiotrSty/HIP-polish-unigram-64k/tokenizer.json")`). El autor menciona que la receta es estilo SentencePiece, pero no se detalla un fichero `spm.model` ni compatibilidad con `sentencepiece`. No hay informacion sobre integracion con vLLM, llama.cpp, Ollama o TGI, que en todo caso corresponderia al modelo de lenguaje, no al tokenizador.
- Latencia y throughput: no disponibles de forma explicita. La codificacion Unigram usa segmentacion de tipo Viterbi por palabra, por lo que su coste crece con la longitud de cada palabra y no con la longitud total del documento; no se publican cifras medidas.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocab | Fertility (wiki pl) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| HIP-polish-unigram-64k | Unigram | 64.000 | 1,7865 | Apache 2.0 | Hugging Face, autor PiotrSty |
| HIP-polish-superbpe-64k | BPE (superbpe) | 63.982 | 1,6204 | no disponible en la info | Hugging Face, mismo autor |
| HIP-polish-unigram-32k | Unigram | 32.000 | 2,0064 | no disponible en la info | Hugging Face, mismo autor |
| allegro/plt5-base | SentencePiece | 50.000 | 1,6451 | no disponible en la info | Hugging Face, Allegro |
| allegro/herbert-base-cased | WordPiece | 50.000 | 1,6447 | no disponible en la info | Hugging Face, Allegro |
| o200k (GPT-4o) | BPE | 200.019 | 2,4190 | no disponible en la info | Uso propietario, no abierto |

Lectura de la comparativa: en fertility pura, el tokenizador de este ficha pierde un 10 % frente a la variante BPE de 64k del mismo autor y un 8,6 % frente a `allegro/plt5-base` de 50k; solo supera con claridad a su variante Unigram de 32k y a `o200k` de GPT-4o, que no esta especializado en polaco. En cambio, la evidencia del autor (medida en 32k) apunta a mejor val_loss que `allegro/plt5-base` y que el BPE equivalente, aunque la fila de 64k no esta publicada.

## Limitaciones y advertencias

- La normalizacion NFKC no es estrictamente sin perdidas para caracteres de compatibilidad (ligaduras, formas precompuestas, superindices, etc.). El propio autor lo advierte como compromiso asumido, igual que en SentencePiece y en los tokenizadores de klue.
- La fertility de esta variante es notablemente peor que la de la variante BPE de 64k del mismo autor (1,7865 frente a 1,6204), lo que implica secuencias un 10 % mas largas para el mismo texto y un coste mayor de ventana de contexto. Si el criterio dominante es el coste por token, esta variante no es la mejor opcion dentro de la familia.
- La justificacion principal de la variante (mejor calidad del modelo de lenguaje aguas abajo) solo ha sido verificada en la version de 32k; para 64k no hay val_loss publicado. Cualquier decision de produccion apoyada en esa afirmacion deberia medirse con el modelo final.
- Es un tokenizador unicamente en polaco. El comportamiento con otros idiomas, con transliteraciones o con texto con muchas erratas no esta documentado y probablemente derive en perdida de compresion y en un uso elevado de `<unk>`.
- Riesgo de alucinacion: no aplica directamente al tokenizador, pero si a los modelos entrenados con el; la segmentacion puede influir en errores de generacion en nombres propios y neologismos polacos.
- Licencia Apache 2.0 para el tokenizador, con la advertencia del autor de que los datos de entrenamiento conservan sus propias licencias abiertas y atribuciones (recogidas en `NOTICE`). El artefacto contiene estadisticas aprendidas (pesos Unigram), no texto fuente reproducido; conviene revisar `NOTICE` antes de un uso comercial extensivo.
- Sesgos conocidos: no hay documentacion de sesgos. El corpus incluye transcripciones parlamentarias, resoluciones administrativas y discusiones de Wikipedia, lo que puede sobrerrepresentar registro institucional y formal frente a otros registros.
- Estado del artefacto: publicado el 31 de diciembre de 2026 con 0 descargas y 0 likes; la documentacion no reporta un pipeline asignado ni un fichero `spm.model`, por lo que la compatibilidad con herramientas que esperan formato SentencePiece nativo deberia verificarse antes de integrarlo.
- No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto propia y no tiene capacidades de razonamiento ni de vision. Cualquier uso en produccion debe combinarlo con un modelo de lenguaje y reentrenar o ajustar sus embeddings para el vocabulario de 64.000 piezas.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-unigram-64k
- Fabryka AI: https://fabryka.ai/
