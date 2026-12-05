# timmyboy26/parakeet-ultra-LiteRT-NPU

## Resumen

Parakeet Ultra LiteRT NPU es una compilación ahead-of-time del encoder de Parakeet Ultra 0.6B, un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, post-entrenado por moondream para cubrir 25 lenguas europeas. El autor, timmyboy26, ha compilado los encoders en float16 con LiteRT para ocho NPUs de telefonía móvil, de modo que el dispositivo carga el modelo directamente sin necesidad de compilar en el propio teléfono.

El paquete contiene únicamente los encoders: los grafos log-mel, el decodificador TDT cuantizado a int8 y el tokenizer se ejecutan en CPU y proceden sin cambios del repositorio base litert-community/parakeet-ultra. La motivación es el despliegue de ASR en el dispositivo dentro de la aplicación LLM Hub, con latencias de transcripción por debajo del segundo en clips de hasta 35 segundos.

Resulta relevante porque demuestra un flujo de compilación reproducible para NPUs heterogéneas (Qualcomm, MediaTek y Google Tensor) con artefactos verificados en dispositivos físicos, algo poco habitual en el ecosistema de modelos ASR abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder compilado con LiteRT |
| Parametros totales | 0.6B (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 10 s o 30 s |
| Tipos de cuantizacion | encoder en float16; decodificador TDT en int8 |
| Idiomas soportados | 25 lenguas europeas (segun el modelo base) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT), artefactos por SoC |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v3, un transducer con decodificación conjunta de tokens y duraciones, post-entrenado por moondream para 25 lenguas europeas. Este repositorio no reentrena el modelo: compila el encoder en float16 mediante `ai_edge_litert.aot.aot_compile` (ai-edge-litert 2.3.0) sobre Linux x86_64, generando un artefacto por chip y por ventana de audio.

Para Qualcomm se usa QAIRT 2.50.0.260828; para MediaTek, `ai-edge-litert-sdk-mediatek` 2.3.0; para Google Tensor, `ai-edge-litert-sdk-google-tensor` 2.3.0 con el Tensor ML SDK beta. El encoder de 10 s para SM8750 requiere `qualcomm_optimization_level=O2` porque el nivel O3 por defecto falla al compilar. El script de compilación es `android/tools/parakeet_npu/compile_npu.py` en el repositorio LLM Hub. No se documentan detalles sobre datos de entrenamiento, número de tokens ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 lenguas europeas, según el modelo base.
- Transcripción de clips de hasta 10 s o 30 s según el encoder elegido; LLM Hub rellena clips cortos hasta la ventana.
- Decodificación TDT con predicción conjunta de tokens y duraciones, lo que mejora la alineación temporal.
- Ejecución íntegra en el dispositivo: log-mel en CPU, encoder en NPU y decodificación TDT en CPU.
- Artefactos precompilados para ocho SoCs: Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5; Dimensity 9400 y 9500; Google Tensor G5 y G6.
- No se documentan tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en aplicaciones Android: el encoder se ejecuta en la NPU con latencias de 0.29 a 0.72 s para un clip de 13 s, adecuado para dictado y subtitulado en vivo.
- Asistentes de voz sin conexión: al no requerir red, el modelo permite dictado y comandos por voz en entornos sin conectividad o con requisitos de privacidad.
- Subtitulado de reuniones y notas de voz: la ventana de 30 s cubre fragmentos habituales de habla continua con una precisión del 99 % de palabras en las pruebas del autor.
- Aplicaciones de accesibilidad: transcripción local para personas con discapacidad auditiva sin enviar audio a servidores externos.
- Procesamiento por lotes en el dispositivo: transcripción de grabaciones almacenadas en el teléfono aprovechando la NPU y liberando la CPU.
- Integración en pipelines de LLM Hub: alimentar un modelo de lenguaje local con transcripciones para asistentes conversacionales completamente offline.
- Evaluación de NPUs en investigación: los artefactos por SoC sirven para comparar rendimiento y compatibilidad entre chips Qualcomm, MediaTek y Google Tensor.

## Benchmarks y rendimiento

Datos de latencia y precisión publicados por el autor (transcripción completa: log-mel en CPU, encoder en NPU, decodificación TDT en CPU):

| Dispositivo | SoC | Carga | Clip 13 s | Clip 35 s | Palabras correctas (13 s / 35 s) |
|---|---|---|---|---|---|
| Galaxy Tab S9+ | Snapdragon 8 Gen 2 | 1.5 a 4.2 s | 0.52 s | 0.69 s | 100 % / 99 % |
| Galaxy S24 Ultra | Snapdragon 8 Gen 3 | 2.1 a 3.1 s | 0.46 s | 0.63 s | 100 % / 99 % |
| Galaxy S25 | Snapdragon 8 Elite | 1.9 s | 0.32 s | 0.46 s | 100 % / 99 % |
| Galaxy S26 Ultra | Snapdragon 8 Elite Gen 5 | 1.2 a 3.0 s | 0.29 s | 0.38 s | 100 % / 99 % |
| Galaxy Tab S11 | Dimensity 9400 | 3.4 a 8.1 s | 0.60 s | 0.95 s | 100 % / 99 % |
| Galaxy Tab S12 Plus | Dimensity 9500 | 3.2 a 4.4 s | 0.42 s | 0.56 s | 100 % / 99 % |
| Pixel 11 | Google Tensor G6 | 1.9 a 2.3 s | 0.72 s | 0.97 s | 100 % / 99 % |
| Pixel 10 (Android 17) | Google Tensor G5 | pasado | pasado | pasado | pasado |

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- NPU compatible entre las ocho soportadas: Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite, 8 Elite Gen 5; Dimensity 9400 y 9500; Google Tensor G5 y G6.
- El repositorio ocupa 19.4 GB porque incluye todos los artefactos por SoC y por ventana; en el dispositivo solo se necesita el archivo correspondiente a su chip.
- Memoria en dispositivo: no disponible de forma explícita; el encoder es float16 de 0.6B, por lo que se espera un consumo en el orden de cientos de MB, aunque el dato exacto no se documenta.
- Despliegue: LiteRT mediante la aplicación LLM Hub con `Accelerator.NPU`; los grafos log-mel y el decodificador TDT se ejecutan en CPU.
- Latencia medida: de 0.29 a 0.97 s para clips de 13 y 35 s según el SoC, con carga en frío de 1.2 a 8.1 s.
- No aplica a GPU de escritorio ni a servidores; es un artefacto específico para NPUs móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Parakeet Ultra LiteRT NPU (este) | 0.6B | 10 s / 30 s de audio | 25 europeos | CC-BY-4.0 | NPU móvil (LiteRT) |
| litert-community/parakeet-ultra | 0.6B | 10 s / 30 s | 25 europeos | CC-BY-4.0 | LiteRT genérico (CPU/GPU/NPU) |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | no disponible | no disponible | CC-BY-4.0 | GPU/servidor (NeMo) |
| Whisper large-v3 | 1.55B | 30 s de audio | multilingüe amplio | MIT | CPU/GPU, múltiples runtimes |

La comparativa se limita a la familia Parakeet y a Whisper como referencia de ASR abierto; no se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo se incluyen los encoders; es necesario obtener los grafos log-mel, el decodificador TDT y el tokenizer del repositorio base para completar el pipeline.
- El artefacto de Tensor G5 falla al cargar en Android 16 ("Failed to compile model") y solo funciona en Android 17; el autor lo atribuye al runtime de Tensor, no a la compilación.
- El encoder de SM8750 de 10 s requiere un nivel de optimización distinto (O2) por un fallo del compilador por defecto.
- Las pruebas se hicieron con dos clips en inglés; no hay validación pública de las 25 lenguas europeas en este paquete.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes, inherente a los modelos ASR; no se documentan sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar a los autores del modelo base y de esta compilación.
- El tamaño del repositorio (19.4 GB) complica su distribución; conviene descargar solo el archivo del SoC objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/parakeet-ultra-LiteRT-NPU
- Modelo base LiteRT: https://huggingface.co/litert-community/parakeet-ultra
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio LLM Hub: https://github.com/timmyy123/LLM-Hub
