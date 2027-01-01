# PiotrSty/HIP-turkish-morphbpe-32k

## Resumen

HIP-turkish-morphbpe-32k es un tokenizador BPE a nivel de byte con conciencia morfológica (MorphBPE) para turco, desarrollado por PiotrSty dentro de la familia de tokenizadores abiertos "HIP" para ese idioma. No es un modelo de lenguaje generativo, sino un componente de preprocesado: convierte texto turco en secuencias de identificadores enteros y las reconstruye de forma sin pérdida.

Su rasgo distintivo es que, durante el entrenamiento de fusiones BPE, nunca se contabilizan las fusiones que cruzan una frontera de morfema. Dichas fronteras proceden de la segmentación de UD Turkish-Kenet (preceding_part/stem/following_part) para las formas conocidas (43.400 tipos, un 27,1 % de los tokens) y de Morfessor Baseline para el resto. En inferencia se comporta como un BPE a nivel de byte convencional, sin segmentador adicional ni coste extra en tiempo de ejecución, siguiendo el artículo MorphBPE (Asgari et al., ACL Findings 2026).

El vocabulario es de 32.000 tokens y se entrenó con 200 millones de caracteres de texto turco de licencia abierta (Wikipedia turca 20231101, 130 M, CC BY-SA 4.0, y allenai/c4 tr, 70 M, ODC-BY 1.0), la misma muestra que HIP-turkish-unigram-32k. Es relevante como experimento controlado: con el mismo corpus, pre-tokenizador y vocabulario, permite medir si las restricciones de fusión basadas en morfología mejoran la alineación con fronteras morfológicas del turco, a costa de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con restricciones de fusión morfológicas (MorphBPE); alfabeto de 256 bytes con byte_fallback, sin pérdida |
| Parametros totales | No aplica (no es un modelo de parámetros; tokenizador con vocabulario de 32.000 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | No aplica (tokenizador; artefacto tokenizer.json) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json (biblioteca `tokenizers` de Hugging Face) |

## Arquitectura y entrenamiento

El tokenizador sigue el esquema byte-level BPE con un alfabeto inicial de 256 bytes y byte_fallback, lo que garantiza que cualquier secuencia de bytes sea codificable y que la decodificación reproduzca exactamente el texto original. El vocabulario final es de 32.000 tokens. La particularidad MorphBPE consiste en una fase de entrenamiento en la que las fusiones candidatas que atraviesan una frontera de morfema se excluyen del recuento de frecuencias, de modo que las unidades resultantes tienden a respetar límites morfológicos del turco.

Las fronteras de morfema se obtuvieron de dos fuentes: UD Turkish-Kenet, que sobrescribe 43.400 tipos (27,1 % de los tokens), y Morfessor Baseline para el resto de formas. El corpus de entrenamiento comprende 200 millones de caracteres: 130 millones de Wikipedia turca (versión 20231101, CC BY-SA 4.0) y 70 millones de allenai/c4 en turco (ODC-BY 1.0), exactamente la misma muestra empleada en HIP-turkish-unigram-32k. No hay datos sobre número de tokens de entrenamiento, esquemas de regularización, ni etapas de ajuste posteriores: el objeto es un tokenizador, no un modelo neuronal.

## Capacidades

- Codificación y decodificación sin pérdida de texto turco mediante byte-level BPE con byte_fallback.
- Exclusión de fusiones que cruzan fronteras de morfema durante el entrenamiento, lo que mejora la alineación morfológica medida con MorphScore v2.
- Inferencia con BPE estándar: no requiere segmentador ni recursos adicionales en tiempo de ejecución.
- Manejo de palabras turcas aglutinantes de gran longitud (el ejemplo de la model card, "Çekoslovakyalılaştıramadıklarımızdanmışsınız", se codifica en 9 tokens) y de caracteres fuera de vocabulario vía fallback de bytes.
- Compatibilidad con la API `tokenizers` de Hugging Face (`Tokenizer.from_file`), con `encode` y `decode`.
- Sin capacidades de generación, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un tokenizador.
- Soporte multilingüe limitado al turco; el resto de idiomas se codificaría mediante bytes sin optimización.

## Casos de uso

- Preprocesado de corpus turcos para entrenar modelos de lenguaje: se suministra el tokenizador a un pipeline de training propio; util si el proyecto quiere investigar el efecto de la tokenización morfológica en la perplejidad de modelos turcos.
- Experimentación en NLP morfológico: sirve como línea base controlada frente a BPE vanilla de 32k con el mismo corpus, para estudiar alineación de morfemas con MorphScore v2, análisis morfológico o etiquetado gramatical.
- Sistemas de análisis morfológico y lematización: la segmentación en tokens más cercana a fronteras de morfema puede simplificar pipelines de stemming o etiquetado en turco, aunque no sustituye a un analizador morfológico.
- Indexado y búsqueda sobre texto turco: la codificación sin pérdida con byte_fallback permite construir índices invertidos o búsqueda exacta sobre texto aglutinante sin pérdida de caracteres.
- Sistemas de clasificación de texto turco (noticias, opiniones): tokenizador reutilizable en pipelines de text classification propios, con la ventaja de ser liviano (un solo `tokenizer.json`) y de licencia permisiva.
- Evaluación comparativa de tokenizadores: los datos publicados (fertilidad sobre `eval_tr.txt` de allenai/c4 y MorphScore turco) permiten replicar el protocolo y comparar contra TURNA, Bilge, o200k o Qwen3.
- Integración en sistemas de moderación o filtrado de contenido en turco donde se precise un tokenizador de tamaño reducido (32k entradas) y sin dependencias de red.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de tokenización, no benchmarks de modelos de lenguaje. Se detallan a continuación.

Fertilidad sobre el conjunto retenido `eval_tr.txt` (2.002.837 caracteres, 263.473 palabras de la validación de allenai/c4 en turco; menor es mejor):

| Tokenizador | Vocab | Fertilidad | Caracteres/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-turkish-superbpe-128k (BPE) | 130.816 | 1,3759 | 5,52 | 6,02 |
| HIP-turkish-128k (BPE) | 128.068 | 1,4434 | 5,27 | 5,74 |
| dbmdz/bert-base-turkish-128k-cased (WordPiece) | 128.000 | 1,5116 | 5,03 | 5,48 |
| HIP-turkish-superbpe-64k (BPE) | 63.488 | 1,5538 | 4,89 | 5,33 |
| Bilge (byte-level BPE) | 144.000 | 1,6059 | 4,73 | 5,16 |
| boun-tabi-LMG/TURNA (SentencePiece) | 32.000 | 1,7264 | 4,40 | 4,80 |
| HIP-turkish-unigram-32k | 32.000 | 1,7551 | 4,33 | 4,72 |
| Control BPE vanilla 32k (mismo corpus) | 32.000 | 1,7816 | 4,27 | 4,65 |
| **HIP-turkish-morphbpe-32k** | 32.000 | 1,9334 | 3,93 | 4,28 |
| o200k (GPT-4o) | 200.019 | 2,3522 | 3,23 | 3,52 |

MorphBPE empeora la fertilidad un ~8,5 % respecto al control BPE vanilla con el mismo corpus y vocabulario (1,9334 frente a 1,7816) y un ~11 % respecto a TURNA con 32k.

MorphScore v2 en turco (n ≈ 30.200, datos de `catherinearnett/morphscore`, UD Turkish-Kenet; mayor es mejor en recall y precision, menor en mean token/char):

| Tokenizador | Recall | Precision | Mean token/char |
|---|---:|---:|---:|
| TURNA | 0,802 | 0,629 | 0,240 |
| HIP-turkish-unigram-32k | 0,720 | 0,496 | 0,278 |
| **HIP-turkish-morphbpe-32k** | 0,639 | 0,292 | 0,324 |
| Control BPE vanilla 32k | 0,621 | 0,279 | 0,331 |
| HIP-turkish-128k (BPE) | 0,619 | 0,375 | 0,283 |
| HIP-turkish-superbpe-128k | 0,615 | 0,408 | 0,267 |
| HIP-turkish-superbpe-64k | 0,606 | 0,364 | 0,288 |
| o200k (GPT-4o) | 0,500 | 0,188 | 0,392 |
| Qwen3 (151k) | 0,490 | 0,170 | 0,429 |
| Bilge (144k) | 0,487 | 0,147 | 0,422 |

Comparación emparejada (mismo corpus, mismo pre-tokenizador, mismo vocabulario de 32k): MorphBPE sube el recall de 0,621 a 0,639 (+3 % relativo) y la precision de 0,279 a 0,292. La mejora es pequeña frente al +60 % reportado en polaco, lo que el autor atribuye a que el control turco ya parte de 0,621 y a que la sobrescritura UD cubre solo el 27,1 % de los tokens. TURNA (0,802) y el Unigram propio (0,720) quedan muy por delante.

## Requisitos de hardware

- VRAM estimada: despreciable; un `tokenizer.json` de vocabulario 32k ocupa del orden de megabytes y su carga y ejecución ocurren en CPU.
- GPU recomendadas: ninguna específica; puede ejecutarse en CPU, incluidos portátiles y dispositivos embebidos. Si el tokenizador acompaña a un modelo de lenguaje, los requisitos dependen de ese modelo, no del tokenizador.
- Cabe en cualquier GPU consumer (y en CPU) por su naturaleza de artefacto ligeramente pesado.
- Opciones de despliegue: biblioteca `tokenizers` de Hugging Face (nativa, con aceleración en Rust), además de cualquier infraestructura que haga uso de ella (transformers, vLLM, TGI, llama.cpp y Ollama mediante conversión al formato de tokenizador propio). No se publican binarios GGUF ni artefactos específicos de vLLM.
- Latencia y throughput: no disponibles. No se han publicado mediciones específicas de latencia o tokens por segundo de este tokenizador.
- Almacenamiento: no disponible el tamaño exacto del fichero; por el tipo de vocabulario (32k entradas BPE byte-level) es del orden de unos pocos megabytes.

## Comparativa con modelos similares

| Tokenizador | Vocab | Tipo | Filas | Fertilidad | Reto: recall / precision | Licencia |
|---|---:|---|---|---|---|---|
| HIP-turkish-morphbpe-32k | 32.000 | Byte-level BPE con restricción morfológica | 0,639 / 0,292 | 1,9334 | Apache-2.0 |
| Control BPE vanilla 32k (mismo corpus) | 32.000 | Byte-level BPE sin restricción | 0,621 / 0,279 | 1,7816 | Apache-2.0 |
| HIP-turkish-unigram-32k | 32.000 | Unigram | 0,720 / 0,496 | 1,7551 | No disponible |
| boun-tabi-LMG/TURNA | 32.000 | SentencePiece | 0,802 / 0,629 | 1,7264 | No disponible |
| dbmdz/bert-base-turkish-128k-cased | 128.000 | WordPiece | No disponible | 1,5116 | No disponible |
| Bilge | 144.000 | Byte-level BPE | 0,487 / 0,147 | 1,6059 | No disponible |

De la comparativa se deduce que TURNA domina la alineación morfológica y la fertilidad en el rango de 32k, mientras que Bilge y o200k (multilingüe) tienen mucho peor recall morfológico en turco. MorphBPE es un experimento controlado que mejora ligeramente a su control de BPE vanilla en alineación morfológica, pero sacrifica compresión y se queda por detrás de TURNA y del Unigram del mismo autor.

## Limitaciones y advertencias

- Los propios datos del autor muestran una ventaja pequeña: +3 % relativo en recall de MorphScore frente al control BPE vanilla del mismo corpus, y un empeoramiento de fertilidad del ~8,5 %. No es un tokenizador recomendado por superioridad aritmética frente a TURNA o HG-turkish-unigram-32k.
- La cobertura de anotaciones morfológicas UD Turkish-Kenet es solo del 27,1 % de los tokens de entrenamiento; el resto usa Morfessor Baseline, por lo que las fronteras de morfema son aproximadas en la mayor parte del corpus.
- Es un tokenizador experimental: 0 descargas y 0 "likes" en el momento de la consulta; sin haber pasado por un proceso de validación comunitario amplio.
- Sesgos: al entrenarse con Wikipedia y allenai/c4, su distribución refleja el sesgo de esos corpus; su uso para análisis de texto fuera de ese dominio (jerga, dialectos, textos legales) puede degradar la calidad de la tokenización.
- Alucinación: no aplica al tokenizador en sí; cualquier riesgo surge del modelo de lenguaje que lo utilice.
- Licencia Apache-2.0: uso comercial permisivo; los datos de entrenamiento conservan sus licencias (CC BY-SA 4.0 para Wikipedia y ODC-BY 1.0 para C4), con atribución en NOTICE. Compartir el tokenizador implicaría, como señala el autor, compartir estadísticas aprendidas (pesos de fusión), no texto fuente recapacitado, pero conviene revisar las obligaciones de atribución.
- El código de uso de la model card carga el fichero con `Tokenizer.from_file("PiotrSty/HIP-turkish-morphbpe-32k/tokenizer.json")`, que requiere que la ruta apunte al fichero descargado o a un directorio local; conviene verificar la disponibilidad de los binarios antes de integrarlo.
- No hay garantía de compatibilidad estricta con el vocabulario o los identificadores de otros tokenizadores turcos (TURNA, Bilge, etc.): los modelos entrenados con este tokenizador no comparten pesos de embeddings con los entrenados con otros.
- El autor no publica un modelo de lenguaje asociado ni resultados de perplejidad, por lo que los beneficios morfológicos no se han traducido en mejoras medibles río abajo.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-morphbpe-32k
- Repositorio/carpeta del tokenizador: https://huggingface.co/PiotrSty/HIP-turkish-morphbpe-32k/tree/main
- Tokenizador emparejado (mismo corpus, Unigram): https://huggingface.co/PiotrSty/HIP-turkish-unigram-32k
- Tokenizadores de la serie: https://huggingface.co/PiotrSty
- Proyecto Fabryka AI: https://fabryka.ai/
- Benchmark de tokenización MorphScore: https://github.com/catherinearnett/morphscore (referenciado en la model card como `catherinearnett/morphscore`)
- Artículo MorphBPE (Asgari et al., ACL Findings 2026): no disponible (citado en la model card sin enlace directo)
- Datos de entrenamiento: Wikipedia turca 20231101 (CC BY-SA 4.0) y allenai/c4 (ODC-BY 1.0); sin enlace directo a la muestra en la información disponible
- Cita BibTeX en la model card: `HIP-turkish-morphbpe-32k: a morphology-aware BPE tokenizer for Turkish`, Piotr Styla, 2027, https://huggingface.co/PiotrSty/HIP-turkish-morphbpe-32k
