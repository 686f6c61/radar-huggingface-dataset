# rasaboun/cohere-transcribe-2.0-nano-ExecuTorch

## Resumen

Cohere Transcribe 2.0 nano para ExecuTorch es una exportación del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, empaquetado como un único programa ExecuTorch con kernels XNNPACK para ejecución en CPU. Lo publica el usuario rasaboun y está pensado específicamente para la tarea `createCohereTranscribeSpeechToText` de la librería react-native-executorch, lo que permite integrar transcripción multilingüe en aplicaciones React Native sin depender de servidores externos.

El programa empaquetado ocupa 301,7 MB e incluye el front-end mel, el encoder, el proyector y las claves y valores de atención cruzada de todas las capas del decoder, además de un paso de decoder con caché KV de auto-atención de 256 posiciones. La cuantización es mixta: activaciones dinámicas de 8 bits en todo el grafo, pesos de 8 bits por canal en la cabeza de salida, el proyector y las cuatro capas del decoder, y pesos de 4 bits (grupo 32) en el resto de lineales y en los embeddings.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y está orientado a reconocimiento del habla en dispositivo con ventanas de hasta 35 segundos por codificación. Es relevante para desarrolladores que necesitan ASR local, con licencia Apache 2.0 y sin dependencia de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención cruzada precalculada (exportación ExecuTorch) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por ventana (prompt incluido); audio de hasta 35 s por codificación |
| Tipos de cuantización | Actividades dinámicas 8 bits; pesos 8 bits por canal (cabeza, proyector, decoder) y 4 bits grupo 32 (resto de lineales y embeddings) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch) + `tokenizer.json` |
| Tamaño del artefacto | 301,7 MB (`.pte`), 1,8 MB (tokenizer) |
| Frecuencia de muestreo | 16 kHz mono |
| Bloques de audio | 1280 muestras (80 ms); de 2 a 437 bloques por codificación |
| Runtime | ExecuTorch 1.6.0 con XNNPACK (CPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder-decoder transformer. La exportación divide el cómputo en dos métodos: `encode`, que recibe muestras de audio en float32 y produce las claves y valores de atención cruzada con forma `f32[8, 8, S, 128]`, y `decode`, que ejecuta un paso de decoder autorregresivo con caché KV de auto-atención de 256 posiciones. El front-end mel se ejecuta dentro del grafo: pre-énfasis, STFT centrada implementada como convolución, mel de Slaney, logaritmo y normalización por característica. Las claves y valores de atención cruzada se calculan una sola vez por clip.

El prompt que se introduce es el del procesador original: token de inicio, `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, modo `<|clean|>` o `<|verbatim|>`, y el token de idioma, alimentado token a token en cada paso de `decode`, seguido de decodificación greedy hasta `<|endoftext|>`. La cuantización se eligió mediante un escaneo de sensibilidad por módulo: cada grupo se cuantizó por separado y se midió la divergencia KL con teacher forcing frente a fp32 sobre clips de calibración de FLEURS y Common Voice. El conjunto de 8 bits (cabeza, proyector y decoder) concentra la mayor parte del daño de la cuantización a 4 bits, mientras que el del encoder está más repartido. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con indicación explícita de idioma en el prompt.
- Transcripción con dos modos de salida: `<|clean|>` (texto limpio) y `<|verbatim|>` (transcripción literal).
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Ejecución completamente en dispositivo sobre CPU con XNNPACK, sin llamadas a red.
- Integración con react-native-executorch mediante la tarea `createCohereTranscribeSpeechToText`.
- Detección de actividad de voz (FSMN VAD) en la tarea de react-native-executorch, con reintento de decodificación prohibiendo el token `▁` como primer token cuando la transcripción sale vacía.
- Métodos constantes expuestos por el programa: `get_model_schema`, `get_max_tokens` (256), `get_eos_id`, `get_decoder_start_id`, `get_sample_rate`, `get_block_samples`, `get_min_samples` y `get_max_samples`.
- No soporta marcas de tiempo por palabra: la cabeza de alineación no se exporta.

## Casos de uso

- Transcripción en aplicaciones móviles React Native: la tarea `createCohereTranscribeSpeechToText` permite dictado y notas de voz locales en iOS y Android sin enviar audio a un servidor, con un artefacto de 301,7 MB que cabe en el bundle de la aplicación.
- Asistentes de voz para comandos cortos: con ventanas de 80 ms y un máximo de 35 s por codificación, el modelo es adecuado para comandos de voz y consultas breves en los que la latencia de red sería inaceptable.
- Subtitulado de clips cortos multilingües: los 14 idiomas cubiertos y el modo `<|clean|>` permiten generar subtítulos de fragmentos de hasta 35 s, dividiendo audio más largo en pausas desde la capa de aplicación.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales en el propio dispositivo, sin coste de API y con la privacidad que implica no salir del terminal.
- Procesamiento por lotes en el borde: transcripción de grabaciones de campo (entrevistas, inspecciones) en dispositivos sin conectividad, usando el runtime de ExecuTorch en CPU.
- Integración en pipelines de análisis de audio: el programa expone `encode` y `decode` como métodos separados, lo que permite reutilizar las claves y valores de atención cruzada de un clip para varias hipótesis de decodificación sin recalcular el encoder.
- Filtrado de voz previo a otros modelos: el detector FSMN VAD integrado en la tarea permite descartar señales sin habla antes de invocar la transcripción, reduciendo el coste computacional en flujos continuos de audio.

## Benchmarks y rendimiento

Tasa de error de palabra (WER) en inglés, francés y alemán, y tasa de error de carácter (CER) en coreano y japonés, tras minúsculas, eliminación de puntuación y deletreo de números. Decodificación greedy, modo `<|clean|>` e idioma indicado. Ejecutado en un Mac con el runtime Python de ExecuTorch 1.6.0.

| | en (SLURP) | fr | de | ko (Speech-MASSIVE val.) | ja (FLEURS test) |
|---|---:|---:|---:|---:|---:|
| clips | 500 | 500 | 500 | 500 | 321 |
| fp32 `.pte` (1,84 GB), decodificación simple | 11,3 | 8,4 | 9,6 | 8,1 | 4,2 |
| este archivo, decodificación simple | 11,1 | 7,8 | 9,8 | 10,8 | 4,2 |
| fp32 `.pte`, con reintento | 11,3 | 6,6 | 8,4 | 5,1 | 4,2 |
| este archivo, con reintento | 11,1 | 6,3 | 8,4 | 5,6 | 4,2 |

El reintento consiste en prohibir el token `▁` como primer token cuando el detector de voz ha oído habla y la transcripción sale vacía. En las pruebas, el detector FSMN VAD oyó habla en los 76 clips que devolvieron transcripción vacía y en ninguna de 8 señales sin habla (silencio, ruido blanco, marrón, ruido de 50 Hz y clics). Prohibir `▁` sin esa compuerta hace que el modelo invente frases sobre silencio.

Comprobaciones de paridad sobre los 28 clips incluidos en `tests/` del modelo base:

| Comprobación | Resultado |
|---|---|
| Módulos eager frente a `generate` de transformers | 27/28 idénticos en tokens (el restante: una coma por un punto, en chino) |
| Programa fp32 frente a módulos eager | 28/28 idénticos en tokens |
| Este archivo frente a módulos eager fp32 | 16/28 idénticos en tokens |

CER frente a las transcripciones registradas del modelo base en esos 28 clips, en los 14 idiomas:

| | ar | de | el | en | es | fr | it | ja | ko | nl | pl | pt | vi | zh | all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fp32 `.pte` | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,5 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| este archivo | 0,8 | 0,0 | 0,4 | 0,0 | 0,0 | 0,5 | 0,0 | 1,6 | 0,0 | 0,2 | 0,3 | 0,0 | 0,4 | 4,8 | 0,4 |

Son dos clips por idioma: miden el efecto de la exportación y la cuantización, no la precisión absoluta (el 4,8 del chino corresponde a un nombre propio).

## Requisitos de hardware

- Inferencia en CPU mediante XNNPACK; no se requiere GPU para el artefacto publicado.
- Tamaño del `.pte`: 301,7 MB, más 1,8 MB del tokenizer. El modelo fp32 equivalente ocupa 1,84 GB.
- Cabe en dispositivos móviles y en cualquier ordenador de consumo; no se especifican requisitos mínimos de memoria RAM en la información disponible.
- Despliegue mediante ExecuTorch 1.6.0 (runtime Python para escritorio y runtime de react-native-executorch para iOS y Android).
- En el simulador de iOS, react-native-executorch produce los mismos tokens que el Mac en clips claros. En casos límite (a menudo los que necesitan reintento) puede salir un token distinto, atribuido al orden de suma de las dos CPU: 110 de 116 de esos clips salieron idénticos y el error del simulador fue igual o menor en todos los idiomas.
- No se publican cifras de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 nano ExecuTorch (este) | no disponible | 35 s de audio; 256 tokens | 14 | Apache 2.0 | `.pte` (ExecuTorch) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | mismo modelo base | 14 | Apache 2.0 | safetensors (transformers) |
| Whisper (variantes pequeñas) | no disponible en la información proporcionada | no disponible | multilingüe | no disponible | no disponible |

La información disponible solo permite comparar el artefacto exportado con su modelo base: la exportación reduce el tamaño de 1,84 GB a 301,7 MB y mantiene el WER en inglés, francés y alemán, con un aumento del CER en coreano (de 8,1 a 10,8 sin reintento, de 5,1 a 5,6 con reintento) y paridad en japonés. No se dispone de datos de benchmarks frente a otras familias de modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Ventana máxima de 35 s por codificación; la tarea divide audio más largo en pausas, pero la gestión del troceado recae en la capa de aplicación.
- Límite de 256 tokens por ventana, prompt incluido, lo que acota la longitud de transcripción por clip.
- El último bloque parcial de 80 ms se descarta y se omite el dither de 1e-5 del procesador; el autor indica que no hay coste de precisión medido.
- No genera marcas de tiempo por palabra: la cabeza de alineación no se exporta.
- El modelo tiende a devolver solo el token de inicio `▁` seguido de `<|endoftext|>` en audio sin habla o en comandos cortos y silenciosos (42 de 2321 clips en fp32, 53 con este archivo). El reintento que prohíbe `▁` debe ir precedido del detector de voz; sin esa compuerta el modelo inventa frases sobre silencio.
- La cuantización introduce divergencias en la decodificación: solo 16 de 28 clips de paridad son idénticos en tokens frente a fp32, y el CER en chino sobre esos clips sube a 4,8 (atribuido a un nombre propio).
- El CER en coreano empeora con la cuantización (de 8,1 a 10,8 sin reintento), aunque el reintento lo reduce a 5,6.
- El idioma debe indicarse explícitamente en el prompt; no se documenta detección automática de idioma.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no documenta sesgos del modelo base ni garantías de producción.
- No se han publicado datos de sesgo, robustez ante ruido o acentos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasaboun/cohere-transcribe-2.0-nano-ExecuTorch
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- react-native-executorch: https://github.com/software-mansion/react-native-executorch
