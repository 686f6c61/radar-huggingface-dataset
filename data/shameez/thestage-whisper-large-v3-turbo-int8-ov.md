# shameez/thestage-whisper-large-v3-turbo-int8-ov

## Resumen

`shameez/thestage-whisper-large-v3-turbo-int8-ov` es una conversión no oficial a OpenVINO IR del modelo de reconocimiento automático del habla TheStage Whisper large-v3-turbo, un fine-tune de TheStage AI sobre el Whisper large-v3-turbo de OpenAI. La conversión comprime los pesos del encoder a enteros de 8 bits (INT8 simétrico, weight-only) manteniendo el decoder en FP16, lo que reduce el tamaño de descarga de 1,63 GB a 0,99 GB.

El modelo resuelve transcripción de audio multilingüe (39 idiomas) con marcas de tiempo, en entornos Intel (CPU, GPU integrada y NPU) mediante OpenVINO y OpenVINO GenAI. Su relevancia radica en que permite ejecutar un modelo Whisper de gama alta en hardware de portátil sin GPU dedicada, con una pérdida de precisión mínima según la evaluación del autor.

Arquitectura transformer encoder-decoder (Whisper), con encoder de 32 bloques y decoder stateful con caché KV. El contexto de audio es de 30 segundos por ventana, con pipeline de troceado para audio largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (repo de 1,0 GB en INT8/FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana (pipeline long-form con VAD) |
| Tipos de cuantizacion | INT8 simetrico weight-only en encoder (194 tensores), FP16 en decoder |
| Idiomas soportados | 39: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | cc-by-4.0 |
| Formato de pesos | OpenVINO IR (`openvino_encoder_model.*`, `openvino_decoder_model.*`, tokenizer/detokenizer OpenVINO) |

## Arquitectura y entrenamiento

El modelo base es TheStageAI/thewhisper-large-v3-turbo (commit `6990767a4b1c15bd7d3a77ba6953236bc8acdb1d`), un fine-tune de TheStage AI sobre Whisper large-v3-turbo de OpenAI. La arquitectura es la estándar de Whisper: encoder de 32 bloques transformer con stem convolucional de 2 capas, y decoder autorregresivo stateful con caché KV. No se dispone de datos sobre el dataset de entrenamiento del fine-tune ni sobre si hubo RLHF o DPO.

La conversión aplica `nncf.compress_weights` con `CompressWeightsMode.INT8_SYM`, sin calibración (data-free), simétrico y por canal de salida, usando NNCF 3.5.0 y OpenVINO 2026.4.1. Se cuantizan 194 tensores de peso: las 192 capas lineales de los 32 bloques (q_proj, k_proj, v_proj, out_proj, fc1, fc2) y las 2 convoluciones del stem. Sesgos, layer-norm y embedding posicional permanecen en FP16. Las activaciones no se cuantizan: los pesos INT8 se convierten a punto flotante dentro del grafo en tiempo de ejecución. El decoder, tokenizers y ficheros de configuración son idénticos byte a byte al repositorio FP16 de origen.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 39 idiomas.
- Detección automática de idioma (si no se especifica `language`).
- Transcripción con marcas de tiempo por fragmento (`return_timestamps=True`).
- Tareas de transcripción y traducción (`task="transcribe"` o traducción al inglés).
- Decodificación greedy con fallback de temperatura en el pipeline de evaluación.
- Pipeline long-form para audio de más de 30 s mediante VAD y troceado.
- Ejecución en CPU, GPU integrada Intel y NPU Intel (con reparto de capas entre NPU y GPU).
- No dispone de tool calling, capacidades de agente ni visión; es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripción de reuniones en portátil: el modelo procesa audio largo troceado con VAD y devuelve texto con timestamps, ejecutándose en la GPU integrada de un Intel Core Ultra sin GPU dedicada.
- Subtitulado de vídeo multilingüe: genera transcripciones con marcas de tiempo y puede traducir al inglés con `task="translate"`, útil para pipelines de postproducción.
- Actas automáticas de llamadas de atención al cliente: el soporte de 39 idiomas y la detección automática de idioma permiten procesar grabaciones de clientes internacionales sin configurar el idioma por adelantado.
- Dictado por voz en aplicaciones de escritorio: la inferencia en CPU/NPU con OpenVINO GenAI permite integrar ASR local sin enviar audio a la nube, relevante por privacidad.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo de grabaciones para alimentar un motor de búsqueda textual, aprovechando el pipeline long-form con decodificación de 4 fragmentos en paralelo.
- Accesibilidad en tiempo casi real: generación de subtítulos en directo en equipos Intel de gama portátil, con latencia reducida gracias a la compresión INT8 del encoder.
- Procesamiento en el borde (edge): despliegue en dispositivos con NPU Intel AI Boost, repartiendo capas del encoder entre NPU y GPU para equilibrar carga.

## Benchmarks y rendimiento

La model card describe una evaluación comparativa entre el modelo FP16 y esta versión INT8 en el mismo pipeline long-form (OpenVINO 2026.4.1 C++ runtime, troceado de 30 s con VAD, 4 fragmentos en paralelo, greedy con fallback de temperatura, cuantización dinámica desactivada). El hardware fue un portátil con Intel Core Ultra 7 165U (Intel Graphics Xe-LPG de 64 EU sin XMX, NPU 3720). Se probaron dos ubicaciones del encoder: GPU completa y reparto NPU (capas 0-23) + GPU (capas 24-31). El audio de test proviene del AMI Meeting Corpus.

Los resultados numéricos de esa evaluación (WER, latencia) no aparecen completos en la información proporcionada, por lo que no se reproducen cifras.

No se han publicado resultados de benchmarks estándar (p. ej. LibriSpeech WER, Common Voice) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 0,99 GB (frente a 1,63 GB de la versión FP16).
- VRAM/RAM estimada: no disponible de forma explícita; el repo ocupa ~1 GB, por lo que la inferencia cabe holgadamente en memoria de GPU integrada o en RAM de sistema.
- GPU recomendadas: GPU integrada Intel (Xe-LPG) y NPU Intel AI Boost; el autor verificó ejecución en GPU y CPU con OpenVINO GenAI 2026.5.1. No se mencionan A100, H100 ni RTX 4090.
- Cabe en hardware consumer: sí, en portátiles con Intel Core Ultra (CPU, iGPU y NPU).
- Opciones de despliegue: OpenVINO y OpenVINO GenAI (`WhisperPipeline`); también carga directa con OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de ejecución importante: fijar `DYNAMIC_QUANTIZATION_GROUP_SIZE="0"` al compilar para reproducir los resultados medidos (desactiva la cuantización dinámica de activaciones).
- Latencia y throughput: no disponibles en cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| shameez/thestage-whisper-large-v3-turbo-int8-ov | no disponible | 30 s/ventana | 39 | cc-by-4.0 | OpenVINO IR (INT8 encoder, FP16 decoder) | ~0,99 GB, orientado a Intel CPU/GPU/NPU |
| shameez/thestage-whisper-large-v3-turbo-ov | no disponible | 30 s/ventana | 39 | cc-by-4.0 | OpenVINO IR (FP16) | ~1,63 GB, versión FP16 de origen |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | 30 s/ventana | no disponible | no disponible | no disponible | Modelo base del fine-tune |
| Whisper large-v3-turbo (OpenAI) | no disponible | 30 s/ventana | 99 (large-v3) | no disponible en la info | no disponible | Referencia original de la arquitectura |

Los datos de parámetros y benchmarks de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por TheStage AI ni por OpenAI.
- La cuantización INT8 es weight-only y data-free (sin calibración con audio); no se han medido resultados con cuantización dinámica de activaciones activada, por lo que el comportamiento por defecto de OpenVINO puede diferir del evaluado.
- El decoder permanece en FP16, de modo que el ahorro de memoria se concentra en el encoder.
- Ventana de audio de 30 s por fragmento; el audio largo depende del pipeline de troceado con VAD, que puede introducir errores en fronteras de segmento.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios o música; la model card menciona la restauración de `suppress_tokens` para mitigar tokens anómalos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; revisar obligaciones de atribución en producción.
- Solo audio a texto: no soporta otras modalidades ni tool calling.
- No se han publicado cifras de WER ni latencia completas en la información disponible; validar en el dominio objetivo antes de producción.
- Dependencia de versiones concretas: NNCF 3.5.0 y OpenVINO 2026.4.1 para la conversión; verificado con OpenVINO GenAI 2026.5.1.

## Enlaces

- Hugging Face: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-int8-ov
- Versión FP16 de origen: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-ov
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- AMI Meeting Corpus (audio de evaluación): https://huggingface.co/datasets/ami (referencia citada en la model card)
