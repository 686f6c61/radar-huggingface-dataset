# SlayerLab/slayer-tokenizer-v11.1-128k-bpe

## Resumen

Slayer Tokenizer v11.1 es un tokenizador byte-level BPE de dos etapas (Two-Stage SuperBPE) desarrollado por SlayerLab para el proyecto Slayer of Tokenizers. No es un modelo de lenguaje, sino el componente de tokenizacion que se situaria por debajo de un LLM: convierte texto y codigo en secuencias de IDs. Su objetivo declarado es mejorar la compresion (bytes por token) en polaco, ingles, aleman, frances y espanol, ademas de codigo, matematicas y esquemas JSON de tool calling, manteniendo una decodificacion sin perdida.

El vocabulario tiene 131.072 entradas: 256 bytes base, 95.744 merges de etapa 1 con limite de palabra, 34.816 merges de etapa 2 que permiten fusiones acotadas entre palabras y sintaxis, y 256 tokens especiales reservados. La innovacion principal es un limite duro de 256 bytes UTF-8 por pre-token, lo que evita el crecimiento cuadratico de latencia en lineas largas (JSON minificado, codigo en una sola linea).

Es relevante ahora porque propone un tokenizador multilingue con soporte nativo de tokens de tool calling, modo de razonamiento y spans no confiables, con paridad bit a bit verificada entre Rust, Python, C# y C++ (llama.cpp). La licencia es Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE de dos etapas (Two-Stage SuperBPE) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | pl, en, de, fr, es (mas codigo, matematicas y JSON) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (Hugging Face tokenizers); parche para llama.cpp |
| Tamano de vocabulario | 131.072 entradas (256 bytes base + 95.744 merges etapa 1 + 34.816 merges etapa 2 + 256 especiales) |
| Limite por pre-token | <= 256 bytes UTF-8 (objetivo interno <= 244) |
| Tokens especiales | IDs 65280-65535 (eot, bos, pad, im_start/im_end, FIM, think, tool-call, untrusted-span, repo/file, reservados) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tokenizador sigue un curriculum de dos etapas. La etapa 1 (95.744 merges, 73,5 % del total) aplica BPE estrictamente limitado por fronteras de palabra, preservando las raices morfologicas del polaco (exceso de MorphScore de +0,0597). La etapa 2 (34.816 merges, 26,5 %, variante +A) permite fusiones acotadas entre palabras y pegamento sintactico como `{"name": "`, `", "` o `):`, ademas de agrupacion de digitos de 1 a 3 de derecha a izquierda, fusion de indentacion LF y CRLF en Python y Go, y proteccion de emojis astrales. Cada pieza queda limitada a 256 bytes UTF-8, lo que garantiza latencia O(N) en el peor caso.

El corpus de entrenamiento es de 200 MB (200.000.000 bytes) con licencias SPDX permisivas y PII depurada: 32 % polaco (64 MB, con un 20 % de mezcla NFD), 38 % ingles, aleman, frances y espanol, y 30 % codigo, esquemas JSON/YAML de herramientas y FineMath. El autor afirma cero colisiones de 13-gramas contra los 16 conjuntos publicos del leaderboard Slayer of Tokenizers. La decodificacion es BPE determinista con cola de prioridad sobre la tabla de merges de dos etapas. No se menciona entrenamiento neuronal ni RLHF, ya que no es un modelo de lenguaje.

## Capacidades

- Tokenizacion byte-level sin perdida de UTF-8 (100 % de detokenizacion verificada segun el autor).
- Compresion multilingue en polaco, ingles, aleman, frances y espanol.
- Manejo de codigo, matematicas (FineMath) y esquemas JSON/YAML de tool calling.
- Tokens especiales para tool calling y resultados de herramientas (IDs 65290-65293).
- Tokens de modo de razonamiento (etiquetas think, IDs 65288-65289).
- Tokens para spans no confiables (IDs 65294-65295) que permiten aislar texto de usuario o web.
- Tokens FIM (fill-in-the-middle) para completado de codigo (IDs 65285-65287).
- Tokens de repositorio y fichero (IDs 65296-65298).
- Paridad bit a bit entre Rust, Python, C# y C++ (llama.cpp) verificada sobre 83 documentos y pruebas de fuzzing.
- No anade BOS/EOS automaticamente.

## Casos de uso

- Preprocesado de corpus multilingue europeo: el tokenizador cubre polaco, ingles, aleman, frances y espanol con un unico vocabulario, lo que simplifica pipelines de entrenamiento que antes requerian tokenizadores separados por idioma.
- Entrenamiento de LLM con contexto largo: al limitar cada pre-token a 256 bytes, la longitud de secuencia fisica se mantiene acotada y predecible, lo que reduce el coste de atencion en documentos con lineas muy largas.
- Serializacion de tool calling: los tokens especiales dedicados a llamadas y resultados de herramientas permiten marcar de forma explicita los limites de una llamada dentro de la secuencia, util en agentes que encadenan pasos.
- Aislamiento de texto no confiable: los tokens de untrusted-span permiten delimitar contenido de usuario o web y evitar inyecciones de tokens de control en aplicaciones de agentes.
- Completado de codigo en editores: los tokens FIM permiten entrenar o usar modelos de autocompletado con relleno en medio, y la fusion de indentacion LF/CRLF preserva la estructura de Python y Go.
- Procesamiento de JSON minificado en produccion: la cota de 256 bytes evita el crecimiento cuadratico de latencia en cargas utiles de una sola linea, relevante en APIs que reciben JSON compacto.
- Integracion en llama.cpp: el parche incluido y el mapeo automatico a `tokenizer.ggml.pre = "slayer-v11.1-plus-a"` permiten usar el tokenizador en despliegues C++ con throughput medido de 22,69 MB/s en JSON minificado de 6 KB.

## Benchmarks y rendimiento

El autor publica un perfil exploratorio sobre 16 conjuntos publicos del leaderboard Slayer of Tokenizers. No son resultados de benchmarks de modelos de lenguaje, sino metricas de compresion del tokenizador.

| Metrica | Valor | Notas |
|---|---:|---|
| Media aritmetica (15 conjuntos de texto) | 4,6041 B/tok | 100 % sin perdida en 15/15, incluido NFD |
| Media armonica H_15 (15 conjuntos de texto) | 4,5110 B/tok | Media armonica de longitud fisica de secuencia |
| Coste modelado (100B tokens base) | 580,05 USD | Modelo solo de compresion frente ancla 32K (793,46 USD) |
| TrueFLOP(1B, 100B) modelado | 688,80 USD | Incluye FLOPs de cabeza V*d_model (d=2048) |
| TrueFLOP(7B, 1T) modelado | 39.984,03 USD | Incluye FLOPs de cabeza V*d_model (d=4096) |
| Exceso MorphScore polaco | +0,0597 | Preservado por etapa 1 |
| Solapamiento con fuentes del leaderboard | 0/16 | Corpus de 200 MB sin colisiones de 13-gramas |
| Throughput C++ single-thread (JSON minificado 6 KB + codigo 8 KB) | 22,69 MB/s | libllama.so |
| Throughput C++ single-thread (probes de una linea >= 4 KB) | 30,79 MB/s | Cuatro probes |
| Throughput C++ single-thread (mezcla dev de 15 dominios) | 5,40 MB/s | Mezcla de desarrollo |

## Requisitos de hardware

- No aplica VRAM de inferencia: es un tokenizador, no un modelo neuronal. El coste es de CPU y memoria del proceso.
- El tokenizador puede ejecutarse en cualquier CPU moderna; el autor reporta throughput single-thread de 22,69 MB/s en C++ con llama.cpp sobre JSON minificado.
- Cabe en cualquier GPU consumer o incluso en entornos sin GPU; no requiere aceleracion.
- Opciones de despliegue: libreria `transformers` (AutoTokenizer), libreria `tokenizers` (Rust), implementacion de referencia en C# (.NET 10) y C++ via llama.cpp con el parche incluido.
- Latencia: O(N) en el peor caso gracias a la cota de 256 bytes por pre-token; el autor no publica percentiles de latencia.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Limite por pre-token | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Slayer Tokenizer v11.1 128K BPE | 131.072 | pl, en, de, fr, es | <= 256 bytes UTF-8 | Apache 2.0 | Hugging Face + parche llama.cpp |
| Tokenizador Llama 3 | 128.256 | multilingue amplio | no disponible | Llama 3 Community License | Hugging Face |
| Tokenizador Qwen2.5 | 151.643 | multilingue amplio | no disponible | Apache 2.0 | Hugging Face |
| Tokenizador GPT-4 (tiktoken cl100k) | 100.256 | multilingue | no disponible | MIT (libreria) | Repositorio OpenAI |

No se dispone de datos publicos de compresion comparables entre estos tokenizadores en la informacion proporcionada, por lo que la comparacion se limita a tamano de vocabulario, idiomas y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas. Solo tokeniza.
- Las cifras en USD y TrueFLOP son modelos analiticos, no medidas empiricas de bits-per-byte por dolar GPU; el autor lo indica explicitamente.
- El perfil de leaderboard es exploratorio y la refinacion de la etapa 2 (+A) se selecciono mediante ablaciones sobre un conjunto dev disjunto de 15 MB, no sobre validacion neural.
- El repositorio registra 0 descargas y 0 likes, lo que indica adopcion nula y ausencia de validacion independiente.
- Cobertura limitada a cinco idiomas europeos; no se declara soporte para otras lenguas.
- Los tokens especiales reservados (65299-65535) deben gestionarse con cuidado para no colisionar con texto de usuario; la model card recomienda `split_special_tokens=True` en texto no confiable.
- No anade BOS/EOS automaticamente, lo que puede provocar errores en pipelines que asumen ese comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero el parche de llama.cpp debe revisarse por compatibilidad con la version upstream utilizada.
- El SHA-256 del tokenizer.json y del parche se publican para verificacion de integridad; conviene comprobarlos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v11.1-128k-bpe
- Parche llama.cpp incluido en el repositorio: `llamacpp/slayer-pretypes-v11_1-bpe-and-pathpiece-upstream.patch`
- Leaderboard Slayer of Tokenizers: no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
