# SlayerLab/slayer-tokenizer-v11.1-64k-bpe

## Resumen

Slayer Tokenizer v11.1 es un tokenizador byte-level BPE de dos etapas (Two-Stage SuperBPE) desarrollado por SlayerLab, disenado especificamente para polaco, ingles, aleman, frances, espanol, codigo, matematicas y esquemas JSON de tool calling. No es un modelo de lenguaje, sino el componente de tokenizacion que se situa antes de un LLM: convierte texto en secuencias de IDs. Su relevancia radica en que combina un vocabulario de 65.536 entradas con una cota estricta de 256 bytes UTF-8 por pre-token, lo que evita las explosiones cuadraticas de latencia en lineas largas (JSON minificado, codigo en una sola linea) y preserva la morfologia del polaco.

La arquitectura del vocabulario se reparte en 256 bytes base, 47.744 merges de Stage 1 con limite de palabra y 17.280 merges de Stage 2 que permiten fusiones acotadas entre palabras y pegamento sintactico (por ejemplo, estructuras JSON y separadores de codigo). El corpus de entrenamiento es de 200 MB de texto con licencias permisivas y PII depurada, verificado sin colisiones de 13-gramas contra los 16 conjuntos publicos del leaderboard Slayer of Tokenizers.

El proyecto incluye paridad bit a bit verificada entre cuatro implementaciones (Rust `tokenizers`, Python de referencia, C# .NET 10 y C++ via un parche para `llama.cpp`), con cero discrepancias de secuencia de IDs en 83 documentos de prueba y sondas de fuzzing adversarial. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE byte-level de dos etapas (Two-Stage SuperBPE), con limite de palabra en Stage 1 |
| Parametros totales | no disponible (es un tokenizador, no un modelo neural) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | pl, en, de, fr, es (mas codigo, matematicas y JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato Hugging Face `tokenizers`); parche GGUF para `llama.cpp` |
| Tamano del vocabulario | 65.536 entradas (256 bytes base + 47.744 merges Stage 1 + 17.280 merges Stage 2 + 256 tokens especiales reservados) |
| Tokens especiales | IDs 65280-65535 (eot, bos, pad, im_start, im_end, FIM, think_start/think_end, tool-call/result, untrusted-span, repo/file, reservados) |
| Cota por pre-token | <= 256 bytes UTF-8 (objetivo interno <= 244) |
| SHA-256 de `tokenizer.json` | `049e7419dc0fe659f3ec17de77cead247bbe1e13bc54387bef792b15d14d3bc8` |
| Libreria | `transformers` / `tokenizers` |

## Arquitectura y entrenamiento

El tokenizador emplea un esquema BPE byte-level en dos etapas. La Stage 1 (47.744 merges, 73.5% del total) aplica BPE estrictamente limitado a palabras, preservando las raices morfologicas del polaco (exceso de `MorphScore` de +0.0627). La Stage 2 (17.280 merges, 26.5%) introduce fusiones acotadas entre palabras y pegamento sintactico para construcciones como `{"name": "`, `", "` o `):`, ademas de agrupacion de digitos de 1 a 3 de derecha a izquierda, fusion de indentacion con LF y CRLF en Python y Go, y seguridad para emojis astrales. Cada pieza resultante queda bajo un techo duro de 256 bytes UTF-8, lo que garantiza latencia O(N) en el peor caso.

El corpus de entrenamiento (`Tor v11.1-cost`) consta de 200.000.000 bytes con licencias SPDX permisivas y PII depurada: 32,0% polaco (64 MB, con un 20% de mezcla NFD), 38,0% ingles, aleman, frances y espanol, y 30,0% codigo, esquemas JSON/YAML de tool calling y FineMath. Se verifico la ausencia total de colisiones de 13-gramas (0/16) contra los conjuntos publicos del leaderboard. El orden de merge en decodificacion es el BPE determinista estandar sobre la tabla de dos etapas. No se menciona RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades

- Tokenizacion lossless de texto en polaco, ingles, aleman, frances y espanol, con preservacion byte a byte de la entrada (100% de detokenizacion sin perdida en 15/15 benchmarks de texto, incluido NFD).
- Manejo de codigo en Python y Go, con fusion de indentacion LF y CRLF.
- Soporte nativo de esquemas JSON de tool calling y YAML, con tokens especiales dedicados para llamadas y resultados de herramientas (IDs 65290-65293).
- Agrupacion de digitos de 1 a 3 de derecha a izquierda, util para importes y numeros largos.
- Tokens especiales para modo de razonamiento (etiquetas think), FIM (fill-in-the-middle) y spans no confiables.
- Proteccion contra inyeccion de roles: el texto no confiable puede codificarse con `split_special_tokens=True` para que cadenas como `<|im_start|>` se traten como texto literal.
- Paridad bit a bit entre cuatro motores (Rust, Python, C# .NET 10, C++ `llama.cpp`), lo que permite usarlo en pipelines heterogeneos sin divergencias de IDs.
- No soporta vision ni audio (no aplica).

## Casos de uso

- Preprocesado de corpus multilingues europeos: el tokenizador cubre polaco, aleman, frances y espanol con un unico vocabulario de 64K, lo que simplifica pipelines de entrenamiento que antes requerian tokenizadores por idioma.
- Ingesta de JSON minificado en produccion: la cota de 256 bytes por pre-token y la latencia O(N) evitan el blowup cuadratico que sufren los BPE clasicos con lineas JSON de varios KB, medido a 25,21 MB/s en C++ monohilo sobre JSON de 6 KB.
- Tokenizacion de codigo en pipelines CI/CD: la fusion de indentacion LF/CRLF y los tokens FIM permiten preparar datos para modelos de autocompletado sin romper la estructura del codigo.
- Construccion de agentes con tool calling: los tokens dedicados de tool-call/result y de spans no confiables permiten separar de forma explicita el contenido del usuario del de las herramientas, reduciendo el riesgo de inyeccion de roles.
- Entrenamiento de modelos con contexto largo en polaco: la preservacion morfologica (Stage 1 con limite de palabra) mantiene las raices polacas intactas, lo que ayuda a la calidad en tareas de morfologia y derivacion.
- Estandarizacion de tokenizacion en equipos multi-lenguaje: la paridad bit a bit entre Rust, Python, C# y C++ permite que servicios escritos en distintos lenguajes produzcan exactamente los mismos IDs, algo critico en sistemas con cache de tokens o verificacion de integridad.
- Evaluacion comparativa de tokenizadores: el perfil del leaderboard (media aritmetica de 4,1810 B/tok en 15 conjuntos de texto) sirve como referencia para comparar eficiencia de compresion frente a otros vocabularios.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Media aritmetica (15 conjuntos de texto) | 4,1810 B/tok | 100% lossless en 15/15, incluido NFD |
| Media armonica H_15 (15 conjuntos) | 4,1104 B/tok | Media armonica de longitud de secuencia fisica |
| Coste modelado (100B tokens base) | 636,59 USD | Modelo de coste solo por compresion frente a ancla 32K (793,46 USD) |
| TrueFLOP(1B, 100B) modelado | 676,37 USD | Incluye FLOPs de cabeza `V * d_model` (d = 2048) |
| TrueFLOP(7B, 1T) modelado | 42.289,77 USD | Incluye FLOPs de cabeza `V * d_model` (d = 4096) |
| Exceso de `MorphScore` en polaco | +0,0627 | Preservado por Stage 1 con limite de palabra |
| Solapamiento con leaderboard publico | 0/16 | Corpus de 200 MB con 0 colisiones de 13-gramas |
| Throughput C++ monohilo (`libllama.so`) | 25,21 MB/s | JSON minificado 6 KB + codigo en una linea 8 KB |
| Throughput C++ monohilo (sondas >= 4 KB) | 33,41 MB/s | Cuatro sondas de una sola linea |
| Throughput C++ monohilo (mezcla dev 15 dominios) | 8,06 MB/s | Mezcla de desarrollo |
| Paridad entre motores | 0 discrepancias | 83 documentos + fuzzing, 3/3 sondas de inyeccion de rol |

No se han publicado resultados de benchmarks de calidad de modelos neurales (MMLU, HumanEval, GSM8K) porque el artefacto es un tokenizador, no un LLM.

## Requisitos de hardware

- Al ser un tokenizador, no requiere VRAM ni GPU para inferencia; se ejecuta en CPU.
- El fichero `tokenizer.json` ocupa del orden de unos pocos MB (vocabulario de 65.536 entradas), por lo que cabe en cualquier entorno, incluidos contenedores ligeros y dispositivos embebidos.
- Motores disponibles: Rust (`HuggingFace tokenizers`), Python de referencia, C# (.NET 10) y C++ via `llama.cpp` con el parche `slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch`.
- Para `llama.cpp`, `convert_hf_to_gguf.py` mapea automaticamente la regex del pre-tokenizador a `tokenizer.ggml.pre = "slayer-v11.1-plus-a"`.
- Throughput de referencia en C++ monohilo: 25,21 MB/s en JSON minificado de 6 KB, 33,41 MB/s en sondas de una linea, 8,06 MB/s en mezcla de 15 dominios.
- No se dispone de datos de latencia en Python ni en C# en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Cota por pre-token | Licencia | Notas |
|---|---:|---|---|---|---|
| Slayer Tokenizer v11.1 64K BPE | 65.536 | pl, en, de, fr, es, codigo, JSON | <= 256 bytes UTF-8 | Apache 2.0 | Dos etapas, paridad en 4 motores, 0/16 solapamiento con leaderboard |
| GPT-2 / GPT-4 cl100k (referencia) | 50.257 / ~100K | Principalmente ingles | Sin cota explicita | Propietaria / MIT en variantes | Sin proteccion frente a blowup en lineas largas |
| Llama 3 tokenizer | 128.256 | Multilingue amplio | Sin cota explicita | Llama 3 license | Mayor vocabulario, pero sin garantia de latencia O(N) en JSON minificado |
| Qwen2 tokenizer | ~151K | Multilingue, fuerte en chino | Sin cota explicita | Apache 2.0 en variantes | Mayor cobertura asiatica, menor foco en morfologia eslava |

No se dispone de datos publicos comparativos de `MorphScore` o B/tok frente a estos tokenizadores en la informacion proporcionada.

## Limitaciones y advertencias

- Los costes en USD y los valores TrueFLOP son modelos analiticos derivados de la compresion bytes-por-token y del conteo `6 * (N_body + V * d_model) * D`; no se ha medido empiricamente el bits-per-byte neural por dolar de GPU para v11.1.
- El estado del leaderboard de 16 columnas es exploratorio: aunque el corpus tiene 0/16 solapamiento de 13-gramas y se congelo antes de v11.0, el refinamiento de la regex de Stage 2 (+A) se selecciono mediante ablaciones pre-registradas en un conjunto `dev_cost` disjunto de 15 MB, lo que puede introducir sesgo de seleccion.
- Al ser un tokenizador, no genera texto ni razona; cualquier evaluacion de calidad debe hacerse con el LLM que lo utilice.
- La cobertura linguistica se limita a pl, en, de, fr y es; no se declara soporte para otras lenguas, y el rendimiento en idiomas no cubiertos no esta documentado.
- El texto no confiable debe codificarse con `split_special_tokens=True` (o `encode_special_tokens = True` en `tokenizers` >= 0.20); de lo contrario, cadenas como `<|im_start|>` pueden interpretarse como tokens de control y abrir la puerta a inyeccion de roles.
- No se anaden BOS ni EOS automaticamente; el pipeline consumidor debe gestionarlos de forma explicita.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del corpus de entrenamiento en despliegues regulados.
- No hay descargas ni likes registrados en Hugging Face en el momento de la consulta, por lo que la madurez de la comunidad es baja y el soporte depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-64k-bpe
- Parche upstream de `llama.cpp` incluido en el repositorio: `llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch` (SHA-256 `fdbb35ee073bd61839a86dd90358adda486262e78e4e01f5d5486becfdb44462`)
- Leaderboard Slayer of Tokenizers: no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
