# PiotrSty/HIP-ethiopic-64k

## Resumen

HIP-ethiopic-64k es un tokenizador byte-level BPE disenado especificamente para amharico (am) y tigrina (ti), los dos idiomas mas hablados escritos en alfabeto ge'ez (etiopico), con soporte adicional para ingles (en). Lo desarrolla PiotrSty bajo licencia Apache-2.0 y se publica como recurso independiente (no como modelo generativo) con un vocabulario de 64.000 tokens.

El problema que resuelve es la ineficiencia de los tokenizadores genericos en idiomas etiopicos: tokenizadores multilingues mainstream como o200k (familia GPT-4o) fragmentan el amharico y el tigrina en multitud de bytes, lo que encarece el entrenamiento e inferencia y reduce el contexto efectivo. Segun los resultados reportados en la model card, HIP-ethiopic-64k reduce la fertilidad de tokens un 82 % en amharico y un 83 % en tigrina frente a o200k, y baja el "premium" de tokens am/en de 7,55× a 1,55×.

Es relevante ahora porque combina una compresion agresiva con una codificacion realmente sin perdidas (round-trip verificado para todas las clases UTF-8), un requisito critico para pipelines de produccion multilingues. No es un modelo de lenguaje: no genera texto ni se publican especificaciones de arquitectura neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica a un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | am (amharico), ti (tigrina), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (artefactos de tokenizador; sin pesos safetensors ni GGUF) |

Datos adicionales de la model card:

| Atributo | Valor |
|---|---|
| Tamano de vocabulario | 64.000 tokens |
| Tipo | Byte-level BPE, `use_regex=False` |
| Alfabeto inicial | `ByteLevel.alphabet()` (256 bytes completos) |
| Commit de referencia | `b9788cddca7be4ab089321951fa6098bfb1f1ebf` |
| Region | us |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

No se publican datos de entrenamiento (corpus, numero de tokens, composicion del dataset, regimen de entrenamiento) en la informacion disponible. Lo que si se detalla es la configuracion del tokenizador: un BPE de nivel de byte con alfabeto inicial completo de 256 bytes, `use_regex=False` para preservar literalmente la secuencia de bytes, y un vocabulario de 64.000 tokens orientado a la escritura ge'ez.

La innovacion tecnica principal es el compromiso entre compresion y losslessness. Un byte-level BPE con el alfabeto completo de 256 bytes garantiza que cualquier cadena UTF-8 puede codificarse y decodificarse de forma exacta; la model card reporta verificacion round-trip sobre todas las clases UTF-8 (DEL U+007F, U+07FF, U+40000, U+100000, emoji, ZWJ) con 0 bytes perdidos. Al mismo tiempo, la fusion de secuencias de caracteres etiopicos en tokens multi-byte reduce la fertilidad de forma sustancial frente a tokenizadores genericos.

## Capacidades

- Tokenizacion y detokenizacion lossless de texto UTF-8 en amharico, tigrina e ingles.
- Codificacion de nivel de byte sin dependencia de pre-tokenizacion regex (`use_regex=False`), lo que evita perdida de información al partir texto arbitrario.
- Compresion mejorada del alfabeto ge'ez: fertilidad reportada de 1,69 tokens por palabra en amharico y 1,38 en tigrina sobre Wikipedia held-out.
- Round-trip exacto verificado en las clases UTF-8 extremas (U+007F, U+07FF, U+40000, U+100000), emoji y ZWJ.
- Uso como componente de tokenizacion en pipelines de LLM, sin requerir arquitectura neuronal propia.
- No soporta generacion de texto, razonamiento, tool calling, agentes, vision ni audio: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje para amharico y tigrina: usar el vocabulario de 64.000 tokens reduce el numero de tokens necesarios por documento frente a tokenizadores genericos, lo que abarata el pre-entrenamiento y amplia el contexto efectivo dentro de una misma ventana.
- Ajuste fino de modelos multilingues existentes: sustituir el tokenizador por defecto por HIP-ethiopic-64k equivale a bajar el coste por token en amharico y tigrina (reduccion del 82 % y 83 % en fertilidad reportada), util cuando el presupuesto de contexto es la restriccion dominante.
- Traduccion automatica amharico-ingles y tigrina-ingles: la proporcion de tokens entre idiomas baja de 7,55× a 1,55×, lo que equilibra las longitudes de secuencia en pares de entrenamiento y reduce el truncado de frases largas.
- Procesamiento de datos y deduplicacion de corpus etiopicos: la codificacion byte-level lossless permite normalizar, contar y filtrar documentos sin riesgo de corrupcion de caracteres, algo critico en escrituras no latinas.
- Sistemas de busqueda y recuperacion (RAG) en amharico/tigrina: un tokenizador con menor fertilidad produce representaciones mas compactas y reduce la longitud de los segmentos indexados, mejorando la relacion coste/cobertura en indices vectoriales o invertidos.
- Pipelines de moderacion y clasificacion de texto en entornos etioparlantes: el round-trip exacto evita alterar contenido sensible al tokenizar (ZWJ, emoji, caracteres de control), algo relevante para trazabilidad y auditoria de datos.

## Benchmarks y rendimiento

La model card reporta resultados de fertilidad de tokens sobre Wikipedia held-out:

| Tokenizador | Fertilidad amharico | Fertilidad tigrina | Fertilidad ingles | Premium am/en |
|---|---|---|---|---|
| HIP-ethiopic-64k | 1,69 | 1,38 | 1,09 | 1,55× |
| o200k (GPT-4o/5) | 9,54 | 8,23 | 1,27 | 7,54× |

Mejora reportada frente a o200k: -82 % en amharico y -83 % en tigrina en numero de tokens, con el premium am/en reducido de 7,54× a 1,55×. No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un tokenizador ni aparecen en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU para usar el tokenizador; el procesamiento es CPU.
- Consumo de memoria: no disponible en la informacion proporcionada; depende del tamano del vocabulario (64.000 tokens) y de la implementacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Despliegue: los artefactos de tokenizador pueden integrarse en librerias habituales de tokenizacion de Hugging Face (Tokenizer/PreTrainedTokenizerFast) dentro de cualquier framework de inferencia (vLLM, TGI, llama.cpp/Ollama como tokenizador del modelo asociado); no se documentan integraciones especificas en la ficha.
- No aplica cuantizacion ni opciones de inferencia on-device.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad amharico | Fertilidad tigrina | Premium am/en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HIP-ethiopic-64k | 64k | 1,69 | 1,38 | 1,55× | Apache-2.0 | Hugging Face (PiotrSty/HIP-ethiopic-64k) |
| o200k (GPT-4o/5) | no disponible en la informacion | 9,54 | 8,23 | 7,54× | no disponible en la informacion | no disponible en la informacion |

No se dispone de otros comparadores (p. ej. tokenizadores tipo SentencePiece o BPE genericos multilingues) en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha publica no documenta el corpus de entrenamiento ni la metodologia exacta de medicion de fertilidad; los resultados proceden unicamente de la model card.
- No es un modelo de lenguaje: no genera texto ni incorpora conocimiento; cualquier expectativa de inferencia generativa queda fuera de su ambito.
- El soporte linguistico declarado se limita a am, ti y en; no se afirma cobertura de otras lenguas etiopicas (p. ej. oromo, somali) aunque compartan familia.
- La compresion optimizada para ge'ez puede penalizar otros idiomas o dominios no evaluados; la fertilidad reportada en ingles (1,09) esta al nivel de o200k (1,27), pero no se detallan otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantias adicionales de calidad, sesgos ni riesgos derivados del vocabulario.
- El modelo no tiene descargas ni likes (0 y 0 en el momento de la consulta), lo que implica ausencia de validacion comunitaria y trazabilidad de uso.
- No hay pipeline declarado ni documentacion de versionado de vocabulario mas alla del commit indicado (`b9788cdda...`), por lo que conviene fijar la revision al integrarlo en produccion.

## Enlaces

- [Ficha en Hugging Face: PiotrSty/HIP-ethiopic-64k](https://huggingface.co/PiotrSty/HIP-ethiopic-64k)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
