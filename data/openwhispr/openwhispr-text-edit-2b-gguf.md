# OpenWhispr/openwhispr-text-edit-2b-GGUF

## Resumen

OpenWhispr Text Edit 2B es un modelo especializado en la limpieza y edición de transcripciones de voz (post-ASR), desarrollado por OpenWhispr como parte de su suite de dictado open source. No es un modelo conversacional de propósito general: recibe una transcripción cruda de un sistema de reconocimiento de voz (por ejemplo, Whisper o el propio OpenWhispr Ribbon 1) y devuelve el mismo texto corregido, eliminando muletillas, resolviendo autocorrecciones del hablante y aplicando formatos de números, fechas, listas o identificadores técnicos, sin responder nunca al contenido dictado.

El modelo parte de Qwen/Qwen3.5-2B mediante un ajuste fino supervisado (SFT) de todos los parámetros en bf16, seguido de un entrenamiento on-policy RPO-DPO. La arquitectura es un transformer híbrido Qwen3.5 con Gated DeltaNet y GQA (24 capas: 18 DeltaNet y 6 de atención completa), con un contexto declarado de 262.144 tokens, aunque entrenado específicamente para turnos de dictado de hasta unas 600 palabras troceadas por frases.

Su relevancia actual radica en que ocupa el punto intermedio de la familia OpenWhispr (0.8B, 2B y 4B), ofreciendo el equilibrio recomendado por el autor entre precisión, memoria (1,27 GB en Q4_K_M) y latencia (~85-200 ms en Apple Metal con KV precalentado y ngram-cache). Está empaquetado en GGUF para llama.cpp y está pensado para ejecutarse en local, en el dispositivo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: Gated DeltaNet + GQA (24 capas: 18 DeltaNet + 6 de atención completa) |
| Parametros totales | 1.881.825.088 (~2,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrenado para turnos de dictado de <= 600 palabras) |
| Tipos de cuantizacion | Q4_K_M (imatrix, incluida en el repo); el autor menciona Q8_0 y Q4_K_M para la familia, pero solo se publica Q4_K_M para este modelo |
| Idiomas soportados | Inglés (en) |
| Licencia | GNU AGPL v3.0 (licencia comercial disponible a través de OpenWhispr) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-2B, un transformer híbrido que combina capas de Gated DeltaNet (atención lineal/estado recurrente) con capas de atención completa con GQA. Esta mezcla busca reducir el coste de memoria y cómputo en contextos largos manteniendo la calidad de atención donde es necesaria. El contexto declarado es de 262.144 tokens, aunque el entrenamiento se orienta a segmentos de dictado de hasta ~600 palabras troceados por frases.

El entrenamiento consistió en un SFT de todos los parámetros en bf16 sobre el modelo base, seguido de un ajuste on-policy con RPO-DPO. La cuantización Q4_K_M se generó con `--imatrix` para llama.cpp. Entre las innovaciones operativas destaca el uso de decodificación especulativa mediante `ngram-cache` (speculative prompt-lookup), que aprovecha que la limpieza de dictado copia entre el 80% y el 95% de los n-gramas directamente del transcript, logrando una aceleración de decodificación de 1,6x a 1,75x con temperatura 0. El modelo está entrenado para operar con `temperature: 0` y thinking desactivado.

## Capacidades

- Limpieza de transcripciones ASR: eliminación de muletillas ("um", "uh"), tartamudeos y arranques falsos, preservando el vocabulario y la voz del hablante.
- Resolución de autocorrecciones a mitad de frase (por ejemplo, "martes — no, espera, mejor jueves a las 3").
- Formateo de números, fechas, divisas, listas y estructuras de correo electrónico dictadas.
- Formateo de identificadores técnicos y de código hablado: `snake_case`, flags de CLI (`--flags`), rutas de fichero, símbolos y nombres de paquetes.
- Aplicación de diccionarios personalizados, diccionarios compartidos de equipo y perfiles de tono y estilo por aplicación.
- Resistencia a inyección de prompts: no responde ni ejecuta instrucciones contenidas dentro de las etiquetas `<transcript>`; edita el texto fielmente sin obedecerlo.
- No soporta tool calling ni function calling (no documentado; el modelo está diseñado para una tarea determinista de edición).
- No soporta agentes ni razonamiento multi-paso (thinking desactivado por diseño).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado en tiempo real en escritorio: integrado en la aplicación OpenWhispr, el modelo limpia cada segmento de transcripción a medida que el usuario habla, con latencias de ~85-200 ms en Apple Metal que permiten una experiencia casi instantánea.
- Limpieza de notas de reuniones: a partir de transcripciones de Whisper u otro ASR, el modelo elimina disfluencias y da formato a listas y correos dictados, adecuado para actas y resúmenes posteriores.
- Dictado de código y comandos de terminal: gracias a VoiceCodeBench y al formateo de `snake_case`, flags y rutas, sirve para dictar comandos de CLI o identificadores en editores de código sin corregir manualmente.
- Correos y mensajes con formato: el modelo aplica perfiles de tono y estilo por aplicación, de modo que un mismo dictado se formatea de forma distinta en un cliente de correo que en un chat.
- Diccionarios de equipo: en entornos con jerga propia (nombres de producto, acrónimos internos), el modelo aplica diccionarios compartidos de hasta 90 términos para normalizar la transcripción.
- Aplicaciones de accesibilidad: usuarios con movilidad reducida que dictan texto largo se benefician de la resolución de autocorrecciones y del formateo automático, reduciendo la edición manual posterior.
- Transcripción de entrevistas o apuntes: con contexto de hasta 262.144 tokens (aunque entrenado para segmentos de ~600 palabras), permite procesar pasajes largos troceados por frases de forma secuencial.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con llama.cpp (b12110, temperatura 0, thinking desactivado) sobre cuatro benchmarks disjuntos: Frozen Dictation Test v2 (1.938 filas), Product Skills v3 (530 filas), VoiceCodeBench Entity Match CTEM (1.482 entidades) y Voice Arena Dictation Bench (151 clips públicos).

| Modelo | Cuantización | Frozen Test v2 ↑ | Product Skills v3 ↑ | VoiceCodeBench CTEM ↑ | Voice Arena (ZER ↑ / AMEND ↓) | Latencia dictado corto |
|---|---|---|---|---|---|---|
| Text Edit 0.8B | Q8_0 | 70,9% (71,5% Q4) | 83,0% (82,3% Q4) | 54,5% | 78,2% / 0,447% | ~50-120 ms |
| Text Edit 2B | Q4_K_M | 73,1% | 85,3% | 54,6% | 78,8% / 0,486% | ~85-200 ms |
| Text Edit 4B | Q4_K_M | 73,1% | 89,4% | 67,8% | 79,5% / 0,525% | ~180-380 ms |

La latencia se midió en Apple Metal con KV precalentado y `ngram-cache`. No se han publicado resultados de benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 1,27 GB (1.274.396.960 bytes); con overhead de contexto y KV cache, se puede ejecutar en GPUs con 2-4 GB de VRAM libre.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon), Vulkan o CUDA. No requiere GPUs de datacenter como A100 o H100; está diseñado para ejecución en dispositivo.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja (por ejemplo, GTX 1650, RTX 3050) y en portátiles con 8 GB de RAM o más.
- Opciones de despliegue: llama.cpp (`llama-server`, versión b12110 o superior) con `--jinja -ngl 99 --spec-type ngram-cache --spec-draft-n-max 32`; también es compatible con endpoints OpenAI (`/v1/chat/completions`). No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: ~85-200 ms por dictado corto en Apple Metal con KV precalentado y ngram-cache; aceleración de decodificación de 1,6x-1,75x gracias al speculative prompt-lookup.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Frozen Test v2 | Product Skills v3 | Licencia | Tamaño Q4 |
|---|---|---|---|---|---|---|
| OpenWhispr Text Edit 0.8B | ~0,8B | no disponible | 70,9% (Q8) | 83,0% (Q8) | AGPL-3.0 | 811,8 MB |
| OpenWhispr Text Edit 2B | ~2,0B | 262.144 | 73,1% | 85,3% | AGPL-3.0 | 1,27 GB |
| OpenWhispr Text Edit 4B | ~4B | no disponible | 73,1% | 89,4% | AGPL-3.0 | 2,71 GB |

Las tres variantes comparten familia, licencia y enfoque (limpieza post-ASR). El 2B es el equilibrio recomendado; el 4B mejora en diccionarios grandes y código hablado (CTEM 67,8% frente a 54,6%) a costa de mayor latencia y memoria. No se dispone de comparación con modelos externos de limpieza de transcripciones en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Entrenado para turnos de dictado de hasta ~600 palabras; para transcripciones más largas debe trocearse por frases y procesarse secuencialmente.
- Diseñado para temperatura 0 y thinking desactivado; usar prompts conversacionales genéricos o activar razonamiento degrada precisión y latencia.
- Riesgo de alucinación: aunque está entrenado para no obedecer instrucciones dentro de `<transcript>`, no se garantiza una resistencia total a inyección de prompts en producción.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; el uso comercial requiere licencia específica de OpenWhispr.
- No soporta tool calling, agentes ni visión; es un modelo de una sola tarea.
- Los benchmarks son internos del autor y no han sido validados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; madurez de ecosistema limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-0.8b-GGUF
- Variante 4B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-4b-GGUF
- Web oficial: https://openwhispr.com/
- Repositorio GitHub: https://github.com/OpenWhispr/openwhispr
- Organización en GitHub: https://github.com/OpenWhispr
- Perfiles de prompt de limpieza: https://github.com/OpenWhispr/openwhispr/blob/main/src/config/cleanupPromptProfiles.ts
