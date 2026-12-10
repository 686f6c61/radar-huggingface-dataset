# SlayerLab/slayer-tokenizer-v11.1-96k-bpe

## Resumen

Slayer Tokenizer v11.1 — 96K BPE es un tokenizador de nivel de byte, sin pérdida y con límite estricto de 256 bytes UTF-8 por pre-token, desarrollado por SlayerLab. No es un modelo de lenguaje: es el componente de tokenización (vocabulario y reglas de segmentación) que se usaría para entrenar o servir un LLM. Implementa una variante de BPE en dos etapas que el autor denomina Two-Stage SuperBPE, con 98.304 entradas totales.

El vocabulario se reparte en 256 bytes base, 71.744 merges de etapa 1 con límites estrictos de palabra y 26.048 merges de etapa 2 que permiten fusiones acotadas entre palabras y pegamento sintáctico de JSON y código. El objetivo declarado es mejorar la compresión en polaco (preservando raíces morfológicas), mantener buen rendimiento en inglés, alemán, francés y español, y cubrir código, matemáticas y esquemas JSON de tool calling sin los picos de latencia cuadrática típicos en JSON minificado de una sola línea.

La relevancia actual está en su orientación a producción: paridad bit a bit verificada entre cuatro implementaciones (Rust, Python, C# y C++ vía llama.cpp), corpus de entrenamiento de 200 MB descontaminado frente a los 16 conjuntos públicos del leaderboard Slayer of Tokenizers (0 colisiones de 13-gramas) y un parche upstream para llama.cpp. Es un artefacto de infraestructura, no un modelo con benchmarks de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE en dos etapas (Two-Stage SuperBPE) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (propiedad del modelo que use el tokenizador) |
| Tipos de cuantizacion | no aplica (vocabulario y tabla de merges) |
| Idiomas soportados | pl, en, de, fr, es; ademas codigo, matematicas y esquemas JSON/YAML |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (Hugging Face tokenizers); compatible con GGUF via convert_hf_to_gguf.py |

Datos adicionales: 98.304 entradas totales (256 bytes base, 71.744 merges de etapa 1, 26.048 merges de etapa 2, 256 tokens especiales reservados en los IDs 65280–65535). SHA-256 de tokenizer.json: ae058188571577c938e2bd8942f5e1134250264f1bf4d403568fe25b00b7ddb0.

## Arquitectura y entrenamiento

El tokenizador aplica BPE de nivel de byte con una pre-tokenización que impone un techo duro de 244–256 bytes UTF-8 por pieza, lo que garantiza latencia O(N) en el peor caso e inmunidad a la explosión cuadrática en JSON minificado de una sola línea. La etapa 1 (73,5% de los merges) es BPE estrictamente limitado a palabra, diseñado para preservar raíces morfológicas del polaco. La etapa 2 (26,5% de los merges, variante +A) admite fusiones acotadas entre palabras y pegamento estructural de JSON y código (por ejemplo `{"name": "`, `", "`, `):`), agrupación de dígitos de 1 a 3 de derecha a izquierda, fusión de indentación con LF y CRLF en Python y Go, y seguridad con emojis y símbolos astrales.

El corpus de entrenamiento es de 200.000.000 bytes con licencias SPDX permisivas y PII eliminada: 32,0% polaco (64 MB, con un 20% de mezcla NFD), 38,0% inglés, alemán, francés y español, y 30,0% código, esquemas JSON/YAML de tool calling y FineMath. Se verificó ausencia de colisiones de 13-gramas contra los 16 conjuntos públicos de evaluación del leaderboard Slayer of Tokenizers. La decodificación usa orden de merges BPE determinista con cola de prioridad. Los tokens especiales se fijan en los IDs 65280–65535 de forma consistente en los niveles de 64K, 96K y 128K; no se añaden BOS ni EOS automáticamente.

## Capacidades

- Segmentación byte-level sin pérdida: detokenización con reconstrucción exacta del 100% de los bytes UTF-8.
- Cobertura multilingüe para polaco, inglés, alemán, francés y español, con énfasis explícito en morfología polaca.
- Tokenización especializada de código en Python y Go (indentación con LF y CRLF) y de JSON/YAML de tool calling.
- Soporte de matemáticas mediante la inclusión de FineMath en el corpus de entrenamiento.
- Conjunto de tokens especiales de chat y agentes: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, tokens FIM, etiquetas think, tokens de tool call y resultado, tokens de span no confiable y tokens de repositorio y fichero.
- Manejo seguro de texto no confiable: modo `split_special_tokens` y `encode_special_tokens` para que cadenas como `<|im_start|>` en entrada de usuario se traten como texto plano y no como token de control.
- Paridad bit a bit entre cuatro implementaciones (Rust, Python, C# .NET 10 y C++ llama.cpp), verificada con 0 discrepancias en 83 documentos de prueba y sondas de fuzzing adversarial.
- Rendimiento en C++ single-thread de 25,50 MB/s en JSON minificado de 6 KB y código en una línea de 8 KB, y 33,91 MB/s en las cuatro sondas de una línea de al menos 4 KB.

## Casos de uso

- Entrenamiento de LLM centrados en polaco: la etapa 1 preserva raíces morfológicas (exceso de MorphScore de +0,0629), lo que reduce la fragmentación de palabras polacas y mejora la eficiencia de secuencia en corpus con declinaciones.
- Servicio de modelos con llama.cpp: el parche upstream incluido mapea la regex de pre-tokenización a `tokenizer.ggml.pre = "slayer-v11.1-plus-a"`, de modo que se puede convertir un checkpoint a GGUF y tokenizar en C++ con paridad bit a bit respecto a la referencia Python.
- Pipelines de agentes con tool calling: los tokens especiales de tool call, resultado y span no confiable permiten delimitar con precisión llamadas y salidas de herramientas, y el modo de tokens especiales desactivado evita inyecciones de rol en texto del usuario.
- Procesamiento de JSON minificado de una sola línea: el techo de 256 bytes por pre-token evita los picos de latencia cuadrática en APIs que devuelven payloads compactos, con 25,50 MB/s medidos en C++ single-thread.
- Tokenización de código en pipelines de CI/CD: la fusión de indentación LF y CRLF en Python y Go mantiene coherencia entre plataformas y facilita el análisis de diffs y la indexación de repositorios.
- Corpus multilingües europeos: la cobertura de pl, en, de, fr y es con un único vocabulario de 96K simplifica el despliegue de modelos multilingües sin tokenizadores por idioma.
- Preprocesamiento de texto no confiable en producción: el modo que trata literales especiales como texto plano reduce la superficie de ataque de inyección de tokens de control en entradas de usuario, web o herramientas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Media aritmetica (15 conjuntos de texto) | 4,4296 B/tok | 100% sin perdida en 15/15, incluido NFD |
| Media armonica H_15 (15 conjuntos de texto) | 4,3483 B/tok | Media armonica de longitud de secuencia fisica |
| Coste modelado (100B tokens base-equivalentes) | 601,76 USD | Modelo solo de compresion frente a ancla de 32K (793,46 USD) |
| TrueFLOP modelado (1B, 100B) | 676,97 USD | Incluye cabeza V * d_model (d = 2048) |
| TrueFLOP modelado (7B, 1T) | 40.728,08 USD | Incluye cabeza V * d_model (d = 4096) |
| Exceso de MorphScore en polaco | +0,0629 | Preservado por la etapa 1 limitada a palabra |
| Solapamiento con el leaderboard publico | 0/16 | Corpus de 200 MB descontaminado, 0 colisiones de 13-gramas |

No se han publicado resultados de benchmarks de modelos neuronales (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de compresion y coste analitico del tokenizador.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador es una tabla de vocabulario y merges que se carga en memoria de sistema (unos pocos MB para tokenizer.json de 96K entradas).
- GPU: no requiere GPU para tokenizar; el coste computacional recae en el modelo que lo use.
- CPU: rendimiento medido en C++ single-thread de 25,50 MB/s en JSON minificado de 6 KB y código en una línea de 8 KB, y 33,91 MB/s en sondas de una línea de al menos 4 KB; 7,46 MB/s en una mezcla de desarrollo de 15 dominios.
- Despliegue: transformers (AutoTokenizer), librería tokenizers, implementación de referencia en C# .NET 10, y llama.cpp mediante el parche incluido.
- Latencia: O(N) en el peor caso por el techo de 256 bytes por pre-token; sin picos cuadraticos en lineas largas.
- Throughput en Python y Rust: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Entradas | Idiomas | Enfoque | Licencia |
|---|---:|---|---|---|
| Slayer Tokenizer v11.1 96K BPE | 98.304 | pl, en, de, fr, es + codigo | BPE en dos etapas con techo de 256 bytes | Apache 2.0 |
| Tokenizadores BPE estandar de Llama | no disponible | multilingue | BPE byte-level de una etapa | licencia del modelo asociado |
| Tokenizadores tipo tiktoken de OpenAI | no disponible | multilingue | BPE byte-level con pre-tokenizacion por regex | licencia del modelo asociado |

No se dispone de datos comparativos de compresion frente a estos tokenizadores en la informacion proporcionada. La comparativa se limita a la estructura y licencia; los valores de B/tok solo estan publicados para Slayer v11.1.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier evaluacion de capacidades debe hacerse sobre el LLM que lo utilice.
- Las cifras de coste en USD y TrueFLOP son modelos analiticos derivados de la compresion en bytes por token, no validacion empirica de bits-per-byte por dolar de GPU; el autor indica que la validacion neuronal empirica de BPB aun no se ha medido para v11.1.
- El perfil del leaderboard es exploratorio: aunque el corpus tiene 0/16 de solapamiento, el refinamiento de la etapa 2 (+A) se selecciono mediante ablaciones pre-registradas en un conjunto de desarrollo disjunto de 15 MB, lo que limita la generalidad de las cifras.
- Cobertura linguistica limitada a pl, en, de, fr y es; no hay soporte declarado para otros idiomas, y el rendimiento en ellos no esta medido.
- El techo de 256 bytes por pre-token puede penalizar la compresion en secuencias muy largas sin delimitadores (por ejemplo, cadenas base64 o hashes), frente a tokenizadores sin limite.
- El uso en llama.cpp requiere aplicar el parche upstream incluido; sin el, la paridad bit a bit no esta garantizada.
- Riesgo de inyeccion de tokens de control si no se usa `split_special_tokens` o `encode_special_tokens` con texto no confiable; la model card lo advierte explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia SPDX del corpus si se redistribuye el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-96k-bpe
- Parche upstream de llama.cpp incluido en el repositorio: `llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch` (SHA-256: fdbb35ee073bd61839a86dd90358adda486262e78e4e01f5d5486becfdb44462)
- Leaderboard Slayer of Tokenizers: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
