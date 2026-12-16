# PiotrSty/HIP-mongolian-64k

## Resumen

HIP-mongolian-64k es un tokenizador BPE (Byte Pair Encoding) a nivel de byte, con un vocabulario de 64.000 tokens, disenado especificamente para mongol en escritura cirilica e ingles. Lo desarrolla el usuario PiotrSty y se publica bajo licencia Apache-2.0 en Hugging Face. No es un modelo de lenguaje, sino el componente de tokenizacion que se usaria como base para entrenar o adaptar un LLM orientado a mongol.

El problema que resuelve es el conocido "premium de tokenizacion" que sufren los idiomas de bajos recursos cuando se usan tokenizadores dominados por el ingles: el texto en mongol se fragmenta en muchos mas tokens que el ingles equivalente, encareciendo el entrenamiento y la inferencia y degradando el rendimiento efectivo. Segun la model card, este tokenizador reduce la fertilidad en mongol de 2,685 tokens/palabra (o200k, el de GPT-4o/GPT-5) a 1,444, una reduccion del 46,2%, y situa la relacion mongol/ingles en 1,081 frente a 1,991.

Su relevancia actual radica en que es, segun el autor, el primer tokenizador para mongol que acerca la penalizacion de tokenizacion a la paridad con el ingles, y supera en un 11,8% al unico tokenizador mongol existente citado (Tsengel-mn/tokenizer-mongolian-32k, con fertilidad 1,638). Ademas, al ser byte-level con alfabeto completo de 256 bytes, codifica de forma sin perdidas tanto el cirilico como la escritura tradicional mongola (U+1800) sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) a nivel de byte con pre-tokenizador ByteLevel |
| Parametros totales | No aplica (no es un modelo de lenguaje); vocabulario de 64.000 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Mongol (mn, cirilico; con soporte sin perdidas para escritura mongola tradicional U+1800) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con el alfabeto completo de 256 bytes y un pre-tokenizador ByteLevel, lo que garantiza codificacion sin perdidas (round-trip verificado, con 0 fallos, en cirilico, escritura mongola, emoji, ZWJ, marcas combinantes y simbolos matematicos). El vocabulario resultante es de 64.000 tokens. No es un modelo neuronal: no hay pesos, capas ni proceso de entrenamiento por gradiente; el "entrenamiento" consiste en el aprendizaje de las fusiones BPE sobre el corpus.

El corpus de entrenamiento declarado en la model card esta formado por Wikipedia en mongol (cirilico), con 50 millones de caracteres, y Wikipedia en ingles, con 45 millones de caracteres. No se menciona el uso de tecnicas como RLHF, DPO ni datos adicionales fuera de esas dos fuentes. La innovacion tecnica destacable es el respaldo a nivel de byte, que permite codificar sin perdidas la escritura mongola tradicional vertical aunque no haya sido incluida en el corpus de entrenamiento, sin necesidad de reentrenar.

## Capacidades

- Tokenizacion sin perdidas (lossless) de texto en mongol cirilico e ingles con un vocabulario de 64.000 tokens.
- Codificacion a nivel de byte que cubre el alfabeto completo de 256 bytes: cirilico, escritura mongola tradicional (U+1800), emoji, ZWJ, marcas combinantes y simbolos matematicos.
- Reduccion de la fertilidad en mongol a 1,444 tokens/palabra (frente a 2,685 de o200k) y relacion mongol/ingles de 1,081.
- Compatibilidad con la libreria `tokenizers` de Hugging Face mediante `Tokenizer.from_file("tokenizer.json")`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de LLM para mongol: usar este tokenizador como base para preentrenar o adaptar un modelo en mongol, reduciendo aproximadamente un 46% el numero de tokens necesarios para representar el mismo texto respecto a o200k, lo que abarata el coste de entrenamiento y amplia el contexto efectivo.
- Ajuste fino de modelos multilingues existentes: sustituir el tokenizador original por HIP-mongolian-64k en un pipeline de adaptacion a mongol para mejorar la eficiencia en inferencia y la calidad en tareas generativas en ese idioma.
- Sistemas de recuperacion de informacion (RAG) en mongol: al reducir la fragmentacion, mejora la correspondencia entre consultas y documentos indexados y reduce el numero de tokens almacenados en el indice vectorial.
- Traduccion automatica mongol-ingles: la relacion de fertilidad cercana a 1 (1,081) equilibra la longitud en tokens de origen y destino, lo que simplifica el alineamiento y reduce el coste computacional de los modelos encoder-decoder.
- Procesamiento de documentos historicos en escritura mongola tradicional: el respaldo byte-level codifica sin perdidas el script vertical U+1800 sin reentrenar, lo que permite indexar y procesar corpus en esa escritura.
- Analisis de texto y clasificacion en entornos de bajos recursos: con un vocabulario de 64.000 tokens y menor fragmentacion, los modelos pequenos entrenados sobre este tokenizador requieren menos pasos y menos memoria para alcanzar coberturas similares.
- Normalizacion y validacion de pipelines de tokenizacion: el round-trip verificado con 0 fallos lo hace adecuado como componente de referencia para comprobar la integridad de codificacion/decodificacion en sistemas de produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de tokenizacion comparadas con o200k (GPT-4o/GPT-5) y con Tsengel-mn/tokenizer-mongolian-32k:

| Metrica | HIP-mongolian-64k | o200k | Reduccion |
|---|---|---|---|
| Fertilidad en mongol (tokens/palabra) | 1,444 | 2,685 | -46,2% |
| Fertilidad en ingles | 1,336 | 1,349 | ~igual |
| Premium mongol (mn/en) | 1,081 | 1,991 | 2,0x a 1,08x |
| Fertilidad frente a Tsengel-mn/tokenizer-mongolian-32k | 1,444 | 1,638 (Tsengel) | -11,8% |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el tokenizador es un fichero `tokenizer.json` que se carga en CPU y ocupa del orden de unos pocos megabytes (vocabulario de 64.000 tokens).
- GPU recomendadas: no requiere GPU; funciona en CPU en cualquier maquina.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portatiles, contenedores, funciones serverless).
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, integracion en pipelines de `transformers`, y uso como componente en frameworks de inferencia (vLLM, TGI, llama.cpp) cuando se asocia a un modelo que lo utilice.
- Latencia y throughput: no se han publicado cifras concretas; al ser BPE a nivel de byte, la tokenizacion es rapida en CPU y su coste es despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad en mongol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-mongolian-64k | 64.000 | mn, en | 1,444 | Apache-2.0 | Hugging Face |
| o200k (GPT-4o/GPT-5) | ~200.000 | multilingue | 2,685 | Propietaria (no redistribuible) | Uso via API |
| Tsengel-mn/tokenizer-mongolian-32k | 32.000 | mn | 1,638 | No disponible en la informacion | Hugging Face |

HIP-mongolian-64k ofrece la menor fertilidad en mongol de los tres, con una licencia permisiva Apache-2.0 y un vocabulario intermedio (64.000) que mantiene la fertilidad en ingles practicamente igual a o200k (1,336 frente a 1,349). Frente a Tsengel-mn/tokenizer-mongolian-32k, mejora un 11,8% en fertilidad y duplica el tamano de vocabulario.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling ni de agentes.
- El corpus de entrenamiento se limita a Wikipedia en mongol (50M caracteres) y en ingles (45M caracteres); el dominio cubierto puede ser limitado para jerga tecnica, legal o conversacional no presente en Wikipedia.
- La escritura mongola tradicional (U+1800) se codifica sin perdidas gracias al respaldo byte-level, pero no fue incluida en el entrenamiento, por lo que su representacion sera menos eficiente (mas tokens) que la del cirilico.
- No se han publicado evaluaciones en tareas posteriores (downstream) ni comparativas con tokenizadores multilingues de gran tamano distintos de o200k.
- La licencia Apache-2.0 permite uso comercial y modificacion, pero conviene verificar los terminos de atribucion y las condiciones del corpus de origen (Wikipedia, CC BY-SA) si se redistribuye el tokenizador entrenado con esos datos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion por parte de la comunidad ni soporte conocido.
- Al ser un tokenizador nuevo, cualquier modelo que lo adopte debe entrenarse o ajustarse desde cero con ese vocabulario; no es compatible con pesos preentrenados de otros tokenizadores.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-mongolian-64k
- Tokenizador de referencia citado: Tsengel-mn/tokenizer-mongolian-32k (mencionado en la model card; no se proporciona URL directa en la informacion disponible)
- Libreria `tokenizers` de Hugging Face: no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponible
