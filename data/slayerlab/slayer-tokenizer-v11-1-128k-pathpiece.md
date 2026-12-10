# SlayerLab/slayer-tokenizer-v11.1-128k-pathpiece

## Resumen

Slayer Tokenizer v11.1 es un tokenizador byte-level de tipo PathPiece (Shortest-Path Unigram) desarrollado por SlayerLab, disenado para segmentar texto en polaco, ingles, aleman, frances, espanol, codigo, matematicas y esquemas JSON de tool calling. No es un modelo de lenguaje: es un componente de tokenizacion que se integra en la libreria `transformers` y que implementa una segmentacion por camino minimo sobre una lattice Unigram con 131.072 entradas.

El vocabulario se compone de 256 bytes base, 95.744 merges de etapa 1 con frontera estricta de palabra (preservando raices morfologicas del polaco), 34.816 merges de etapa 2 que permiten pegamento sintactico entre palabras y estructuras de codigo/JSON, y 256 tokens especiales reservados en los IDs 65280-65535. La innovacion principal es el limite duro de 256 bytes UTF-8 por pre-token, lo que garantiza latencia O(N) en el peor caso e inmunidad a la explosion cuadratica en lineas JSON minificadas.

Su relevancia actual reside en que aborda dos problemas practicos de los tokenizadores BPE convencionales: la fragmentacion excesiva de texto polaco con morfologia rica y el comportamiento patologico ante lineas largas sin espacios. Ademas, ofrece paridad bit-exacta verificada entre cuatro implementaciones (Rust, Python, C# y C++ via `llama.cpp`) y un perfil de compresion de 4,69 bytes por token en media aritmetica sobre 15 conjuntos de texto publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level PathPiece (Shortest-Path Unigram) sobre lattice Viterbi |
| Parametros totales | no aplica (tokenizador, no modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a tokenizadores) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | pl, en, de, fr, es (mas codigo, matematicas y JSON) |
| Licencia | apache-2.0 |
| Formato de pesos | `tokenizer.json` (HuggingFace Unigram); export GGUF con `tokenizer.ggml.pre = "slayer-v11.1-plus-a"` |

| Parametro adicional | Valor |
|---|---|
| Tamano de vocabulario | 131.072 entradas (256 bytes base + 95.744 merges etapa 1 + 34.816 merges etapa 2 + 256 especiales) |
| Limite por pre-token | <= 256 bytes UTF-8 (objetivo interno <= 244) |
| Corpus de entrenamiento | 200.000.000 bytes, SPDX permisivo, PII depurado |
| Composicion del corpus | 32,0% polaco (64 MB, 20% NFD), 38,0% en+de+fr+es, 30,0% codigo + JSON/YAML + FineMath |
| SHA-256 de `tokenizer.json` | `5cfca8a039ec6c009372a82d1f582ccddf6dc057e8f3709ee587f9cfcdd2208c` |
| SHA-256 del patch `llama.cpp` | `fdbb35ee073bd61839a86dd90358adda486262e78e4e01f5d5486becfdb44462` |
| Tokens especiales | 65280-65535 (`<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, FIM, think, tool-call/result, untrusted-span, repo/file, reservados) |
| BOS/EOS automatico | no (no se anade automaticamente) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El tokenizador se serializa como una lattice `Unigram` de HuggingFace con puntuaciones exactas `-1.0 - 1e-8 * ln(id + 1)`, lo que implementa segmentacion por camino minimo (Viterbi) que minimiza el numero de tokens sobre el vocabulario v11.1. El entrenamiento sigue un curriculum de dos etapas: la etapa 1 (95.744 merges, 73,5% del total) aplica BPE estrictamente acotado a fronteras de palabra para preservar las raices morfologicas del polaco (exceso de MorphScore de +0,1141); la etapa 2 (34.816 merges, 26,5%) anade regex de sintaxis y multi-palabra acotada para permitir pegamento estructural como `{"name": "`, `", "` o `):` dentro de una misma linea, manteniendo agrupacion de digitos de 1-3 de derecha a izquierda, fusion de indentacion LF/CRLF en Python/Go y seguridad para emoji astral.

El corpus de entrenamiento es de 200 MB con licencias SPDX permisivas y PII depurada, verificado con cero colisiones de 13-gramas contra los 16 conjuntos de evaluacion publicos del leaderboard Slayer of Tokenizers (solapamiento 0/16). La validacion incluye paridad bit-exacta de secuencias de `token_id` en 293 documentos de prueba y sondas de fuzzing adversarial entre Rust (`tokenizers`), Python (encoder de referencia), C# (.NET 10) y C++ (`llama.cpp` via `libllama.so`), con detokenizacion UTF-8 100% sin perdidas. Para PathPiece en GGUF se requiere exportar la matriz de puntuaciones `FLOAT64` bajo `tokenizer.ggml.slayer_pathpiece_scores_f64` y aplicar el patch upstream incluido, que implementa un DP Viterbi sobre Trie de bytes crudos sin asignaciones en `src/llama-vocab.cpp`.

## Capacidades

- Segmentacion byte-level sin perdidas de texto en polaco, ingles, aleman, frances y espanol, con manejo explicito de formas NFD.
- Tokenizacion de codigo fuente (Python, Go y otros) con fusion de indentacion LF y CRLF.
- Tokenizacion de esquemas JSON/YAML de tool calling, con pegamento estructural de claves y separadores.
- Tokenizacion de expresiones matematicas (corpus FineMath).
- Limite duro de 256 bytes UTF-8 por pre-token, con latencia O(N) en el peor caso.
- Modo de tratamiento seguro de texto no confiable: `split_special_tokens=True` en `transformers` y `encode_special_tokens = True` en `tokenizers` >= 0.20 para que cadenas literales como `<|im_start|>` se traten como texto plano.
- Conjunto de tokens especiales para chat (`<|im_start|>`, `<|im_end|>`), FIM, modo think (`<|think_start|>`, `<|think_end|>`), tool calling, spans no confiables y referencias a repositorio/fichero.
- No anade BOS/EOS automaticamente, lo que deja el control de la plantilla al pipeline.
- Compatibilidad con `endpoints_compatible` segun los tags del repositorio.

## Casos de uso

- Procesamiento de lenguaje natural en polaco: el tokenizador preserva raices morfologicas gracias a la etapa 1 con frontera de palabra, lo que reduce la fragmentacion de palabras con declinaciones y prefijos respecto a tokenizadores BPE genericos y mejora la relacion bytes/token en corpus polacos.
- Pipelines de codigo en produccion: la fusion de indentacion LF/CRLF y el limite de 256 bytes por pre-token permiten tokenizar ficheros fuente y diffs sin picos de latencia, integrándose en herramientas de analisis estatico o de autocompletado.
- Servidores de tool calling con JSON: el pegamento sintactico de etapa 2 reduce el numero de tokens en esquemas JSON y llamadas a funciones, lo que abarata el coste por peticion en agentes que emiten JSON estructurado.
- Defensa frente a inyeccion de tokens: el modo de tratamiento literal de cadenas especiales permite tokenizar texto de usuario, herramientas o web sin que cadenas como `<|im_start|>` se conviertan en tokens de control, un requisito habitual en sistemas con prompt no confiable.
- Procesamiento de JSON minificado: el limite duro por pre-token evita la explosion cuadratica que sufren algunos tokenizadores ante lineas largas sin espacios; el rendimiento medido en C++ de un solo hilo es de 47,48 MB/s en probes de JSON minificado de 6 KB y codigo de una linea de 8 KB.
- Despliegue en `llama.cpp` con paridad multi-motor: el patch upstream y la exportacion GGUF con la matriz de puntuaciones `FLOAT64` permiten servir el tokenizador en C++ obteniendo las mismas secuencias de IDs que en Rust, Python y C#, lo que simplifica la validacion cruzada en produccion.
- Investigacion en tokenizacion multilingue: la composicion controlada del corpus (32% polaco, 38% en+de+fr+es, 30% codigo/matematicas) y la verificacion de cero colisiones de 13-gramas lo hacen util como linea base descontaminada en estudios comparativos de compresion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Media aritmetica (15 conjuntos de texto) | 4,6909 B/tok | 100% sin perdidas en 15/15, incluye NFD |
| Media armonica H_15 (15 conjuntos de texto) | 4,5961 B/tok | Media armonica de longitud fisica de secuencia |
| Coste modelado ~USD (100B tokens base-equivalentes) | 569,31 USD | Modelo de coste solo compresion frente a ancla 32K (793,46 USD) |
| TrueFLOP(1B, 100B) modelado | 676,03 USD | Incluye FLOPs de cabeza `V * d_model` (d = 2048, `6 * N * D`) |
| TrueFLOP(7B, 1T) modelado | 39.243,20 USD | Incluye FLOPs de cabeza `V * d_model` (d = 4096) |
| Exceso de MorphScore polaco (`morfologia_pl`) | +0,1141 | Preservado por etapa 1 (73,5% de merges) |
| Solapamiento con fuentes del leaderboard | 0/16 | Corpus descontaminado, 0 colisiones de 13-gramas |
| Throughput C++ un hilo (`libllama.so`, JSON 6KB + codigo 8KB) | 47,48 MB/s | Probes de una linea >= 4 KB: 50,86 MB/s |
| Throughput C++ un hilo (mezcla dev de 15 dominios) | 9,03 MB/s | Medicion de un solo hilo |
| Paridad entre motores | 0 discrepancias | 293 documentos + fuzzing; 3/3 sondas de inyeccion de rol con `--no-parse-special` |
| Detokenizacion UTF-8 | 100,0% sin perdidas | Verificado en las cuatro implementaciones |

No se han publicado resultados de benchmarks neuronales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; el tokenizador no requiere GPU para funcionar. El fichero `tokenizer.json` es de orden de megabytes (vocabulario de 131.072 entradas con puntuaciones).
- GPU recomendadas: no aplica para el tokenizador en si; las GPU (A100, H100, RTX 4090, etc.) son relevantes solo para el modelo de lenguaje que consuma estos IDs.
- Compatibilidad con GPU de consumo: irrelevante para el tokenizador; cualquier CPU moderna puede ejecutarlo.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), `tokenizers` (Rust/Python), implementacion de referencia en C# (.NET 10), y `llama.cpp` (`libllama.so` y `llama-tokenize`) con el patch upstream incluido y export GGUF.
- Latencia y throughput: en C++ de un solo hilo, 47,48 MB/s en probes de JSON minificado de 6 KB y codigo de una linea de 8 KB; 50,86 MB/s en todos los probes de una linea >= 4 KB; 9,03 MB/s en la mezcla dev de 15 dominios. Latencia O(N) garantizada por el limite de 256 bytes por pre-token.
- Memoria: el DP Viterbi sobre Trie de bytes crudos en `llama.cpp` se describe como zero-malloc.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Limite por pre-token | Licencia | Formatos |
|---|---:|---|---|---|---|
| Slayer Tokenizer v11.1 128K PathPiece | 131.072 | pl, en, de, fr, es + codigo/mates/JSON | <= 256 bytes UTF-8 | apache-2.0 | `tokenizer.json`, GGUF |
| Tokenizadores BPE tipo Llama/GPT (referencia generica) | variable (32K-128K) | mayoritariamente ingles | sin limite duro documentado | variable | `tokenizer.json`, GGUF |
| Tokenizadores SentencePiece Unigram convencionales | variable | multilingue variable | sin limite duro documentado | variable | `tokenizer.model`, `tokenizer.json` |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de compresion (4,6909 B/tok de media aritmetica, 4,5961 B/tok de media armonica) y el exceso de MorphScore (+0,1141) son especificos de este tokenizador y no se acompanan de cifras equivalentes de otros sistemas.

## Limitaciones y advertencias

- El coste en USD y los TrueFLOP son modelos analiticos derivados de la compresion bytes/token y de la contabilidad `6 * (N_body + V * d_model) * D`; no son medidas empiricas de bits-per-byte por dolar de GPU, que no se han medido para v11.1.
- El perfil del leaderboard de 16 columnas se describe como exploratorio y ciego (Arm A == Arm B); no debe interpretarse como una validacion neural completa.
- La cobertura linguistica se limita a polaco, ingles, aleman, frances y espanol; otros idiomas no estan cubiertos de forma explicita.
- El uso con texto no confiable requiere activar `split_special_tokens=True` o `encode_special_tokens = True`; de lo contrario, cadenas literales con formato de token especial podrian interpretarse como tokens de control.
- No se anade BOS/EOS automaticamente; los pipelines deben gestionar la plantilla y los tokens de control de forma explicita.
- El despliegue en `llama.cpp` con PathPiece exige el patch upstream y la exportacion de la matriz de puntuaciones `FLOAT64` bajo `tokenizer.ggml.slayer_pathpiece_scores_f64`; sin ellos la segmentacion no sera equivalente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad documentada.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes si se redistribuye el artefacto.
- Al ser un tokenizador y no un modelo generativo, no aplican riesgos de alucinacion ni sesgos de generacion; los riesgos se limitan a la segmentacion y al tratamiento de tokens especiales.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-128k-pathpiece
- Patch upstream de `llama.cpp` incluido en el repositorio: `llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch`
- Leaderboard Slayer of Tokenizers: no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
