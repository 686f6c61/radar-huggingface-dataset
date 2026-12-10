# SlayerLab/slayer-tokenizer-v10-128k-pathpiece

## Resumen

Slayer Tokenizer v10 es un tokenizador de nivel de byte basado en el modelo Unigram con segmentación por camino más corto (PathPiece), desarrollado por SlayerLab (Fabryka AI). No es un modelo de lenguaje, sino el componente de tokenización que se situaría en la base de un futuro modelo: convierte texto en identificadores y viceversa de forma lossless, garantizando que cualquier secuencia UTF-8 se recupere exactamente tras codificar y decodificar.

Su vocabulario contiene 131.072 entradas: 130.816 piezas de byte y subpalabras, más 256 tokens especiales reservados en el rango 65280–65535. Está optimizado para polaco, inglés, código, matemáticas y esquemas JSON de tool calling, con especial atención a la preservación exacta de bytes y a la agrupación numérica de tres dígitos.

Es relevante ahora porque la eficiencia de tokenización impacta directamente en el coste de entrenamiento e inferencia: el autor reporta una media aritmética de 4,8768 bytes por token en 15 conjuntos de texto públicos y una preservación lossless del 100 % en todos ellos. La ficha describe únicamente el tokenizador; no hay pesos de modelo ni benchmarks de tareas downstream disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram con segmentación Viterbi por camino más corto (PathPiece) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | pl, en (optimizado además para código, matemáticas y JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json (serialización HuggingFace Unigram); SHA-256 d111d5afc2ca6510da3718a81d98a83f50113a64d8fa0f0c61e6beabdfa17431 |

## Arquitectura y entrenamiento

El tokenizador usa un modelo Unigram serializado en formato HuggingFace `tokenizers`, con log-scores definidos como `-1.0 - 1e-8 * ln(id + 1)`. Esta formulación implementa una segmentación exacta por camino más corto que minimiza el número de tokens, con desempate determinista hacia el identificador menor. El vocabulario se construye a partir del conjunto `A-all` de 128K en dos etapas: 256 bytes crudos (IDs 0–255), 256 tokens especiales reservados (IDs 65280–65535) y el resto ocupado por piezas de subpalabra y multi-palabra dentro de línea.

El pre-tokenizador aplica agrupación numérica de tres dígitos de derecha a izquierda (por ejemplo, `1234567` se segmenta como `1`, `234`, `567`), absorción de espacios horizontales finales en los saltos de línea y agrupación limpia de saltos consecutivos sin pegar puntuación entre líneas. No aplica normalización Unicode NFC/NFD, lo que permite una preservación exacta de bytes del 100 % sobre los 15 benchmarks de texto públicos, incluido texto en NFD.

El conjunto de entrenamiento del vocabulario (`A-all`) incluyó volcados de Wikipedia en polaco e inglés, corpus de QA y wiki en polaco y diálogos de tool calling de Glaive. El autor declara explícitamente un solapamiento de fuentes de entrenamiento de 4 de 16 columnas del leaderboard (`wiki_pl`, `wiki_en`, `qa_pl_poquad`, `agent_glaive`), marcadas con asterisco. Los 256 tokens especiales cubren etiquetas de control de conversación (`<|im_start|>`, `<|im_end|>`, `<|eot|>`, `<|bos|>`, `<|pad|>`), tokens FIM (65285–65287), etiquetas think (65288–65289), delimitadores de tool call y resultado (65290–65293), delimitadores de texto no confiable (65294–65295), delimitadores de repositorio y fichero (65296–65298) y 237 tokens reservados (65299–65535). No se añade BOS/EOS automáticamente.

## Capacidades

- Codificación y decodificación lossless a nivel de byte: `decode(encode(text)) == text` con 0 tokens `<unk>` y sin normalización Unicode.
- Segmentación exacta por camino más corto (PathPiece) con desempate determinista por ID menor.
- Soporte nativo de tokens especiales de chat, tool calling, FIM, thinking y delimitadores de texto no confiable.
- Manejo seguro de texto no confiable: `split_special_tokens=True` en `transformers` y `encode_special_tokens = True` en `tokenizers` >= 0.20 permiten que cadenas como `<|im_start|>` se traten como texto plano.
- Agrupación numérica de tres dígitos de derecha a izquierda para mejorar la compresión de cifras.
- Absorción de espacios horizontales en saltos de línea y agrupación limpia de saltos consecutivos.
- Cobertura optimizada para polaco, inglés, código, matemáticas y esquemas JSON de tool calling.
- Compatibilidad con `transformers`, `tokenizers`, vLLM y TGI mediante el modelo Unigram.

## Casos de uso

- Preprocesado de corpus polacos: el tokenizador preserva exactamente bytes UTF-8 y mantiene una media de 4,8768 B/tok en 15 conjuntos de texto, lo que reduce la longitud de secuencia en pipelines de entrenamiento sobre texto en polaco con diacríticos.
- Tokenización de código y matemáticas: la segmentación PathPiece y la agrupación numérica de tres dígitos permiten comprimir expresiones numéricas y fragmentos de código de forma más eficiente que un BPE convencional en estos dominios.
- Formateo de conversaciones con tool calling: los tokens especiales `<|im_start|>`, `<|im_end|>`, delimitadores de tool call y resultado permiten estructurar diálogos de agente sin colisiones con texto de usuario.
- Ingesta de texto no confiable: el uso de `split_special_tokens=True` evita que cadenas literales como `<|im_start|>` inyectadas por un usuario o una herramienta se interpreten como tokens de control, un requisito habitual en pipelines RAG y agentes.
- Integración en vLLM y TGI: al ser un modelo Unigram compatible con HuggingFace, puede cargarse directamente en estos motores de inferencia para servir modelos que lo utilicen como tokenizador.
- Construcción de vocabulario para modelos bilingües pl/en: la cobertura declarada de polaco e inglés y la preservación exacta de bytes lo hacen adecuado como base para entrenar o evaluar modelos en estos idiomas.
- Evaluación comparativa de tokenizadores: el perfil reportado en el Slayer of Tokenizers Leaderboard permite contrastar su compresión en bytes por token frente a alternativas de 32K u otros vocabularios.

## Benchmarks y rendimiento

Datos reportados por el autor en el leaderboard público (medición mediante replicación ciega de dos brazos, `max_abs_diff <= 1e-9`):

| Métrica | Valor | Notas |
|---|---:|---|
| Media aritmética (15 conjuntos de texto) | 4,8768 B/tok | 100 % lossless en 15/15 |
| Media armónica H_15 (15 conjuntos de texto) | 4,6855 B/tok | Media armónica de longitud física de secuencia |
| Coste modelado ~USD (100B tokens base-equivalentes) | 558,44 USD | Modelo de coste solo de compresión frente a ancla de 32K (793,46 USD) |
| TrueFLOP(1B, 100B) modelado | 663,13 USD | Incluye FLOPs de cabeza `V * d_model` (d = 2048) |
| TrueFLOP(7B, 1T) modelado | 38.494,20 USD | Incluye FLOPs de cabeza `V * d_model` (d = 4096) |
| Exceso de MorphScore en polaco (`morfologia_pl`) | +0,1142 | Mayor = más cerca de fronteras morfológicas |
| Solapamiento de fuentes del leaderboard | 4/16 * | `wiki_pl`, `wiki_en`, `qa_pl_poquad`, `agent_glaive` |

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un tokenizador y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con consumo de memoria mínimo (el fichero `tokenizer.json` ocupa del orden de megabytes, no se especifica el tamaño exacto).
- GPU recomendadas: no aplica para el tokenizador en sí; la GPU dependerá del modelo de lenguaje que lo utilice.
- Cabe en cualquier GPU consumer: sí, al no requerir aceleración por hardware.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), `tokenizers`, vLLM y TGI. Para tokenización nativa en C++ de `llama.cpp` (>= 22 MB/s monohilo) el autor remite a la serie `SlayerLab/slayer-tokenizer-v11.1-{64k,96k,128k}-{bpe,pathpiece}`.
- Latencia y throughput: no se reportan cifras de latencia para este tokenizador; el autor solo indica el rendimiento de `llama.cpp` para la serie v11.1.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Lossless byte-level | Licencia | Motores compatibles |
|---|---:|---|---|---|---|
| Slayer v10 128K PathPiece | 131.072 | pl, en, código, matemáticas | Sí (100 % en 15/15) | Apache-2.0 | transformers, tokenizers, vLLM, TGI |
| Slayer v11.1 128K PathPiece | 128K (no se detalla el conteo exacto) | pl, en y otros (mejor DE/FR/ES) | No se detalla | Apache-2.0 | transformers, tokenizers, vLLM, TGI, llama.cpp nativo |
| Slayer v11.1 128K BPE | 128K (no se detalla el conteo exacto) | pl, en y otros | No se detalla | Apache-2.0 | transformers, tokenizers, vLLM, TGI, llama.cpp nativo |
| Tokenizadores BPE convencionales (p. ej. familias tipo Llama/GPT) | Variable (32K–128K típicamente) | Multilingüe variable | No garantizado | Variable según modelo | Variable |

La comparativa se limita a las alternativas mencionadas en la información proporcionada; no se dispone de datos de otros tokenizadores comparables en la búsqueda.

## Limitaciones y advertencias

- El coste en USD y los valores TrueFLOP son modelos analíticos derivados de la compresión en bytes por token y del cómputo `6 * (N_body + V * d_model) * D`; no son mediciones empíricas de bits-per-byte (BPB) sobre modelos entrenados.
- Solapamiento de fuentes de entrenamiento en 4 de 16 columnas del leaderboard (`wiki_pl`, `wiki_en`, `qa_pl_poquad`, `agent_glaive`), lo que puede inflar la compresión reportada en esos conjuntos. El autor recomienda la serie v11.1 para una familia estrictamente descontaminada (0/16 *).
- Soporte nativo en `llama.cpp` no disponible para este tokenizador; para tokenización C++ nativa hay que usar la serie v11.1.
- Ámbito lingüístico limitado: optimizado para polaco, inglés, código, matemáticas y JSON; la compresión en alemán, francés y español es inferior a la de v11.1.
- No se añade BOS/EOS automáticamente, por lo que el pipeline debe gestionar los tokens de control de forma explícita.
- Riesgo de inyección de tokens especiales si no se usa `split_special_tokens=True` (o `encode_special_tokens = True` en `tokenizers` >= 0.20) al procesar texto no confiable.
- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio ni tool calling por sí mismo; solo proporciona la tokenización para un modelo que las implemente.
- Sin descargas ni likes en el momento de la consulta, y sin validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v10-128k-pathpiece
- Leaderboard Slayer of Tokenizers: https://huggingface.co/spaces/SlayerLab/slayer-of-tokenizers-leaderboard
- Serie v11.1 (referenciada por el autor): `SlayerLab/slayer-tokenizer-v11.1-{64k,96k,128k}-{bpe,pathpiece}` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
