# SlayerLab/slayer-tokenizer-v9.1-64k

## Resumen

Slayer tokenizer v9.1 (64K) es un tokenizador BPE a nivel de byte desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) para polaco, inglés, código, matemáticas y texto de tool calling. No es un modelo de lenguaje, sino el componente de tokenización que se usaría junto a un LLM; cuenta con 65.536 entradas: 65.280 tokens BPE y 256 tokens especiales reservados. Es lossless: `decode(encode(text)) == text` para cualquier entrada UTF-8.

Su relevancia radica en la compresión para polaco, un idioma históricamente mal cubierto por tokenizadores entrenados principalmente en inglés. Según las mediciones del autor con las fórmulas del leaderboard `eduagarcia/multilingual_tokenizer_benchmark`, alcanza 4,48 bytes por token en polaco, frente a 3,20 de GPT-4o (o200k), 2,83 de Llama 3 (128K) o 3,36 de Bielik v3 (32K). Incluye tokens especiales para tool calling, etiquetas think, FIM y texto no confiable, orientados a pipelines de agentes.

Existe un hermano de 131.072 entradas construido con la misma receta (SlayerLab/slayer-tokenizer-v9.1-128k). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte, en dos etapas (tokens de palabra + tokens multi-palabra dentro de línea) |
| Parametros totales | No aplica (tokenizador); 65.536 entradas en total |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) e inglés (en); cobertura pobre en otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (librería transformers); el autor menciona también GGUF con `tokenizer.ggml.pre = slayer-clean-lines-xd3` |
| Vocabulario | 65.280 tokens BPE + 256 tokens especiales (IDs 65280-65535) |
| SHA-256 de `tokenizer.json` | `1088a8609d6b16e5399ab99ae79c907c8408db9958558ef7c11200c90ade224d` |
| Librería | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El tokenizador es un BPE a nivel de byte entrenado en dos etapas. La etapa 1 aprende tokens BPE a nivel de palabra; la etapa 2 añade 16.384 tokens multi-palabra dentro de una línea (por ejemplo ` tego samego`, ` = document.createElement` o `", "message": "`). Estos tokens nunca cruzan un salto de línea, una secuencia de dos o más espacios ni un número de cuatro o más dígitos. La etapa 2 descarta cualquier token que el codificador no pudiera producir, de modo que todas las entradas son alcanzables.

El texto de entrenamiento son 2,3 GB muestreados con la siguiente composición: polaco 30% (FineWeb-2 `pol_Latn`), inglés 24% (FineWeb-Edu), código 23%, diálogos de tool calling y agentes 15%, matemáticas 8% (incluido FineMath). Un 20% de los documentos polacos muestreados se añadieron una segunda vez en forma Unicode NFD, por encima de ese presupuesto. No se incluyeron otros idiomas naturales.

Las reglas del pre-tokenizador incluyen: un salto de línea arrastra los espacios y tabuladores previos, y los saltos consecutivos forman una sola pieza; la indentación tras un salto de línea es una pieza separada, salvo que su último espacio se une a la palabra siguiente (estilo GPT); la puntuación nunca se une a un salto de línea; los números de cuatro o más dígitos se dividen en grupos de tres desde la derecha (`1`, `234`, `567`); todos los números ASCII de 0 a 999 son un único token; y no hay normalización Unicode. Reconstruir desde los mismos ficheros de corpus fijados produjo el mismo SHA-256 bit a bit en dos máquinas distintas.

Los tokens especiales ocupan los IDs 65280-65298: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|think_start|>`, `<|think_end|>`, `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`, `<|untrusted_start|>`, `<|untrusted_end|>`, `<|fim_pad|>`, `<|repo_name|>` y `<|file_sep|>`. Los IDs 65299-65535 son `<|reserved_0|>` a `<|reserved_236|>`. No se añaden BOS ni EOS automáticamente.

## Capacidades

- Tokenización lossless de texto UTF-8: `decode(encode(text)) == text` para cualquier entrada.
- Compresión optimizada para polaco, inglés, código, matemáticas y texto de tool calling.
- Tokens especiales para chat (`<|im_start|>`, `<|im_end|>`), relleno FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`), razonamiento (etiquetas think), tool calling (`<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`) y texto no confiable (`<|untrusted_start|>`, `<|untrusted_end|>`).
- Soporte de separación de tokens especiales en texto de usuario no confiable mediante `split_special_tokens=True` en transformers o `--no-parse-special` en llama.cpp.
- Partición determinista de números de cuatro o más dígitos en grupos de tres.
- Tokens únicos para todos los números ASCII de 0 a 999.
- Integración con transformers vía `AutoTokenizer`.

## Casos de uso

- Entrenamiento de LLM en polaco: usar este tokenizador como base para modelos orientados a polaco reduce el número de tokens por documento (4,48 bytes/token frente a 2,83 de Llama 3 en polaco), lo que abarata el preentrenamiento y amplía la ventana efectiva de contexto para el mismo presupuesto de tokens.
- Asistentes de código con tool calling: los tokens especiales de tool calling y los tokens multi-palabra como ` = document.createElement` o `", "message": "` reducen la longitud de las trazas de agente y de las llamadas a funciones, algo relevante en pipelines con muchas iteraciones.
- Aplicaciones de chat con separación de texto no confiable: el par `<|untrusted_start|>`/`<|untrusted_end|>` permite delimitar entradas de usuario y evitar que un literal `<|im_start|>` en el texto del usuario se interprete como token de control si se tokeniza con `split_special_tokens=True`.
- Relleno de código (FIM): los tokens `fim_prefix`, `fim_middle`, `fim_suffix` y `fim_pad` habilitan tareas de infilling de código en editores e IDE.
- Procesamiento de documentos polacos con números y tablas: la división de números de cuatro o más dígitos en grupos de tres y los tokens únicos para 0-999 facilitan el manejo consistente de importes, fechas y referencias numéricas.
- Tokenización de corpus mixtos de matemáticas y agentes: la inclusión de FineMath y de diálogos de agentes en el entrenamiento mejora la compresión en esos dominios (según el autor, +18,7% en agente y +14,4% en matemáticas frente a su tokenizador 64K anterior).
- Integración en llama.cpp: con el parche `slayer-pretypes-d3-xd3.patch` y la configuración `tokenizer.ggml.pre = slayer-clean-lines-xd3` en el GGUF, la tokenización coincide token a token con transformers en 500 de 500 textos de prueba.

## Benchmarks y rendimiento

Compresión medida en bytes UTF-8 por token (mayor es mejor) con las fórmulas del leaderboard `eduagarcia/multilingual_tokenizer_benchmark`, según ejecuciones del propio autor antes de enviar al leaderboard:

| Tokenizador | Polaco (6 dominios) | Inglés (14 dominios) | Código (18 lenguajes) |
|---|---:|---:|---:|
| Slayer v9.1 64K | 4,48 | 4,61 | 3,56 |
| Slayer v9.1 128K | 5,02 | 5,04 | 3,86 |
| GPT-4o (o200k) | 3,20 | 4,33 | 3,65 |
| Llama 3 (128K) | 2,83 | 4,26 | 3,67 |
| Qwen3 (152K) | 2,94 | 4,17 | 3,53 |
| Bielik v3 (32K) | 3,36 | 2,55 | 1,73 |

Ratio de tokens respecto a inglés en textos paralelos FLORES:

| Idioma | Ratio frente a inglés |
|---|---:|
| Polaco | 1,18 |
| Alemán, francés, español | 2,2-2,35 |
| Checo | 2,55 |
| Ruso, ucraniano | 4,1 |
| Árabe | 4,7 |
| Chino | 2,7 |

Mejora sobre el tokenizador 64K anterior del autor, medida en datos propios de desarrollo (el tokenizador se seleccionó sobre esos mismos datos, por lo que los números favorecen al nuevo):

| Dominio | Cambio |
|---|---:|
| Polaco | +6,0% |
| Inglés | +6,5% |
| Agente | +18,7% |
| Matemáticas | +14,4% |
| Código | Sin cambio apreciable |

## Requisitos de hardware

- No aplica VRAM de inferencia: es un tokenizador, no un modelo de lenguaje. El coste es CPU y memoria del proceso de tokenización.
- No requiere GPU. Funciona en CPU en cualquier máquina capaz de ejecutar Python y transformers.
- El fichero principal es `tokenizer.json`; el tamaño en disco no está indicado en la información disponible.
- Despliegue: transformers (`AutoTokenizer.from_pretrained`), llama.cpp (con el parche `slayer-pretypes-d3-xd3.patch` y `tokenizer.ggml.pre = slayer-clean-lines-xd3` en el GGUF), `llama-tokenize` para pruebas de tokenización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Tamaño de vocabulario | Polaco (bytes/token) | Inglés (bytes/token) | Código (bytes/token) | Licencia |
|---|---:|---:|---:|---:|---|
| Slayer v9.1 64K | 65.536 | 4,48 | 4,61 | 3,56 | Apache-2.0 |
| Slayer v9.1 128K | 131.072 | 5,02 | 5,04 | 3,86 | Apache-2.0 |
| GPT-4o (o200k) | 200.000 aprox. | 3,20 | 4,33 | 3,65 | Propietaria |
| Llama 3 | 128.000 | 2,83 | 4,26 | 3,67 | Licencia Llama 3 |
| Qwen3 | 152.000 aprox. | 2,94 | 4,17 | 3,53 | Apache-2.0 (según versión) |
| Bielik v3 | 32.000 | 3,36 | 2,55 | 1,73 | No disponible en la información |

La comparativa se limita a compresión; el autor advierte que la compresión no equivale a calidad de modelo (ver limitaciones).

## Limitaciones y advertencias

- La compresión no es calidad de modelo: un cribado con un modelo pequeño de 51,7 M de parámetros y 3 semillas no mostró diferencias significativas en bits por byte frente al tokenizador anterior del autor en polaco ni en inglés; hay una prueba controlada más grande planificada.
- llama.cpp requiere un parche: la regex del pre-tokenizador no está entre las integradas en llama.cpp. El parche `llamacpp/slayer-pretypes-d3-xd3.patch` (probado en el commit `4a31d3eb`) añade el tipo `slayer-clean-lines-xd3`, y el GGUF debe llevar `tokenizer.ggml.pre = slayer-clean-lines-xd3`.
- Tokenización de texto de usuario no confiable: si se deja activado el parseo de tokens especiales, un literal `<|im_start|>` en el texto del usuario se convierte en token de control. Usar `split_special_tokens=True` en transformers o `--no-parse-special` en llama.cpp.
- Decodificación JSON restringida por gramática: unos 150 tokens contienen una clave JSON seguida de `": ` (por ejemplo `", "message": "`), lo que puede requerir cuidado en decodificación JSON con gramática sin token healing.
- Cobertura de idiomas: solo polaco e inglés están bien cubiertos. En FLORES, el mismo contenido cuesta entre 2,2 y 4,7 veces más tokens que en inglés en alemán, francés, español, checo, ruso, ucraniano, árabe y chino.
- Tamaño de la tabla de embeddings: debe dimensionarse con `len(tok)` (65.536); `tok.vocab_size` devuelve 65.280 porque no cuenta los tokens especiales.
- Sin normalización Unicode: el tokenizador no normaliza, por lo que variantes NFD/NFC de un mismo texto pueden tokenizarse de forma distinta.
- Datos de descargas y likes en Hugging Face: 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente (creado el 2026-12-09).
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-64k
- Hermano de 128K: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-128k
- Leaderboard de tokenizadores multilingües: `eduagarcia/multilingual_tokenizer_benchmark`
- Parche para llama.cpp: `llamacpp/slayer-pretypes-d3-xd3.patch` (mencionado en la model card; no se proporciona URL completa)
- Autor: Fabryka AI - Arkadiusz Słota (SlayerLab)
