# SlayerLab/slayer-tokenizer-v11.1-96k-pathpiece

## Resumen

Slayer Tokenizer v11.1 es un tokenizador byte-level de tipo PathPiece (Shortest-Path Unigram) desarrollado por SlayerLab. No es un modelo de lenguaje, sino el componente de tokenizacion que acompanaria a un LLM: convierte texto y codigo en secuencias de IDs. Su vocabulario tiene 98.304 entradas (96K), con 256 bytes base, 71.744 merges de Stage 1 acotados por palabra y 26.048 merges de Stage 2 que permiten unir fragmentos entre palabras y estructuras sintacticas como JSON o codigo.

El tokenizador esta disenado para polaco, ingles, aleman, frances y espanol, ademas de codigo, matematicas y esquemas JSON de tool calling. Su rasgo mas distintivo es un limite duro de 256 bytes UTF-8 por pre-token, lo que garantiza una latencia O(N) en el peor caso y evita la degradacion cuadratica tipica de los tokenizadores BPE clasicos ante lineas muy largas o JSON minificado.

Es relevante porque aborda dos problemas practicos de los tokenizadores modernos: la preservacion de la morfologia en lenguas eslavas (con una metrica MorphScore reportada de +0.1135 de exceso) y la robustez ante entradas adversariales o no confiables, con tokens especiales anclados en IDs fijos y separacion explicita de spans no confiables. La licencia es Apache 2.0 y se distribuye como tokenizer.json compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level PathPiece (Shortest-Path Unigram) con curriculum BPE de dos etapas |
| Parametros totales | no disponible (no es un modelo neural; 98.304 entradas de vocabulario) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (tokenizador; limite de 256 bytes UTF-8 por pre-token) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | pl, en, de, fr, es; ademas codigo, matematicas y JSON |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (formato HuggingFace); exportacion GGUF documentada para llama.cpp |

## Arquitectura y entrenamiento

El tokenizador se construyo con un curriculum de dos etapas sobre un corpus de 200 MB (200.000.000 bytes) con licencias permisivas (SPDX) y PII eliminada. La composicion del corpus es 32% polaco (64 MB, con un 20% de mezcla NFD), 38% ingles, aleman, frances y espanol, y 30% codigo, esquemas JSON/YAML de tool calling y FineMath. El autor reporta cero colisiones de 13-gramas contra los 16 conjuntos publicos de evaluacion del Slayer of Tokenizers Leaderboard.

La Stage 1 (71.744 merges, 73,5% del total) aplica BPE estrictamente acotado por palabra para preservar las raices morfologicas del polaco. La Stage 2 (26.048 merges, 26,5%) permite unir fragmentos entre palabras y estructuras sintacticas dentro de una misma linea, incluyendo agrupacion de digitos de 1 a 3 de derecha a izquierda, fusion de indentacion LF y CRLF para Python y Go, y proteccion de emojis astrales. Cada pieza queda limitada a un maximo de 244 bytes UTF-8 efectivos, con techo duro de 256.

La decodificacion se serializa como un lattice Unigram de HuggingFace con puntuaciones exactas de la forma -1.0 - 1e-8 * ln(id + 1), implementando segmentacion Viterbi de camino mas corto (minimo numero de tokens). El autor reporta paridad bit-exacta de IDs entre Rust (tokenizers), Python, C# (.NET 10) y C++ (llama.cpp con un parche upstream incluido), con cero discrepancias en 293 documentos de prueba y sondas de fuzzing, y detokenizacion UTF-8 sin perdida al 100%.

## Capacidades

- Tokenizacion lossless byte-level de texto en polaco, ingles, aleman, frances y espanol.
- Manejo de codigo y JSON/YAML con merges especificos para estructuras sintacticas y esquemas de tool calling.
- Fusion de indentacion LF y CRLF para Python y Go.
- Agrupacion de digitos en bloques de 1 a 3 de derecha a izquierda, util para numeros y cantidades.
- Soporte de caracteres astrales (emojis y simbolos) sin romper la segmentacion.
- Tokens especiales predefinidos en IDs fijos 65280-65535: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, tokens FIM, etiquetas think, tokens de tool call y resultado, tokens de span no confiable, tokens de repositorio/fichero y 237 tokens reservados.
- Separacion configurable de tokens especiales en texto no confiable (split_special_tokens y encode_special_tokens) para evitar inyeccion de roles.
- Exportacion a GGUF para su uso en llama.cpp con el campo tokenizer.ggml.pre = "slayer-v11.1-plus-a".
- No anade BOS/EOS automaticamente.

## Casos de uso

- Preprocesado de corpus multilingues en espanol, polaco, aleman, frances e ingles: el tokenizador cubre las cinco lenguas con merges especificos y preserva la morfologia polaca, lo que reduce la fragmentacion en lenguas con declinacion frente a tokenizadores entrenados solo en ingles.
- Tokenizacion de codigo en pipelines de CI/CD: los merges de Stage 2 fusionan indentacion y estructuras sintacticas, y el limite de 256 bytes por pre-token evita picos de latencia ante ficheros generados o minificados.
- Procesamiento de JSON minificado y payloads de APIs: el techo de bytes por pre-token y la segmentacion Viterbi garantizan latencia O(N) incluso con lineas de varios kilobytes, algo critico en servicios que reciben JSON de terceros.
- Formateo de esquemas de tool calling: los tokens especiales de tool call/result y los merges de glue JSON permiten representar llamadas a funciones de forma compacta y consistente.
- Defensa frente a inyeccion de roles en entradas no confiables: la API permite tratar cadenas como `<|im_start|>` como texto plano en lugar de como token de control, lo que mitiga ataques de prompt injection en aplicaciones con entrada de usuario o web.
- Entrenamiento de modelos de lenguaje para Europa central y del este: al preservar raices morfologicas del polaco y mantener un vocabulario de 96K, sirve como base para modelos que necesitan equilibrio entre lenguas eslavas y germanicas/romances.
- Sustitucion de tokenizadores en despliegues con llama.cpp: el parche upstream y la exportacion GGUF permiten integrarlo en inferencia C++ con paridad de IDs respecto a la implementacion de referencia en Rust y Python.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Media aritmetica (15 conjuntos de texto) | 4,5167 B/tok | 100% lossless en 15/15 benchmarks de texto, incluido NFD |
| Media armonica H_15 (15 conjuntos de texto) | 4,4346 B/tok | Media armonica de longitud fisica de secuencia |
| Coste modelado (~USD, 100B tokens base-equivalentes) | 590,04 USD | Modelo de coste solo por compresion frente a ancla de 32K (793,46 USD) |
| TrueFLOP modelado (1B, 100B) | 663,78 USD | Incluye FLOPs de cabeza V * d_model (d = 2048) |
| TrueFLOP modelado (7B, 1T) | 39.934,79 USD | Incluye FLOPs de cabeza V * d_model (d = 4096) |
| MorphScore exceso polaco (morfologia_pl) | +0,1135 | Preservado por Stage 1 acotado por palabra |
| Solapamiento con fuentes del leaderboard publico | 0 / 16 | Corpus decontaminado de 200 MB, 0 colisiones de 13-gramas |
| Throughput C++ single-thread (Minified_JSON_6KB + SingleLineCode_8KB) | 39,60 MB/s | libllama.so con el parche upstream |
| Throughput C++ single-thread (probes de una linea >= 4 KB) | 58,70 MB/s | Cuatro sondas de una sola linea |
| Throughput C++ single-thread (mezcla dev de 15 dominios) | 10,55 MB/s | Mezcla de desarrollo de 15 dominios |

Los datos de compresion y coste son analiticos, no mediciones neuronales de bits-per-byte por dolar de GPU; el autor lo indica explicitamente en la model card.

## Requisitos de hardware

- No aplica VRAM para inferencia neuronal: es un tokenizador, no un modelo de lenguaje.
- El tokenizador en si ocupa del orden de megabytes (tokenizer.json con 98.304 entradas), por lo que cabe en cualquier maquina, incluidos portatiles y contenedores pequenos.
- La implementacion de referencia en Rust/Python funciona en CPU sin requisitos especiales.
- Para C++ se requiere llama.cpp con el parche upstream incluido en el repositorio; el autor reporta 39,60-58,70 MB/s single-thread en sondas de una linea y 10,55 MB/s en la mezcla de 15 dominios.
- Opciones de despliegue: HuggingFace transformers (AutoTokenizer), libreria tokenizers, implementacion C# .NET 10, y llama.cpp/libllama con exportacion GGUF.
- No requiere GPU; el rendimiento depende de CPU y de la implementacion elegida.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Limite por pre-token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer Tokenizer v11.1 96K PathPiece | 98.304 | pl, en, de, fr, es, codigo, matematicas, JSON | 256 bytes UTF-8 | Apache 2.0 | HuggingFace, GGUF/llama.cpp |
| Tokenizador Llama 3 | 128.256 | multilingue amplio | no disponible | Llama 3 Community License | HuggingFace, llama.cpp |
| Tokenizador Qwen2.5 | 151.643 | multilingue amplio | no disponible | Apache 2.0 (segun variante) | HuggingFace, llama.cpp |
| Tokenizador GPT-4 (cl100k/o200k) | 100.256 / 200.019 | multilingue amplio | no disponible | propietaria | solo API |

La comparativa se limita a vocabulario, idiomas y licencia; no se dispone de datos publicos de compresion comparables para los tokenizadores alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas; solo tokeniza.
- Los valores de coste en USD y TrueFLOP son modelos analiticos, no mediciones empiricas de bits-per-byte por dolar de GPU; el autor lo reconoce.
- El perfil de leaderboard se describe como exploratorio y de 16 columnas; la validacion neuronal empirica de v11.1 no se ha medido todavia.
- La cobertura linguistica se limita a polaco, ingles, aleman, frances y espanol; otras lenguas pueden fragmentarse de forma suboptima.
- El limite de 256 bytes por pre-token puede penalizar ligeramente la compresion en textos con palabras o secuencias muy largas sin separadores.
- Los tokens especiales anclados en IDs fijos requieren usar correctamente las opciones de separacion en entradas no confiables; un uso incorrecto puede permitir inyeccion de tokens de control.
- El rendimiento en C++ depende de aplicar el parche upstream y de exportar el GGUF con los campos correctos (tokenizer.ggml.pre y tokenizer.ggml.slayer_pathpiece_scores_f64); una exportacion incorrecta rompe la paridad de IDs.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del corpus y de los datos con los que entrene o despliegue el modelo asociado.
- No se han publicado resultados de benchmarks neuronales (MMLU, HumanEval, GSM8K) porque no aplican a un tokenizador.

## Enlaces

- HuggingFace: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-96k-pathpiece
- Parche upstream de llama.cpp incluido en el repositorio: llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch
- Slayer of Tokenizers Leaderboard: no disponible (referenciado en la model card sin URL)
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
