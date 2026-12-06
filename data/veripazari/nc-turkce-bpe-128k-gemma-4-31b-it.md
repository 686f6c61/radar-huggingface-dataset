# veripazari/nc-turkce-bpe-128k-gemma-4-31b-it

## Resumen

El repositorio `veripazari/nc-turkce-bpe-128k-gemma-4-31b-it` no contiene un modelo de lenguaje, sino un tokenizer. Se trata del tokenizer oficial de `gemma-4-31B-it` (Google) extendido con el vocabulario turco de NC-128k, un BPE de nivel de byte entrenado desde cero sobre turco. El autor original es `nesicn`; VeriPazarı ha archivado y traducido la documentación al turco sin modificar los artefactos. El objetivo es reducir el coste en tokens del turco sin alterar el tamaño del vocabulario ni los IDs de los tokens especiales del modelo base.

El vocabulario mantiene las 262.144 entradas del original: 99.613 tokens de NC-128k sustituyen a los 99.613 tokens de mayor ID de gemma-4-31B-it, mientras que el resto conserva su ID. Sobre el mismo corpus de prueba, el turco pasa de 296,9 a 183,3 tokens por cada 1.000 caracteres (−37,8 %) y la F1 de frontera morfológica sube de 33,31 a 57,37. El inglés apenas varía (+0,1 %) y el código mejora un 7,4 %.

Es relevante ahora porque los modelos abiertos de gran tamaño siguen teniendo tokenizers ineficientes para lenguas aglutinantes como el turco. Este repositorio demuestra que es posible reasignar un tercio del vocabulario a morfemas turcos sin tocar la arquitectura del modelo, a cambio de reentrenar las embeddings afectadas. La licencia es Apache 2.0 y el repo ocupa 0,0 GB (solo ficheros de tokenizer).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (byte-level BPE), no es un modelo neuronal |
| Parámetros totales | No aplica (tokenizer); el modelo destino es gemma-4-31B-it |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo destino) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json` (transformers) |
| Tamaño de vocabulario | 262.144 tokens (idéntico al original) |
| Tokens sustituidos | 99.613 (los de mayor ID del original) |
| Compatibilidad | `transformers` 5.22.2, clase `GemmaTokenizer` |

## Arquitectura y entrenamiento

El artefacto es una extensión de vocabulario construida con `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(target).merge_from(nc, max_vocab_size=262144)`. Las reglas de merge de NC-128k se insertan antes que las del tokenizer destino. Se preservan los tokens de un solo carácter, los delimitados por `<…>` o `[…]`, los tokens especiales del vocabulario y los que ya existían en ambos; el resto se rellena por orden de ID y se descartan los de ID más alto. El normalizador, la pre-tokenización, el decoder, la plantilla y el chat template son idénticos a los del tokenizer de gemma-4-31B-it.

NC-128k es un BPE de nivel de byte entrenado desde cero sobre turco con 128.000 entradas. Durante la fusión se descartaron 163 tokens de NC que eran fragmentos UTF-8 incompletos y no podían convertirse a texto. El resultado es sin pérdidas: en todos los textos de prueba se cumple `decode(encode(x)) == x` y no se genera `<unk>`. El repositorio incluye `merged-to-original-token-ids.json`, que mapea cada ID nuevo a los IDs de los tokens originales que lo componen, útil para inicializar embeddings.

## Capacidades

- Tokenización sin pérdidas de texto turco, inglés y código fuente, con round-trip exacto verificado.
- Segmentación morfológica del turco muy superior al original: F1 de frontera morfológica de 57,37 frente a 33,31.
- Reducción del 37,8 % en tokens para turco sobre el mismo texto, lo que abarata el preprocesado y amplía el contexto efectivo.
- Manejo correcto de sufijos y casos turcos (`Ankara'da`, `Türkiye'deki`, `evlerimizden`) como unidades únicas o casi únicas.
- Conservación de los tokens especiales y sus IDs, por lo que las plantillas de chat y los tokens de control siguen funcionando.
- Rendimiento neutro en inglés (+0,1 % de tokens) y ligera mejora en código (−7,4 %).
- No soporta tool calling, agentes ni razonamiento: es un componente de preprocesado, no un modelo generativo.

## Casos de uso

- Adaptación de gemma-4-31B-it al turco: sustituir el tokenizer original por este y reentrenar únicamente las embeddings de los 99.613 IDs reasignados usando `merged-to-original-token-ids.json` como inicialización, reduciendo el coste de entrenamiento frente a un vocabulario nuevo desde cero.
- Ajuste fino (fine-tuning) de modelos Gemma en corpus turcos: con un 37,8 % menos de tokens por documento, el mismo presupuesto de contexto cubre más texto y el throughput de entrenamiento aumenta de forma proporcional.
- Servicio de inferencia en producción para turco: al reducir tokens por consulta, baja el coste por petición y la latencia de prefill en despliegues con vLLM o TGI, siempre que el modelo haya sido adaptado a las nuevas embeddings.
- Procesamiento de documentos legales y administrativos turcos (Resmî Gazete): la mejora en morfología y la reducción de tokens facilitan la indexación y la búsqueda sobre textos formales con sufijación densa.
- Análisis morfológico y NLP lingüístico: usar la segmentación del tokenizer como aproximación a fronteras de morfema para tareas de etiquetado, lematización o evaluación de herramientas morfológicas.
- Preprocesado mixto turco-inglés y código: pipelines que combinan documentación en turco, código y textos en inglés mantienen el rendimiento en inglés y mejoran en código, sin necesidad de tokenizers separados.
- Investigación sobre eficiencia de tokenizers: base reproducible para comparar vocabularios (NC-128k, Altus, gemma original) sobre los mismos conjuntos de evaluación.

## Benchmarks y rendimiento

Los datos publicados son métricas de tokenizer, no de calidad de modelo.

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| Este tokenizer | 262.144 | 183,3 | 1,417 | 57,37 | 227,6 | 309,3 |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodología: turco sobre 2.128 documentos y 2,37 M de caracteres, con cuatro dominios equiponderados (Resmî Gazete, Wikipedia, noticias, Ekşi Sözlük), todos de 2026. Inglés sobre `Salesforce/wikitext` (wikitext-103-raw-v1, test, commit `b08601e0`). Código sobre `openai/openai_humaneval` (test, prompt + canonical_solution, commit `7dce6050`). Morfología sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras, commit `ebfe5f56`).

## Requisitos de hardware

- El tokenizer en sí no requiere GPU: se ejecuta en CPU con `transformers` y consume unos pocos MB de RAM.
- El coste real depende del modelo destino, gemma-4-31B-it: inferencia en bf16 en torno a 62 GB de VRAM, por lo que requiere A100 80 GB, H100 80 GB o varias GPU.
- En GPU de consumo (RTX 4090, 24 GB) solo cabe con cuantización de 4 bits o inferior del modelo adaptado, con la consiguiente pérdida de calidad.
- Despliegue del modelo adaptado mediante vLLM, TGI o llama.cpp; el tokenizer se carga con `AutoTokenizer.from_pretrained(...)`.
- No hay datos de latencia ni throughput publicados para este tokenizer; la reducción de tokens del 37,8 % en turco implica una reducción proporcional en el coste de prefill y en el consumo de contexto.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | Morfología F1 | EN tok/1.000 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este (NC-128k + gemma-4-31B-it) | 262.144 | 183,3 | 57,37 | 227,6 | Apache 2.0 | Hugging Face |
| gemma-4-31B-it original | 262.144 | 296,9 | 33,31 | 227,3 | Según Gemma | Hugging Face |
| NC-128k | 128.000 | 184,8 | 57,28 | 268,1 | No disponible en la información | Hugging Face |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de gemma-4-31B-it: los nuevos tokens ocupan IDs cuyas embeddings corresponden a los tokens descartados; sin inicializar y entrenar esas embeddings, el modelo produce salidas incorrectas.
- Requiere reentrenamiento de las embeddings afectadas (99.613 IDs) y, preferiblemente, de las capas de salida asociadas.
- El vocabulario de 262.144 se mantiene fijo: la mejora en turco se obtiene a costa de eliminar 99.613 tokens del original, lo que puede degradar lenguas distintas del turco y del inglés no evaluadas aquí.
- Los benchmarks publicados son de tokenizer (tokens, fertility, F1 morfológica), no de calidad generativa; no hay datos de MMLU, HumanEval ni GSM8K del modelo adaptado.
- El corpus de evaluación turco es de 2026 y de cuatro dominios concretos; puede no representar otros registros (técnico, coloquial, dialectal).
- Riesgo de sobreajuste al dominio periodístico y enciclopédico en la segmentación de términos especializados.
- La licencia Apache 2.0 cubre el tokenizer, pero el uso del modelo destino sigue sujeto a la licencia de Gemma; conviene verificar las condiciones de uso comercial de los pesos base.
- El repositorio no incluye pesos ni instrucciones de entrenamiento; el trabajo de adaptación del modelo corre a cargo del usuario.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/nc-turkce-bpe-128k-gemma-4-31b-it
- Repositorio original: https://huggingface.co/nesicn/nc-turkce-bpe-128k-gemma-4-31b-it
- Tokenizer NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo destino gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Herramienta de fusión: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazarı: https://veripazari.com.tr
