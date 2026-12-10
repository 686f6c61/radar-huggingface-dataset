# SlayerLab/slayer-tokenizer-v9.2-64k

## Resumen

Slayer tokenizer v9.2 (64K) es un tokenizador byte-level BPE desarrollado por SlayerLab, disenado especificamente para texto en polaco, ingles, codigo, matematicas y dialogos de tool-calling. Con un vocabulario de 65.536 entradas (65.280 tokens BPE y 256 tokens especiales reservados), no es un modelo de lenguaje sino el componente de tokenizacion que acompana a un futuro modelo de la familia Slayer. Su relevancia radica en que aborda una carencia habitual en los tokenizadores multilingues genericos: la ineficiencia sobre polaco, un idioma con alta morfologia y diacriticos que los vocabularios centrados en ingles fragmentan en exceso.

La version 9.2 sustituye a v9.1 e introduce un normalizador Unicode NFC en el propio `tokenizer.json`, lo que reduce el coste de tokens para texto polaco almacenado en forma NFD. Ademas, corrige la duplicacion de documentos polacos en NFC (en v9.1 se anadian en NFD), mejora el tratamiento de espacios antes de numeros largos y agrupa la indentacion con tabuladores. Los IDs de token no son compatibles entre v9.1 y v9.2.

El tokenizador esta publicado bajo licencia Apache 2.0, es compatible con la libreria `transformers` y esta pensado para integrarse en pipelines de entrenamiento e inferencia que requieran un vocabulario eficiente para polaco e ingles junto con codigo, matematicas y formato de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con normalizador Unicode NFC y pre-tokenizador por reglas |
| Parametros totales | no disponible (es un tokenizador, no un modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | pl, en (corpus sin otras lenguas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (transformers); compatible con GGUF en llama.cpp con salvedades |
| Tamano de vocabulario | 65.536 entradas (65.280 BPE + 256 especiales) |
| Tokens especiales | IDs 65280-65298 (19 tokens de control) y 65299-65535 (237 reservados) |
| SHA-256 de tokenizer.json | d5dd92cf592ed26e9cc16a6a707077d010bde59e5164460c7a6adca909f7699e |
| Normalizacion | Unicode NFC (lossless para texto NFC) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con un vocabulario construido en dos etapas. La primera etapa aprende tokens a nivel de palabra; la segunda anade 16.384 tokens multi-palabra dentro de una misma linea, que nunca cruzan un salto de linea, una secuencia de dos o mas espacios ni un numero de cuatro o mas digitos. La etapa 2 descarta cualquier token que el codificador no pudiera producir, de modo que las 65.280 entradas BPE son alcanzables (verificado con 0 tokens inalcanzables).

El corpus de entrenamiento suma 2,3 GB muestreados con la siguiente composicion: polaco 30 % (FineWeb-2 `pol_Latn`), ingles 24 % (FineWeb-Edu), codigo 23 %, dialogos de tool-calling y agentes 15 %, matematicas 8 % (incluido FineMath), mas una duplicacion del 20 % de los documentos polacos fuera de ese presupuesto. No se incluyeron otras lenguas naturales. Las reglas del pre-tokenizador cubren saltos de linea con espacios y tabuladores previos, indentacion como pieza separada (con el ultimo espacio unido a la palabra siguiente), separacion de numeros de cuatro o mas digitos en grupos de tres desde la derecha, y tokens unicos para todos los numeros ASCII de 0 a 999. La reproducibilidad se garantiza mediante `code/build_v92.sh` y `code/train_d2n.patch` sobre los ficheros de corpus fijados por SHA-256.

## Capacidades

- Tokenizacion byte-level BPE lossless para texto en NFC: `decode(encode(text)) == text` cuando el texto esta en forma NFC.
- Normalizacion Unicode NFC integrada en `tokenizer.json`, de modo que la entrada NFD consume el mismo numero de tokens que la NFC.
- Vocabulario optimizado para polaco con diacriticos (por ejemplo, la frase de prueba "Zażółć gęślą jaźń").
- Cobertura de codigo, matematicas y texto de tool-calling y agentes.
- 16.384 tokens multi-palabra para mejorar la compresion dentro de linea.
- Tokens especiales para chat (`<|im_start|>`, `<|im_end|>`), FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`), razonamiento (etiquetas think), tool calling (`<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`), contenido no confiable (`<|untrusted_start|>`, `<|untrusted_end|>`) y contexto de repositorio (`<|repo_name|>`, `<|file_sep|>`).
- Soporte de `split_special_tokens=True` para tratar literales como `<|im_start|>` en texto de usuario como texto plano y no como token de control.
- No anade BOS ni EOS automaticamente.
- Capacidades multilingues limitadas a polaco e ingles; no se entrenaron otras lenguas naturales.

## Casos de uso

- Entrenamiento de modelos de lenguaje para polaco: el vocabulario dedica el 30 % del corpus a polaco y normaliza NFC, lo que reduce el numero de tokens por documento y abarata el entrenamiento y la inferencia en ese idioma.
- Pipelines bilingues polaco-ingles: al cubrir ambas lenguas con un unico vocabulario, se evita mantener dos tokenizadores y se simplifica el enrutado de datos en sistemas de traduccion o atencion al cliente.
- Generacion de codigo asistida: los tokens FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`) permiten entrenar modelos de autocompletado en el editor con relleno en medio de linea.
- Agentes y tool calling: los tokens `<|tool_call_start|>`/`<|tool_call_end|>` y `<|tool_result_start|>`/`<|tool_result_end|>` estructuran las llamadas a funciones y sus resultados en dialogos multi-turno.
- Procesamiento de texto legal polaco: el conjunto de test sellado incluye texto legal polaco, y el tokenizador esta disenado para manejar numeracion larga y referencias normativas con la regla de agrupacion de digitos en grupos de tres.
- Razonamiento con modo thinking: las etiquetas think (`<|think_start|>`, `<|think_end|>`) permiten delimitar cadenas de razonamiento en modelos que las usen.
- Preprocesamiento de contenido no confiable: los tokens `<|untrusted_start|>`/`<|untrusted_end|>` permiten marcar entradas de usuario y separarlas del contexto de confianza en aplicaciones de agentes.

## Benchmarks y rendimiento

La model card reporta compresion medida en bytes UTF-8 por token sobre un conjunto de test sellado de 7 dominios (Wikipedia polaca, texto legal polaco, Wikipedia inglesa, noticias en ingles, codigo, matematicas y texto de agentes):

| Tokenizador 64K | Bytes por token |
|---|---:|
| Este tokenizador (v9.2) | 4,494 |
| Build v9.2 con duplicados NFD | 4,477 |
| pOnczek v2 (64K) | 4,448 |
| v9.1 | 4,438 |

Frente a v9.1, v9.2 empaqueta un 1,2 % mas de bytes por token. El texto de la model card se interrumpe en ese punto, por lo que no se dispone del resto de cifras de compresion ni de resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros), que no aplican a un tokenizador.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU con la libreria `transformers` o con implementaciones nativas como `tokenizers`.
- Memoria estimada: el fichero `tokenizer.json` ocupa del orden de unos pocos MB; el vocabulario de 65.536 entradas es ligero en RAM.
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU o incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), libreria `tokenizers` de Hugging Face, y llama.cpp/GGUF con la salvedad de que llama.cpp no aplica el normalizador NFC para vocabularios byte-level BPE.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Normalizacion | Licencia | Bytes/token (test sellado) |
|---|---:|---|---|---|---:|
| Slayer tokenizer v9.2 | 65.536 | pl, en | NFC | Apache 2.0 | 4,494 |
| Slayer tokenizer v9.1 | 65.536 | pl, en | ninguna | Apache 2.0 | 4,438 |
| pOnczek v2 | 65.536 | pl (principalmente) | no disponible | no disponible | 4,448 |

La comparativa se limita a los tokenizadores mencionados en la model card. No se dispone de datos de otros tokenizadores multilingues de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo convierte texto en IDs y viceversa.
- Solo cubre polaco e ingles como lenguas naturales; el rendimiento en otros idiomas no esta garantizado y probablemente sea pobre en compresion.
- La decodificacion devuelve siempre NFC: el texto que estaba en NFD vuelve con los mismos caracteres en pantalla pero distintos bytes, por lo que no hay round-trip byte-exacto para NFD.
- Algunos caracteres singleton canonicos se sustituyen: el signo de ohmio U+2126 pasa a omega griega U+03A9 y el signo de angstrom U+212B pasa a `Å`. Los caracteres de compatibilidad como `ﬁ` o `½` no se modifican (NFC no es NFKC).
- llama.cpp no aplica el normalizador NFC para vocabularios byte-level BPE; con GGUF hay que normalizar la entrada manualmente. Sin ello, el polaco en NFD cuesta aproximadamente un 74 % mas de tokens y produce IDs distintos que el mismo texto en NFC.
- Los IDs de token no son compatibles entre v9.1 y v9.2; migrar un modelo entrenado con v9.1 requiere reentrenar o remapear.
- No anade BOS ni EOS automaticamente; el integrador debe gestionarlos.
- El conjunto de test sellado ya se leyo una vez antes con un candidato previo, por lo que no es completamente fresco para esta version.
- La licencia Apache 2.0 permite uso comercial, pero el tokenizador por si solo no constituye un producto utilizable sin un modelo asociado.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.2-64k
- Version anterior: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-64k
