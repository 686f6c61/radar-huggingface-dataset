# veripazari/nc-turkce-bpe-32k-gemma-4-31b-it

## Resumen

`veripazari/nc-turkce-bpe-32k-gemma-4-31b-it` es un **tokenizer**, no un modelo de lenguaje. Se trata del tokenizer de `google/gemma-4-31B-it` (vocabulario de 262.144 tokens) extendido con el vocabulario turco de NC-32k, un BPE a nivel de byte entrenado desde cero sobre turco. El resultado mantiene el tamano de vocabulario y los IDs de tokens especiales del original, pero sustituye los 21.169 tokens de mayor ID de gemma-4-31B-it por 21.169 tokens turcos de NC-32k. El repositorio es un archivo redistribuido por VeriPazarı del trabajo original de `nesicn`, con documentacion traducida al turco.

La relevancia practica es directa: el turco es un idioma aglutinante y morfologicamente rico, y el tokenizer original de Gemma fragmenta agresivamente las palabras turcas. Segun las mediciones del autor, sobre el mismo texto turco el tokenizer pasa de 296,9 a 209,0 tokens por 1.000 caracteres (-29,2 %), y la F1 de fronteras morfologicas sube de 33,31 a 57,99. El coste es minimo en ingles (+0,5 % de tokens) y negativo en codigo (-6,7 %).

Es importante entender que este repositorio **no contiene pesos de modelo** (tamano del repo: 0,0 GB) y que no puede usarse directamente con los pesos originales de gemma-4-31B-it: los tokens nuevos ocupan IDs que en el modelo original correspondian a tokens eliminados, por lo que sus embeddings no estan entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (byte-level BPE); no aplica arquitectura de red neuronal |
| Parametros totales | No disponible (el repositorio no contiene pesos; tamano del repo 0,0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo con el que se use; no es una propiedad del tokenizer) |
| Tipos de cuantizacion | No aplica (tokenizer) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefactos de tokenizer (`tokenizer.json`, `tokenizer_config.json`, `merged-to-original-token-ids.json`) |

Datos adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 262.144 |
| Tokens turcos anadidos | 21.169 (procedentes de NC-32k) |
| Tokens eliminados | 21.169 tokens de mayor ID de gemma-4-31B-it |
| Tokens especiales | IDs sin cambios respecto al original |
| Libreria | transformers (se carga como `GemmaTokenizer`) |
| Version de transformers verificada | 5.22.2 |

## Arquitectura y entrenamiento

El artefacto es un tokenizer BPE a nivel de byte. El vocabulario base es el de `google/gemma-4-31B-it` (262.144 tokens) y se le fusiona el vocabulario de NC-32k, un BPE a nivel de byte entrenado desde cero sobre turco con 32.000 tokens. La fusion se realizo con la herramienta `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=262144)`.

El procedimiento concreto fue: (1) convertir el `tokenizer.json` de NC al formato de texto que espera la herramienta (token a nivel de byte a texto, espacio a `▁`, byte unico a `<0xXX>`), descartando 43 tokens de NC que eran fragmentos UTF-8 incompletos y no se podian convertir a texto; (2) anteponer las reglas de merge de NC a las del tokenizer objetivo; (3) conservar los tokens de un solo caracter, los de formato `<...>` / `[...]`, los tokens especiales del vocabulario y los que ya existian en NC; (4) rellenar los IDs restantes en orden, descartando los de mayor ID. El normalizador, la pre-segmentacion, el decoder, la plantilla y la plantilla de chat son identicos a los del tokenizer objetivo.

No hay entrenamiento de red neuronal implicado en este repositorio: es una operacion determinista de fusion de vocabularios. Las mediciones se hicieron sobre 2.128 documentos turcos (2,37 M de caracteres, cuatro dominios con igual peso: Boletin Oficial, Wikipedia, noticias y Eksi Sozluk, todos de 2026), sobre `Salesforce/wikitext` (wikitext-103-raw-v1, test) para ingles, `openai/openai_humaneval` (test, prompt + canonical_solution) para codigo, y `turkish-nlp-suite/turkish-morph-analysis` (split `cekimli`, 163.112 palabras) para morfologia.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas: en todos los textos de prueba (turco, ingles, codigo) se cumple `decode(encode(x)) == x` con 0 tokens `<unk>`.
- Segmentacion morfologica del turco muy superior a la del tokenizer original: F1 de fronteras morfologicas de 57,99 frente a 33,31.
- Reduccion de la longitud en tokens del texto turco: 209,0 frente a 296,9 tokens por 1.000 caracteres (-29,2 %), con fertility de 1,617 frente a 2,298.
- Preservacion del rendimiento en ingles (+0,5 % de tokens) y mejora en codigo (-6,7 % de tokens).
- Compatibilidad con la API de `transformers`: se carga con `AutoTokenizer.from_pretrained` y funciona tanto aislado como junto al `config.json` del modelo, produciendo los mismos IDs que `tokenizer.json`.
- Compatibilidad con la plantilla de chat del tokenizer original.
- Mapa de correspondencia `merged-to-original-token-ids.json`: asigna cada ID a su token o tokens equivalentes en el tokenizer original, util para inicializar embeddings.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento: es un tokenizer, no un modelo generativo.

## Casos de uso

- **Ajuste fino de gemma-4-31B-it para turco**: usar este tokenizer como base para un fine-tuning en turco reduce la longitud de las secuencias en ~29 %, lo que se traduce directamente en menos tokens de contexto consumidos, menor coste de atencion y mayor densidad de informacion por ventana. Requiere inicializar y entrenar los embeddings de los 21.169 tokens nuevos antes de usar los pesos originales.
- **Inicializacion de embeddings en modelos extendidos**: el archivo `merged-to-original-token-ids.json` permite mapear cada token nuevo a sus fragmentos originales y promediar sus embeddings como punto de partida, acelerando la convergencia del fine-tuning.
- **Preprocesado de corpus turcos para entrenamiento**: al reducir tokens por caracter, disminuye el numero total de tokens a procesar en pipelines de entrenamiento o evaluacion de modelos sobre turco, con ahorro de computo y de almacenamiento de secuencias tokenizadas.
- **Evaluacion de calidad morfologica**: la metrica de F1 de fronteras morfologicas sobre `turkish-nlp-suite/turkish-morph-analysis` sirve como referencia reproducible para comparar tokenizers en turco antes de decidir cual usar en un proyecto.
- **Sistemas de recuperacion y busqueda en turco**: una tokenizacion que respeta mejor los sufijos y las fronteras morfologicas mejora la coincidencia de terminos en indices invertidos y en modelos de recuperacion dispersa sobre documentacion turca.
- **Analisis de coste y presupuesto de contexto**: para aplicaciones en produccion con turco (atencion al cliente, resumen de documentos), permite estimar con precision cuantos tokens consumira un texto antes de enviarlo al modelo y ajustar los limites de contexto.
- **Investigacion comparativa de tokenizers**: el repositorio incluye mediciones frente a NC-32k y Altus (Magibu) sobre los mismos conjuntos de prueba, lo que lo convierte en una referencia util para estudios de extension de vocabulario en idiomas de baja morfologia en recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el repositorio no contiene pesos. Las mediciones disponibles son de tokenizacion:

| Tokenizer | Vocabulario | TR tok/1.000 (menor mejor) | TR fertility (menor mejor) | F1 morfologia (mayor mejor) | EN tok/1.000 | Codigo tok/1.000 |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| Este tokenizer | 262.144 | 209,0 | 1,617 | 57,99 | 228,4 | 311,5 |
| NC-32k | 32.000 | 216,4 | 1,674 | 57,75 | 336,3 | 410,0 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Ejemplos de segmentacion (con espacio inicial, ` · ` marca frontera de token):

| Palabra | Este tokenizer | gemma-4-31B-it | NC-32k |
|---|---|---|---|
| Ankara'da | `Ankara · 'da` | `Ankara · ' · da` | `Ankara · 'da` |
| 1923'te | `19 · 23 · 'te` | `1 · 9 · 2 · 3 · ' · te` | `192 · 3 · 'te` |
| Turkiye'deki | `Türkiye · 'deki` | `Türkiye · ' · deki` | `Türkiye · 'deki` |
| evlerimizden | `ev · lerimizden` | `ev · lerimiz · den` | `ev · lerimizden` |
| ogretmenlerimize | `öğretmen · lerimize` | `öğretmen · ler · imize` | `öğretmen · lerimize` |
| Cumhurbaskanligi | `Cumhurbaşkanlığı` | `Cumhur · baş · kan · lığı` | `Cumhurbaşkanlığı` |
| gerceklestirilmistir | `gerçekleştirilmiştir` | `gerçekleştir · ilmiştir` | `gerçekleştirilmiştir` |
| return | `return` | `return` | `ret · urn` |
| struct | `struct` | `struct` | `st · ru · ct` |
| probably | `pro · bab · ly` | `probably` | `pro · bab · ly` |

## Requisitos de hardware

- El repositorio no contiene pesos de modelo: el almacenamiento necesario es practicamente nulo (tamano del repo 0,0 GB) y la tokenizacion se ejecuta en CPU.
- No requiere VRAM para funcionar por si solo; la VRAM dependera exclusivamente del modelo con el que se empareje (por ejemplo, gemma-4-31B-it).
- No hay GPU recomendada ni opciones de despliegue especificas para el tokenizer; se integra en cualquier stack que use `transformers` (vLLM, TGI, llama.cpp con conversion previa a GGUF, Ollama mediante importacion, etc.), siempre que el formato de tokenizer sea compatible con el motor elegido.
- Latencia y throughput: no se han publicado mediciones especificas del tokenizer; el coste de tokenizacion BPE es del orden de microsegundos por frase en CPU, pero no hay cifras oficiales en la informacion disponible.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | F1 morfologia | EN tok/1.000 | Codigo tok/1.000 | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Este (gemma-4-31B-it + NC-32k) | 262.144 | 209,0 | 57,99 | 228,4 | 311,5 | Apache 2.0 |
| gemma-4-31B-it original | 262.144 | 296,9 | 33,31 | 227,3 | 334,0 | Apache 2.0 |
| NC-32k | 32.000 | 216,4 | 57,75 | 336,3 | 410,0 | Apache 2.0 |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | 336,4 | Apache 2.0 |

La comparativa se limita a tokenizers, ya que no se dispone de modelos comparables en la informacion proporcionada. Frente a NC-32k, este tokenizer mejora en ingles y codigo a costa de un vocabulario mucho mayor (262.144 frente a 32.000). Frente a Altus, mejora en turco y en F1 morfologica manteniendo el mismo tamano de vocabulario.

## Limitaciones y advertencias

- **No usar directamente con los pesos originales de gemma-4-31B-it**: los 21.169 tokens nuevos ocupan IDs que en el modelo original correspondian a tokens eliminados, por lo que sus embeddings no estan entrenados. Es necesario inicializarlos (por ejemplo, promediando los embeddings de los fragmentos originales segun `merged-to-original-token-ids.json`) y entrenarlos antes de la inferencia.
- **Perdida de tokens originales**: se eliminan los 21.169 tokens de mayor ID del vocabulario de gemma-4-31B-it, lo que puede degradar la tokenizacion de contenido que dependia de esos tokens (idiomas distintos de turco e ingles, dominios muy especializados).
- **Sesgo de dominio en la evaluacion**: las mediciones en turco se hicieron sobre 2.128 documentos de cuatro dominios (Boletin Oficial, Wikipedia, noticias, Eksi Sozluk) de 2026; el comportamiento en otros registros (tecnico, juridico, coloquial) no esta documentado.
- **Riesgo de alucinacion**: no aplica directamente al tokenizer, pero si al modelo con el que se empareje; no hay datos sobre el efecto de la extension de vocabulario en la calidad generativa.
- **Idiomas**: solo se documenta turco e ingles; no hay datos sobre el impacto en otros idiomas del vocabulario original de Gemma.
- **Licencia**: Apache 2.0 segun la model card; no se detallan restricciones adicionales de uso comercial, pero conviene verificar la licencia del modelo base (gemma-4-31B-it) antes de combinarlos en produccion.
- **Tokenizacion de codigo y numeros**: aunque mejora en codigo (-6,7 %), algunos numeros se fragmentan mas que en el original (por ejemplo, `1923'te` pasa a `19 · 23 · 'te` frente a `1 · 9 · 2 · 3 · ' · te`), lo que puede afectar a tareas aritmeticas.
- **Compatibilidad de motores**: el repositorio se ha verificado con `transformers` 5.22.2; otros motores de inferencia (vLLM, TGI, llama.cpp) pueden requerir conversion manual del tokenizer.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-32k-gemma-4-31b-it
- Repositorio original de nesicn: https://huggingface.co/nesicn/nc-turkce-bpe-32k-gemma-4-31b-it
- Tokenizer NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo base gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazari: https://veripazari.com.tr
- Dataset de morfologia turca: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
