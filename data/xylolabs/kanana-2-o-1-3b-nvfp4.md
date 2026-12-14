# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

kanana-2-o-1.3b-NVFP4 es una cuantización NVFP4 del modelo omnimodal kanana-2-o-1.3b desarrollado originalmente por Kakao Corp. El modelo base es un sistema any-to-any que comprende texto, imagen y audio, y responde siempre en texto. Esta versión, publicada por Xylolabs, aplica cuantización de 4 bits (FP4 E2M1) con escalas de bloque FP8 E4M3 de grupo 16 y escalas globales FP32 sobre todas las proyecciones lineales del decodificador de texto, manteniendo en BF16 los codificadores de visión y audio, las normalizaciones y los embeddings atados.

El modelo base parte de kanana-2-1.3b-instruct como LLM troncal, al que se añaden el codificador de visión kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny, sumando aproximadamente 1.53B parámetros totales. Está orientado a coreano e inglés y cubre chat general, comprensión de imágenes y documentos, reconocimiento de voz con transcripción multi-hablante, respuesta a preguntas habladas y tool calling a partir de peticiones escritas o dictadas.

La relevancia de esta ficha radica en que la cuantización reduce el peso del repositorio a 1.44 GB en un único shard, lo que permite ejecutar un modelo omnimodal completo en GPUs con 4 GB o más de VRAM, incluyendo GPUs de consumo. La cuantización se realizó con OBS/GPTQ sobre un corpus de calibración bilingüe coreano/inglés y código, y se distribuye con soporte para vLLM (mediante un plugin incluido) y SGLang con compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM troncal + codificador de vision + codificador de audio); decodificador de texto de 32 capas |
| Parametros totales | Aproximadamente 1.53B (incluyendo codificadores de audio y vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de bloque FP8 E4M3 grupo 16, escalas globales FP32) en 224 proyecciones lineales del decodificador; BF16 en embeddings atados, codificadores de vision y audio y RMSNorms |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (compressed-tensors), un unico shard de 1.44 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un sistema omnimodal construido sobre el LLM kanana-2-1.3b-instruct, al que se incorporan dos codificadores especializados: kanana-2-vision-encoder-tiny para imagen y kanana-2-audio-encoder-tiny para audio. El decodificador de texto consta de 32 capas con 7 proyecciones lineales por capa (224 en total). El modelo responde siempre en texto, independientemente de si la entrada es texto, imagen o audio, y puede combinar modalidades en una misma petición.

Esta versión cuantizada aplica OBS/GPTQ sobre las 224 proyecciones lineales del decodificador de texto, usando un corpus de calibración bilingüe coreano/inglés y código de 192 secuencias de 1024 tokens. Los codificadores de visión y audio, las capas de normalización, los embeddings atados y el código Python de modelado y procesamiento del upstream permanecen sin modificar en BF16. La model card reporta una similitud de características de 0.999997 para visión y 1.000000 para audio frente a la referencia BF16, lo que indica que la cuantización no degrada las representaciones de los codificadores. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y chat general en coreano e inglés.
- Comprensión de imágenes y documentos (a través del codificador de visión tiny).
- Reconocimiento de voz (STT), incluyendo transcripción multi-hablante.
- Respuesta a preguntas habladas (spoken question answering): el modelo puede responder a una pregunta dictada sobre una foto o un documento.
- Tool calling / function calling a partir de peticiones escritas o dictadas.
- Procesamiento omnimodal conjunto: una misma petición puede combinar texto, imagen y audio.
- STT y traducción en streaming: el modelo procesa audio mientras llega.
- Respuesta siempre en texto, independientemente de la modalidad de entrada.

## Casos de uso

- Asistente de atención al cliente bilingüe coreano/inglés: el modelo puede gestionar conversaciones multi-turno con entradas de texto, imágenes (capturas de pantalla, documentos) y audio (mensajes de voz), respondiendo en texto. Su tamaño compacto permite desplegarlo en infraestructura modesta.
- Transcripción de reuniones con múltiples hablantes: el soporte de STT multi-hablante y streaming permite transcribir audio en curso y generar actas en texto, adecuado para herramientas de productividad en coreano e inglés.
- Respuesta a preguntas sobre documentos escaneados: combinando el codificador de visión con el LLM troncal, el modelo puede leer facturas, formularios o capturas y responder preguntas sobre su contenido.
- Asistentes de voz para dispositivos: al caber en GPUs con 4 GB de VRAM, puede desplegarse en entornos edge o servidores pequeños para interfaces de voz que respondan en texto.
- Tool calling desde dictado: el modelo puede interpretar una petición hablada y emitir una llamada a función estructurada, útil en automatización de tareas por voz.
- Traducción y subtitulado en streaming: el soporte de STT y traducción en streaming permite generar subtítulos o traducciones mientras se reproduce el audio.
- Prototipado de aplicaciones omnimodales: al ser una cuantización de 1.44 GB con soporte para vLLM y SGLang, es adecuado para entornos de desarrollo con recursos limitados que necesiten probar pipelines any-to-any.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas estándar como MMLU o HumanEval). Se midieron sobre WikiText-2 (80×512), Chat (33×512) y un conjunto held-out bilingüe coreano/inglés/código (39×512):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1.44 GB | 0.032948 | 90.29% | 0.038910 | 91.40% | 0.036432 | 90.36% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 1.44 GB | 0.230693 | 76.44% | 0.198776 | 79.85% | 0.213091 | 77.76% | 6/7 |

Las pruebas de humo omnimodales de imagen y audio pasan con características de codificador sin pérdida (vision_feat_cos = 0.999997, audio_feat_cos = 1.000000). La model card remite a BENCHMARKS.md y accuracy-by-size.csv para la comparación completa frente a la cuantización oficial w4a16 de Kakao, NVFP4 RTN y Q4_K_M estándar. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 GB o más, según la model card, manteniendo la capacidad omnimodal completa (texto + imagen + audio).
- GPU recomendadas: cualquier GPU Blackwell (soporte nativo W4A4 FP4 con Tensor Cores FP4), o GPUs Hopper/Ada/Ampere en modo W4A16.
- Cabe en GPU de consumo: sí, con 4 GB o más de VRAM (por ejemplo, RTX 4090 y gamas con suficiente memoria).
- Opciones de despliegue: vLLM (instalando el plugin incluido en el repositorio) y SGLang con soporte compressed-tensors NVFP4. El comando de ejemplo de la model card usa `vllm serve` con `--trust-remote-code`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-NVFP4 | ~1.53B | No disponible | Kanana Open License | Hugging Face (33 descargas) | Cuantizacion NVFP4, 1.44 GB, omnimodal |
| kakaocorp/kanana-2-o-1.3b | ~1.53B | No disponible | Kanana Open License | Hugging Face | Modelo base BF16 omnimodal |
| kakaocorp/kanana-2-1.3b-instruct | No disponible | No disponible | No disponible | Hugging Face | LLM troncal del modelo base |

No se dispone de datos de rendimiento comparativo en benchmarks de tareas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantización W4A4 en Blackwell degrada notablemente la fidelidad frente a W4A16 (KL de 0.23 frente a 0.033 en WikiText-2; top-1 de 76.44% frente a 90.29%), por lo que conviene usar W4A16 en Hopper/Ada/Ampere si la precisión es crítica.
- El answer check es 6/7 en ambas configuraciones, lo que indica que puede fallar en algunas respuestas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- La licencia Kanana Open License Agreement puede imponer restricciones al uso comercial; es necesario revisar LICENSE y NOTICE antes de desplegar en producción.
- El modelo responde únicamente en texto, aunque acepte entradas de audio e imagen.
- Requiere `--trust-remote-code` y un plugin de vLLM incluido en el repositorio, lo que añade complejidad de despliegue.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM troncal: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
