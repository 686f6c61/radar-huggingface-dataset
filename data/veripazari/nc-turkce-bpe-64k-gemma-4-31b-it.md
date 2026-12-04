# veripazari/nc-turkce-bpe-64k-gemma-4-31b-it

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un tokenizer: una extensión del vocabulario de gemma-4-31B-it con 48.094 tokens del diccionario turco NC-64k, un BPE a nivel de byte entrenado desde cero sobre turco. Lo desarrolla originalmente nesicn y lo archiva VeriPazari con documentación traducida al turco. El objetivo es reducir el coste en tokens del turco (un idioma aglutinante con morfología compleja) sin tocar el tamaño del vocabulario (262.144 entradas) ni los IDs de los tokens especiales.

La estrategia es de sustitución, no de ampliación: los 48.094 tokens NC ocupan los IDs de los 48.094 tokens de gemma-4-31B-it de ID más alto, que se descartan. El resto de IDs permanece intacto, de modo que el normalizador, el pre-split, el decoder y la plantilla de chat son idénticos a los del modelo base. Sobre el mismo texto turco se mide una reducción del 34,7 % en tokens (296,9 a 192,6 por cada 1.000 caracteres) y una mejora del F1 en fronteras morfológicas de 33,31 a 57,28, con un coste de +0,5 % en inglés y una ganancia del 7,0 % en código.

Es relevante ahora porque demuestra que es posible adaptar un tokenizer de un modelo grande a un idioma de morfología rica sin cambiar el tamaño del vocabulario ni romper el pipeline de transformers. La contrapartida es explícita: los embeddings de los tokens nuevos no están entrenados, por lo que el tokenizer no es utilizable con los pesos originales de gemma-4-31B-it sin inicializar y entrenar previamente esas filas de embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (extensión de vocabulario sobre gemma-4-31B-it) |
| Parametros totales | no disponible (el repositorio contiene solo ficheros de tokenizer, 0.0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del modelo base gemma-4-31B-it, no especificada) |
| Tipos de cuantizacion | no aplica (tokenizer) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json, ficheros de tokenizer de transformers, merged-to-original-token-ids.json |
| Tamano de vocabulario | 262.144 tokens (48.094 sustituidos por tokens NC) |
| Tokens especiales | mismos IDs que gemma-4-31B-it |
| Libreria | transformers (GemmaTokenizer) |
| Autor original | nesicn |
| Archivo / documentacion | VeriPazari |

## Arquitectura y entrenamiento

El tokenizer parte de gemma-4-31B-it y le incorpora el vocabulario de NC-64k, un BPE a nivel de byte entrenado desde cero sobre turco con 64.000 entradas. La fusión se realizó con la herramienta bpe-tokenizer-editor 0.2.0 mediante `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=262144)`, siguiendo el mismo método que el script `examples/merge_magibu_into_tokenizers.py` del propio repositorio de la herramienta. Las reglas de merge de NC se anteponen a las del tokenizer destino.

Antes de la fusión, el `tokenizer.json` de NC se convirtió al formato textual que espera la herramienta (token de byte a texto, espacio a `▁`, byte suelto a `<0xXX>`), porque si se entrega directamente la herramienta vuelve a codificar los tokens de byte. Se descartaron 73 tokens NC que eran fragmentos UTF-8 incompletos y no podían convertirse a texto. Durante la fusión no se descartan tokens de un solo carácter, tokens con forma `<…>` o `[…]`, tokens especiales del diccionario ni tokens ya presentes en NC; el resto se rellena por orden de ID y se eliminan los de ID más alto hasta encajar en 262.144. El repositorio incluye `merged-to-original-token-ids.json`, que mapea cada ID nuevo a los IDs de los tokens originales que lo componen, útil para inicializar los embeddings.

No hay entrenamiento de pesos ni ajuste fino en este repositorio: es exclusivamente un artefacto de tokenización. La validación es de ida y vuelta: en todos los textos de prueba (turco, inglés y código) se cumple `decode(encode(x)) == x` al 100 % y no se genera ningún `<unk>`. Además, la carga con transformers 5.22.2 produce los mismos IDs que `tokenizer.json`, tanto con los ficheros de tokenizer solos como junto al `config.json` del modelo.

## Capacidades

- Tokenización de texto turco e inglés con vocabulario de 262.144 entradas.
- Segmentación morfológica mejorada en turco: F1 de fronteras morfológicas de 33,31 a 57,28 sobre `turkish-nlp-suite/turkish-morph-analysis` (163.112 palabras).
- Reducción del coste en tokens en turco: 192,6 frente a 296,9 tokens por 1.000 caracteres (−34,7 %).
- Rendimiento estable en inglés (+0,5 % de tokens) y mejora en código (−7,0 % de tokens sobre HumanEval).
- Codificación sin pérdida: ida y vuelta exacta y cero tokens desconocidos en los corpus de prueba.
- Compatibilidad con la API de transformers como `GemmaTokenizer`, incluida la plantilla de chat del modelo base.
- Mapa de correspondencia ID nuevo a IDs originales para inicialización de embeddings.
- No incluye capacidades de generación, razonamiento, tool calling ni visión: es un tokenizer, no un modelo.

## Casos de uso

- Adaptación de gemma-4-31B-it al turco: sustituir el tokenizer del modelo base por este y entrenar las filas de embedding de los 48.094 tokens nuevos usando `merged-to-original-token-ids.json` como inicialización, reduciendo aproximadamente un tercio los tokens necesarios para el mismo texto turco.
- Reducción de coste de inferencia en producción turca: con un 34,7 % menos de tokens por documento, disminuyen los requisitos de contexto y el coste por petición en tareas de clasificación, resumen o extracción sobre textos en turco.
- Preprocesamiento de corpus turcos para entrenamiento: usar el tokenizer para tokenizar grandes volúmenes de texto (prensa, Wikipedia, foros) con mayor eficiencia y mejor alineación con fronteras morfológicas, lo que facilita tareas posteriores de etiquetado.
- Análisis morfológico y lingüística computacional: la mejora de F1 en fronteras de morfema permite segmentar palabras aglutinantes turcas de forma más fiable en pipelines de análisis gramatical o búsqueda léxica.
- Evaluación comparativa de tokenizers: sirve como referencia reproducible frente a NC-64k y Altus con el mismo conjunto de evaluación (2.128 documentos turcos, wikitext-103 para inglés, HumanEval para código).
- Investigación sobre extensiones de vocabulario: el repositorio documenta el proceso completo de fusión y los artefactos de mapeo, útil para replicar la técnica con otros idiomas o modelos base.
- Integración en pipelines de transformers: al cargarse como `GemmaTokenizer` con la misma plantilla de chat, puede incorporarse en flujos existentes sin cambios en el código de preprocesamiento.

## Benchmarks y rendimiento

Datos de tokenización publicados en la model card (menor es mejor en tok/1.000 y fertility; mayor es mejor en F1):

| Tokenizer | Vocabulario | TR tok/1.000 | TR fertility | Morfologia F1 | EN tok/1.000 | Codigo tok/1.000 |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| este tokenizer | 262.144 | 192,6 | 1,489 | 57,28 | 228,5 | 310,6 |
| NC-64k | 64.000 | 196,9 | 1,522 | 57,10 | 308,6 | 377,3 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodología: turco sobre 2.128 documentos y 2,37 M de caracteres, con cuatro dominios equiponderados (Resmî Gazete, Wikipedia, prensa y Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext` (wikitext-103-raw-v1, test, commit `b08601e0`); código sobre `openai/openai_humaneval` (test, prompt más canonical_solution, commit `7dce6050`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis`, split `cekimli` (163.112 palabras, commit `ebfe5f56`). No se han publicado resultados de benchmarks de modelo (MMLU, GSM8K, HumanEval de generación) en la información disponible.

## Requisitos de hardware

- El repositorio pesa 0.0 GB y solo contiene ficheros de tokenizer: la inferencia de tokenización es trivial y cabe en cualquier CPU.
- No hay requisitos de VRAM para este artefacto. Para usar el tokenizer junto a gemma-4-31B-it hay que contar con los requisitos del modelo base (no disponibles en esta información).
- GPU recomendadas: no aplica para el tokenizer; para el modelo base habría que consultar su ficha (no disponible).
- Cabe en cualquier GPU consumer para la tokenización; para el modelo base, no disponible.
- Despliegue: compatible con transformers (GemmaTokenizer) y con cualquier framework que consuma `tokenizer.json` (por ejemplo, servidores de inferencia basados en Hugging Face Tokenizers). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El beneficio esperado es indirecto, por la reducción de tokens de entrada en turco.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | Morfologia F1 | EN tok/1.000 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| este tokenizer | 262.144 | 192,6 | 57,28 | 228,5 | apache-2.0 | Hugging Face (veripazari y nesicn) |
| gemma-4-31B-it (original) | 262.144 | 296,9 | 33,31 | 227,3 | la del modelo base | Hugging Face (google) |
| NC-64k | 64.000 | 196,9 | 57,10 | 308,6 | no disponible en esta información | Hugging Face (nesicn) |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | no disponible en esta información | Hugging Face (magibu) |

Frente a NC-64k, este tokenizer mantiene la calidad en turco y morfología pero mejora claramente en inglés (228,5 frente a 308,6) y en código (310,6 frente a 377,3) al conservar el vocabulario del modelo base. Frente a Altus, obtiene mejor compresión en turco y mejor F1 morfológico con el mismo tamaño de vocabulario.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no puede usarse como sustituto de gemma-4-31B-it.
- No debe usarse directamente con los pesos originales de gemma-4-31B-it. Los tokens nuevos ocupan los IDs de tokens descartados, cuyas filas de embedding corresponden a otros tokens; sin inicializar y entrenar esas filas el modelo no funciona correctamente con este tokenizer.
- Los 73 tokens NC que eran fragmentos UTF-8 incompletos no se incorporaron, por lo que la cobertura del vocabulario NC no es total.
- El mapa `merged-to-original-token-ids.json` es necesario para inicializar embeddings; ignorarlo produce un modelo mal inicializado.
- Ligero empeoramiento en inglés (+0,5 % de tokens) respecto al tokenizer original.
- Solo se declaran los idiomas tr y en; no hay evaluación en otros idiomas.
- No se han publicado evaluaciones de calidad de generación tras el ajuste de embeddings; el rendimiento downstream del modelo adaptado es desconocido.
- Licencia apache-2.0 para el tokenizer, pero el uso conjunto con gemma-4-31B-it queda sujeto a la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- La model card original está en turco; esta ficha se basa en su resumen en inglés y en los datos de Hugging Face.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/nc-turkce-bpe-64k-gemma-4-31b-it
- Repositorio original de nesicn: https://huggingface.co/nesicn/nc-turkce-bpe-64k-gemma-4-31b-it
- Tokenizer NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo base gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazari: https://veripazari.com.tr
- Corpus de evaluación en inglés: https://huggingface.co/datasets/Salesforce/wikitext
- Corpus de evaluación de código: https://huggingface.co/datasets/openai/openai_humaneval
- Corpus de análisis morfológico: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
