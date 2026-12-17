# veripazari/nc-turkce-bpe-32k-qwen3.8-27b

## Resumen

`veripazari/nc-turkce-bpe-32k-qwen3.8-27b` no es un modelo de lenguaje, sino un **tokenizer** (vocabulario BPE a nivel de byte) que extiende el tokenizer de Qwen3.8-27B con el vocabulario turco de NC-32k, un BPE entrenado desde cero sobre turco. El repositorio es un archivo redistribuido por VeriPazarı del trabajo original de `nesicn`, con la documentación traducida al turco y la licencia Apache 2.0.

El objetivo es reducir la fragmentación del turco en tokens sin alterar el tamaño del vocabulario (248.077 entradas) ni los IDs de los tokens especiales: 21.991 tokens de NC sustituyen a los 21.991 tokens de Qwen3.8-27B con ID más alto. Según la model card, el resultado es una reducción del 27,9 % en número de tokens para turco, una mejora de F1 en fronteras morfológicas de 32,55 a 57,92, a costa de un aumento del 6,3 % en inglés y una reducción del 1,8 % en código.

Es relevante porque aborda un cuello de botella habitual en modelos multilingües: la ineficiencia del tokenizador en lenguas aglutinantes como el turco, donde los sufijos se parten en múltiples subtokens. La contrapartida crítica es que **los nuevos tokens no tienen embeddings entrenados**, por lo que el tokenizer no puede usarse directamente con los pesos originales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (byte-level BPE) |
| Parametros totales | No aplica (tokenizer, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json` (libreria `transformers`) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del vocabulario | 248.077 tokens (identico al de Qwen3.8-27B) |
| Tokens NC incorporados | 21.991 |
| Reglas de merge | 291.053 (250.437 originales + 40.616 de reparacion de accesibilidad) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-04 / 2026-12-06 |
| Creador original | `nesicn` |
| Clase de tokenizer | `PreTrainedTokenizerFast` en `tokenizer_config.json`; con `transformers` 5.22.2 se carga como `Qwen3_5Tokenizer` si se usa junto al `config.json` del modelo |

## Arquitectura y entrenamiento

El tokenizer combina dos vocabularios BPE: el de Qwen3.8-27B como base y el de NC-32k (BPE a nivel de byte entrenado desde cero sobre turco) como fuente de tokens nuevos. La fusion se realizo con `bpe-tokenizer-editor` 0.2.0, usando `max_vocab_size=248077` para fijar el tamano en el del tokenizer original. Las reglas de merge de NC se anteponen a las de Qwen; se descartan tokens de un solo caracter, tokens con forma `<...>` o `[...]`, tokens especiales, tokens ya presentes en el vocabulario base y 43 tokens de NC que son fragmentos UTF-8 incompletos. Los tokens restantes se asignan por orden de ID y desplazan a los de ID mas alto del vocabulario original.

Tras la fusion se detecto un problema de accesibilidad: al aplicar primero las reglas de NC, 63.914 tokens de Qwen3.8-27B ya no podian construirse desde sus propios caracteres (mayoritariamente ingles y codigo). Como Qwen3.8-27B no usa `ignore_merges`, esto inflaba el recuento de tokens (sin reparacion: ingles +28,2 %, codigo +11,8 %). La reparacion anadio 40.616 reglas de merge al final de la lista, con la prioridad mas baja, de modo que solo actuan cuando las reglas principales no producen nada. Para 9.241 tokens no existia ruta en el vocabulario y no se anadio nada. Se verifico sobre el vocabulario completo que las reglas anadidas no aumentan el recuento de tokens en ningun texto ni rompen tokens ya construibles. No se aplico `ignore_merges=true` porque `transformers` lo ignora al cargar con la clase `Qwen3_5Tokenizer`, lo que produciria tokenizaciones distintas segun el cargador.

No hay datos de entrenamiento de un modelo asociado: el tokenizer se archiva sin pesos y sin proceso de ajuste documentado. La model card no incluye informacion sobre corpus de entrenamiento de NC-32k, numero de tokens de entrenamiento ni tecnicas de RLHF/DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Tokenizacion BPE a nivel de byte sin perdida: `decode(encode(x)) == x` en todos los textos de prueba y sin generacion de `<unk>`.
- Reduccion del 27,9 % en numero de tokens para turco (de 312,5 a 223,9 tokens por 1.000 caracteres en el mismo texto).
- Mejora de F1 en fronteras morfologicas turcas de 32,55 a 57,92.
- Preservacion de tokens turcos aglutinados completos: `Cumhurbaşkanlığı`, `gerçekleştirilmiştir`, `evlerimizden`, `öğretmenlerimize` se codifican como un unico token.
- Mantenimiento del vocabulario de codigo e ingles casi intacto tras la reparacion: ingles +6,3 % de tokens, codigo -1,8 %.
- Compatibilidad con la API de `transformers` (`AutoTokenizer.from_pretrained`) y con `endpoints_compatible` segun los tags del repositorio.
- Normalizador, pre-tokenizador, decoder, plantilla y plantilla de chat identicos a los del tokenizer de Qwen3.8-27B.
- Tokens especiales con IDs sin cambios respecto al tokenizer original.
- Fichero auxiliar `merged-to-original-token-ids.json` que mapea cada ID nuevo a los IDs originales que lo componen, util para inicializar embeddings.
- No dispone de capacidades de generacion, razonamiento, vision, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento: al reducir un 27,9 % el numero de tokens, el mismo presupuesto de contexto cubre aproximadamente un 38 % mas de texto turco, lo que se traduce directamente en menos pasos de entrenamiento y menor coste de computo por documento.
- Ajuste fino de Qwen3.8-27B para turco: el tokenizer sirve como base para reentrenar o inicializar los embeddings de los 21.991 tokens nuevos usando `merged-to-original-token-ids.json`, antes de continuar el preentrenamiento o el SFT sobre datos turcos.
- Sistemas de recuperacion y busqueda (RAG) en turco: la mejora de F1 en fronteras morfologicas (de 32,55 a 57,92) permite que la coincidencia de tokens entre consulta y documento sea mas precisa en lengua aglutinante, donde los sufijos derivativos rompen la coincidencia exacta.
- Analisis morfologico y etiquetado linguistico: la segmentacion en tokens alineada con morfemas (`Ankara · 'd · a`, `Türkiye · 'd · eki`) facilita tareas de stemming ligero, lematizacion y extraccion de rasgos morfologicos sin herramientas externas.
- Clasificacion y moderacion de contenido en turco: con textos mas cortos en tokens, los modelos de clasificacion basados en este tokenizer procesan mas documentos por lote y reducen el coste de inferencia en produccion.
- Medicion de compression ratio en evaluaciones multilingues: util como referencia para comparar la eficiencia de tokenizadores en turco frente a ingles y codigo, con cifras verificables sobre el mismo texto.
- Archivado y reproducibilidad de tokenizadores: el repositorio documenta el procedimiento completo (herramienta, version, numero de reglas, reparacion aplicada), lo que permite reproducir la fusion o auditarla en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un tokenizer y no un modelo. Las metricas propias del tokenizer que si aparecen en la model card son las siguientes:

| Metrica | NC-32k + Qwen3.8-27B | Qwen3.8-27B | NC-32k |
|---|---|---|---|
| Tokens / 1.000 caracteres (turco) | 223,9 | 312,5 | no disponible |
| Variacion de tokens en turco | -27,9 % | referencia | no disponible |
| F1 en fronteras morfologicas | 57,92 | 32,55 | no disponible |
| Variacion de tokens en ingles | +6,3 % | referencia | no disponible |
| Variacion de tokens en codigo | -1,8 % | referencia | no disponible |
| Perdida en decodificacion | 0 (sin perdida) | sin perdida | sin perdida |
| Generacion de `<unk>` | no | no | no |

Ejemplos de segmentacion documentados en la model card (separador ` · ` entre tokens):

| Palabra | Este tokenizer | Qwen3.8-27B | NC-32k |
|---|---|---|---|
| Ankara'da | `Ankara · 'd · a` | `Ankara · 'd · a` | `Ankara · 'da` |
| 1923'te | `1 · 9 · 2 · 3 · 't · e` | `1 · 9 · 2 · 3 · 't · e` | `192 · 3 · 'te` |
| Türkiye'deki | `Türkiye · 'd · eki` | `Türkiye · 'd · eki` | `Türkiye · 'deki` |
| evlerimizden | `ev · lerimizden` | `ev · lerimiz · den` | `ev · lerimizden` |
| öğretmenlerimize | `öğretmen · lerimize` | `öğretmen · ler · imize` | `öğretmen · lerimize` |
| Cumhurbaşkanlığı | `Cumhurbaşkanlığı` | `Cumhurbaş · kan · lığı` | `Cumhurbaşkanlığı` |
| gerçekleştirilmiştir | `gerçekleştirilmiştir` | `gerçekleştir · il · miştir` | `gerçekleştirilmiştir` |
| return | `return` | `return` | `ret · urn` |
| struct | `st · ru · ct` | `struct` | `st · ru · ct` |
| probably | `pro · bab · ly` | `probably` | `pro · bab · ly` |

## Requisitos de hardware

- VRAM para inferencia: no aplica en sentido estricto; el tokenizer es un fichero de texto de tamano muy reducido (el repositorio figura con 0,0 GB en los metadatos de Hugging Face) y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. El coste computacional se limita a la aplicacion de reglas BPE en CPU.
- GPU de consumo: irrelevante; funciona en cualquier maquina, incluidos entornos sin acelerador.
- Opciones de despliegue: carga mediante `transformers` (`AutoTokenizer.from_pretrained`), con `PreTrainedTokenizerFast` o con `Qwen3_5Tokenizer` si se combina con el `config.json` de Qwen3.8-27B; tambien es consumible por librerias que lean `tokenizer.json` (por ejemplo, el ecosistema de `tokenizers`). Los tags del repositorio indican `endpoints_compatible`.
- Latencia y throughput: no disponibles de forma explicita. Por la naturaleza del artefacto, la latencia por documento es del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.
- Requisito adicional para uso con pesos: si se pretende usar con Qwen3.8-27B, hace falta memoria suficiente para el modelo (27B parametros) y ademas inicializar y entrenar los embeddings de los 21.991 tokens nuevos; no hay datos publicados de VRAM para ese ajuste.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Licencia | Uso con pesos originales |
|---|---|---|---|---|
| NC-32k + Qwen3.8-27B (este) | 248.077 | tr, en | Apache 2.0 | No directo: requiere inicializar y entrenar embeddings nuevos |
| Qwen3.8-27B (tokenizer original) | 248.077 | multilingue | Apache 2.0 (segun la model card de referencia) | Si, es el tokenizer nativo |
| NC-32k | no disponible | tr | no disponible | No aplica a Qwen3.8-27B sin fusion |

Respecto a Qwen3.8-27B, este tokenizer mejora el turco (-27,9 % de tokens, F1 morfologico de 32,55 a 57,92) a cambio de un ligero empeoramiento en ingles (+6,3 %) y una mejora marginal en codigo (-1,8 %). Frente a NC-32k puro, el tokenizer fusionado conserva el rendimiento en ingles y codigo (NC-32k fragmenta `return` en `ret · urn` y `struct` en `st · ru · ct`) mientras mantiene los tokens turcos aglutinados de NC. No se dispone de comparativas con otros tokenizers turcos publicados (por ejemplo, variantes de BERTurk o tokenizers de modelos turcos especificos) en la informacion proporcionada.

## Limitaciones y advertencias

- **No usar directamente con los pesos de Qwen3.8-27B.** Los 21.991 tokens nuevos ocupan los IDs de los 21.991 tokens eliminados, cuyos embeddings en el modelo original corresponden a otros tokens. Sin inicializar y entrenar los embeddings nuevos, el modelo no funciona correctamente con este tokenizer.
- **Degradacion en ingles**: +6,3 % de tokens respecto al tokenizer original, lo que reduce el contexto efectivo disponible para texto en ingles.
- **Tokens sin ruta de merge**: 9.241 tokens de Qwen3.8-27B no pueden construirse desde sus componentes en el vocabulario fusionado (por ejemplo, `ackage` queda como `ac · ka · ge`). No se anadieron tokens para resolverlo.
- **Tokens de NC descartados**: 43 tokens de NC que son fragmentos UTF-8 incompletos no se incorporaron al vocabulario fusionado.
- **Compatibilidad de cargador**: la clase declarada en `tokenizer_config.json` es `PreTrainedTokenizerFast` en lugar de `Qwen2Tokenizer`; segun la model card, con `transformers` 5.22.2 el repositorio se carga como `TokenizersBackend` y, junto al `config.json` del modelo, como `Qwen3_5Tokenizer`. La opcion `ignore_merges=true` no se usa porque `transformers` la ignora en esa clase, lo que puede provocar tokenizaciones distintas segun el cargador empleado.
- **Cobertura linguistica limitada**: solo turco e ingles; no hay evaluacion de otros idiomas.
- **Repositorio sin traccion**: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con tamano de repo de 0,0 GB; conviene verificar la integridad de los ficheros antes de integrarlo en produccion.
- **Procedencia**: es una redistribucion de `nesicn/nc-turkce-bpe-32k-qwen3.8-27b` con documentacion traducida; para auditoria y trazabilidad es preferible consultar el repositorio original.
- **Licencia**: Apache 2.0 permite uso comercial, pero la licencia del tokenizer base de Qwen3.8-27B y las condiciones de uso del modelo asociado deben verificarse por separado antes de desplegar en produccion.
- **Riesgo de alucinacion y sesgos**: no aplica al tokenizer en si, pero si al modelo que se use con el tras el ajuste de embeddings; no hay evaluaciones de sesgo publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-32k-qwen3.8-27b
- Repositorio original del tokenizer: https://huggingface.co/nesicn/nc-turkce-bpe-32k-qwen3.8-27b
- Vocabulario turco NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de edicion de tokenizers: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma compiladora: https://veripazari.com.tr
