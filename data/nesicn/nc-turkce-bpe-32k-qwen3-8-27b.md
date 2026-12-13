# nesicn/nc-turkce-bpe-32k-qwen3.8-27b

## Resumen

`nc-turkce-bpe-32k-qwen3.8-27b` es un tokenizer para el modelo Qwen3.8-27B, publicado por el usuario `nesicn`, que sustituye parte del vocabulario original por un léxico turco de 21.991 tokens procedente de NC-32k, un BPE a nivel de byte entrenado desde cero sobre turco. No es un modelo de lenguaje: es un artefacto de tokenización que debe emparejarse con los pesos de Qwen3.8-27B tras inicializar y entrenar las nuevas filas de embedding.

El objetivo es reducir el coste de tokenización del turco, un idioma aglutinante y morfológicamente rico que el tokenizer original de Qwen fragmenta de forma agresiva. Según la model card, sobre el mismo texto se pasa de 312,5 a 223,9 tokens por cada 1.000 caracteres en turco (−27,9 %), y la F1 de fronteras morfológicas sube de 32,55 a 57,92. El precio es un aumento del 6,3 % en inglés y una reducción del 1,8 % en código.

La relevancia práctica es doble: por un lado, demuestra una metodología reproducible de extensión de vocabulario con reparación de reglas de merge; por otro, advierte de un riesgo serio, ya que los tokens nuevos ocupan los ID de los tokens de mayor ID del tokenizer original y, sin reentrenamiento, el modelo produciría salidas incorrectas. El tamaño del vocabulario (248.077) y los ID de tokens especiales se mantienen idénticos al original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (byte-level BPE) con normalizador, pre-tokenizador y decoder heredados de Qwen3.8-27B |
| Parametros totales | No aplica (artefacto de tokenización, no es un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo Qwen3.8-27B al que se empareje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `merged-to-original-token-ids.json` (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es un tokenizer BPE a nivel de byte derivado del de Qwen3.8-27B. Se construyó fusionando el vocabulario de NC-32k (BPE byte-level entrenado desde cero sobre turco) dentro del vocabulario de Qwen3.8-27B mediante la herramienta `bpe-tokenizer-editor` 0.2.0, con `max_vocab_size=248077` como límite. Las reglas de merge de NC se insertan antes que las del tokenizer original, y los 21.991 tokens NC que no colisionan con tokens de un solo carácter, tokens especiales delimitados por `<…>` o `[…]`, tokens ya presentes en NC o fragmentos UTF-8 incompletos ocupan los ID de los 21.991 tokens de mayor ID de Qwen3.8-27B. El resto de IDs permanece inalterado.

Una innovación destacable es la reparación de accesibilidad de las reglas de merge. Al anteponer las reglas de NC, 63.914 tokens de Qwen3.8-27B quedaban inalcanzables desde sus propios caracteres, lo que inflaba el inglés un 28,2 % y el código un 11,8 %. El autor añadió 40.616 reglas de merge al final de la lista (de 250.437 a 291.053) para reconstruir esos tokens, con la garantía de que no aumentan el número de tokens en ningún texto y no rompen ningún token reconstruible. Para 9.241 tokens no existe camino con el vocabulario existente y no se añadieron tokens nuevos. Se descartó `ignore_merges=true` porque la clase `Qwen3_5Tokenizer` de `transformers` lo ignora, lo que produciría tokenizaciones distintas según el cargador.

## Capacidades

- Tokenización sin pérdidas: `decode(encode(x)) == x` en todos los textos de prueba y sin generar `<unk>`.
- Reducción del coste en turco: −27,9 % de tokens por cada 1.000 caracteres (312,5 → 223,9).
- Mejora de fronteras morfológicas en turco: F1 de 32,55 a 57,92.
- Segmentación más natural de sufijos turcos: `Türkiye'deki` → `Türkiye · 'd · eki`, frente a `Türkiye · 'deki` en NC-32k.
- Conservación de tokens completos para palabras turcas largas: `Cumhurbaşkanlığı` y `gerçekleştirilmiştir` quedan como un único token.
- Compatibilidad con el pipeline `transformers`: se carga como `TokenizersBackend` en solitario y como `Qwen3_5Tokenizer` junto al `config.json` del modelo, con los mismos IDs que `tokenizer.json`.
- Normalizador, pre-tokenizador, decoder, plantilla y chat template idénticos a los del tokenizer de destino.
- Mapa `merged-to-original-token-ids.json` que asocia cada ID a sus tokens originales, útil para inicializar embeddings.
- No incluye tool calling, agentes, visión ni audio: es un tokenizer, no un modelo generativo.

## Casos de uso

- Adaptación de Qwen3.8-27B al turco: inicializar las filas de embedding de los 21.991 tokens nuevos usando `merged-to-original-token-ids.json` y reentrenarlas con datos turcos, reduciendo el coste de secuencia un 27,9 % y liberando ventana de contexto efectiva.
- Fine-tuning de modelos turcos con presupuesto de cómputo ajustado: al necesitar menos tokens por el mismo texto, se procesan más documentos por paso y se reduce el coste de atención cuadrática en entrenamiento.
- Preprocesado de corpus turcos para investigación lingüística: la F1 morfológica de 57,92 permite analizar sufijos y fronteras de morfema con mayor granularidad que el tokenizer original.
- Sistemas de búsqueda y recuperación en turco: una tokenización más compacta mejora la relación señal-ruido en índices invertidos y en modelos de reranking basados en tokens.
- Evaluación de metodologías de extensión de vocabulario: el repositorio documenta el proceso completo (conversión de formato, fusión, reparación de merges, criterios de aceptación) y sirve como referencia reproducible para otros idiomas.
- Migración controlada de pipelines existentes: al conservar tamaño de vocabulario e ID de tokens especiales, se puede sustituir el tokenizer en un pipeline `transformers` sin cambiar shapes ni configuración del modelo, siempre que se reentrenen los embeddings.
- Tokenización de código y texto mixto turco-inglés: la penalización medida es del 6,3 % en inglés y una mejora del 1,8 % en código, aceptable en aplicaciones bilingües.

## Benchmarks y rendimiento

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | F1 morfología ↑ | EN tok/1.000 ↓ | Código |
|---|---|---|---|---|---|---|
| nc-turkce-bpe-32k-qwen3.8-27b | 248.077 | 223,9 | No disponible | 57,92 | +6,3 % vs original | −1,8 % vs original |
| Qwen3.8-27B (original) | 248.077 | 312,5 | No disponible | 32,55 | Referencia | Referencia |
| NC-32k | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de la tabla proceden de la model card. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje y no genera texto.

## Requisitos de hardware

- El tokenizer en sí no requiere GPU: es un conjunto de ficheros JSON de tamaño reducido (el repo indica 0,0 GB).
- El coste real de hardware corresponde al modelo Qwen3.8-27B con el que se empareje, no a este repositorio.
- Para usar el tokenizer basta con CPU y `transformers` (probado con la versión 5.22.2 según la model card); también puede cargarse con la librería `tokenizers` de forma independiente.
- El entrenamiento de los embeddings nuevos requiere GPU, pero el repositorio no especifica VRAM, GPU recomendadas ni throughput.
- Opciones de despliegue del tokenizer: `transformers` (`AutoTokenizer`), `tokenizers` y cualquier servidor que acepte un `tokenizer.json` compatible con la familia Qwen. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Vocabulario | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| nc-turkce-bpe-32k-qwen3.8-27b | Tokenizer extendido | 248.077 | tr, en | Apache 2.0 | Publicado, sin embeddings entrenados |
| nc-turkce-bpe-32k | Tokenizer BPE desde cero | No disponible | tr | No disponible | Referencia base del léxico turco |
| Tokenizer original de Qwen3.8-27B | Tokenizer del modelo base | 248.077 | Multilingüe | No disponible | Listo para usar con los pesos originales |

No se dispone de otros tokenizers comparables con métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de Qwen3.8-27B: los tokens nuevos ocupan los ID de los tokens de mayor ID del vocabulario original, cuyas embeddings están entrenadas para otros tokens. Sin inicializar y reentrenar, el modelo produce salidas incorrectas.
- El mapa `merged-to-original-token-ids.json` es necesario para inicializar los embeddings de los tokens nuevos a partir de sus piezas originales.
- El rendimiento en inglés empeora un 6,3 % en número de tokens; en código mejora solo un 1,8 %, por lo que no es una mejora universal.
- Quedan 9.241 tokens de Qwen3.8-27B sin camino de reconstrucción en el vocabulario (por ejemplo, `ackage` se queda en `ac · ka · ge`), lo que puede afectar a la tokenización de algunas palabras inglesas y de código.
- La clase declarada en `tokenizer_config.json` es `PreTrainedTokenizerFast` en lugar de `Qwen2Tokenizer`; la model card explica que es intencionado, pero implica revisar la compatibilidad con herramientas que esperen la clase original.
- No hay resultados de benchmarks de tareas ni evaluación de calidad tras el reentrenamiento de embeddings, porque ese reentrenamiento no forma parte del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial del tokenizer, pero la licencia del modelo base Qwen3.8-27B debe verificarse por separado antes de desplegar el conjunto.
- Riesgo de sesgos: un vocabulario entrenado sobre un corpus turco concreto puede infrarrepresentar variantes dialectales, jerga técnica o transliteraciones; la model card no documenta la composición del corpus de NC-32k.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-32k-qwen3.8-27b
- Tokenizer base NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo de destino Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de fusión `bpe-tokenizer-editor`: https://github.com/malibayram/bpe-tokenizer-editor
- Script de referencia `merge_magibu_into_tokenizers.py`: incluido en el repositorio de `bpe-tokenizer-editor` (ruta `examples/merge_magibu_into_tokenizers.py`)
