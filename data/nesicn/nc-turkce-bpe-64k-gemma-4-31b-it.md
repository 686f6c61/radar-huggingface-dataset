# nesicn/nc-turkce-bpe-64k-gemma-4-31b-it

## Resumen

`nc-turkce-bpe-64k-gemma-4-31b-it` es un tokenizer para el modelo Gemma 4 31B IT de Google, publicado por el usuario nesicn. No se trata de un modelo de lenguaje completo, sino de una extensión del vocabulario del tokenizer original de Gemma 4 31B IT con 48.094 tokens procedentes de NC-64k, un vocabulario BPE entrenado desde cero sobre turco. El objetivo es reducir el coste en tokens del turco, un idioma con morfología aglutinante que el tokenizer original fragmenta de forma ineficiente.

El tokenizer mantiene intactos el tamano del vocabulario (262.144) y los ID de los tokens especiales. Los 48.094 tokens nuevos sustituyen a los 48.094 tokens del original con ID más alto, de modo que el resto de IDs no cambia. Según las mediciones del autor, el turco pasa de 296,9 a 192,6 tokens por cada 1.000 caracteres (−34,7 %), la F1 de frontera morfológica sube de 33,31 a 57,28, el inglés empeora un 0,5 % y el código mejora un 7,0 %. La codificación es sin pérdidas: `decode(encode(x)) == x` en todas las pruebas y no se genera `<unk>`.

Es relevante ahora porque demuestra una vía de adaptación lingüística de bajo coste para modelos grandes: en lugar de reentrenar el modelo, se extiende el tokenizer y se inicializan los embeddings nuevos. El autor advierte explícitamente de que este repositorio no debe usarse directamente con los pesos originales de Gemma 4 31B IT, ya que los tokens nuevos ocupan ID que en el modelo original corresponden a otros tokens y sus embeddings no están entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tokenizer byte-level BPE (extensión de vocabulario sobre el tokenizer de Gemma 4 31B IT) |
| Parametros totales | no disponible (el repositorio contiene solo archivos de tokenizer; tamano del repo 0,0 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo Gemma 4 31B IT, no especificada en la información) |
| Tipos de cuantizacion | no aplica (tokenizer) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos de tokenizer (`tokenizer.json`, `tokenizer_config.json`, `config.json`); no incluye pesos del modelo |

## Arquitectura y entrenamiento

El tokenizer es una extensión del vocabulario de Gemma 4 31B IT mediante BPE byte-level. El proceso de construcción parte del `tokenizer.json` de NC-64k, que se convierte al formato textual que espera la herramienta de fusión (token byte-level a texto, espacio a `▁`, byte único a `<0xXX>`). Se descartaron 73 tokens de NC-64k que representaban fragmentos UTF-8 incompletos y no podían convertirse a texto. A continuación se aplicó `bpe-tokenizer-editor` 0.2.0 con `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=262144)`, siguiendo el mismo método que el script `examples/merge_magibu_into_tokenizers.py` de la herramienta.

Las reglas de fusión de NC-64k se anteponen a las del tokenizer destino. No se eliminan los tokens de un solo carácter, los de formato `<…>` o `[…]`, los tokens especiales del vocabulario ni los que ya existen en NC-64k. El resto se rellena por orden de ID y se descartan los de ID más alto. El normalizador, la pre-segmentación, el decoder, la plantilla y la plantilla de chat son idénticos a los del tokenizer de destino. No hay datos de entrenamiento del modelo ni de RLHF/DPO, ya que el repositorio no contiene pesos.

## Capacidades

- Tokenización sin pérdidas de texto turco e inglés: `decode(encode(x)) == x` en todos los textos de prueba y cero tokens `<unk>`.
- Segmentación morfológica mejorada del turco: F1 de frontera morfológica de 57,28 frente a 33,31 del original.
- Reducción del coste en tokens del turco: 192,6 tokens por 1.000 caracteres frente a 296,9 del original.
- Compatibilidad con `transformers` 5.22.2: el repositorio se carga como `GemmaTokenizer`, tanto solo con los archivos del tokenizer como junto con el `config.json` del modelo, y produce los mismos IDs que `tokenizer.json`.
- Conservación del tamano de vocabulario (262.144) y de los ID de tokens especiales, con IDs consecutivos de 0 a 262.143.
- Mapa `merged-to-original-token-ids.json` con los 262.144 registros verificados a nivel de byte, útil para inicializar los embeddings de los tokens nuevos a partir de los fragmentos originales.
- No incluye capacidades de generación, tool calling, agentes, visión ni audio: es un componente de tokenización.

## Casos de uso

- Adaptación de Gemma 4 31B IT al turco: inicializar los embeddings de los 48.094 tokens nuevos a partir de `merged-to-original-token-ids.json` y ajustar el modelo con datos turcos, reduciendo el coste de secuencia un 34,7 %.
- Preprocesamiento de corpus turcos para entrenamiento: menos tokens por documento implica secuencias más cortas y mayor aprovechamiento de la ventana de contexto en el mismo presupuesto de cómputo.
- Sistemas de búsqueda y recuperación en turco: la mejor segmentación morfológica (F1 57,28) favorece la coincidencia de términos con sufijos frente a la fragmentación excesiva del tokenizer original.
- Análisis morfológico y lingüística computacional: la tokenización respeta mejor las fronteras de morfemas, lo que facilita tareas de etiquetado y análisis de sufijos.
- Reducción de costes de inferencia en producción para cargas en turco: al necesitar menos tokens por el mismo texto, baja el coste por petición y la latencia en modelos servidos con vLLM o TGI, una vez entrenados los embeddings.
- Evaluación comparativa de tokenizers: sirve como referencia para medir el impacto de extender vocabularios en modelos grandes, junto con NC-64k y Altus.
- Pipelines de código con texto turco mezclado: el código mejora un 7,0 % en tokens, por lo que no penaliza en repositorios con documentación y comentarios en turco.

## Benchmarks y rendimiento

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | F1 morfología ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| nc-turkce-bpe-64k-gemma-4-31b-it | 262.144 | 192,6 | 1,489 | 57,28 | 228,5 | 310,6 |
| NC-64k | 64.000 | 196,9 | 1,522 | 57,10 | 308,6 | 377,3 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodología: turco sobre 2.128 documentos y 2,37 M de caracteres, con cuatro dominios de igual peso (Resmî Gazete, Vikipedi, noticias, Ekşi Sözlük), todos de 2026; tok/1.000 es tokens por 1.000 caracteres y fertility es tokens divididos por palabras separadas por espacio, promediado sobre los cuatro dominios. Inglés sobre `Salesforce/wikitext`, `wikitext-103-raw-v1`, test (commit `b08601e0`). Código sobre `openai/openai_humaneval`, test, prompt + `canonical_solution` (commit `7dce6050`). Morfología sobre `turkish-nlp-suite/turkish-morph-analysis`, `cekimli` (163.112 palabras, commit `ebfe5f56`), codificando con espacio inicial y sin contar el límite final de palabra. No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No requiere VRAM para su uso como tokenizer: el repositorio ocupa 0,0 GB y solo contiene archivos de tokenización.
- Para usarlo con Gemma 4 31B IT es necesario el modelo completo, cuyos requisitos de VRAM no se detallan en la información disponible.
- La inferencia con el modelo base requeriría GPUs de clase A100 u H100 para precisión completa; no hay datos en la información proporcionada.
- Opciones de despliegue del tokenizer: `transformers` (versión 5.22.2 verificada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | F1 morfología | EN tok/1.000 | Código tok/1.000 | Licencia |
|---|---:|---:|---:|---:|---:|---|
| nc-turkce-bpe-64k-gemma-4-31b-it | 262.144 | 192,6 | 57,28 | 228,5 | 310,6 | Apache 2.0 |
| gemma-4-31B-it (original) | 262.144 | 296,9 | 33,31 | 227,3 | 334,0 | no disponible en la información |
| NC-64k | 64.000 | 196,9 | 57,10 | 308,6 | 377,3 | no disponible en la información |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | 336,4 | no disponible en la información |

La comparación es exclusivamente de tokenización; no hay datos de rendimiento de modelos comparables en la información disponible.

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de Gemma 4 31B IT: los tokens nuevos ocupan ID que en el modelo original corresponden a otros tokens, y sus embeddings no están inicializados ni entrenados.
- Es necesario inicializar y entrenar los embeddings de los 48.094 tokens nuevos, por ejemplo a partir de `merged-to-original-token-ids.json`, antes de usar el tokenizer con el modelo.
- El inglés empeora ligeramente (+0,5 % de tokens), por lo que en cargas predominantemente inglesas no aporta ventaja.
- Solo cubre turco e inglés; no hay evidencia de comportamiento en otros idiomas.
- Se descartaron 73 tokens de NC-64k por ser fragmentos UTF-8 incompletos, lo que puede afectar a la cobertura de algunos caracteres poco frecuentes.
- No hay datos publicados de sesgos, alucinación ni rendimiento en producción, ya que el repositorio no contiene un modelo entrenado.
- La licencia Apache 2.0 cubre el tokenizer, pero el uso del modelo Gemma subyacente se rige por su propia licencia, no detallada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-64k-gemma-4-31b-it
- Tokenizer NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo base Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Dataset de morfología turca: `turkish-nlp-suite/turkish-morph-analysis` (commit `ebfe5f56`)
- Dataset Wikitext: `Salesforce/wikitext`, `wikitext-103-raw-v1`, commit `b08601e0`
- Dataset HumanEval: `openai/openai_humaneval`, commit `7dce6050`
