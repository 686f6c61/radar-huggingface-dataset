# strangelab/Charsiu-ByT5-small-100-G2P-fp16

## Resumen

Charsiu-ByT5-small-100-G2P-fp16 es una version cuantizada a FP16 del modelo multilingue de conversion de grafemas a fonemas (G2P) Charsiu ByT5 Small, publicado por el usuario strangelab sobre el modelo original de charsiu/g2p_multilingual_byT5_small_100. Su proposito es convertir palabras escritas en transcripcion fonetica IPA para ingles (EE. UU. y Reino Unido), frances y aleman, resolviendo el problema de obtener pronunciaciones para palabras ausentes de un diccionario de voz en sistemas de sintesis de habla (TTS) o reconocimiento de voz.

El modelo se apoya en la arquitectura ByT5-small de Google (un transformer encoder-decoder basado en tokens de bytes, sin tokenizador subword) y cuenta con 299.637.760 parametros. La aportacion de esta variante es reducir el peso descargable de 1.199 MB a 599 MB redondeando los tensores a FP16, manteniendo, segun las mediciones del autor, una salida identica a la del modelo original en 314 de 314 pruebas realizadas en CPU Apple M4.

Es relevante para desarrolladores que integran G2P en pipelines de TTS o diccionarios de pronunciacion y necesitan un modelo ligero, con licencia MIT y compatible con la libreria transformers, que puede ejecutarse en CPU sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (transformer encoder-decoder sobre tokens de bytes) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos redondeados desde FP32); el ejemplo de inferencia carga los pesos en FP32 |
| Idiomas soportados | en (EE. UU. y Reino Unido), fr, de |
| Licencia | MIT (tokenizador Google ByT5 bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Modelo base | charsiu/g2p_multilingual_byT5_small_100 |
| Libreria | transformers (probado con transformers 5.25.1 y torch 2.15.0) |
| Tamano del repo | 0,6 GB |
| Descargas en el Hub | 41 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ByT5-small de Google: un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite procesar caracteres de alfabetos diversos sin un vocabulario fijo. La configuracion conserva `tie_word_embeddings` en `false`, de modo que los pesos de embedding y de salida permanecen separados. La tarea es text2text-generation: la entrada es una palabra precedida por un codigo de idioma Charsiu (por ejemplo `<eng-us>: library`) y la salida es su transcripcion IPA (`ˈɫaɪbɹɛɹi` en el ejemplo de la model card).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La unica transformacion aplicada por strangelab respecto al modelo base es el redondeo de los tensores de punto flotante de la conversion safetensors de Kjarni a FP16, manteniendo sin cambios los ficheros de configuracion y tokenizador. Segun la model card, la carga en el ejemplo de inferencia expande los pesos a FP32 en memoria, por lo que la reduccion de descarga no implica menor uso de memoria ni mejora de velocidad.

## Capacidades

- Conversion de grafemas a fonemas (G2P) en transcripcion IPA para palabras individuales.
- Soporte multilingue limitado a ingles estadounidense, ingles britanico, frances y aleman, seleccionable mediante codigos de idioma Charsiu (`eng-us`, `fra`, `ger`, entre otros).
- Generacion de texto secuencial con decodificacion greedy o por haces (`num_beams`, `do_sample=False`).
- No sintetiza audio: unicamente devuelve texto fonetico.
- No utiliza contexto de frase para desambiguar palabras homografas; procesa una palabra cada vez.
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Relleno de diccionarios de pronunciacion en sistemas TTS: cuando una palabra no existe en el lexico de un motor de sintesis, el modelo genera su transcripcion IPA en tiempo de ejecucion para ingles, frances o aleman, evitando errores de pronunciacion por reglas.
- Normalizacion fonetica en pipelines de reconocimiento de voz: se puede usar para generar variantes de pronunciacion de nombres propios o terminos tecnicos y ampliar el lexico del decodificador acustico.
- Procesamiento por lotes en CPU: al ser un modelo de 300 millones de parametros ejecutable en CPU Apple M4 con decodificacion greedy, es adecuado para precalcular pronunciaciones de listas de palabras (por ejemplo, entradas de WikiPron o diccionarios de dominio) sin GPU.
- Integracion en herramientas de aprendizaje de idiomas: generacion de transcripciones IPA para vocabulario nuevo en aplicaciones de ensenanza de ingles, frances o aleman.
- Evaluacion y comparacion de modelos G2P: sirve como referencia compacta para medir la paridad de salida frente al modelo original en tareas de investigacion sobre conversion grafema-fonema.
- Sistemas embebidos o de escritorio con almacenamiento limitado: la reduccion de 1.199 MB a 599 MB de descarga facilita el despliegue en aplicaciones locales donde el espacio en disco es una restriccion.
- Generacion de datos de entrenamiento para modelos TTS: produccion masiva de pares palabra-IPA para construir corpus foneticos de forma automatizada.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (medidos en CPU Apple M4 en FP32, con decodificacion greedy) son los siguientes:

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 599 |
| Descarga de pesos del modelo original (MB) | 1.199 |
| Salidas identicas al modelo original (de 314) | 314 |
| Salidas identicas al modelo original (denominador) | 314 |
| Bytes de pesos (original) | 1.198.571.496 |
| Bytes de pesos (compacto) | 599.295.896 |
| Salidas de referencia Kjarni reproducidas (original / compacto) | 3/3 / 3/3 |
| Sondas de diccionario (fallback) coincidentes con small | 55/55 |
| Sondas WikiPron coincidentes con small | 256/256 |

El conjunto de prueba incluye tres entradas de referencia, 55 palabras de diccionario (27 de ingles estadounidense y 28 de ingles britanico de los fixtures Misaki de Kjarni) y 256 entradas de WikiPron (64 por lista en ingles estadounidense, ingles britanico, frances y aleman, con palabras alfabeticas unicas de 4 a 14 caracteres seleccionadas por SHA-256). Estas metricas miden acuerdo con el modelo original, no precision de pronunciacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 299.637.760 parametros, lo que en FP16 supone aproximadamente 0,6 GB de pesos y en FP32 aproximadamente 1,2 GB, mas el overhead de activaciones y del runtime de transformers.
- GPU recomendadas: no se especifican; el autor valida el modelo en CPU Apple M4, por lo que cualquier GPU consumer (por ejemplo RTX 4090) o profesional (A100, H100) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, dado el tamano de 300 millones de parametros.
- Opciones de despliegue: transformers (probado con transformers 5.25.1 y torch 2.15.0); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints del Hub, aunque no se documenta un flujo especifico.
- Latencia y throughput estimados: no disponibles; la model card indica que no se reclama mejora de velocidad ni de memoria respecto al original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento G2P | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/Charsiu-ByT5-small-100-G2P-fp16 | 299.637.760 | no disponible | 314/314 salidas identicas al original | MIT | Hugging Face, 41 descargas |
| charsiu/g2p_multilingual_byT5_small_100 | no disponible | no disponible | referencia original | MIT | Hugging Face |
| charsiu/g2p_multilingual_byT5_tiny_16_layers_100 | no disponible (83 MB de descarga) | no disponible | 1/3 salidas de referencia Kjarni coincidentes | MIT | Hugging Face |
| kjarni-ai/g2p_multilingual_byT5_small_100 | no disponible | no disponible | referencia de la conversion safetensors | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia Charsiu ByT5; no se dispone de datos de otros modelos G2P en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo devuelve transcripcion fonetica de una palabra cada vez; no sintetiza audio ni emplea contexto de frase para desambiguar palabras ambiguas.
- Las metricas publicadas miden acuerdo con el modelo original, no precision real de pronunciacion; el modelo original puede pronunciar mal nombres propios y abreviaturas.
- Es necesario normalizar numeros y horas antes de pasar el texto al modelo.
- La carga en el ejemplo de inferencia expande los pesos a FP32 en memoria: la reduccion de descarga no implica menor uso de memoria ni mayor velocidad.
- Transformers 5.25.1 puede emitir una advertencia de que los pesos de embedding y de salida difieren; la configuracion original ya establece `tie_word_embeddings` en `false` y mantiene ambos separados.
- Cobertura linguistica limitada a ingles (EE. UU. y Reino Unido), frances y aleman.
- Riesgo de sesgos y alucinaciones no documentado en la informacion disponible.
- Licencia MIT para el modelo; el tokenizador de Google ByT5 se distribuye bajo Apache 2.0 (ver LICENSE-tokenizer.txt).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Charsiu-ByT5-small-100-G2P-fp16
- Model card y mediciones: https://huggingface.co/strangelab/Charsiu-ByT5-small-100-G2P-fp16/blob/363405d19a66c3807d306c76ba6600d93207a86f/README.md
- Modelo base: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
- Conversion safetensors de Kjarni: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100/tree/6914fff6cc46eac478826e9a06f2c501d62266a6
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Codigos de idioma Charsiu: https://github.com/lingjzhu/CharsiuG2P/blob/0c929390759fb94f8ecdfc05cc0bc5f2ff2dc0f4/lang_list.txt
- Tokenizador Google ByT5: https://huggingface.co/google/byt5-small
- Alternativa Tiny: https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_16_layers_100
- Referencias de paridad Kjarni: https://github.com/kjarni-ai/kjarni/blob/26672d1c384ce76cc48d96532161913dff055c4e/crates/kjarni/tests/parity/byt5-g2p.json
- Fixtures Misaki de Kjarni: https://github.com/kjarni-ai/kjarni/blob/26672d1c384ce76cc48d96532161913dff055c4e/crates/kjarni-models/src/tts/g2p/testdata/misaki.json
- WikiPron: https://github.com/CUNY-CL/wikipron/tree/d282e848a211ea31cfd730f0ced8bc8cdab9e83d/data/scrape/tsv
