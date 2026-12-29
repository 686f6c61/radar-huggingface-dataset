# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

Kanana-2-o-1.3b-NVFP4 es una cuantización en NVFP4 (4 bits de peso, activaciones en 16 bits, W4A16) del modelo omnimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs sobre el checkpoint base `kakaocorp/kanana-2-o-1.3b` (commit `5112669c1f03`). El modelo original es un sistema *any-to-any* de unos 1,53B parámetros totales que entiende texto, imagen y audio y responde en texto, construido sobre el LLM kanana-2-1.3b-instruct (1,29B) más encoders "tiny" de visión (98,7M) y audio.

La relevancia de esta versión concreta está en el empaquetado: reduce los pesos a 1,44 GB en un único `model.safetensors` compatible con `compressed-tensors`, vLLM 0.34.0 y SGLang, manteniendo los encoders de visión y audio en BF16. Según la model card, con decodificación en vLLM sobre una NVIDIA DGX Spark y cuantizando solo pesos, la perplejidad en WikiText-2 pasa de 36,7 (BF16) a 38,6, con una divergencia KL media de 0,04998 y un 88,91% de acuerdo top-1 frente a BF16 sobre 154 ventanas de 512 tokens (80 de WikiText-2, 35 de chat y 39 held-out).

El interés práctico es disponer de un modelo omnimodal (STT con diarización, comprensión de imagen y documento, tool calling por voz) en un espacio de memoria que cabe en GPUs de 8 GB, algo poco habitual en la categoría de modelos que combinan audio, visión y lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM kanana-2-1.3b-instruct con encoder de visión tiny y encoder de audio tiny (modelo omnimodal texto/imagen/audio → texto); arquitectura interna del transformer no detallada en la información disponible |
| Parametros totales | ~1,53B en el modelo base (LLM 1,29B + visión 98,7M + audio; el resto del desglose no está disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos de 4 bits, activaciones de 16 bits) con `compressed-tensors`; encoders de visión y audio en BF16 |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, etiquetada como `other`) |
| Formato de pesos | safetensors (repo de 1,4 GB; archivo `model.safetensors` de 1,44 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo: Xylolabs parte del checkpoint `kakaocorp/kanana-2-o-1.3b` y aplica cuantización NVFP4 a los pesos del LLM, dejando los encoders de visión (`kanana-2-vision-encoder-tiny`, 98,7M) y audio (`kanana-2-audio-encoder-tiny`) en BF16. El pipeline declarado es `any-to-any`, con salida únicamente en texto. La arquitectura interna del backbone (tipo de atención, normalización, etc.) no se detalla en la información disponible.

Sobre el proceso de cuantización, la card reporta métricas de fidelidad frente a BF16 usando las escalas de peso que aplica vLLM: KL media de 0,04998, acuerdo top-1 del 88,91%, y perplejidades de 38,6 (WikiText-2) y 43,5 (held-out) frente a 36,7 y 41,8 en BF16. Se advierte explícitamente de que esas cifras corresponden a cuantizar solo pesos; con activaciones también en 4 bits la perplejidad sube a 49,9 y 51,4. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Comprensión omnimodal: texto, imagen y audio en una misma petición, con respuesta en texto (por ejemplo, una pregunta hablada sobre una foto o un documento).
- Comprensión de documentos e imágenes mediante el encoder de visión tiny.
- Reconocimiento de voz (ASR/STT) en coreano e inglés.
- ASR multispeaker: transcripción de conversaciones de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- STT y traducción en streaming: emite texto en bloques cortos mientras llega el audio, para subtítulos de baja latencia e interpretación simultánea entre coreano e inglés.
- Respuesta a preguntas habladas (spoken question answering).
- Tool calling / function calling desde peticiones escritas o habladas, mediante la interfaz estándar `tools` de OpenAI.
- Conversación general multi-turno en coreano e inglés.

## Casos de uso

- Subtitulado en directo: usar el modo de streaming STT para emitir bloques de texto mientras llega el audio en una retransmisión o reunión, con latencia baja gracias a la emisión incremental.
- Interpretación simultánea coreano-inglés: traducción en streaming sobre la misma señal de audio, adecuada para videollamadas o eventos binacionales.
- Actas de reuniones: transcripción multispeaker de hasta 7 participantes y 20 minutos con etiquetas y timestamps, suficiente para generar resúmenes con hablante asignado.
- Asistentes de voz con acciones: tool calling desde voz permite que un asistente telefónico invoque funciones (consultar pedidos, reservar) usando la interfaz `tools` de OpenAI.
- Comprensión de documentos escaneados o fotografiados: preguntas sobre facturas, recibos o capturas en coreano o inglés usando el encoder de visión y el contexto de 32K para documentos largos.
- Atención al cliente en dispositivo: con pesos de 1,4 GB y un plan de GPU de 8 GB, se puede desplegar en un nodo local o edge para soporte en coreano e inglés sin depender de la nube.
- Accesibilidad: describir imágenes o leer documentos en voz alta e interactuar por voz, combinando visión y audio en una sola petición.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 (154 ventanas de 512 tokens: 80 de WikiText-2, 35 de chat, 39 held-out), con las escalas que aplica vLLM:

| Métrica | Valor |
|---|---|
| Tamaño del archivo | 1,44 GB |
| WikiText-2 KL | 0,03920 |
| Chat KL | 0,06786 |
| Held-out KL | 0,04288 |
| Mean KL | 0,04998 |
| Acuerdo top-1 | 88,91% |

| Servido en vLLM (NVIDIA DGX Spark) | Redondeo | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 38,6 | 43,5 |
| BF16 | - | 36,7 | 41,8 |

Nota de la card: con activaciones también en 4 bits, la perplejidad en DGX Spark fue 49,9 y 51,4. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos en disco/RAM: 1,4 GB (archivo `model.safetensors` de 1,44 GB).
- Caché KV para un contexto de 32K: 1,5 GB.
- VRAM recomendada: 8 GB aproximadamente, sumando pesos, caché KV y los buffers de vLLM.
- Cabe en GPUs de consumo con 8 GB o más (la card no enumera modelos concretos); el ejemplo oficial usa una NVIDIA DGX Spark.
- Despliegue: vLLM 0.34.0 con el plugin de Kakao incluido en `requirements.txt` (`vllm serve . --served-model-name kanana-o --trust-remote-code --max-model-len 32768`); SGLang aparece en los tags como soportado. No se mencionan llama.cpp ni GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/kanana-2-o-1.3b-NVFP4 | ~1,53B (cuantizado a 1,44 GB) | 32K | texto, imagen, audio → texto | kanana-open-license | Hugging Face, vLLM, SGLang |
| kakaocorp/kanana-2-o-1.3b (BF16) | ~1,53B | 32K (según la card de la variante) | texto, imagen, audio → texto | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | 1,29B | no disponible | solo texto | kanana-open-license | Hugging Face |

No hay en la información disponible comparativas de rendimiento con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Licencia Kanana Open License Agreement (`other`), no una licencia estándar permisiva: el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, y esa obligación se traslada a cualquiera a quien se pasen los archivos. Revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y es probable que sea deficiente.
- La cuantización introduce pérdida: 88,91% de acuerdo top-1 y un incremento de perplejidad de 36,7 a 38,6 en WikiText-2. Con activaciones en 4 bits la degradación es notable (perplejidad 49,9/51,4), por lo que esta version debe usarse como W4A16.
- Al ser un modelo de 1,3B, el riesgo de alucinación en razonamiento complejo, matemáticas o generación de código no está acotado por benchmarks publicados; no se han publicado resultados de MMLU, HumanEval o GSM8K.
- Longitud maxima de transcripción: 20 minutos y 7 hablantes según la card; fuera de ese rango no hay garantía.
- Requiere `--trust-remote-code` y código personalizado (`custom_code` en los tags), lo que implica revisar el código antes de ejecutarlo en producción.
- El archivo `model.safetensors` se reemplazó el 2026-12-23 (capas que vLLM fusiona comparten una escala); las descargas anteriores deben repetirse.
- No se detallan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base usado: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Blog técnico de Kakao: https://tech.kakao.com/posts/853
- Guía de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
