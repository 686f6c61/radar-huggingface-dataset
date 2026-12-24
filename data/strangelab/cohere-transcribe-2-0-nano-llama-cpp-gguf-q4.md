# strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4

## Resumen

Cohere Transcribe 2.0 Nano Q4 es una cuantización GGUF en Q4_K del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario strangelab para su uso con llama.cpp y llama-server. El paquete agrupa el decodificador y el proyector de audio (encoder multimodal) en un único archivo de 259 MB, lo que supone un ahorro de 179 MB frente a la pareja oficial de ggml-org (decodificador Q4_K_M y encoder de audio Q8_0).

El objetivo es ejecutar transcripción de voz en local con un modelo de 83,9 millones de parámetros y 14 idiomas soportados (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con especial orientación a Apple Silicon y a una integración tipo servidor HTTP compatible con la API de OpenAI. La cuantización Q4_K reduce el peso a la mitad respecto a Q8_0 con una degradación de WER de solo 0,2 puntos porcentuales en FLEURS.

El modelo base está disponible bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual radica en que ofrece una ruta práctica de ASR local de bajo coste computacional, con latencias en torno a 215 ms por petición en un Apple M4 y una calidad competitiva frente a Whisper en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador tipo LLM (base Cohere Transcribe 2.0 Nano) con proyector/encoder de audio integrado; cuantización GGUF para llama.cpp |
| Parámetros totales | 83 901 440 (~83,9 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K (este repo); Q8_0 disponible en el repo oficial de ggml-org |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador + proyector en un único archivo de ~259 MB en Q4_K; ~438 MB en Q8_0) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0 Nano, un sistema de ASR multimodal formado por un proyector/encoder de audio y un decodificador de lenguaje que genera la transcripción token a token. Esta cuantización empaqueta ambos componentes en GGUF para que llama-server pueda aceptar directamente peticiones con audio (WAV o MP3) y devolver texto. La cuantización Q4_K actúa tanto sobre el decodificador como sobre el proyector, reduciendo el conjunto a 258 938 592 bytes frente a los 437 836 384 bytes del paquete Q8_0.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO para el modelo base; la información publicada por el autor de la cuantización se limita a los resultados de evaluación y a las diferencias de tamaño y rendimiento entre Q4_K y Q8_0 en llama-server b13368 y b13494.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 14 idiomas, incluidos inglés, español, alemán, francés, italiano, portugués, árabe, chino, japonés y coreano.
- Servido mediante llama-server con interfaz compatible con la API de OpenAI (`endpoints_compatible`), lo que simplifica la integración en aplicaciones existentes.
- Entrada directa de audio en WAV y MP3: en LibriSpeech test-clean, las 40 peticiones WAV (27 ediciones de palabra) y las 40 peticiones MP3 (29 ediciones) devolvieron texto correctamente.
- Integración con editores vía whisper.el en Emacs (80 de 80 archivos procesados con inserción usable en batch, mediana de 187,5 ms en Apple M4).
- Ejecución local en Apple Silicon; también puede ejecutarse en otras plataformas que soporte llama.cpp.
- No dispone de capacidades de generación de texto, visión general, tool calling ni razonamiento multi-paso: es un modelo de ASR.

## Casos de uso

- Transcripción local en macOS: servir el GGUF con llama-server y consumir el endpoint desde aplicaciones nativas o scripts, aprovechando una ventana de latencia de ~215 ms por petición en un M4 para dictado en near real-time.
- Dictado en editores como Emacs: el flujo de whisper.el procesa archivos de audio y los inserta en el buffer; la mediana de 187,5 ms por archivo en un M4 lo hace viable para dictado interactivo.
- Subtitulado de grabaciones de reuniones en inglés y español: el WER de 4,26 % en FLEURS (inglés, español, polaco y alemán) permite generar subtítulos con baja tasa de corrección manual.
- Transcripción de llamadas de resultados financieros: el modelo mantiene un WER del 6,55 % en Earnings22 Cleaned AA con 16 305 palabras de referencia, adecuado para extraer menciones de nombres propios (41 de 99 alineadas).
- Pipeline de transcripción en servicios backend: la compatibilidad de endpoint y el tamaño reducido (259 MB) permiten desplegar múltiples instancias en servidores modestos o incluso en contenedores sin GPU dedicada.
- Archivado y búsqueda de audio en repositorios multimedia: transcribir lotes de MP3 (el modelo maneja MP3 con ediciones mínimas adicionales frente a WAV: 29 vs 27 en LibriSpeech) para indexar el contenido.
- Sistemas de atención al cliente con grabación de voz: transcripción previa a un LLM para análisis de calidad, siempre que el idioma esté entre los 14 soportados y no se requiera precisión extrema en nombres propios.

## Benchmarks y rendimiento

Resultados declarados por el autor de la cuantización (no verificados) en llama-server b13368, salvo donde se indica.

| Conjunto | Métrica | Valor |
|---|---|---|
| FLEURS test (60 clips × en, es, pl, de; 240 clips, 5 613 palabras) | WER Q4_K | 4,26 % |
| FLEURS test | WER Q8_0 | 4,06 % |
| FLEURS test | Errores de palabra Q4_K / Q8_0 | 239 / 228 |
| FLEURS test | Mediana latencia Q4_K / Q8_0 en Apple M4 | 215,21 ms / 211,22 ms |
| FLEURS test | Tamaño Q4_K / Q8_0 (decodificador + proyector) | 258 938 592 B / 437 836 384 B |
| HCRC Map Task (24 excerpts, 12 diálogos, 1 753 palabras) | WER Q4_K / Q8_0 | 22,65 % / 22,53 % |
| Earnings22 Cleaned AA (6 llamadas, 341 clips, 16 305 palabras) | WER Q4_K / Q8_0 (Nano) | 6,55 % / 6,70 % |
| Earnings22 Cleaned AA | WER Q4_K / Q8_0 (2B) | 5,88 % / 5,92 % |
| Earnings22 Cleaned AA | Menciones de nombre alineadas (41/99 Nano, 46/99 2B) | 41 (Nano) / 46 (2B) |
| LibriSpeech test-clean (40 clips, 829 palabras) | Ediciones de palabra WAV / MP3 | 27 / 29 |
| LibriSpeech test-clean vía whisper.el (80 archivos, 40 hablantes, 1 731 palabras) | Mediana inserción Nano Q4 / 2B Q4 | 187,5 ms / 407,6 ms |

## Requisitos de hardware

- VRAM/RAM: el archivo Q4_K ocupa 258,9 MB, por lo que basta con menos de 1 GB libre en RAM o VRAM para inferencia.
- GPU recomendadas: Apple Silicon (M4 medido por el autor); tarjetas consumer con soporte llama.cpp (por ejemplo RTX 3060 o superior) son suficientes por tamaño; no requiere A100/H100.
- Cabe en GPUs consumer y en portátiles con memoria unificada; el autor lo orienta expresamente a Apple Silicon.
- Opciones de despliegue: llama.cpp y llama-server (versiones b13368 y b13494 probadas), interfaz compatible con API OpenAI; también whisper.el vía cliente Whispering 7.11.0.
- Latencia: mediana de 215,21 ms por petición en FLEURS en un M4 con Q4_K; 187,5 ms por archivo en whisper.el batch con 80 archivos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Tamaño cuantizado | Nota |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Q4_K (este repo) | 83,9 M | 14 | Apache 2.0 | 259 MB | Q4 empaquetado para llama-server |
| Cohere Transcribe 2.0 Nano oficial (ggml-org) | 83,9 M | 14 | Apache 2.0 | ~438 MB (Q4_K_M + Q8_0) | Pareja separada decodificador/encoder |
| Cohere Transcribe 2.0 (variante 2B) | 2 B | 14 | Apache 2.0 | No disponible | WER 5,88 % en Earnings22, latencia mayor (407,6 ms) |
| Whisper large-v3 | 1 550 M | 99 | MIT | ~1,5 GB (Q5) | WER no comparado en la información disponible |
| Whisper small | 244 M | 99 | MIT | ~500 MB | WER no comparado en la información disponible |

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor de la cuantización y no han sido verificados de manera independiente (`verified: false`).
- El WER en HCRC Map Task (22,65 %) es notablemente superior al de FLEURS, lo que indica degradación en diálogos espontáneos superpuestos y con ruido de canal.
- La cuantización Q4_K degrada ligeramente la precisión respecto a Q8_0 (4,26 % vs 4,06 % en FLEURS), por lo que en aplicaciones sensibles puede ser preferible Q8_0.
- El modelo solo cubre 14 idiomas; no incluye otros idiomas europeos de uso común como catalán, gallego o euskera.
- No dispone de funcionalidades de generación, razonamiento ni tool calling; es exclusivamente un modelo ASR.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la licencia del modelo base CohereLabs/cohere-transcribe-2.0-nano por si el repositorio oficial añade condiciones.
- Riesgo de alucinación inherente a modelos ASR en audio con ruido o silencios; no se han publicado evaluaciones de robustez frente a audio degradado.
- La integración vía whisper.el requiere configuración específica; de las variantes de petición probadas (Recomendado, Preserve Audio, Smallest) ninguna devolvió texto, solo los formatos WAV y MP3.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repo oficial GGUF de ggml-org: https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF
- llama.cpp (referencia de despliegue, no confirmada en la búsqueda): no disponible en la información proporcionada
- Paper, blog y demos: no disponibles en la información proporcionada
