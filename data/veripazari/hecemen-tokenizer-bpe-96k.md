# veripazari/hecemen-tokenizer-bpe-96k

## Resumen

Hecemen Tokenizer BPE 96k es un tokenizador de SentencePiece entrenado específicamente para turco, con un vocabulario de 96.000 piezas y algoritmo BPE. Lo desarrolla originalmente Mürşide Aki (mursideaki) y esta ficha corresponde a una réplica documentada en turco por VeriPazarı. No es un modelo de lenguaje: es un componente de preprocesado que convierte texto turco en identificadores que alimentan a un modelo posterior.

Su relevancia radica en la morfología aglutinante del turco, que genera cadenas de sufijos largas y hace que los tokenizadores multilingües genéricos fragmenten las palabras en exceso. Según la model card, en la frase de ejemplo "Kitapçılıktan kazandığı parayla yeni bir dükkan açtı." el tokenizador de Gemma produce 19 tokens frente a los 10 de Hecemen BPE 96k, una reducción del 52 % que se traduce en menor coste de inferencia y mejor representación semántica por token.

El entrenamiento se realizó sobre aproximadamente 1 GB de texto turco procedente de noticias, libros, corpus web, textos legales y médicos, con cobertura completa del alfabeto turco y byte fallback activado. La licencia es MIT y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE sobre SentencePiece (no es un modelo neuronal) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | SentencePiece (`turk_spm.model`) |
| Vocabulario | 96.000 piezas |
| Normalizacion | nmt_nfkc_cf |
| Byte fallback | Activado |
| Cobertura de caracteres | 1.0 (alfabeto turco completo) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Hecemen BPE 96k es un tokenizador de subpalabras basado en Byte Pair Encoding implementado con SentencePiece. A diferencia de un modelo transformer, no tiene capas ni parámetros entrenables en el sentido habitual: su "entrenamiento" consiste en aprender las fusiones de pares de bytes que maximizan la compresión sobre el corpus. La normalización aplicada es `nmt_nfkc_cf` y se ha activado byte fallback, de modo que cualquier carácter fuera del vocabulario se descompone en bytes en lugar de producir un token desconocido.

El corpus de entrenamiento ronda 1 GB de texto turco con mezcla de noticias, libros, corpus web, terminología legal y médica. La model card declara cuatro objetivos de diseño: preservar unidades léxicas completas siempre que sea posible, generar segmentaciones lingüísticamente naturales cuando haga falta dividir, minimizar el número de tokens en texto turco y generalizar bien entre dominios. No se documentan fases de RLHF, DPO ni ajuste por instrucciones, ya que no procede en un tokenizador.

## Capacidades

- Segmentación de texto turco en subpalabras mediante BPE con vocabulario de 96.000 piezas.
- Codificación y decodificación a identificadores (`encode_as_ids`, `encode_as_pieces`) mediante la API de SentencePiece.
- Cobertura completa del alfabeto turco, incluidas letras como ç, ğ, ı, ö, ş y ü, con cobertura de caracteres 1.0.
- Byte fallback para caracteres no vistos, evitando tokens `<unk>`.
- Normalización `nmt_nfkc_cf` integrada.
- Manejo razonable de morfología aglutinante: reduce la fragmentación de palabras con sufijos largos frente a tokenizadores multilingües.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un componente de preprocesado, no un generador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: usar Hecemen como tokenizador base reduce la longitud media de las secuencias, lo que disminuye el coste de atención y permite ventanas de contexto más efectivas con el mismo presupuesto de tokens.
- Ajuste fino de modelos existentes con vocabulario adaptado: en pipelines de continued pretraining sobre corpus turcos, sustituir un tokenizador multilingüe por Hecemen puede reducir entre un 40 % y un 50 % el número de tokens por frase según los ejemplos de la model card, abaratando el entrenamiento.
- Clasificación de texto turco (noticias, reseñas, tickets): al preservar mejor las unidades léxicas, los modelos tipo RoBERTa o BERT entrenados con este tokenizador reciben representaciones más informativas por posición.
- Búsqueda y recuperación documental en turco: la tokenización más compacta reduce el tamaño de los índices invertidos y mejora la coincidencia de términos con sufijos.
- Procesamiento de textos legales y médicos turcos: el corpus de entrenamiento incluye estos dominios, por lo que la segmentación de terminología especializada es más fiel que con tokenizadores generalistas.
- Análisis morfológico y lingüístico: la segmentación en piezas cercanas a morfemas facilita tareas de etiquetado y estudio de la estructura de palabras turcas.
- Integración en pipelines de NLP con SentencePiece: cualquier framework que consuma modelos `.model` de SentencePiece (Hugging Face `tokenizers`, fairseq, Marian, etc.) puede cargarlo directamente con `hf_hub_download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la comparación de número de tokens sobre una frase de ejemplo:

| Tokenizador | Tokens en la frase de ejemplo |
|---|---|
| Gemma (multilingüe) | 19 |
| Hecemen BPE 96k | 10 |
| Hecemen Unigram 128k | 9 |

La model card menciona además una comparación con Gemma 7B sobre una frase turca compleja (27 tokens frente a 10 de Hecemen Unigram), aunque la imagen asociada corresponde a la variante Unigram y no a la BPE.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es un fichero de SentencePiece de pocos megabytes que se ejecuta en CPU.
- GPU recomendadas: ninguna; funciona en CPU sin aceleración.
- Cabe en cualquier máquina, incluidos entornos sin GPU y dispositivos embebidos.
- Opciones de despliegue: carga directa con la librería `sentencepiece` de Python, o mediante `tokenizers` de Hugging Face y los pipelines que lo integren.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica la tokenización de SentencePiece en CPU procesa del orden de millones de caracteres por segundo, pero no hay cifras publicadas para este tokenizador concreto.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idioma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hecemen BPE 96k | BPE (SentencePiece) | 96.000 | Turco | MIT | Hugging Face (veripazari y mursideaki) |
| Hecemen Unigram 128k | Unigram (SentencePiece) | 128.000 | Turco | No disponible en la información | Hugging Face (mursideaki) |
| Tokenizador de Gemma | BPE multilingüe | No disponible | Multilingüe | Términos de Gemma | Integrado en los modelos Gemma |
| Tokenizadores multilingües genéricos (p. ej. mT5, XLM-R) | SentencePiece / BPE | 250.000 aprox. en XLM-R | Multilingüe | Según modelo | Hugging Face |

La ventaja declarada de Hecemen frente a los multilingües es la eficiencia en turco (10 tokens frente a 19 de Gemma en la frase de ejemplo). La variante Unigram 128k obtiene 9 tokens en la misma frase, según la model card, pero no se dispone de sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling ni de agentes.
- El entrenamiento se limita a turco; su uso con otros idiomas producirá una fragmentación excesiva.
- El corpus de entrenamiento (~1 GB) es modesto frente a los tokenizadores multilingües de gran escala, por lo que la cobertura de dominios muy específicos puede ser limitada.
- La model card no documenta sesgos ni evaluación de sesgos; no hay datos sobre el tratamiento de dialectos turcos o de texto informal.
- El repositorio de VeriPazarı es una réplica documentada en turco del original de mursideaki; conviene verificar que los ficheros de pesos coinciden con el repositorio original antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero debe conservarse la atribución al autor original (Mürşide Aki) y a VeriPazarı según los términos del repositorio.
- No se han publicado benchmarks de downstream tasks (clasificación, NER, perplejidad) que respalden las cifras de eficiencia más allá de los ejemplos de la model card.
- El modelo RoBERTa entrenado con este tokenizador se anuncia como "próximamente" y no está disponible.

## Enlaces

- Repositorio en Hugging Face (réplica VeriPazarı): https://huggingface.co/veripazari/hecemen-tokenizer-bpe-96k
- Repositorio original (mursideaki): https://huggingface.co/mursideaki/hecemen-tokenizer-bpe-96k
- Variante Unigram 128k: https://huggingface.co/mursideaki/hecemen-tokenizer-unigram-128k
- Plataforma VeriPazarı: https://veripazari.com.tr
- Imagen comparativa Gemma: https://huggingface.co/veripazari/hecemen-tokenizer-bpe-96k/resolve/main/images/gemma_comparison.png
- Imagen comparativa Hecemen: https://huggingface.co/veripazari/hecemen-tokenizer-bpe-96k/resolve/main/images/hecemen_bpe.png
