# PiotrSty/HIP-korean-64k

## Resumen

HIP-korean-64k es un tokenizador de tipo byte-level Byte-Pair Encoding (BPE) para coreano, con un vocabulario de 64 000 entradas, desarrollado por PiotrSty (Piotr Styla) y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenizacion que se acopla a un LM para procesar texto en hangul; el repositorio contiene unicamente los ficheros del tokenizador.

Resuelve un problema concreto en el ecosistema coreano: los tokenizadores multilingues generalistas fragmentan el hangul en jamo o incluso en bytes, lo que infla la longitud de secuencia y penaliza el entrenamiento y la inferencia. HIP-korean-64k desactiva la normalizacion Unicode, mantiene las silabas hangul precompuestas (penalizacion NFD del 0 %) y aplica `byte_fallback = true`, de modo que cualquier secuencia de bytes —incluidos emoji y bytes crudos— se codifica y decodifica sin perdida.

El valor de esta variante de 64k es el compromiso entre compression y eficiencia parametrica: obtiene 0,668 tokens por silaba hangul en Wikipedia coreana y 0,782 en el subconjunto coreano de C4, por delante de klue/roberta-large (0,886 / 1,106), kanana-2-30b (0,950 / 0,991) y el tokenizador o200k de GPT-4o (1,227 / 1,206), con una cabeza de embedding notablemente menor que la variante de 128k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level Byte-Pair Encoding (BPE); no es un modelo neuronal |
| Parametros totales | No disponible (no aplica: artefacto de tokenizacion) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica: depende del modelo de lenguaje al que se acople) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros del tokenizador de Hugging Face `tokenizers` (sin sufijos definidos en la informacion disponible; no aplica como modelo de pesos) |

## Arquitectura y entrenamiento

El tokenizador sigue el esquema byte-level BPE, con `normalizer = null` (sin normalizacion Unicode), de forma que el hangul permanece en forma precompuesta de silaba y no se descompone en jamo; esto elimina por completo la penalizacion por normalizacion NFD. El conjunto de simbolos especiales esta vacio: `unk_token = null`, sin BOS, EOS ni PAD. Con `byte_fallback = true`, el vocabulario cubre todos los bytes posibles, lo que garantiza round-trip sin perdida sobre cualquier entrada, incluidos emoji y secuencias binarias arbitrarias.

El autor indica que el vocabulario esta entrenado sobre texto coreano con licencia abierta, y declara dos comprobaciones de verificacion sobre el propio tokenizador: round-trip sin perdida mediante byte-fallback y preservacion de la integridad de las silabas hangul (sin descomposicion en jamo). No se detallan el numero de tokens de entrenamiento ni la composicion exacta del corpus mas alla de las fuentes usadas para evaluar, que si se identifican (muestra de Wikipedia coreana y subconjunto coreano de C4). No hay informacion sobre upstream RLHF/DPO ni sobre decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Codificacion y decodificacion sin perdida de texto en hangul, con integridad total de silaba (sin jamo decomposition).
- Soporte de bytes arbitrarios y emoji mediante `byte_fallback = true`.
- Compression con 64 000 entradas de vocabulario: 0,668 tokens/silaba en Wikipedia coreana y 0,782 tokens/silaba en C4 coreano.
- Extraordinaria eficiencia de tokens en coreano frente a tokenizadores multilingues de 131k y 200k.
- Sin tokens especiales: el integrador debe anadir manualmente BOS, EOS, PAD o tokens de instruccion si los requiere su pipeline.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio, ya que no es un modelo generativo.

## Casos de uso

- Preprocesamiento de corpus coreanos para trabajo linguistico: menores recuentos de tokens por silaba (0,668 en Wikipedia) reducen secuencias y coste de compute en tareas de anotacion y mineria de texto.
- Construccion de un dataset tokenizado de alta eficiencia: con menos entradas de vocabulario que un tokenizador de 128k, la matriz de embeddings de un LM de nuevo entrenamiento se mantiene pequena y el modelo converge con mas eficiencia de muestra para el mismo presupuesto de parametros.
- Ajuste fino de un LM coreano con ventana de contexto restringida: al reducir sustancialmente la longitud en tokens del hangul frente a tokenizadores multilingues, cabe mas texto original en la misma ventana de contexto.
- Integracion en servidores de inferencia multimodal y de chat: la ausencia de normalizacion y el byte-fallback garantizan que texto mezclado con emoji o bytes crudos no genera errores de decodificacion ni corrupcion de caracteres.
- Sistemas de busqueda y recuperacion (BM25/indice invertido) sobre documentos coreanos: los IDs de 64k permiten indices de terminos consistentes y comparables, con round-trip exacto del texto original.
- Evaluacion y comparacion de arquitecturas de tokenizacion: representa un punto de referencia documentado de las series HIP, con metricas publicadas frente a klue/roberta-large, kanana-2-30b, HIP-korean-128k y o200k.

## Benchmarks y rendimiento

Resultados de tokens por silaba hangul (menor es mejor), sobre texto coreano retenido, mismo metodo para todos los tokenizadores:

| Tokenizer | Vocab | ko-wiki | c4-ko |
|---|---:|---:|---:|
| **HIP-korean-64k** | 64 000 | 0,668 | 0,782 |
| klue/roberta-large | 32 000 | 0,886 | 1,106 |
| kanana-2-30b | 131 072 | 0,950 | 0,991 |
| HIP-korean-128k | 128 000 | 0,601 | 0,700 |
| o200k (GPT-4o) | 200 019 | 1,227 | 1,206 |

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- No aplica en los terminos habituales de un modelo de lenguaje: el tokenizador es un artefacto de texto (vocabulario de 64 000 entradas) ejecutable en CPU.
- Memoria y conmutacion: memoria despreciable (del orden de unos pocos MB en Python con `tokenizers`); no requiere GPU.
- Despliegue: libreria `tokenizers` de Hugging Face (`Tokenizer.from_pretrained("PiotrSty/HIP-korean-64k")`); integrable en la mayoria de stacks de inferencia que admitan tokenizadores compatibles con Hugging Face.
- Latencia y throughput: no disponibles; dependen del entorno y no se ha publicado ninguna medicion.
- Cabe en cualquier equipo, incluidos portatiles de consumo, contenedores y funciones serverless.

## Comparativa con modelos similares

| Tokenizer | Vocab | ko-wiki (tokens/silaba) | c4-ko (tokens/silaba) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-korean-64k | 64 000 | 0,668 | 0,782 | Apache 2.0 | Hugging Face (`PiotrSty/HIP-korean-64k`) |
| HIP-korean-128k | 128 000 | 0,601 | 0,700 | No disponible | Misma serie HIP |
| klue/roberta-large | 32 000 | 0,886 | 1,106 | No disponible | Hugging Face (`klue/roberta-large`) |
| kanana-2-30b | 131 072 | 0,950 | 0,991 | No disponible | Hugging Face |
| o200k (GPT-4o) | 200 019 | 1,227 | 1,206 | Propietario (OpenAI) | No abierto |

## Limitaciones y advertencias

- La metrica publicada limita la comparativa a compression en coreano; no hay evaluaciones directas de calidad downstream de un LM entrenado con cada tokenizador, solo el argumento del autor sobre eficiencia parametrica.
- Sin tokens especiales (`unk_token = null`, sin BOS/EOS/PAD): los pipelines de entrenamiento e inferencia deben anadir esos tokens si su arquitectura los requiere, y su omision puede provocar errores o comportamientos inesperados.
- Con `normalizer = null`, entradas en forma NFD o con variantes de composicion no se normalizan: el mismo contenido puede tokenizar de forma distinta segun su forma Unicode de origen, lo que afecta a deduplicacion e indexacion si no se normaliza aguas arriba.
- La licencia Apache 2.0 cubre el artefacto del tokenizador, pero no se documentan restricciones ni condiciones de uso sobre los datos de entrenamiento del vocabulario; el autor solo indica que son textos coreanos con licencia abierta.
- La evaluacion se basa en muestras de Wikipedia coreana y C4 coreano; no hay garantia de rendimiento en dominios especializados (legal, tecnico, jerga coloquial) ni en mezcla de idiomas.
- El alcance es un vocabulario unico de 64k; no se documenta soporte para otros idiomas ni tokens especificos de dominio.
- Advertencia de ecosistema: repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-31, sin pipeline publicado ni pruebas de terceros; conviene validar el artefacto antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-64k
- Fabryka AI (reconocimiento al equipo y al proyecto Slayer): https://fabryka.ai/
- Referencia de arquitectura de tokenizadores BPE de Hugging Face: libreria `tokenizers` (`https://github.com/huggingface/tokenizers`)
- Modelo comparativo mencionado: klue/roberta-large (`https://huggingface.co/klue/roberta-large`)
- Modelo comparativo mencionado: kanana-2-30b (no se proporciona URL directa en la informacion disponible)
- Variante de la misma serie: HIP-korean-128k (no se proporciona URL directa en la informacion disponible)
