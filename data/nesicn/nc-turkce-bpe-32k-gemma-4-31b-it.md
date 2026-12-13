# nesicn/nc-turkce-bpe-32k-gemma-4-31b-it

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un tokenizer para el modelo gemma-4-31B-it de Google, publicado por el usuario nesicn. Se trata de una extensión del vocabulario del tokenizer original de gemma-4-31B-it con 21.169 tokens del vocabulario turco NC-32k, un BPE de nivel de byte entrenado desde cero sobre turco. El objetivo es reducir el coste de tokenización del turco sin alterar el tamaño del vocabulario (262.144 entradas) ni los identificadores de los tokens especiales.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de extensión de vocabulario sobre un tokenizer existente; por otro lado, advierte de un problema crítico de integración: los nuevos tokens ocupan los identificadores de los tokens de mayor ID que han sido desplazados, por lo que los pesos originales del modelo no sirven para esos tokens hasta que se inicialicen y entrenen sus embeddings. Sin ese paso, el modelo no funciona correctamente con este tokenizer.

El autor reporta mejoras medibles en eficiencia de tokenización en turco (-29,2 % de tokens sobre el mismo texto), una mejora sustancial en el F1 de fronteras morfológicas (de 33,31 a 57,99) y un impacto mínimo en inglés (+0,5 %) y favorable en código (-6,7 %). La licencia es Apache 2.0 y el paquete se distribuye únicamente con los ficheros del tokenizer, sin pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer de nivel de byte (BPE) derivado de gemma-4-31B-it |
| Parametros totales | no disponible (el repositorio no incluye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo destino, no especificada en la información) |
| Tipos de cuantizacion | no aplica (solo tokenizer) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; se distribuyen ficheros de tokenizer (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`) |

## Arquitectura y entrenamiento

El componente es un tokenizer BPE de nivel de byte. El vocabulario del tokenizer original de gemma-4-31B-it (262.144 entradas) se ha combinado con el vocabulario turco NC-32k mediante la herramienta `bpe-tokenizer-editor` 0.2.0, en concreto con la llamada `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=262144)`. Las reglas de fusión de NC se insertan antes que las del tokenizer destino. No se descartan tokens de un solo carácter, tokens con formato `<…>` o `[…]`, tokens especiales del vocabulario ni tokens ya presentes en NC; el resto se rellena por orden de ID y se eliminan los de ID más alto. En total, 21.169 tokens NC sustituyen a los 21.169 tokens de mayor ID de gemma-4-31B-it; los IDs del resto no cambian.

Un detalle técnico relevante: 43 tokens NC que representaban fragmentos UTF-8 incompletos no pudieron convertirse a texto y quedaron fuera de la fusión. El normalizador, la pre-segmentación, el decoder, la plantilla y la plantilla de chat son idénticos a los del tokenizer destino. El autor reporta que `transformers` 5.22.2 carga el repositorio como `GemmaTokenizer`, tanto de forma aislada como junto al `config.json` del modelo, y que ambos caminos producen los mismos IDs que `tokenizer.json`. No se ha realizado ningún entrenamiento de embeddings en este repositorio: el autor indica explícitamente que los nuevos tokens no tienen embeddings entrenados y que el fichero `merged-to-original-token-ids.json` mapea cada ID a los tokens originales correspondientes para poder inicializarlos.

## Capacidades

- Tokenización de texto turco e inglés con un vocabulario de 262.144 entradas.
- Reducción del número de tokens en turco: -29,2 % (de 296,9 a 209,0 tokens por 1.000 caracteres) sobre el corpus de evaluación del autor.
- Mejora de la segmentación morfológica del turco: F1 de fronteras de 33,31 a 57,99.
- Impacto mínimo en inglés: +0,5 % de tokens (de 227,3 a 228,4 tokens por 1.000 caracteres).
- Mejora en código: -6,7 % de tokens (de 334,0 a 311,5 tokens por 1.000 caracteres).
- Tokenización sin pérdida: `decode(encode(x)) == x` en todos los textos de prueba y cero tokens `<unk>`.
- Compatibilidad con la API de `transformers` (`AutoTokenizer`) y con `tokenizer.json`.
- No incluye capacidades de generación, razonamiento, tool calling ni vision: es exclusivamente un tokenizer.

## Casos de uso

- Sustitución del tokenizer en un pipeline de fine-tuning de gemma-4-31B-it para turco: se cargaría este tokenizer, se inicializarían los embeddings de los nuevos IDs usando `merged-to-original-token-ids.json` y se entrenarían dichos embeddings antes de usar el modelo en producción.
- Reducción de coste de inferencia en turco: al necesitar aproximadamente un 29 % menos de tokens para el mismo texto, se reduce el coste por petición y se libera espacio en la ventana de contexto para más contenido útil.
- Preprocesado de corpus turcos para entrenamiento: la menor fertilidad (1,617 frente a 2,298) permite empaquetar más documentos por lote y acelerar el procesamiento de datasets.
- Análisis morfológico y lingüística computacional: el F1 de fronteras morfológicas de 57,99 lo hace útil para tareas de segmentación de sufijos y estudio de la morfología aglutinante del turco.
- Procesamiento de documentos oficiales y prensa en turco: el corpus de evaluación incluye Resmî Gazete, Vikipedi, noticias y Ekşi Sözlük, por lo que encaja en pipelines de indexación y búsqueda sobre ese tipo de fuentes.
- Evaluación comparativa de tokenizers: sirve como referencia para medir el impacto de extender vocabularios sobre modelos multilingües, junto a alternativas como NC-32k o Altus.
- Prototipado de aplicaciones bilingües tr/en: mantiene un rendimiento en inglés prácticamente idéntico al original, lo que permite reutilizar el mismo vocabulario en flujos mixtos.

## Benchmarks y rendimiento

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| Este tokenizer | 262.144 | 209,0 | 1,617 | 57,99 | 228,4 | 311,5 |
| NC-32k | 32.000 | 216,4 | 1,674 | 57,75 | 336,3 | 410,0 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodología reportada por el autor: turco sobre 2.128 documentos y 2,37 millones de caracteres, con cuatro dominios ponderados por igual (Resmî Gazete, Vikipedi, noticias y Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext` (`wikitext-103-raw-v1`, test, commit `b08601e0`); código sobre `openai/openai_humaneval` (test, prompt + `canonical_solution`, commit `7dce6050`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras, commit `ebfe5f56`). No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K) porque el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizer en sí; los requisitos dependen del modelo gemma-4-31B-it con el que se combine.
- GPU recomendadas: no disponible para el tokenizer; para el modelo destino de 31B se necesitarían GPUs de clase A100/H100 o equivalentes con suficiente memoria, aunque este dato no se especifica en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` (`AutoTokenizer`) y uso de `tokenizer.json`; el autor verifica compatibilidad con `transformers` 5.22.2 y con `GemmaTokenizer`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este tokenizer | 262.144 | 209,0 | 57,99 | 228,4 | Apache 2.0 | Hugging Face |
| gemma-4-31B-it (original) | 262.144 | 296,9 | 33,31 | 227,3 | no disponible en la información | Hugging Face |
| NC-32k | 32.000 | 216,4 | 57,75 | 336,3 | no disponible en la información | Hugging Face |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | no disponible en la información | Hugging Face |

La comparación se limita a métricas de tokenización, ya que el repositorio no incluye pesos ni resultados de benchmarks de modelo.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: no contiene pesos. El autor advierte explícitamente de que no debe usarse directamente con los pesos de gemma-4-31B-it.
- Los 21.169 tokens nuevos ocupan IDs de tokens desplazados del vocabulario original; sus embeddings no están entrenados y deben inicializarse y entrenarse antes de usar el modelo.
- El repositorio no incluye los embeddings ni un script de inicialización; solo el mapeo `merged-to-original-token-ids.json`.
- El rendimiento en inglés empeora ligeramente (+0,5 % de tokens); no es una mejora universal.
- El corpus de evaluación turco es propio del autor (2.128 documentos de 2026), por lo que los resultados pueden no generalizarse a otros dominios.
- 43 tokens NC con fragmentos UTF-8 incompletos quedaron excluidos de la fusión.
- Riesgo de sesgo y alucinación: no evaluable en un tokenizer; dependerá del modelo con el que se combine.
- Licencia Apache 2.0 para el tokenizer; el uso comercial del modelo destino queda sujeto a la licencia de gemma-4-31B-it, que no se detalla en la información disponible.
- No se documentan resultados de benchmarks de modelo ni métricas de calidad de generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-32k-gemma-4-31b-it
- Vocabulario NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo destino gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Herramienta de edición de tokenizers: https://github.com/malibayram/bpe-tokenizer-editor
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
