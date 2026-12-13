# nesicn/nc-turkce-bpe-32k-muse-glimmer-30b

## Resumen

El repositorio `nesicn/nc-turkce-bpe-32k-muse-glimmer-30b` no contiene un modelo de lenguaje, sino un tokenizer: una extensión del vocabulario del tokenizer de Muse-Glimmer-30B con el léxico turco de NC-32k (un BPE byte-level entrenado desde cero sobre turco). Lo publica el usuario nesicn bajo licencia Apache 2.0 y su propósito es reducir el coste en tokens del turco sin alterar el tamaño del vocabulario ni los IDs de los tokens especiales del tokenizer original.

El problema que aborda es concreto: el tokenizer original de Muse-Glimmer-30B segmenta el turco de forma ineficiente (275,4 tokens por cada 1.000 caracteres, fertility 2,131), lo que encarece y alarga cualquier inferencia en ese idioma. La extensión sustituye los 20.869 tokens de mayor ID del original por 20.869 tokens del vocabulario NC, manteniendo el vocabulario en 202.048 entradas y preservando los IDs del resto de tokens.

Es relevante ahora porque demuestra una técnica de extensión de vocabulario con preservación de IDs, con métricas de compresión y de frontera morfológica medidas sobre corpus de 2026. Ahora bien, el propio autor advierte de que no debe usarse directamente con los pesos originales del modelo: los tokens nuevos ocupan IDs cuyos embeddings corresponden a los tokens descartados, por lo que requieren inicialización y entrenamiento previos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje; no aplica arquitectura de red) |
| Parametros totales | no disponible (el repositorio solo contiene artefactos de tokenizer) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo de destino, Muse-Glimmer-30B) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json y ficheros auxiliares de tokenizer de transformers; incluye `merged-to-original-token-ids.json`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un tokenizer byte-level BPE construido por fusión de vocabularios, no un modelo entrenado con gradient descent. El procedimiento documentado parte del `tokenizer.json` de NC-32k, convertido al formato textual que espera la herramienta de fusión (token byte a texto, espacio a `▁`, byte suelto a `<0xXX>`); se descartaron 43 tokens NC que eran fragmentos UTF-8 incompletos y no podían convertirse a texto. Después se aplicó `bpe-tokenizer-editor` 0.2.0 con `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=202048)`, siguiendo el mismo método que el script `examples/merge_magibu_into_tokenizers.py` del proyecto.

Las reglas de merge de NC se anteponen a las del tokenizer de destino. No se descartan tokens de un solo carácter, tokens con forma `<…>` o `[…]`, tokens especiales del vocabulario, tokens presentes también en NC ni los fragmentos UTF-8 de los caracteres base de NC (los "puentes" de la herramienta). El resto se rellena por orden de ID y se eliminan los de ID más alto. El normalizador, la pre-tokenización, el decoder, la plantilla y la plantilla de chat son idénticos a los del tokenizer de destino. El autor declara compatibilidad con `transformers` 5.22.2, que carga el repositorio como `TokenizersBackend`, solo o junto al `config.json` del modelo, produciendo los mismos IDs que `tokenizer.json`.

## Capacidades

- Segmentación de texto turco e inglés con vocabulario de 202.048 entradas, sin generar `<unk>` en los textos de prueba.
- Codificación sin pérdida: `decode(encode(x)) == x` en todos los textos de prueba (turco, inglés y código).
- Mejora de la frontera morfológica en turco: F1 de 36,20 a 57,93 sobre `turkish-nlp-suite/turkish-morph-analysis` (split `cekimli`).
- Compresión del turco: 214,5 tokens por 1.000 caracteres frente a 275,4 del original (−21,7 %); fertility de 2,131 a 1,659.
- Preservación del rendimiento en inglés y código: +1,8 % y +0,7 % de tokens respectivamente.
- Conservación del 96,2 % de las segmentaciones de inglés idénticas al tokenizer original (medido sobre las piezas de pre-tokenización inglesas ponderadas por número de transiciones).
- Compatibilidad de IDs con el tokenizer de destino: los IDs especiales y los de los tokens no sustituidos no cambian.
- No incluye capacidades de generación, tool calling, agentes ni visión: es un componente de tokenización.

## Casos de uso

- Adaptación de Muse-Glimmer-30B al turco con coste reducido: tras inicializar y entrenar los embeddings de los 20.869 tokens nuevos, el modelo procesaría un 21,7 % menos de tokens en el mismo texto turco, lo que reduce el coste por petición y permite cubrir más contenido dentro de la ventana de contexto.
- Preentrenamiento o fine-tuning continuado en turco: el tokenizer sirve como base para un modelo que se entrene desde cero o se adapte, con mejor compresión y mejor alineación morfológica que el vocabulario original.
- Inicialización de embeddings con `merged-to-original-token-ids.json`: cada ID nuevo se mapea a sus tokens originales, de modo que los embeddings nuevos pueden inicializarse como la media (u otra combinación) de los embeddings de las piezas originales antes del entrenamiento.
- Análisis morfológico y procesamiento lingüístico del turco: la mejora de F1 en fronteras morfológicas (36,20 a 57,93) resulta útil en pipelines de etiquetado, lematización o análisis de sufijos, donde la segmentación afecta a las características extraídas.
- Estimación de costes y planificación de capacidad: las métricas de tokens por 1.000 caracteres permiten presupuestar almacenamiento, longitud de secuencia y throughput para corpus turcos antes de desplegar un modelo.
- Evaluación comparativa de tokenizers: sirve como referencia reproducible frente a NC-32k y Arcus para decidir qué vocabulario conviene en un proyecto multilingüe turco-inglés.
- Integración en pipelines de `transformers`: al cargarse como `TokenizersBackend` con la misma API, puede sustituir al tokenizer original en scripts existentes sin cambiar el código de preprocesado.

## Benchmarks y rendimiento

Datos de la model card (medidos por el autor, no benchmarks estándar de modelos):

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ | EN segmentado como el original ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100 % |
| Este tokenizer | 202.048 | 214,5 | 1,659 | 57,93 | 228,2 | 295,2 | 96,2 % |
| NC-32k | 32.000 | 216,4 | 1,674 | 57,75 | 336,3 | 410,0 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6 % |

Metodología declarada: turco sobre 2.128 documentos y 2,37 M de caracteres, cuatro dominios con peso igual (Resmî Gazete, Vikipedi, prensa y Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext`, `wikitext-103-raw-v1`, test (commit `b08601e0`); código sobre `openai/openai_humaneval`, test, prompt más `canonical_solution` (commit `7dce6050`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis`, `cekimli` (163.112 palabras, commit `ebfe5f56`). No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) porque el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizer; el consumo depende del modelo de destino Muse-Glimmer-30B, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible para este artefacto.
- Cabe en GPU de consumo: el tokenizer se ejecuta en CPU sin requisitos relevantes; el modelo de destino no se especifica.
- Despliegue: `transformers` (versión 5.22.2 citada por el autor), cargándolo como `TokenizersBackend`; también puede usarse `tokenizer.json` de forma directa. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | Morfología F1 | EN tok/1.000 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este tokenizer | 202.048 | 214,5 | 57,93 | 228,2 | apache-2.0 | Hugging Face (nesicn) |
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 36,20 | 224,3 | no disponible | Hugging Face (meta-models) |
| NC-32k | 32.000 | 216,4 | 57,75 | 336,3 | no disponible | Hugging Face (nesicn) |
| Arcus (Magibu) | 245.353 | 204,7 | 46,08 | 225,1 | no disponible | Hugging Face (magibu) |

Nota del autor: Arcus se construyó con otro léxico turco (Magibu, 65.536) y su vocabulario es mayor (245.353 frente a 202.048), lo que debe tenerse en cuenta al comparar.

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de Muse-Glimmer-30B: los tokens nuevos ocupan IDs cuyos embeddings corresponden a los tokens descartados; sin inicializar y entrenar esos embeddings, el modelo no funcionará correctamente con este tokenizer.
- El repositorio no contiene pesos de modelo; cualquier expectativa de inferencia directa es incorrecta.
- La inicialización de los embeddings nuevos requiere `merged-to-original-token-ids.json`, que mapea cada ID a sus tokens originales; el autor no documenta una receta de inicialización ni de entrenamiento.
- Regresión en inglés y código: +1,8 % y +0,7 % de tokens respectivamente; el 3,8 % de las segmentaciones inglesas ya no coinciden con las del tokenizer original, lo que puede degradar ligeramente el rendimiento en esas lenguas.
- Las métricas proceden del propio autor, con corpus de 2026 y commits concretos; no hay validación independiente ni resultados de benchmarks de modelos.
- El turco se mide sobre cuatro dominios concretos (Resmî Gazete, Vikipedi, prensa, Ekşi Sözlük); el comportamiento en otros registros (técnico, jurídico especializado, dialectal) no está documentado.
- Sesgos y alucinación: no aplica al tokenizer en sí, pero el vocabulario sustituido puede alterar la distribución de tokens y, con ello, el comportamiento del modelo tras el entrenamiento.
- Licencia Apache 2.0 permite uso comercial del tokenizer, pero no concede derechos sobre los pesos de Muse-Glimmer-30B, cuya licencia no se detalla en la información disponible.
- El autor descartó 43 tokens de NC por ser fragmentos UTF-8 incompletos; no se documenta el impacto de esa pérdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-32k-muse-glimmer-30b
- Tokenizer NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo de destino Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus
- Herramienta de fusión `bpe-tokenizer-editor`: https://github.com/malibayram/bpe-tokenizer-editor
- Dataset de morfología: `turkish-nlp-suite/turkish-morph-analysis` (Hugging Face)
- Dataset de inglés: `Salesforce/wikitext`, `wikitext-103-raw-v1` (Hugging Face)
- Dataset de código: `openai/openai_humaneval` (Hugging Face)
