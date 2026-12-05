# TriusAI/TriusLD-32k

## Resumen

TriusLD-32k es un tokenizador byte-level BPE desarrollado por TriusAI, no un modelo de lenguaje. Forma parte de la familia TriusLD ("Trius's Little Dictionary") y constituye la variante compacta de 32.750 tokens frente al build mayor de vocabulario extendido. Su proposito es ofrecer una tokenizacion multilingue eficiente que cubra 58 idiomas y 19 sistemas de escritura manteniendo un vocabulario reducido, lo que se traduce en matrices de embedding mas pequenas y menor huella de parametros en el modelo que lo utilice.

La relevancia de esta pieza reside en su relacion compresion/vocabulario: con solo 32.750 tokens alcanza un promedio de 0,576 tokens por caracter sobre 58 idiomas (0,467 ponderado por mezcla web), situandose por delante de tokenizadores mucho mayores como cl100k de GPT-4 (100.277 tokens, 0,564 ponderado) o Llama 3 (128.256 tokens, 0,446 ponderado). Frente a o200k y Gemma 3, con vocabularios de 200.000 y 262.144 tokens respectivamente, queda por detras en compresion pero a una fraccion del coste en parametros de embedding.

Al ser un tokenizador, no dispone de arquitectura de red, pesos neuronales ni capacidad generativa propia: es un componente de preprocesamiento que define el alfabeto de tokens de un modelo. Su licencia Apache 2.0 y su construccion a partir de FineWeb y FineWeb-2 lo hacen directamente utilizable en pipelines de entrenamiento e inferencia de modelos multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con normalizacion NFC |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (aplica al modelo, no al tokenizador) |
| Idiomas soportados | 58 idiomas en 19 sistemas de escritura |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, vocabulary y merges (libreria `tokenizers` / `transformers`) |

| Parametro adicional | Valor |
|---|---|
| Tamano de vocabulario | 32.750 (256 bytes + 14 especiales + 32.483 merges) |
| Sistemas de escritura | Latin, cirilico, griego, hebreo, arabe, thai, devanagari, bengali, tamil, telugu, malayalam, gujarati, kannada, odia, gurmukhi, sinhala, han, kana, hangul |
| Tokens especiales | `<|pad|>`, `<|bos|>`, `<|eos|>`, `<|unk|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|tool_call|>`, `<|tool_result|>`, `<|image|>` |
| Normalizacion | NFC (no NFKC) |
| BOS/EOS automatico | No; deben anadirse explicitamente |
| add_prefix_space | False |
| Compresion media (58 idiomas) | 0,576 tokens por caracter |
| Compresion ponderada web | 0,467 tokens por caracter |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con un alfabeto base de 256 tokens que garantiza codificacion y decodificacion sin perdida de cualquier entrada UTF-8, incluyendo escrituras no contempladas en el entrenamiento. La normalizacion aplicada es NFC, de modo que las formas compuesta y descompuesta del mismo texto producen los mismos IDs; se descarta deliberadamente NFKC para no colapsar puntuacion de ancho completo ni ligaduras.

La construccion se realizo entrenando BPE por sistema de escritura con cuotas explicitas, seguido de una union que respeta dependencias entre subvocabularios, y una pasada de cobertura que fuerza los caracteres mas frecuentes de cada escritura a ser tokens unicos. La tabla de cuotas del build de 32k esta en `profiles/32k.json`. Los datos de entrenamiento son FineWeb (ingles) y FineWeb-2 (resto de idiomas), ambos publicados bajo ODC-By 1.0; el repositorio solo redistribuye estadisticas (vocabulario y pares de merge), no texto fuente. El chino simplificado y el tradicional se tratan como inventarios de puntos de codigo distintos, no como variantes de normalizacion.

## Capacidades

- Tokenizacion lossless de cualquier entrada UTF-8 gracias al alfabeto de 256 bytes.
- Cobertura nativa de 19 sistemas de escritura y 58 idiomas, incluyendo latin, cirilico, griego, hebreo, arabe, thai, escrituras indicas, han, kana y hangul.
- Soporte de tokens especiales para conversacion con roles (system, user, assistant, end).
- Soporte de fill-in-the-middle mediante `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>`, orientado a tareas de completado de codigo.
- Soporte de tool calling a traves de `<|tool_call|>` y `<|tool_result|>`.
- Token reservado para imagen (`<|image|>`), lo que permite integrarlo en arquitecturas multimodales.
- Normalizacion NFC integrada y decodificacion exacta.
- Compatible con la API `AutoTokenizer` de `transformers` y con la libreria `tokenizers` de forma independiente.

## Casos de uso

- Entrenamiento de modelos multilingues con presupuesto de parametros ajustado: al fijar el vocabulario en 32.750 tokens, la matriz de embedding y la capa de salida ocupan una fraccion de lo que requeriria un vocabulario de 128.000 o 262.144 tokens, liberando capacidad para las capas del transformer.
- Modelos pequenos en dispositivos con memoria limitada: la reduccion del vocabulario disminuye directamente el numero de parametros asociados al embedding, lo que resulta critico en despliegues en movil o edge.
- Preprocesamiento de corpus multilingues diversos: la cobertura de 19 escrituras permite procesar un corpus heterogeneo sin fragmentar idiomas no latinos en secuencias de bytes.
- Pipelines de generacion de codigo: los tokens FIM permiten tareas de infilling en editores, y el inventario latino cubre la sintaxis de lenguajes de programacion de forma suficiente, aunque no optimizada.
- Sistemas conversacionales con roles: los tokens `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>` estructuran el dialogo de forma explicita.
- Integracion en pipelines de agentes con herramientas: los tokens `<|tool_call|>` y `<|tool_result|>` permiten serializar llamadas y respuestas de herramientas dentro de la misma secuencia.
- Investigacion sobre eficiencia de tokenizacion: sirve como referencia para comparar la relacion compresion/vocabulario frente a tokenizadores de mayor tamano en estudios de coste computacional.

## Benchmarks y rendimiento

Compresion medida en tokens por caracter sobre texto retenido (menor es mejor):

| Tokenizador | Vocabulario | Media (58 idiomas) | Ponderada web |
|---|---:|---:|---:|
| TriusLD-32k | 32.750 | 0,576 | 0,467 |
| GPT-2 | 50.257 | 1,264 | 0,859 |
| cl100k (GPT-4) | 100.277 | 0,842 | 0,564 |
| Llama 3 | 128.256 | 0,699 | 0,446 |
| Qwen3 | 151.643 | 0,675 | 0,443 |
| o200k (GPT-4o) | 200.019 | 0,394 | 0,338 |
| Gemma 3 | 262.144 | 0,392 | 0,319 |

Compresion por familia de escritura (tokens por caracter):

| Familia | tpc |
|---|---:|
| Latin | 0,337 |
| Cirilico | 0,506 |
| Arabe | 0,543 |
| Griego + hebreo | 0,625 |
| Thai | 0,675 |
| CJK | 0,793 |
| Indic | 0,851 |

Idiomas seleccionados (tpc): ingles 0,292; vietnamita 0,303; espanol 0,312; aleman 0,330; ruso 0,473; arabe 0,552; hebreo 0,633; hindi 0,678; japones 0,739; chino simplificado 0,777; coreano 0,791; bengali 0,829; tamil 0,836; chino tradicional 0,866.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el artefacto es un tokenizador y no un modelo generativo.

## Requisitos de hardware

- No requiere GPU: la tokenizacion se ejecuta en CPU con coste despreciable frente a la inferencia del modelo.
- El fichero `tokenizer.json` ocupa del orden de unos pocos MB, por lo que cabe en cualquier entorno, incluidos contenedores minimos.
- Compatible con `transformers` (`AutoTokenizer`) y con la libreria `tokenizers` en modo standalone.
- Puede integrarse en servidores de inferencia como vLLM, TGI o llama.cpp siempre que el modelo asociado se entrene o adapte con este vocabulario; el tokenizador por si solo no ejecuta inferencia.
- Latencia y throughput: no aplica como metricas del tokenizador; dependen del modelo que lo utilice.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Media 58 idiomas | Ponderada web | Licencia |
|---|---:|---:|---:|---|
| TriusLD-32k | 32.750 | 0,576 | 0,467 | Apache 2.0 |
| Llama 3 | 128.256 | 0,699 | 0,446 | Llama 3 Community License |
| Qwen3 | 151.643 | 0,675 | 0,443 | Apache 2.0 (segun build) |
| o200k (GPT-4o) | 200.019 | 0,394 | 0,338 | Propietaria |
| Gemma 3 | 262.144 | 0,392 | 0,319 | Gemma Terms of Use |

TriusLD-32k ofrece mejor compresion media que Llama 3 y Qwen3 con una cuarta parte de vocabulario, y queda por detras de o200k y Gemma 3 en compresion absoluta a cambio de un vocabulario entre 6 y 8 veces menor. Su ventaja es el equilibrio entre cobertura multilingue, tamano de vocabulario y licencia permisiva.

## Limitaciones y advertencias

- Las escrituras indicas conservan el inventario de caracteres pero muy pocos merges de palabras: operan cerca de un token por caracter frente a aproximadamente 0,7 de un vocabulario de 200.000 tokens. Son usables, no competitivas.
- El chino dispone de caracteres para ambos estandares a un token por caracter, pero pocos bigramas, por lo que la compresion a nivel de palabra queda muy por detras del build mayor.
- El coreano usa las 1.900 silabas hangul mas frecuentes mas jamo; el resto de silabas se componen en dos o tres tokens.
- Cualquier caracter fuera del inventario cuesta dos o tres tokens a nivel de byte.
- El codigo se sirve del inventario latino: adecuado, pero no ajustado especificamente.
- No inserta BOS/EOS automaticamente; deben anadirse de forma explicita, lo que puede provocar errores si se asume el comportamiento por defecto de otros tokenizadores.
- Los IDs no son intercambiables con el build mayor TriusLD: es necesario convertir los datos tokenizados mediante el mapeo indicado en la model card.
- Al ser un tokenizador, no genera texto ni razona; las limitaciones de alucinacion, sesgo o contexto dependen exclusivamente del modelo que lo emplee.
- La licencia Apache 2.0 permite uso comercial, pero el `NOTICE` recoge la procedencia de los datos (FineWeb y FineWeb-2, ODC-By 1.0) y conviene conservarlo.

## Enlaces

- Hugging Face: https://huggingface.co/TriusAI/TriusLD-32k
- Build mayor de la familia: https://huggingface.co/TriusAI/TriusLD
- FineWeb: no disponible enlace directo en la informacion proporcionada
- FineWeb-2: no disponible enlace directo en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
