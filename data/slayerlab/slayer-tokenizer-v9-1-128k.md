# SlayerLab/slayer-tokenizer-v9.1-128k

## Resumen

Slayer tokenizer v9.1 (128K) es un tokenizador BPE a nivel de byte desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) para polaco, ingles, codigo, matematicas y texto de tool calling. No es un modelo de lenguaje, sino el componente de tokenizacion que se distribuye via `transformers` con `AutoTokenizer` y un `tokenizer.json` de 131.072 entradas: 130.816 tokens BPE y 256 tokens especiales reservados en los IDs 65280-65535.

Su relevancia radica en la compression diferencial: frente a tokenizadores multilingues generalistas como GPT-4o (o200k), Llama 3 o Qwen3, consigue 5,02 bytes/token en polaco (frente a 3,20 de GPT-4o, 2,83 de Llama 3 y 2,94 de Qwen3) y 5,04 en ingles, a costa de un vocabulario entrenado exclusivamente con polaco e ingles. Incluye tokens especiales para chat, FIM, razonamiento, tool calling y contenido no confiable, lo que lo hace directamente usable en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE) con pre-tokenizacion por regex |
| Parametros totales | No aplica (tokenizador, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al tokenizador |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | pl, en (entrenado solo con polaco e ingles; otros idiomas son costosos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (JSON de Hugging Face; compatible con `transformers`), SHA-256 `e2637af23648144a486cf602cff3c8ea6ebc22cdfd5b2e78021afe72f03ae04b` |
| Tamano de vocabulario | 131.072 entradas (130.816 BPE + 256 especiales) |
| Libreria | transformers |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El tokenizador se entrena en dos etapas sobre 2,3 GB de texto muestreado: polaco 30% (FineWeb-2 `pol_Latn`), ingles 24% (FineWeb-Edu), codigo 23%, dialogos de tool calling y agentes 15% y matematicas 8% (incluido FineMath). Un 20% de los documentos polacos se anadio una segunda vez en forma Unicode NFD sobre ese presupuesto. No se incluyeron otras lenguas naturales.

La etapa 1 aprende tokens BPE a nivel de palabra. La etapa 2 anade 32.768 tokens multi-palabra dentro de una linea (por ejemplo ` tego samego`, ` = document.createElement` o `", "message": "`), que nunca cruzan un salto de linea, una secuencia de dos o mas espacios ni numeros de cuatro o mas digitos. La etapa 2 descarta cualquier token que el encoder no pueda producir, de modo que todas las entradas son alcanzables. Las reglas de pre-tokenizacion incluyen: el salto de linea absorbe espacios y tabulaciones previos y los saltos consecutivos forman una pieza; la indentacion tras un salto de linea es una pieza separada salvo que su ultimo espacio se une a la palabra siguiente (estilo GPT); la puntuacion nunca se une a un salto de linea; los numeros de cuatro o mas digitos se parten en grupos de tres desde la derecha (`1`, `234`, `567`); todos los numeros ASCII de 0 a 999 son tokens unicos; y no hay normalizacion Unicode.

Los IDs 0-48895 y los tokens especiales en 65280-65535 coinciden con la version de 64K, pero los IDs 48896-65279 difieren, por lo que el vocabulario de 64K no es prefijo de este y los IDs no son intercambiables. El tokenizador es sin perdida: `decode(encode(text)) == text` para cualquier entrada UTF-8. No se anaden BOS ni EOS automaticamente; la tabla de embeddings debe dimensionarse con `len(tok)` (131.072).

## Capacidades

- Tokenizacion sin perdida de texto UTF-8 (polaco, ingles, codigo, matematicas, tool calling).
- Tokens especiales de chat: `<|im_start|>`, `<|im_end|>`, `<|bos|>`, `<|eot|>`, `<|pad|>`.
- Tokens de relleno de codigo (FIM): `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`.
- Tokens para modo de razonamiento (etiquetas think): `<|think_start|>`, `<|think_end|>`.
- Tokens para tool calling: `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`.
- Tokens para delimitar contenido no confiable: `<|untrusted_start|>`, `<|untrusted_end|>`.
- Tokens de repositorio y separador de ficheros: `<|repo_name|>`, `<|file_sep|>`.
- 237 tokens reservados adicionales (`<|reserved_0|>` a `<|reserved_236|>`).
- Soporte de `split_special_tokens=True` para tratar etiquetas literales en texto de usuario como texto plano y no como tokens de control.
- Compression superior a tokenizadores generalistas en polaco e ingles (ver benchmarks).

## Casos de uso

- Modelos de lenguaje para polaco: usar este tokenizador como base de un LLM entrenado en polaco reduce el numero de tokens por documento un 57% respecto a GPT-4o (5,02 vs 3,20 bytes/token), lo que se traduce en menor coste de atencion y mayor contexto efectivo.
- Pipeline de agentes con tool calling: los tokens `<|tool_call_start|>` / `<|tool_result_start|>` permiten delimitar llamadas y resultados sin colisiones con texto natural si se tokeniza el texto de usuario con `split_special_tokens=True`.
- Edicion de codigo asistida (FIM): los tokens `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` habilitan tareas de infill en editores y pipelines de CI/CD con 3,86 bytes/token en codigo (18 lenguajes).
- Generacion de matematicas y razonamiento: los tokens `<|think_start|>` / `<|think_end|>` permiten separar trazas de razonamiento de la respuesta final, con 9% mas bytes/token que la version 64K en el dominio de matematicas.
- Tokenizacion de repositorios: los tokens `<|repo_name|>` y `<|file_sep|>` facilitan empaquetar varios ficheros en una sola secuencia para modelos de codigo a nivel de repositorio.
- Higiene de prompt injection: `<|untrusted_start|>` / `<|untrusted_end|>` permiten marcar contenido externo (resultados de herramientas, texto de usuario) para que el modelo lo trate como no confiable.
- Despliegue en llama.cpp: con el parche `llamacpp/slayer-pretypes-d3-xd3.patch` y `tokenizer.ggml.pre = slayer-clean-lines-xd3`, la tokenizacion coincide token a token entre Hugging Face y `llama-tokenize` en 500 de 500 textos de prueba.

## Benchmarks y rendimiento

Compression en bytes UTF-8 por token (mas alto es mejor) segun el Multilingual Tokenizer Leaderboard (`eduagarcia/multilingual_tokenizer_benchmark`), ejecuciones propias del autor antes de enviar:

| Tokenizador | Polaco (6 dominios) | Ingles (14 dominios) | Codigo (18 lenguajes) |
|---|---:|---:|---:|
| Slayer v9.1 128K | 5,02 | 5,04 | 3,86 |
| Slayer v9.1 64K | 4,48 | 4,61 | 3,56 |
| GPT-4o (o200k) | 3,20 | 4,33 | 3,65 |
| Llama 3 (128K) | 2,83 | 4,26 | 3,67 |
| Qwen3 (152K) | 2,94 | 4,17 | 3,53 |
| Bielik v3 (32K) | 3,36 | 2,55 | 1,73 |

Ratio de tokens respecto a ingles en textos paralelos FLORES (menor es mejor):

| Idioma | Ratio a ingles |
|---|---:|
| Polaco | 1,14 |
| Aleman, frances, espanol | 2,26-2,36 |
| Checo | 2,60 |
| Ruso, ucraniano | 3,75-3,77 |
| Arabe | 4,3 |
| Chino | 2,4 |

En el conjunto de desarrollo propio del autor (6 dominios; la version 64K se selecciono sobre el, por lo que tiene ventaja local), la version 128K obtiene 8-15% mas bytes por token: polaco +15%, ingles +11%, codigo +8%, agente +9%, matematicas +9%, chat +11%.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- Coste de memoria despreciable (un `tokenizer.json` de 131.072 entradas).
- Impacto indirecto en hardware: al usar un vocabulario de 131.072 entradas, la tabla de embeddings de cualquier LLM que lo adopte ocupa el doble que la de la version 64K.
- Despliegue en `transformers` via `AutoTokenizer.from_pretrained`, y en llama.cpp con el parche indicado y `tokenizer.ggml.pre = slayer-clean-lines-xd3` (probado en el commit `4a31d3eb`).
- Latencia y throughput: no disponibles; al ser un tokenizador BPE en CPU, el coste es marginal frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Polaco (bytes/token) | Ingles | Codigo | Licencia |
|---|---:|---:|---:|---:|---|
| Slayer v9.1 128K | 131.072 | 5,02 | 5,04 | 3,86 | Apache-2.0 |
| GPT-4o (o200k) | ~200.000 | 3,20 | 4,33 | 3,65 | Propietaria |
| Llama 3 (128K) | 128.256 | 2,83 | 4,26 | 3,67 | Llama 3 Community |
| Qwen3 (152K) | ~152.000 | 2,94 | 4,17 | 3,53 | Apache-2.0 |
| Bielik v3 (32K) | 32.000 | 3,36 | 2,55 | 1,73 | Apache-2.0 |

Slayer v9.1 128K supera a todos los comparados en polaco e ingles y queda por detras de GPT-4o y Llama 3 solo en codigo (3,86 frente a 3,65 y 3,67, aunque por delante de Qwen3 y Bielik v3). Su desventaja es la cobertura multilingue: en aleman, frances o espanol el coste es 2,26-2,36 veces el de ingles, y en ruso o ucraniano 3,75-3,77 veces.

## Limitaciones y advertencias

- La compression no equivale a calidad del modelo: la version 128K no se ha probado aun dentro de un modelo, y su tabla de embeddings es el doble de grande que la de la version 64K.
- llama.cpp requiere un parche: la regex de pre-tokenizacion no esta integrada en upstream; hay que aplicar `llamacpp/slayer-pretypes-d3-xd3.patch` y configurar `tokenizer.ggml.pre = slayer-clean-lines-xd3` en el GGUF.
- Seguridad en texto no confiable: si se tokeniza texto de usuario con el parseo de tokens especiales activado, un `<|im_start|>` literal se convierte en token de control. Usar `split_special_tokens=True` en `transformers` o `--no-parse-special` en llama.cpp.
- Decodificacion JSON restringida: unos 270 tokens contienen una clave JSON seguida de `": ` (por ejemplo `", "message": "`), lo que puede exigir cuidado en decodificacion JSON con gramatica sin token healing.
- Cobertura linguistica limitada: solo polaco e ingles estan bien cubiertos; otros idiomas son caros en tokens (ver tabla FLORES).
- Incompatibilidad de IDs con la version 64K: los IDs 48896-65279 difieren, por lo que los vocabularios no son intercambiables.
- Sin normalizacion Unicode: el texto no se normaliza; el entrenamiento incluyo un 20% de documentos polacos en NFD, pero el comportamiento en otras formas Unicode no esta documentado.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; revisar el fichero `LICENSE` del repositorio.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-128k
- Version 64K: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-64k
- Parche para llama.cpp: `llamacpp/slayer-pretypes-d3-xd3.patch` (incluido en el repositorio)
- Benchmark de tokenizadores multilingues: `eduagarcia/multilingual_tokenizer_benchmark`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
