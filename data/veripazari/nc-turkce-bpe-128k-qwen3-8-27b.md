# veripazari/nc-turkce-bpe-128k-qwen3.8-27b

## Resumen

nc-turkce-bpe-128k-qwen3.8-27b es un tokenizer para modelos de la familia Qwen3.8-27B en el que se ha sustituido parte del vocabulario original por un vocabulario turco de 103.136 tokens procedentes de NC-128k, un BPE a nivel de byte entrenado desde cero sobre texto turco. Lo publica el usuario veripazari como archivo de la versión original de nesicn, con documentación traducida al turco. No es un modelo de lenguaje: es un artefacto de tokenización que debe emparejarse con pesos compatibles.

El objetivo es reducir el coste de tokenización del turco, un idioma aglutinante con morfología muy productiva que el tokenizer de Qwen3.8-27B fragmenta en exceso. Según la model card, sobre el mismo texto turco se pasa de 312,5 a 197,6 tokens por cada 1.000 caracteres (−36,4 %) y la F1 de fronteras morfológicas sube de 32,55 a 57,31. El precio es un aumento del 4,3 % en inglés y una reducción del 3,0 % en código.

La relevancia es doble: por un lado demuestra una técnica de extensión de vocabulario con reparación de reglas de merge; por otro, advierte explícitamente de que no puede usarse con los pesos originales de Qwen3.8-27B sin inicializar y entrenar los embeddings de los tokens nuevos, porque estos ocupan los ID de tokens eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (artefacto de tokenización, no modelo de lenguaje) |
| Parametros totales | no disponible (no aplica; el tokenizer no tiene pesos neuronales) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo con el que se empareje) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) e inglés (en); el vocabulario base de Qwen cubre más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, merged-to-original-token-ids.json |
| Tamano del vocabulario | 248.077 tokens (103.136 tokens NC + resto del vocabulario Qwen3.8-27B) |
| Reglas de merge | 283.420 (256.186 originales del merge + 27.234 de reparación de accesibilidad) |
| Libreria | transformers (clase PreTrainedTokenizerFast; compatible con Qwen3_5Tokenizer) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto es un tokenizer byte-level BPE construido en tres pasos. Primero se convierte el tokenizer.json de NC-128k al formato de texto que espera la herramienta de merge (token de byte a texto, espacio a `▁`, byte único a `<0xXX>`); se descartan 163 tokens NC que son fragmentos UTF-8 incompletos y no pueden convertirse. Después se aplica `bpe-tokenizer-editor` 0.2.0 con `merge_from(nc, max_vocab_size=248077)`: las reglas de merge de NC se colocan antes que las del tokenizer de Qwen, se conservan los tokens de un solo carácter, los de forma `<…>` o `[…]`, los especiales y los duplicados, y los 103.136 tokens NC restantes ocupan los ID de los 103.136 tokens Qwen de ID más alto, que se eliminan. El tamaño del vocabulario y los ID de tokens especiales no cambian.

El paso crítico es la reparación de accesibilidad. Como las reglas de NC se aplican primero, 37.816 tokens de Qwen3.8-27B dejaban de poder construirse a partir de sus propios caracteres, lo que inflaba el recuento en inglés y código (sin reparación: inglés +13,7 %, código +3,9 %). Se añadieron 27.234 reglas de merge al final de la lista (de 256.186 a 283.420) que reconstruyen esos tokens pasando por piezas intermedias ya presentes en el vocabulario; por ejemplo, `tur` + `n` → `turn`. Estas reglas tienen la prioridad más baja y solo actúan cuando las originales se detienen. Para 5.420 tokens no existe camino con tokens del vocabulario (por ejemplo, `␣struct`), y no se añadieron tokens nuevos. La alternativa de usar `ignore_merges=true` se descartó porque transformers lo ignora al cargar con la clase Qwen3_5Tokenizer.

## Capacidades

- Tokenización sin pérdidas: `decode(encode(x)) == x` en todos los textos de prueba y sin generar `<unk>`.
- Reducción del coste de tokenización en turco: −36,4 % de tokens sobre el mismo texto (312,5 → 197,6 tokens por 1.000 caracteres).
- Mejora de la segmentación morfológica: F1 de fronteras de 32,55 a 57,31.
- Mejor agrupación de sufijos turcos y palabras derivadas: `evlerimizden`, `öğretmenlerimize`, `Cumhurbaşkanlığı` y `gerçekleştirilmiştir` se codifican como un solo token, frente a la fragmentación del tokenizer de Qwen.
- Compatibilidad de plantilla: normalizador, pre-tokenización, decoder, plantilla y plantilla de chat idénticos a los del tokenizer de destino.
- Carga con transformers 5.22.2 como TokenizersBackend en solitario o como Qwen3_5Tokenizer junto al config.json del modelo, con los mismos tokens que tokenizer.json.
- Mapa `merged-to-original-token-ids.json` que traduce cada ID nuevo a sus tokens originales, útil para inicializar embeddings.
- No incluye capacidades de generación, razonamiento, visión ni tool calling: es un componente de tokenización.

## Casos de uso

- Adaptación de Qwen3.8-27B al turco: sustituir el tokenizer original por este y reinicializar los embeddings de los tokens nuevos usando `merged-to-original-token-ids.json`, seguido de un fine-tuning o de un continued pretraining sobre corpus turco. El ahorro del 36,4 % en tokens reduce directamente el coste de entrenamiento y de inferencia.
- Reducción de coste en producción para aplicaciones en turco: con menos tokens por documento, se abaratan las llamadas a API por token, se reduce la latencia y caben más documentos en la misma ventana de contexto del modelo emparejado.
- Preprocesamiento de corpus turcos para entrenamiento: usar el tokenizer para medir y filtrar por longitud en tokens, construir datasets y estimar presupuestos de cómputo con una segmentación más fiel a la morfología del idioma.
- Análisis morfológico y lingüística computacional: la F1 de fronteras de 57,31 y los ejemplos de segmentación permiten usar las fronteras de token como aproximación a fronteras de morfema en tareas de etiquetado y estudio de sufijos.
- Búsqueda y recuperación aumentada (RAG) en turco: al reducir el número de tokens por fragmento, se pueden indexar más pasajes en el mismo presupuesto de contexto y mejorar la densidad de información recuperada.
- Evaluación comparativa de tokenizers: sirve como referencia reproducible para medir el impacto de la extensión de vocabulario en inglés y código (penalización del 4,3 % y ganancia del 3,0 %) antes de adoptar el cambio en un pipeline real.
- Archivado y reproducibilidad comunitaria: el repositorio conserva la documentación traducida al turco y el mapa de IDs, lo que facilita replicar el proceso de merge y auditar cada regla añadida.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de tokenización, no benchmarks de modelos de lenguaje.

| Metrica | Este tokenizer | Qwen3.8-27B | NC-128k |
|---|---|---|---|
| Tokens por 1.000 caracteres (turco) | 197,6 | 312,5 | no disponible |
| Variación de tokens en turco | −36,4 % | referencia | no disponible |
| F1 de fronteras morfológicas | 57,31 | 32,55 | no disponible |
| Variación de tokens en inglés | +4,3 % | referencia | no disponible |
| Variación de tokens en código | −3,0 % | referencia | no disponible |
| Variación en inglés sin reparación | +13,7 % | referencia | no disponible |
| Variación en código sin reparación | +3,9 % | referencia | no disponible |
| Reversibilidad decode(encode(x)) | sin pérdidas, sin `<unk>` | no disponible | no disponible |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizer; depende enteramente del modelo con el que se empareje. El repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica al tokenizer. Para el modelo emparejado, la VRAM requerida será la de Qwen3.8-27B con los embeddings ampliados a 248.077 entradas, lo que añade una matriz de embeddings mayor que la original.
- GPU de consumo: el tokenizer se ejecuta en CPU sin requisitos relevantes; el modelo emparejado necesita la VRAM correspondiente a su tamaño.
- Opciones de despliegue: carga con transformers mediante `AutoTokenizer.from_pretrained`; el procesamiento de texto se puede ejecutar en CPU con la librería tokenizers. Para servir el modelo emparejado se usarían vLLM, TGI o llama.cpp, siempre que acepten el tokenizer modificado.
- Latencia y throughput: no disponibles. Cabe esperar una reducción proporcional del coste de tokenización en turco (del orden del 36 % en número de tokens), pero no se han publicado mediciones de latencia.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Tipo | Idiomas | Licencia | Uso con pesos Qwen3.8-27B |
|---|---|---|---|---|---|
| nc-turkce-bpe-128k-qwen3.8-27b | 248.077 | Byte-level BPE con extensión turca | tr, en | Apache 2.0 | Requiere inicializar y entrenar embeddings nuevos |
| Tokenizer original de Qwen3.8-27B | 248.077 | Byte-level BPE | multilingüe | Apache 2.0 (según el modelo) | Directo |
| NC-128k | no disponible | Byte-level BPE entrenado desde cero en turco | tr | no disponible | No compatible; requiere merge |
| Tokenizer de otros modelos turcos (p. ej. family BERTurk) | no disponible | WordPiece o BPE | tr | no disponible | No compatible con Qwen |

La comparación se limita a los tokenizers citados en la información disponible; no se han publicado datos de otros tokenizers turcos en este contexto.

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de Qwen3.8-27B: los tokens nuevos ocupan los ID de tokens eliminados, cuyos embeddings pertenecen a otros tokens. Sin inicializar y entrenar los embeddings nuevos, el modelo no funcionará correctamente con este tokenizer.
- El mapa `merged-to-original-token-ids.json` es necesario para inicializar los embeddings; sin él, la inicialización sería arbitraria.
- Penalización en inglés (+4,3 % de tokens) y en otros idiomas del vocabulario base de Qwen, que no se han medido en la información disponible.
- 5.420 tokens de Qwen3.8-27B no pueden reconstruirse con tokens del vocabulario (por ejemplo, `␣struct`), lo que puede afectar a la tokenización de código en esos casos.
- Se descartaron 163 tokens NC que eran fragmentos UTF-8 incompletos, por lo que parte del vocabulario turco original no está presente.
- La clase del tokenizer en tokenizer_config.json se cambió de Qwen2Tokenizer a PreTrainedTokenizerFast, lo que puede afectar a integraciones que dependan de la clase original.
- `ignore_merges=true` no es una alternativa viable con la clase Qwen3_5Tokenizer de transformers, que lo ignora.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-07; conviene verificar la vigencia y el mantenimiento antes de usarlo en producción.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad de generación, porque el artefacto no genera texto por sí mismo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-128k-qwen3.8-27b
- Tokenizer original de nesicn: https://huggingface.co/nesicn/nc-turkce-bpe-128k-qwen3.8-27b
- NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma del compilador: https://veripazari.com.tr
