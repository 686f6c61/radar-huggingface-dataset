# SlayerLab/slayer-tokenizer-v9.1-64k

## Resumen

Slayer tokenizer v9.1 (64K) es un tokenizador byte-level BPE desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) para polaco, inglés, código, matemáticas y texto de tool calling. No es un modelo de lenguaje, sino el componente de tokenización que acompaña a la familia de modelos Slayer; su relevancia radica en que mejora sustancialmente la compresión en polaco y en dominios de agentes respecto a tokenizadores multilingües genéricos como o200k o Llama 3.

El vocabulario consta de 65.536 entradas: 65.280 tokens BPE y 256 tokens especiales reservados. Emplea un esquema de dos etapas: la primera aprende tokens BPE a nivel de palabra y la segunda añade 16.384 tokens multi-palabra dentro de una misma línea, siempre que no crucen saltos de línea, secuencias de dos o más espacios ni números de cuatro o más dígitos. El resultado es un tokenizador sin pérdida (lossless) para cualquier entrada UTF-8.

Se distribuye bajo licencia Apache-2.0, con pesos en formato `tokenizer.json` compatible con la librería `transformers`, y tiene un hermano de 128.000 entradas construido con la misma receta. Su interés actual es doble: por un lado, ofrece una compresión en polaco de 4,48 bytes por token, muy por encima de GPT-4o (3,20) o Llama 3 (2,83); por otro, incorpora tokens especiales nativos para razonamiento, tool calling y código FIM, lo que lo hace directamente utilizable en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE en dos etapas (palabra + multi-palabra intra-línea) |
| Parametros totales | no disponible (es un tokenizador, no un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | pl, en (entrenado solo con estos dos idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (compatible con `transformers`) |

## Arquitectura y entrenamiento

El tokenizador se entrenó sobre 2,3 GB de texto muestreado con la siguiente composición: polaco 30% (FineWeb-2 `pol_Latn`), inglés 24% (FineWeb-Edu), código 23%, diálogos de tool calling y agentes 15%, y matemáticas 8% (incluyendo FineMath). Un 20% de los documentos polacos se añadieron una segunda vez en forma Unicode NFD, además del presupuesto base. No se incluyeron otras lenguas naturales.

La construcción tiene dos etapas. La etapa 1 aprende tokens BPE a nivel de palabra. La etapa 2 añade 16.384 tokens multi-palabra dentro de una línea, como ` tego samego`, ` = document.createElement` o `", "message": "`, que nunca cruzan un salto de línea, una secuencia de dos o más espacios ni un número de cuatro o más dígitos. La etapa 2 descarta cualquier token que el codificador no pudiera producir, de modo que todas las entradas son alcanzables. Las reglas del pre-tokenizador incluyen: un salto de línea absorbe los espacios y tabulaciones previos y los saltos consecutivos forman una sola pieza; la indentación tras un salto de línea es una pieza separada salvo que su último espacio se une a la palabra siguiente (estilo GPT); la puntuación nunca se une a un salto de línea; los números de cuatro o más dígitos se parten en grupos de tres desde la derecha (`1`, `234`, `567`); todos los números ASCII de 0 a 999 son un único token; y no hay normalización Unicode. Reconstruir el tokenizador desde los mismos ficheros de corpus fijados produjo el mismo SHA-256 bit a bit en dos máquinas distintas.

## Capacidades

- Tokenización sin pérdida: `decode(encode(text)) == text` para cualquier entrada UTF-8.
- Compresión específica para polaco, inglés, código, matemáticas y texto de agentes.
- Tokens especiales para razonamiento (etiquetas think), tool calling, resultados de herramientas, código FIM (prefix, middle, suffix, pad), repositorio y separador de fichero.
- Soporte de texto no confiable mediante tokens `<|untrusted_start|>` y `<|untrusted_end|>`, y tokenización con `split_special_tokens=True` para evitar que texto literal del usuario se convierta en tokens de control.
- Números ASCII de 0 a 999 como tokens únicos, útil para matemáticas y JSON.
- Partición de números largos en grupos de tres, que facilita el razonamiento numérico y la serialización estructurada.
- Idiomas cubiertos: polaco e inglés; el resto de idiomas resulta caro en tokens (ver limitaciones).

## Casos de uso

- Modelos de lenguaje en polaco: el tokenizador reduce el número de tokens por texto polaco a 4,48 bytes/token frente a 3,20 de o200k o 2,83 de Llama 3, lo que abarata el entrenamiento y la inferencia de modelos entrenados en polaco.
- Pipelines de agentes y tool calling: los tokens multi-palabra del 15% de diálogos de agente y los tokens especiales de tool call y tool result permiten representar conversaciones con herramientas con menos tokens y sin ambigüedad.
- Generación de código con FIM: los tokens `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>` y `<|fim_pad|>` permiten usarlo en tareas de infilling en editores y asistentes de código.
- Razonamiento con modo thinking: los tokens `<|think_start|>` y `<|think_end|>` permiten delimitar cadenas de razonamiento sin colisiones con texto normal.
- Preprocesado de datos de entrenamiento: su compresión en matemáticas (+14,4% respecto al tokenizador 64K anterior) y en agentes (+18,7%) lo hace adecuado para curar corpus de entrenamiento con menos tokens.
- Serialización de JSON y datos estructurados: la partición de números y los tokens que incluyen claves JSON con `": ` facilitan la decodificación de salidas estructuradas, aunque requieren cuidado con decodificación restringida por gramática.
- Atención al cliente multilingüe en polaco e inglés: al cubrir bien ambos idiomas, es una opción para sistemas de chat que operen en esos dos mercados.

## Benchmarks y rendimiento

Compresión medida en bytes UTF-8 por token (más alto es mejor), según el benchmark `eduagarcia/multilingual_tokenizer_benchmark` con las fórmulas del leaderboard y ejecuciones propias del autor:

| Tokenizador | Polaco (6 dominios) | Inglés (14 dominios) | Código (18 lenguajes) |
|---|---:|---:|---:|
| Slayer v9.1 64K | 4,48 | 4,61 | 3,56 |
| Slayer v9.1 128K | 5,02 | 5,04 | 3,86 |
| GPT-4o (o200k) | 3,20 | 4,33 | 3,65 |
| Llama 3 (128K) | 2,83 | 4,26 | 3,67 |
| Qwen3 (152K) | 2,94 | 4,17 | 3,53 |
| Bielik v3 (32K) | 3,36 | 2,55 | 1,73 |

Ratio de tokens respecto al inglés en textos paralelos FLORES:

| Idioma | Ratio frente a inglés |
|---|---:|
| Polaco | 1,18 |
| Alemán, francés, español | 2,2–2,35 |
| Checo | 2,55 |
| Ruso, ucraniano | 4,1 |
| Árabe | 4,7 |
| Chino | 2,7 |

Mejora sobre el tokenizador 64K anterior del mismo autor, medida en sus propios datos de desarrollo (con ventaja de haber sido seleccionado sobre esos mismos datos):

| Dominio | Cambio |
|---|---:|
| Polaco | +6,0% |
| Inglés | +6,5% |
| Agente | +18,7% |
| Matemáticas | +14,4% |

El código queda al mismo nivel que el tokenizador anterior.

## Requisitos de hardware

- Al ser un tokenizador, no requiere VRAM ni GPU para funcionar; se ejecuta en CPU.
- El coste de memoria es despreciable: un vocabulario de 65.536 entradas ocupa unos pocos MB en memoria.
- La tabla de embeddings del modelo que lo use debe dimensionarse con `len(tok)` = 65.536; `tok.vocab_size` devuelve 65.280 porque no cuenta los tokens especiales.
- Despliegue en `transformers` mediante `AutoTokenizer.from_pretrained`.
- Despliegue en llama.cpp requiere aplicar el parche `llamacpp/slayer-pretypes-d3-xd3.patch`, que añade el tipo de pre-tokenizador `slayer-clean-lines-xd3`; con él, HF y `llama-tokenize` coinciden token a token en los 422 textos de prueba del autor.
- En llama.cpp, tokenizar texto no confiable con `--no-parse-special`; en `transformers`, con `split_special_tokens=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Entradas | Polaco (bytes/token) | Inglés (bytes/token) | Código (bytes/token) | Licencia |
|---|---:|---:|---:|---:|---|
| Slayer v9.1 64K | 65.536 | 4,48 | 4,61 | 3,56 | Apache-2.0 |
| Slayer v9.1 128K | 131.072 | 5,02 | 5,04 | 3,86 | Apache-2.0 |
| GPT-4o (o200k) | ~200.000 | 3,20 | 4,33 | 3,65 | propietaria |
| Llama 3 | 128.256 | 2,83 | 4,26 | 3,67 | Llama 3 Community License |
| Qwen3 | ~152.000 | 2,94 | 4,17 | 3,53 | Apache-2.0 |
| Bielik v3 | 32.000 | 3,36 | 2,55 | 1,73 | Apache-2.0 |

## Limitaciones y advertencias

- La compresión no equivale a calidad del modelo: una prueba con un modelo pequeño de 51,7M de parámetros y 3 semillas no mostró diferencias significativas en bits por byte frente al tokenizador anterior en polaco ni en inglés; hay un test controlado mayor previsto.
- llama.cpp necesita el parche indicado; sin él, el pre-tokenizador no es compatible de serie.
- Cerca de 150 tokens contienen una clave JSON seguida de `": ` (por ejemplo `", "message": "`), lo que puede complicar la decodificación JSON restringida por gramática sin token healing.
- La cobertura lingüística se limita a polaco e inglés; otros idiomas consumen entre 2,2 y 4,7 veces más tokens que el inglés en FLORES, lo que encarece su uso en esas lenguas.
- Riesgo de colisión de tokens especiales con texto del usuario si no se tokeniza con el parseo de tokens especiales desactivado.
- No añade BOS ni EOS automáticamente; el modelo que lo use debe gestionarlos explícitamente.
- Las cifras de mejora sobre el tokenizador anterior se midieron en los mismos datos de desarrollo usados para seleccionarlo, por lo que pueden estar sesgadas al alza.
- No se han publicado resultados de benchmarks de calidad de modelo asociados a este tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-64k
- Tokenizador hermano de 128K: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-128k
- Parche para llama.cpp: `llamacpp/slayer-pretypes-d3-xd3.patch` (incluido en el repositorio del modelo)
- Benchmark de tokenizadores multilingües: `eduagarcia/multilingual_tokenizer_benchmark`
- Dataset FineWeb-2 (pol_Latn): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
