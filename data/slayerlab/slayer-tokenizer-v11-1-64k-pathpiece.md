# SlayerLab/slayer-tokenizer-v11.1-64k-pathpiece

## Resumen

Slayer Tokenizer v11.1 — 64K PathPiece es un tokenizador byte-level de 65.536 entradas desarrollado por SlayerLab, diseñado específicamente para polaco, inglés, alemán, francés, español, código, matemáticas y esquemas JSON de tool calling. No es un modelo de lenguaje, sino el componente de tokenización que se usaría como base para entrenar o servir un LLM. Su innovación principal es el uso de un esquema PathPiece (Shortest-Path Unigram) que serializa el vocabulario como una retícula Unigram en Hugging Face, con segmentación Viterbi de camino más corto.

El tokenizador se construyó con un corpus descontaminado de 200 MB (32% polaco, 38% inglés/alemán/francés/español, 30% código, JSON/YAML y FineMath), verificado con cero colisiones de 13-gramas contra los 16 conjuntos públicos del leaderboard Slayer of Tokenizers. Emplea un currículo de dos etapas: 47.744 merges BPE con límites estrictos de palabra (preservando raíces morfológicas del polaco) y 17.280 merges adicionales que permiten pegamento sintáctico entre palabras y estructuras JSON/código, con un techo duro de 256 bytes UTF-8 por pre-token.

La relevancia actual radica en su enfoque en robustez y eficiencia: garantiza latencia O(N) en el peor caso (inmune a blowups cuadráticos en JSON minificado de una sola línea), paridad bit-exacta entre cuatro motores (Rust, Python, C# y C++ con llama.cpp) y un throughput single-thread de 48,87 MB/s en C++. Está publicado bajo licencia Apache 2.0 y es compatible con la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level PathPiece (Shortest-Path Unigram) con currículo BPE de dos etapas |
| Parámetros totales | no disponible (no es un modelo de lenguaje) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (tokenizador sin ventana de contexto propia) |
| Tipos de cuantización | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | pl, en, de, fr, es, más código, matemáticas y esquemas JSON |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json (serialización Unigram de Hugging Face); exportable a GGUF con `tokenizer.ggml.pre = "slayer-v11.1-plus-a"` |

## Arquitectura y entrenamiento

El tokenizador sigue una arquitectura de dos etapas sobre un corpus de 200.000.000 bytes con licencias permisivas (SPDX) y PII eliminada. La etapa 1 (47.744 merges, 73,5% del total) aplica BPE con límites estrictos de palabra, preservando raíces morfológicas del polaco (MorphScore excess de +0,1086). La etapa 2 (17.280 merges, 26,5%) añade pegamento sintáctico acotado: frases multi-palabra dentro de una línea, estructuras JSON/código como `{"name": "`, `", "` o `):`, agrupación de dígitos de derecha a izquierda en grupos de 1 a 3, fusión de indentación Python/Go con LF y CRLF, y seguridad para emojis astrales. Cada pieza pre-token está limitada a un máximo de 244 bytes UTF-8 (techo duro de 256), lo que garantiza latencia O(N) en el peor caso.

La decodificación se serializa como una retícula Unigram de Hugging Face con puntuaciones exactas `-1.0 - 1e-8 * ln(id + 1)`, implementando segmentación Viterbi de camino más corto (PathPiece) sobre el vocabulario v11.1. El vocabulario incluye 256 bytes base, 47.744 merges de etapa 1, 17.280 merges de etapa 2 y 256 tokens especiales reservados en los IDs 65280–65535: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, tokens FIM, etiquetas think, tokens de tool-call/result, tokens de span no confiable y tokens de repositorio/fichero. No se añade BOS/EOS automáticamente.

## Capacidades

- Tokenización lossless byte-level con detokenización UTF-8 verificada al 100%.
- Soporte nativo de polaco, inglés, alemán, francés y español, con mezcla NFD del 20% en el corpus polaco.
- Tokenización especializada de código (Python, Go, etc.), matemáticas (FineMath) y JSON/YAML.
- Manejo de esquemas JSON de tool calling y function calling mediante tokens estructurales dedicados.
- Tokens especiales para tool-call/result, FIM (fill-in-the-middle), etiquetas think, spans no confiables y repositorio/fichero.
- Protección contra inyección de roles: los literales de tokens especiales en texto no confiable se tratan como texto plano con `split_special_tokens=True`.
- Paridad bit-exacta entre cuatro motores: Rust (Hugging Face tokenizers), Python, C# (.NET 10) y C++ (llama.cpp).
- Throughput single-thread en C++ de 48,87 MB/s en JSON minificado de 6 KB más código de una línea de 8 KB, 66,07 MB/s en las cuatro pruebas de una sola línea de al menos 4 KB, y 12,35 MB/s en una mezcla de 15 dominios.
- Cero desajustes de secuencia de token_id en 293 documentos de prueba y pruebas de fuzzing adversariales.

## Casos de uso

- Entrenamiento de LLMs multilingües con foco en polaco: el tokenizador preserva raíces morfológicas del polaco (MorphScore excess +0,1086) y ofrece 4,2682 B/tok de media aritmética en 15 conjuntos de texto, lo que reduce la longitud de secuencia y el coste de entrenamiento frente a alternativas de 32K.
- Servicio de inferencia con llama.cpp: el parche upstream incluido permite exportar a GGUF con `tokenizer.ggml.pre = "slayer-v11.1-plus-a"` y usar el array `tokenizer.ggml.slayer_pathpiece_scores_f64`, logrando paridad bit-exacta con la implementación de referencia en Rust.
- Pipelines de código en producción: la tokenización de indentación LF/CRLF para Python y Go, junto con el pegamento estructural de JSON, permite procesar código y configuraciones sin blowups de latencia en líneas largas.
- Tool calling y agentes: los tokens especiales de tool-call/result y de span no confiable permiten separar texto de usuario o web de las llamadas a herramientas, con protección contra inyección de roles mediante `split_special_tokens=True`.
- Procesamiento de JSON minificado de una sola línea: el techo de 256 bytes por pre-token y la latencia O(N) evitan el comportamiento cuadrático que sufren tokenizadores BPE convencionales en documentos JSON de gran tamaño.
- Aplicaciones multilingües europeas: la cobertura de pl, en, de, fr y es con un único vocabulario de 65.536 entradas simplifica el despliegue de sistemas que atienden a varios mercados sin tokenizadores separados.
- Repositorios de código y análisis de ficheros: los tokens de repositorio/fichero y FIM facilitan tareas de completado de código y navegación de repositorios en pipelines de CI/CD.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---:|---|
| Media aritmética (15 conjuntos de texto) | 4,2682 B/tok | 100% lossless en 15/15 benchmarks de texto (incl. NFD) |
| Media armónica H_15 (15 conjuntos de texto) | 4,1967 B/tok | Media armónica de longitud de secuencia física |
| Coste modelado (~USD, 100B tokens base-equivalentes) | 623,48 USD | Modelo de coste solo por compresión frente al ancla de 32K (793,46 USD) |
| TrueFLOP modelado (1B, 100B) | 662,45 USD | Incluye FLOPs de cabeza V * d_model (d = 2048) |
| TrueFLOP modelado (7B, 1T) | 41.419,35 USD | Incluye FLOPs de cabeza V * d_model (d = 4096) |
| MorphScore excess polaco (morfologia_pl) | +0,1086 | Preservado por la etapa 1 con límites de palabra |
| Solapamiento con fuentes del leaderboard público | 0/16 | Corpus descontaminado de 200 MB (0 colisiones de 13-gramas) |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un tokenizador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica; el rendimiento medido es single-thread en CPU (C++ `libllama.so`).
- Cabe en cualquier consumer GPU o CPU: el vocabulario de 65.536 entradas y el array de puntuaciones FLOAT64 son de tamaño reducido.
- Opciones de despliegue: Hugging Face `transformers` (`AutoTokenizer`), librería `tokenizers` (Rust), implementación de referencia en Python, implementación en C# (.NET 10) y C++ vía `llama.cpp` con el parche `slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch`.
- Latencia y throughput: 48,87 MB/s single-thread en C++ para JSON minificado de 6 KB más código de una línea de 8 KB; 66,07 MB/s en las cuatro pruebas de una sola línea de al menos 4 KB; 12,35 MB/s en la mezcla de 15 dominios.

## Comparativa con modelos similares

| Tokenizador | Entradas | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Slayer Tokenizer v11.1 64K PathPiece | 65.536 | pl, en, de, fr, es, código, matemáticas | apache-2.0 | tokenizer.json, GGUF | PathPiece Unigram, techo de 256 bytes, paridad en 4 motores |
| Tokenizadores BPE convencionales de 64K | ~64.000 | variable | variable | tokenizer.json | Sin techo de bytes por pre-token; riesgo de blowup cuadrático en JSON de una línea |
| Tokenizadores de 32K (ancla del leaderboard) | ~32.000 | variable | variable | tokenizer.json | Menor compresión (793,46 USD modelados frente a 623,48 USD) |

No se dispone de datos de otros tokenizadores comparables en la información proporcionada; los datos de la fila de 32K provienen del modelo de coste del propio autor.

## Limitaciones y advertencias

- El coste FLOP modelado no es un USD-to-BPB neural empírico: las cifras en dólares son modelos analíticos derivados de la compresión bytes-por-token y de la contabilidad `6 * (N_body + V * d_model) * D`; la validación neural empírica de bits-per-byte por dólar de GPU no se ha medido para v11.1.
- Estado exploratorio del perfil de 16 columnas del leaderboard: los resultados son preliminares y no constituyen una validación neural completa.
- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas; es únicamente un componente de tokenización.
- No se añade BOS/EOS automáticamente, lo que requiere gestión explícita en los pipelines de entrenamiento e inferencia.
- El texto no confiable debe tokenizarse con `split_special_tokens=True` (o `encode_special_tokens = True` en `tokenizers` >= 0.20) para evitar que literales como `<|im_start|>` se conviertan en tokens de control.
- La cobertura lingüística se limita a pl, en, de, fr y es; otros idiomas no están optimizados y pueden producir secuencias más largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera del corpus de entrenamiento.
- El parche de llama.cpp debe aplicarse para obtener paridad bit-exacta en C++; sin él, el comportamiento puede diferir del resto de motores.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-64k-pathpiece
- Parche upstream de llama.cpp incluido en el repositorio: `llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch`
- Leaderboard Slayer of Tokenizers: no disponible como enlace directo en la información proporcionada
