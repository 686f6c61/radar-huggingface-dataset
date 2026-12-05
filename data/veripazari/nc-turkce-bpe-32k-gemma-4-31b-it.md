# veripazari/nc-turkce-bpe-32k-gemma-4-31b-it

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un tokenizer: una extensión del vocabulario de gemma-4-31B-it con el diccionario turco NC-32k. Lo desarrolla originalmente nesicn y lo archiva VeriPazarı bajo licencia Apache 2.0, con el objetivo de mejorar la eficiencia del procesamiento de turco en modelos de la familia Gemma sin alterar el tamaño del vocabulario ni los identificadores de tokens especiales.

El tokenizer mantiene las 262.144 entradas del vocabulario original de gemma-4-31B-it, pero sustituye los 21.169 tokens de mayor ID por otros tantos tokens del vocabulario NC-32k, entrenado desde cero sobre turco con BPE a nivel de byte. Según las mediciones del autor, esto reduce un 29,2 % el número de tokens necesarios para texto turco (de 296,9 a 209,0 tokens por 1.000 caracteres) y eleva la F1 de fronteras morfológicas de 33,31 a 57,99, con un coste mínimo en inglés (+0,5 %) y una mejora del 6,7 % en código.

Es relevante porque aborda un problema estructural: los tokenizers multilingües genéricos fragmentan agresivamente el turco, lengua aglutinante con palabras largas, lo que encarece la inferencia y degrada la calidad en tareas morfológicas. La ficha describe exclusivamente el tokenizer, ya que no se publican pesos de modelo en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (no es un modelo de lenguaje) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base gemma-4-31B-it) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, special_tokens_map.json (compatible con transformers) |
| Tamano del vocabulario | 262.144 tokens (idéntico al de gemma-4-31B-it) |
| Tokens sustituidos | 21.169 (los de mayor ID del vocabulario original) |
| Libreria | transformers (GemmaTokenizer) |

## Arquitectura y entrenamiento

El tokenizer es una extensión por fusión de vocabularios. Se parte del tokenizer.json de NC-32k, un BPE a nivel de byte entrenado desde cero sobre turco con 32.000 entradas, y se convierte a la representación textual que espera la herramienta de fusión (token de byte a texto, espacio a `▁`, byte único a `<0xXX>`). A continuación se aplica `BPETokenizerEditor` 0.2.0 con `merge_from(nc, max_vocab_size=262144)`, de modo que las reglas de fusión de NC preceden a las del tokenizer de Gemma.

Las reglas de exclusión preservan los tokens de un solo carácter, los tokens con formato `<…>` o `[…]`, los tokens especiales del vocabulario y los que ya existen en ambos vocabularios. Los tokens restantes se asignan por orden de ID y se descartan los de ID más alto del vocabulario original. Se excluyeron 43 tokens de NC que eran fragmentos UTF-8 incompletos y no podían convertirse a texto. El normalizador, el pre-tokenizador, el decoder y la plantilla de chat son idénticos a los del tokenizer de gemma-4-31B-it.

No hay entrenamiento de pesos ni ajuste fino asociado: el repositorio solo distribuye artefactos de tokenización. El autor advierte explícitamente de que los nuevos tokens no tienen embeddings entrenados y que no debe usarse con los pesos originales del modelo antes de inicializar y entrenar esos embeddings; el archivo `merged-to-original-token-ids.json` mapea cada ID a sus tokens originales para facilitar esa inicialización.

## Capacidades

- Tokenización de texto turco con una reducción del 29,2 % en tokens por 1.000 caracteres respecto al tokenizer original de gemma-4-31B-it.
- Segmentación morfológica mejorada: F1 de fronteras morfológicas de 57,99 frente a 33,31 del original.
- Codificación sin pérdida: `decode(encode(x)) == x` en todos los textos de prueba (turco, inglés y código) y cero tokens `<unk>`.
- Compatibilidad con el ecosistema transformers: se carga como `GemmaTokenizer`, tanto con los archivos del tokenizer solos como junto al config.json del modelo.
- Conservación del tamaño de vocabulario (262.144) y de los IDs de tokens especiales, lo que simplifica la integración con infraestructura existente.
- Rendimiento estable en inglés (+0,5 % de tokens) y mejora en código (-6,7 % de tokens) frente al tokenizer original.
- No incluye capacidades de generación, razonamiento, tool calling ni visión, al no contener pesos de modelo.

## Casos de uso

- Adaptación de gemma-4-31B-it al turco: sustituir el tokenizer original por este en un pipeline de ajuste fino, inicializando los embeddings de los 21.169 tokens nuevos a partir del mapeo `merged-to-original-token-ids.json`, para reducir coste de entrenamiento e inferencia en turco.
- Reducción de costes de inferencia en producción turca: al necesitar aproximadamente un 29 % menos de tokens para el mismo texto, se reduce proporcionalmente el coste por petición en APIs facturadas por token y se libera espacio de contexto efectivo.
- Procesamiento de documentos legales y administrativos: el corpus de evaluación incluye Resmî Gazete, y la mejora en fronteras morfológicas favorece tareas de extracción y clasificación sobre texto formal turco.
- Análisis morfológico y lingüística computacional: la F1 de 57,99 en el conjunto `turkish-morph-analysis` lo hace adecuado para pipelines de análisis de sufijos y lematización en turco.
- Indexación y búsqueda semántica en turco: menos tokens por documento permite indexar más contenido en el mismo espacio de embeddings y reducir el coste de generación de vectores.
- Evaluación comparativa de tokenizers: sirve como referencia reproducible para comparar vocabularios turcos (NC-32k, Altus) con métricas de fertilidad, tokens por 1.000 caracteres y F1 morfológica.
- Preprocesamiento de código y texto mixto: la mejora del 6,7 % en código permite usar el mismo tokenizer en repositorios con documentación en turco sin penalizar los fragmentos de código.

## Benchmarks y rendimiento

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | F1 morfologia ↑ | EN tok/1.000 ↓ | Codigo tok/1.000 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| Este tokenizer | 262.144 | 209,0 | 1,617 | 57,99 | 228,4 | 311,5 |
| NC-32k | 32.000 | 216,4 | 1,674 | 57,75 | 336,3 | 410,0 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodología: turco sobre 2.128 documentos y 2,37 millones de caracteres, con cuatro dominios ponderados por igual (Resmî Gazete, Wikipedia, noticias y Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext` (wikitext-103-raw-v1, test, commit `b08601e0`); código sobre `openai/openai_humaneval` (test, prompt + canonical_solution, commit `7dce6050`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis` (conjunto `cekimli`, 163.112 palabras, commit `ebfe5f56`). No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K) porque el repositorio no contiene pesos.

## Requisitos de hardware

- El repositorio no contiene pesos de modelo, por lo que no requiere VRAM para su uso como tokenizer.
- El tamaño del repositorio es de 0,0 GB; el almacenamiento necesario es de unos pocos megabytes para los archivos JSON del vocabulario.
- El coste de CPU es despreciable: la tokenización se ejecuta en CPU con la implementación de transformers.
- Para usar el tokenizer junto a gemma-4-31B-it, los requisitos de hardware son los del modelo base, no los de este repositorio.
- Despliegue: compatible con transformers; la integración en servidores de inferencia (vLLM, TGI, llama.cpp) depende de que estos acepten un tokenizer personalizado con el mismo tamaño de vocabulario.
- Latencia y throughput del tokenizer: no disponibles de forma explícita; la reducción del 29,2 % en tokens turcos implica menos pasos de decodificación por el mismo texto.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | F1 morfologia | EN tok/1.000 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este tokenizer | 262.144 | 209,0 | 57,99 | 228,4 | Apache 2.0 | Hugging Face (veripazari, nesicn) |
| gemma-4-31B-it (original) | 262.144 | 296,9 | 33,31 | 227,3 | Sujeta a los terminos de Gemma | Hugging Face (google) |
| NC-32k | 32.000 | 216,4 | 57,75 | 336,3 | no disponible | Hugging Face (nesicn) |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | no disponible | Hugging Face (magibu) |

La comparación se limita a tokenizers, ya que no se publican pesos de modelo en este repositorio ni datos de benchmarks de modelo para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No debe usarse directamente con los pesos originales de gemma-4-31B-it: los nuevos tokens ocupan IDs cuyos embeddings corresponden a tokens descartados; es imprescindible inicializar y entrenar los embeddings de los 21.169 tokens nuevos.
- Los 21.169 tokens de mayor ID del vocabulario original dejan de existir, lo que puede romper pipelines que dependan de esos IDs concretos.
- El rendimiento en inglés empeora ligeramente (+0,5 % de tokens) y el vocabulario está optimizado para turco; otros idiomas no se han evaluado.
- La evaluación se apoya en corpus turcos de 2026 y en conjuntos públicos concretos; el comportamiento en dominios no representados (por ejemplo, turco coloquial o técnico especializado) no está medido.
- Licencia Apache 2.0 para los artefactos del tokenizer, pero el uso conjunto con gemma-4-31B-it queda sujeto a los términos de licencia de Gemma, que deben verificarse por separado para uso comercial.
- El repositorio es un archivo de un trabajo original de nesicn; la autoría y el mantenimiento corresponden al autor original.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente de las métricas reportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-32k-gemma-4-31b-it
- Tokenizer original de nesicn: https://huggingface.co/nesicn/nc-turkce-bpe-32k-gemma-4-31b-it
- Vocabulario NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo base gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazarı: https://veripazari.com.tr
