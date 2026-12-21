# strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4 es una cuantización Q4_K en formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario strangelab para su uso con llama.cpp y llama-server. El paquete incluye el decodificador y el proyector de audio cuantizados, con un tamaño combinado de aproximadamente 259 MB, lo que permite ejecutar transcripción de voz completamente en local en hardware modesto, incluidos equipos Apple Silicon.

El modelo resuelve el problema de la transcripción offline multilingüe con una huella de memoria muy reducida: cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y está pensado para integrarse en servidores llama-server con una sola ranura y contexto de 2048 tokens. Su relevancia actual radica en que ofrece una alternativa ligera (259 MB frente a los 438 MB de la variante Q8_0) para despliegues embebidos, aplicaciones de escritorio y flujos de trabajo sin conexión.

El modelo base cuenta con 83.901.440 parámetros según los metadatos del Hub, y esta variante se distribuye bajo licencia Apache 2.0. El autor reporta resultados de WER en FLEURS, HCRC Map Task, Earnings22 y LibriSpeech, comparando las cuantizaciones Q4_K y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de transcripción de audio (decodificador + proyector de audio) en formato GGUF para llama.cpp |
| Parametros totales | 83.901.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración recomendada en llama-server, `-c 2048`) |
| Tipos de cuantizacion | Q4_K (esta variante); el autor compara con Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0-nano es un sistema de reconocimiento automático del habla compuesto por un decodificador y un proyector de audio. Esta variante GGUF empaqueta ambos componentes cuantizados a Q4_K, con un tamaño combinado de 258.938.592 bytes (aproximadamente 259 MB), frente a los 437.836.384 bytes (aproximadamente 438 MB) de la variante Q8_0. El paquete se ejecuta sobre llama.cpp a partir de la build b13368 o compatible, requiriendo ambos archivos GGUF en el servidor.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El autor indica que el par oficial (decodificador Q4_K_M y codificador de audio Q8_0) cometió menos errores en lecturas cortas, mientras que este par más pequeño cometió menos errores en seis llamadas de resultados financieros; no se observó mejora de velocidad en un Apple M4.

## Capacidades

- Transcripción automática del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución local y offline mediante llama.cpp y llama-server, sin dependencia de servicios en la nube.
- Soporte de audio en formato WAV y MP3 (el autor reporta 40/40 peticiones con texto en ambos formatos en LibriSpeech test-clean).
- Configuración de una sola ranura (`-np 1`) y contexto de 2048 tokens, con especificación del idioma por grabación corta.
- Compatibilidad con Apple Silicon (pruebas realizadas en Apple M4).
- Integración con endpoints compatibles (tag `endpoints_compatible`) y flujo conversacional (tag `conversational`).
- No se reportan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo procesa grabaciones de audio en WAV o MP3 con un consumo de memoria de 259 MB, adecuado para equipos de escritorio o portátiles donde no se quiere enviar audio a la nube.
- Subtitulado y actas de vídeo en varios idiomas: al cubrir 14 idiomas, puede generar transcripciones de contenido multilingüe especificando el idioma por segmento.
- Análisis de llamadas de resultados financieros: el autor evaluó el modelo en seis llamadas de Earnings22 con un WER del 6,55 % en Q4_K, lo que lo hace viable para extracción de menciones de nombres y resúmenes posteriores.
- Aplicaciones de escritorio con dictado por voz: el tamaño reducido permite empaquetar el modelo dentro de una app de escritorio en Apple Silicon con latencia mediana de 215 ms por petición en caliente.
- Pipelines de accesibilidad para sordera o hipoacusia: transcripción en tiempo casi real de audio grabado o transmitido, con despliegue en servidor llama-server local.
- Procesamiento por lotes de archivos de audio archivados: al no requerir GPU dedicada, puede ejecutarse en CPU para transcribir grandes volúmenes de grabaciones históricas.
- Prototipado de asistentes de voz en entornos sin conectividad: integración en dispositivos edge o entornos aislados donde no se permite tráfico saliente.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Dataset | Metrica | Q4_K | Q8_0 |
|---|---|---|---|
| FLEURS test (60 clips × 4 idiomas: en, es, pl, de; 5613 palabras) | WER (%) | 4,26 | 4,06 |
| FLEURS test | Errores de palabra | 239 | 228 |
| FLEURS test | Latencia mediana en caliente, Apple M4 (ms) | 215,21 | 211,22 |
| FLEURS test | Bytes decodificador + proyector | 258.938.592 | 437.836.384 |
| HCRC Map Task (24 extractos mono, 12 diálogos en inglés; 1753 palabras) | WER (%) | 22,65 | 22,53 |
| HCRC Map Task | Errores de palabra | 397 | 395 |
| Earnings22 Cleaned AA (6 llamadas, 341 clips, 16.305 palabras) | WER (%) | 6,55 | 6,70 |
| Earnings22 Cleaned AA | Errores de palabra | 1.068 | 1.092 |
| Earnings22 Cleaned AA | Menciones de nombre alineadas (de 99) | 41 | 41 |
| Earnings22 Cleaned AA (modelo 2B de referencia) | WER (%) | 5,88 | 5,92 |
| Earnings22 Cleaned AA (modelo 2B de referencia) | Menciones de nombre alineadas (de 99) | 46 | 46 |
| LibriSpeech test-clean (40 clips en inglés, 829 palabras) | Peticiones WAV con texto | 40/40 | — |
| LibriSpeech test-clean | Errores de palabra WAV | 27 | — |
| LibriSpeech test-clean | Peticiones MP3 con texto | 40/40 | — |
| LibriSpeech test-clean | Errores de palabra MP3 | 29 | — |

Notas del autor: el par oficial (Q4_K_M + Q8_0) cometió menos errores en lecturas cortas; este par más pequeño cometió menos errores en las seis llamadas de resultados financieros. No se observó mejora de velocidad en Apple M4. En LibriSpeech, las peticiones con configuración "Recommended", "Preserve Audio" y "Smallest" devolvieron texto en 0 de 40 casos, lo que indica que esas opciones no son compatibles con este par.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 259 MB para el par Q4_K (decodificador + proyector), más el overhead del servidor llama-server.
- GPU recomendadas: no se especifican; el autor probó en Apple M4 (Apple Silicon). Al ser un modelo de 84 M de parámetros, es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con más de 1 GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp (build b13368 o compatible) y llama-server con `-np 1 -c 2048`. Para Unsloth Studio, el autor recomienda usar la variante audio.cpp en su lugar.
- Latencia y throughput estimados: latencia mediana en caliente de 215,21 ms (Q4_K) y 211,22 ms (Q8_0) por petición en Apple M4 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS (en/es/pl/de) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano Q4_K (este) | 83,9 M | 2048 | 4,26 % | Apache 2.0 | GGUF en HF |
| Cohere-Transcribe-2.0-Nano Q8_0 | 83,9 M | 2048 | 4,06 % | Apache 2.0 | GGUF en HF |
| Cohere-Transcribe-2.0-Nano (oficial Q4_K_M + Q8_0) | 83,9 M | 2048 | no disponible | Apache 2.0 | GGUF en HF (ggml-org) |
| Modelo 2B de referencia (Earnings22) | ~2 B | no disponible | no disponible | no disponible | no disponible |

El autor indica que el par oficial cometió menos errores en lecturas cortas, mientras que esta variante Q4_K cometió menos errores en llamadas de resultados financieros (6,55 % frente a 5,88 % del modelo 2B en Earnings22). No se dispone de comparativas con otros sistemas ASR como Whisper en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en ASR el riesgo se manifiesta como inserciones o sustituciones de palabras, con WER de hasta 22,65 % en HCRC Map Task.
- Limitaciones de contexto o idioma: contexto de 2048 tokens y una sola ranura; el idioma debe especificarse por grabación corta. El rendimiento en conversaciones solapadas (HCRC Map Task) es notablemente peor que en lecturas (22,65 % frente a 4,26 %).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia.
- Caveats para producción: el autor advierte que el par oficial cometió menos errores en lecturas cortas; las opciones "Recommended", "Preserve Audio" y "Smallest" de llama-server devolvieron 0/40 transcripciones en LibriSpeech; Unsloth Studio puede listar este par pero no usarlo para transcripción (usar la variante audio.cpp); no se observó mejora de velocidad frente a Q8_0 en Apple M4; los benchmarks son declarados por el autor y no están verificados.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Par oficial GGUF (ggml-org): https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/5f9f904d20e6f5184dbf8458400d4782dc272b58
- Variante audio.cpp para Unsloth Studio: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- llama.cpp build b13368: https://github.com/ggml-org/llama.cpp/releases/tag/b13368
