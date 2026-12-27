# strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4 es una cuantización en formato GGUF (Q4) del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, preparada por el usuario strangelab para su uso con llama.cpp y llama-server. El paquete incluye decodificador y proyector de audio, con un total de 83.901.440 parámetros y un tamaño de repositorio de 0,3 GB, lo que permite transcripción local en equipos con recursos limitados, incluidos Apple Silicon.

El modelo resuelve el problema de la transcripción de voz a texto multilingüe (14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) en entornos locales, sin depender de APIs externas. Su relevancia actual radica en que ofrece una alternativa compacta (259 MB para el par decodificador Q4_K y proyector) con tiempos de petición en caliente de unos 215 ms en Apple M4, lo que lo hace adecuado para aplicaciones de escritorio, asistentes personales y pipelines de transcripción de bajo coste.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de transcripción de voz; el paquete GGUF incluye decodificador y proyector de audio) |
| Parametros totales | 83.901.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (Q4_K) y Q8_0 (referenciados en los benchmarks del autor) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano en la información proporcionada. Se trata de un modelo de reconocimiento automático de voz (ASR) que en el paquete GGUF se distribuye como un par de decodificador y proyector de audio, lo que sugiere una arquitectura de tipo encoder-decoder o similar con un proyector que transforma características de audio en tokens para el decodificador.

Tampoco se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor de la cuantización ha realizado evaluaciones propias sobre FLEURS, HCRC Map Task, Earnings22 y LibriSpeech, pero no se detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en 14 idiomas.
- Reconocimiento automático de habla (ASR) para audio mono.
- Soporte de entrada de audio en formato WAV y MP3 (según los benchmarks del autor, ambos formatos devuelven texto correctamente en 40 de 40 peticiones en LibriSpeech).
- Integración con llama-server y llama.cpp, lo que permite despliegue local y compatibilidad con endpoints.
- Capacidad de procesamiento por lotes de clips de audio (evaluado con 240 clips en FLEURS y 341 clips en Earnings22).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; el modelo está orientado exclusivamente a transcripción.

## Casos de uso

- Transcripción local de reuniones y llamadas: el modelo puede procesar audio de conversaciones (evaluado en Earnings22 con 6 llamadas y 341 clips) con una tasa de error de palabras del 6,55 % en Q4_K, lo que lo hace adecuado para generar actas o resúmenes en entornos de escritorio sin enviar datos a la nube.
- Subtitulado y transcripción de contenido audiovisual en 14 idiomas: al soportar idiomas como español, francés, alemán, japonés o coreano, puede usarse para generar subtítulos automáticos en plataformas de vídeo o podcasts, con la ventaja de ejecutarse en local.
- Asistentes de voz en aplicaciones de escritorio: con tiempos de petición en caliente de ~215 ms en Apple M4 y un tamaño de 259 MB, es viable integrarlo en aplicaciones nativas de macOS o Linux para dictado y comandos por voz.
- Pipeline de transcripción de atención al cliente: el modelo puede transcribir grabaciones de llamadas para su posterior análisis de sentimiento o extracción de entidades, gracias a su licencia Apache 2.0 que permite uso comercial sin restricciones.
- Accesibilidad y dictado para personas con discapacidad: al ejecutarse en hardware consumer (Apple Silicon, CPU), permite ofrecer funcionalidades de dictado por voz en aplicaciones de accesibilidad sin depender de servicios externos.
- Investigación en ASR y evaluación de cuantizaciones: el paquete incluye benchmarks comparativos entre Q4_K y Q8_0, lo que lo convierte en una referencia útil para estudiar el impacto de la cuantización en la tasa de error de palabras en tareas de transcripción.
- Transcripción de audio en entornos con privacidad estricta: al no requerir conexión a internet ni APIs de terceros, es adecuado para sectores como salud o legal donde el audio no puede salir de la infraestructura local.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor de la cuantización (no verificados de forma independiente):

| Dataset | Metrica | Q4_K | Q8_0 |
|---|---|---|---|
| FLEURS test (240 clips, 5613 palabras, EN/ES/PL/DE) | WER (%) | 4,26 | 4,06 |
| FLEURS test | Ediciones de palabras | 239 | 228 |
| FLEURS test | Tiempo mediano en caliente en Apple M4 (ms) | 215,21 | 211,22 |
| HCRC Map Task (24 clips, 1753 palabras, EN) | WER (%) | 22,65 | 22,53 |
| HCRC Map Task | Ediciones de palabras | 397 | 395 |
| Earnings22 Cleaned AA (341 clips, 16305 palabras, EN) | WER (%) | 6,55 | 6,70 |
| Earnings22 Cleaned AA | Ediciones de palabras | 1068 | 1092 |
| Earnings22 Cleaned AA | Coincidencias de nombres alineados (de 99) | 41 | 41 |
| LibriSpeech test-clean (40 clips, 829 palabras, EN) | Ediciones de palabras WAV | 27 | No disponible |
| LibriSpeech test-clean | Ediciones de palabras MP3 | 29 | No disponible |
| LibriSpeech test-clean (whisper.el, 80 archivos, 1731 palabras) | Ediciones de palabras | 39 | No disponible |
| LibriSpeech test-clean (whisper.el) | Tiempo mediano de inserción (ms) | 187,5 | No disponible |

Tamaños de artefactos: decodificador y proyector Q4_K = 258.938.592 bytes (~259 MB); Q8_0 = 437.836.384 bytes (~438 MB).

## Requisitos de hardware

- VRAM estimada: aproximadamente 259 MB para el par decodificador y proyector en Q4_K, y ~438 MB en Q8_0. Con overhead de llama-server, el consumo total de memoria es inferior a 1 GB.
- GPU recomendadas: no se especifican GPU dedicadas; los benchmarks se han realizado en Apple M4 (Apple Silicon). Por el tamaño, cabe en cualquier GPU consumer con al menos 1 GB de VRAM libre (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en Apple Silicon.
- Opciones de despliegue: llama.cpp y llama-server (versiones b13368 y b13494 citadas en los benchmarks). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: en Apple M4, tiempo mediano en caliente de 215,21 ms (Q4_K) y 211,22 ms (Q8_0) por petición en FLEURS; 187,5 ms de mediana de inserción por archivo en whisper.el con Q4_K. No se dispone de datos de throughput (tokens/s) ni de latencia en GPU dedicada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona una comparación con el paquete oficial de ggml-org (cohere-transcribe-2.0-nano-GGUF), indicando que esta cuantización ahorra 179 MB respecto al decodificador Q4_K_M y encoder de audio Q8_0 oficiales, pero no se ofrecen datos de rendimiento de ese paquete oficial para una comparativa completa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano Q4 (este) | 83,9 M | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Cohere-Transcribe-2.0-Nano oficial (ggml-org) | No disponible | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks declarados por el autor no están verificados de forma independiente (`verified: false` en el model-index).
- El WER en HCRC Map Task es elevado (22,65 % en Q4_K), lo que indica un rendimiento degradado en diálogos espontáneos con solapamiento o ruido, en comparación con audio limpio (4,26 % en FLEURS).
- En Earnings22, la tasa de acierto de nombres propios es baja: 41 coincidencias de 99 menciones en la lista fija, lo que sugiere dificultades con entidades nombradas y jerga específica de dominio.
- En las pruebas con whisper.el, las peticiones con opciones "Recommended", "Preserve Audio" y "Smallest" devolvieron texto en 0 de 40 casos, lo que indica problemas de compatibilidad con ciertas configuraciones del cliente.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación en transcripción (por ejemplo, inserción de texto no presente en el audio) ni limitaciones de longitud de contexto.
- La cuantización Q4_K introduce una degradación mínima frente a Q8_0 en FLEURS (4,26 % vs 4,06 % WER) y en Earnings22 (6,55 % vs 6,70 % WER, donde Q4_K es ligeramente mejor), pero el impacto en otros dominios no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base CohereLabs/cohere-transcribe-2.0-nano por si existieran condiciones adicionales no reflejadas en esta ficha.
- El modelo está orientado exclusivamente a transcripción; no debe esperarse razonamiento, generación de texto libre ni otras capacidades de un LLM general.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Paquete oficial GGUF de ggml-org (referenciado en la model card): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/5f9f904d20e6f5184dbf8458400d4
