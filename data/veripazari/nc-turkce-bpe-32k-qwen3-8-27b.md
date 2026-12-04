# veripazari/nc-turkce-bpe-32k-qwen3.8-27b

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un tokenizer: una extensión del vocabulario de Qwen3.8-27B que incorpora el diccionario turco NC-32k, un BPE byte-level entrenado desde cero sobre corpus turco por el autor original (nesicn) y reempaquetado aquí por VeriPazarı como archivo comunitario. El objetivo es reducir el coste de tokenización del turco, un idioma aglutinante y morfológicamente complejo que los tokenizers multilingües genéricos fragmentan en exceso.

La intervención es quirúrgica: se mantiene el tamaño de vocabulario (248.077 entradas) y los IDs de los tokens especiales, y se sustituyen los 21.991 tokens de mayor ID de Qwen3.8-27B por 21.991 tokens turcos de NC-32k. Según la model card, esto reduce un 27,9 % el número de tokens en texto turco (de 312,5 a 223,9 tokens por cada 1.000 caracteres) y eleva la F1 de frontera morfológica de 32,55 a 57,92, a cambio de un aumento del 6,3 % en inglés y una reducción del 1,8 % en código.

Es relevante ahora porque demuestra una técnica de adaptación de vocabulario de bajo coste para idiomas de recursos medios, pero con una advertencia crítica: los nuevos tokens ocupan IDs cuyos embeddings del modelo original corresponden a tokens eliminados, por lo que el tokenizer no es utilizable directamente con los pesos de Qwen3.8-27B sin inicializar y entrenar esos embeddings.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (el repositorio contiene solo artefactos de tokenizer) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del modelo destino Qwen3.8-27B, no declarada) |
| Tipos de cuantizacion | no aplica (tokenizer sin pesos cuantizables) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, reglas de merge en texto; sin safetensors ni GGUF |
| Tamano de vocabulario | 248.077 tokens (21.991 turcos de NC-32k) |
| Reglas de merge | 291.053 (250.437 originales del merge + 40.616 de reparación de accesibilidad) |
| Libreria | transformers (clase PreTrainedTokenizerFast; tambien cargable como Qwen3_5Tokenizer con el config del modelo) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El tokenizer base de Qwen3.8-27B es un BPE byte-level con normalizador, pre-tokenizador, decoder y chat template propios de la familia Qwen. Sobre él se aplica `bpe-tokenizer-editor` 0.2.0 con la llamada `merge_from(nc, max_vocab_size=248077)`: las reglas de merge de NC-32k se insertan antes que las del destino, se preservan los tokens de un solo carácter, los delimitados por `<…>` o `[…]`, los especiales y los ya presentes en ambos vocabularios, y se descartan 43 tokens de NC que son fragmentos UTF-8 incompletos y no se pueden convertir a texto. El resto se coloca por orden de ID y se eliminan los 21.991 tokens de mayor ID del vocabulario original.

La innovación técnica destacable es la reparación de accesibilidad: al anteponer las reglas turcas, 63.914 tokens de Qwen3.8-27B dejaban de ser construibles desde sus propios caracteres (la mayoría piezas inglesas y de código), lo que inflaba el recuento en inglés un 28,2 % y en código un 11,8 %. Se añadieron 40.616 reglas de merge de prioridad mínima al final de la lista (por ejemplo `tur` + `n` → `turn`) que solo se activan cuando las reglas principales no producen merge, sin aumentar nunca el número de tokens de ningún texto. Para 9.241 tokens no existe camino en el vocabulario y quedan sin reparar. Se documenta que la alternativa `ignore_merges=true` habría sido más simple, pero `transformers` la ignora al cargar con la clase `Qwen3_5Tokenizer`, produciendo segmentaciones distintas según el cargador.

No se detalla la composición del corpus de entrenamiento de NC-32k ni el número de tokens utilizados, más allá de que fue entrenado desde cero sobre turco.

## Capacidades

- Tokenización lossless: `decode(encode(x)) == x` en todos los textos de prueba, sin emisión de `<unk>`.
- Reducción del 27,9 % en tokens para turco (312,5 → 223,9 tokens por 1.000 caracteres).
- Mejora de la F1 de frontera morfológica de 32,55 a 57,92, con segmentaciones más coherentes con los sufijos turcos (`Türkiye · 'd · eki` frente a `Türkiye · 'deki` en NC puro).
- Conservación de tokens completos para palabras turcas frecuentes y compuestas: `Cumhurbaşkanlığı` y `gerçekleştirilmiştir` quedan como token único.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería transformers.
- No incluye capacidades de generación, razonamiento, tool calling, agentes, visión ni audio: es exclusivamente un componente de preprocesado.
- Multilingüismo limitado a turco e inglés; el comportamiento en otros idiomas no está documentado.

## Casos de uso

- Reducción de coste de inferencia en turco: al recortar un 27,9 % los tokens de entrada y salida, un servicio de generación de texto en turco sobre un modelo de 27B disminuye proporcionalmente el cómputo de atención y el coste por petición, siempre que se reentrenen los embeddings afectados.
- Preprocesado de corpus turcos para entrenamiento: pipelines de limpieza y tokenización de datasets turcos que necesiten segmentaciones morfológicamente coherentes para análisis de sufijos, lematización o etiquetado.
- Búsqueda y recuperación léxica en turco: un tokenizer con F1 de frontera morfológica de 57,92 facilita índices invertidos y coincidencias parciales sobre raíces y sufijos, útil en motores de búsqueda documental en turco.
- Adaptación de vocabulario de bajo coste: sirve como receta reproducible (herramienta, límite de vocabulario, reparación de accesibilidad) para equipos que quieran extender el tokenizer de un modelo abierto a otro idioma sin cambiar el tamaño del vocabulario.
- Investigación en tokenización multilingüe: permite medir el compromiso entre compresión en turco y degradación en inglés (+6,3 %) y código (−1,8 %) con un vocabulario de tamaño fijo.
- Clasificación y etiquetado de texto turco: tareas de moderación, análisis de sentimiento o categorización donde la longitud de secuencia es el cuello de botella y una reducción del 27,9 % permite lotes mayores con la misma memoria.
- Integración en entornos transformers: carga directa con `AutoTokenizer.from_pretrained` para prototipos, con la salvedad de que el modelo asociado debe haberse adaptado.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de tokenización, no benchmarks de tareas:

| Metrica | Qwen3.8-27B (original) | NC-32k + Qwen3.8-27B | Variacion |
|---|---|---|---|
| Tokens en turco (por 1.000 caracteres) | 312,5 | 223,9 | −27,9 % |
| F1 de frontera morfologica | 32,55 | 57,92 | +25,37 puntos |
| Tokens en ingles | referencia | +6,3 % | empeora |
| Tokens en codigo | referencia | −1,8 % | mejora |
| Round-trip `decode(encode(x)) == x` | si | si | sin perdida |
| Emision de `<unk>` | no | no | sin cambios |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio no contiene pesos: no requiere VRAM por sí mismo y su huella en disco es de 0,0 GB.
- Para usar el tokenizer junto a Qwen3.8-27B hay que reentrenar los embeddings de los 21.991 IDs sustituidos; el entrenamiento completo del modelo de 27B exige GPUs de clase A100/H100 con memoria agregada muy superior a 80 GB en precisión completa, o estrategias de sharding y precisión reducida.
- El ajuste fino únicamente de la matriz de embeddings es viable en una GPU consumer de 24 GB (RTX 4090) si se congela el resto del modelo y se usa precisión reducida, aunque el modelo completo en BF16 no cabe en ninguna GPU consumer.
- Opciones de despliegue del tokenizer: transformers (clase `PreTrainedTokenizerFast` o `Qwen3_5Tokenizer` con el `config.json` del modelo), y cualquier servidor que consuma `tokenizer.json` (vLLM, TGI) una vez adaptado el modelo.
- Latencia y throughput: no disponibles; la reducción del 27,9 % en tokens turcos implica menos pasos de decodificación y menor coste de atención, pero no se publican mediciones.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Enfoque | Turco | Ingles / codigo | Licencia |
|---|---|---|---|---|---|
| nc-turkce-bpe-32k-qwen3.8-27b (este) | 248.077 | Extension de Qwen3.8-27B con NC-32k | −27,9 % tokens, F1 57,92 | +6,3 % / −1,8 % | Apache 2.0 |
| Qwen3.8-27B (original) | 248.077 | BPE multilingue generico | referencia, F1 32,55 | referencia | Apache 2.0 (segun model card del destino) |
| NC-32k (nesicn) | 32k aprox. | BPE byte-level entrenado desde cero en turco | F1 57,92, mejor compresion turca | peor en ingles y codigo (`ret · urn`, `st · ru · ct`) | no disponible |

La comparativa con tokenizers de otros modelos abiertos de tamano similar (por ejemplo, familias Llama o Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No usable directamente con los pesos de Qwen3.8-27B: los 21.991 tokens nuevos ocupan IDs cuyos embeddings corresponden a tokens eliminados. Sin inicializar y entrenar esos embeddings, el modelo produce salidas incorrectas. El archivo `merged-to-original-token-ids.json` mapea cada ID a sus piezas originales para la inicialización.
- 9.241 tokens de Qwen3.8-27B quedan inalcanzables desde sus propios caracteres (por ejemplo `ackage` se segmenta como `ac · ka · ge`), lo que puede inflar ligeramente el recuento en inglés y código en esos casos.
- El inglés empeora un 6,3 % en número de tokens, por lo que no es adecuado como tokenizer principal en cargas de trabajo mayoritariamente inglesas.
- El comportamiento en idiomas distintos de turco e inglés no está documentado; no hay garantía de segmentación razonable en español u otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-04): no hay evidencia de uso en producción ni validación independiente.
- Es un reempaquetado de un trabajo ajeno (nesicn); la licencia Apache 2.0 se declara en este repositorio, pero conviene verificar la del artefacto original.
- La carga con `transformers` puede dar segmentaciones distintas según la clase usada (`PreTrainedTokenizerFast` frente a `Qwen3_5Tokenizer`), por lo que hay que fijar la versión y la ruta de carga en producción.
- Riesgo de alucinación y sesgos: no aplica al tokenizer en sí, pero cualquier modelo adaptado con él hereda los sesgos y el riesgo de alucinación del modelo base, no evaluados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-32k-qwen3.8-27b
- Tokenizer original de nesicn: https://huggingface.co/nesicn/nc-turkce-bpe-32k-qwen3.8-27b
- Diccionario NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo destino Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de edicion de tokenizers: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma del compilador: https://veripazari.com.tr
