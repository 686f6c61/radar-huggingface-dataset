# suryatmodulus/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo transformer denso desarrollado por Nanbeige, con 3.000 millones de parámetros no pertenecientes a embeddings (4.169.800.704 parámetros totales según los pesos en safetensors) y una ventana de contexto de hasta 524.288 tokens (512K). Este repositorio concreto, publicado por el usuario suryatmodulus, contiene los pesos oficiales en formato GGUF del modelo base, preparados para despliegue local con llama.cpp, Ollama y LM Studio.

El modelo está orientado a tareas de razonamiento, uso de herramientas y flujos agénticos, con un modo de pensamiento (thinking mode) activable mediante el template de chat y soporte de tool calling en formato XML o JSON. Su tamaño compacto lo hace apto para equipos con 8-16 GB de memoria, mientras que su contexto de 512K permite procesar documentos y conversaciones muy largas.

La relevancia de esta ficha radica en que el checkpoint GGUF emplea técnicas de cuantización consciente de la sensibilidad, QAD (quantization-aware distillation) y RL-QAT (quantization-aware training con refuerzo en línea), aplicadas sobre la caché KV cuantizada. Esto permite que las versiones Q6_K y Q4_K_M mantengan una calidad cercana al modelo en BF16 con huellas de memoria notablemente menores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `nanbeige` en llama.cpp) |
| Parámetros totales | 4.169.800.704 (3B no-embedding) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); también FP8, INT8 e INT4 en otros repositorios del modelo base |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 3B parámetros no-embedding con soporte de contexto extendido hasta 512K tokens. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información no está disponible en los materiales proporcionados.

La innovación técnica destacable de esta distribución GGUF reside en el proceso de cuantización. Los checkpoints Q6_K y Q4_K_M se generaron con precisión mixta consciente de la sensibilidad, junto con QAD y RL-QAT en línea bajo caché KV cuantizada (q8_0/q5_1 para Q6_K y q5_1/q5_1 para Q4_K_M), mientras que Q8_0 se verificó con caché KV q8_0/q8_0. Por defecto se emplea caché KV en FP16, y la cuantización de la caché puede activarse para despliegues de contexto largo o con memoria restringida. El template de chat admite los parámetros `enable_thinking`, `preserve_thinking` y `tools`/`tool_call_format`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con trazas explícitas mediante modo de pensamiento (thinking mode), activado por defecto y desactivable para respuestas rápidas.
- Tool calling y function calling, con formato XML recomendado y JSON también soportado.
- Flujos agénticos multi-turno, con la opción `preserve_thinking` para conservar el razonamiento entre turnos en tareas de herramientas, ofimática y agentes de código.
- Procesamiento de contexto muy largo gracias a la ventana de hasta 512K tokens.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Agentes de código y automatización de tareas: con `preserve_thinking` activado y tool calling en XML, el modelo puede encadenar pasos de razonamiento entre turnos y ejecutar herramientas en pipelines de desarrollo, aprovechando su contexto de 512K para mantener el estado de tareas largas.
- Asistentes de atención al cliente multi-turno: la ventana de 512K tokens permite arrastrar historiales extensos y documentación de producto sin truncar, y el modo no-thinking reduce la latencia en respuestas simples.
- Análisis de documentos extensos: informes, contratos o bases de código de gran tamaño caben en una sola ventana de contexto, lo que facilita tareas de resumen, extracción y preguntas sobre el documento completo.
- Despliegue local en portátiles y equipos de gama media: el checkpoint Q4_K_M (2,60 GiB) cabe en dispositivos con 8 GB de RAM/VRAM, lo que permite prototipar agentes sin infraestructura cloud.
- Razonamiento matemático y lógico con trazas verificables: el modo thinking por defecto genera cadenas de razonamiento que pueden auditarse, útil en entornos educativos o de validación.
- Integración en asistentes de ofimática: la combinación de tool calling y `preserve_thinking` está pensada para tareas de oficina con múltiples pasos, como rellenar formularios o consultar APIs internas.
- Servicio de inferencia autoalojado: mediante llama.cpp u Ollama con caché KV cuantizada (q8_0) para reducir el consumo de memoria en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según el fichero: BF16 7,77 GiB; Q8_0 4,13 GiB; Q6_K 3,47 GiB; Q4_K_M 2,60 GiB.
- El Q6_K se recomienda para dispositivos con 8-16 GB; el Q4_K_M para equipos con 8 GB o para ventanas de contexto más largas; Q8_0 y BF16 requieren al menos 16 GB.
- Cabe en GPU de consumo como la RTX 4090 (24 GB) con holgura en cualquier cuantización; el Q4_K_M y el Q6_K son viables en GPUs de 8-12 GB.
- Opciones de despliegue: Ollama (etiquetas bf16, q8_0, q6_k, q4_k_m), llama.cpp (requiere versión >= v0.4.0 con soporte de arquitectura `nanbeige`) y LM Studio.
- Para contexto largo o memoria restringida puede activarse caché KV de 8 bits (`OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0` en Ollama, o `-fa on` en llama.cpp).
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B (este) | 4,17B totales (3B no-embedding) | 512K | Apache 2.0 | GGUF, BF16, FP8, INT8, INT4, DFlash2 |
| Alternativas de ~3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en los materiales proporcionados; no se han incluido alternativas para no inventar datos.

## Limitaciones y advertencias

- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de conocimiento factual extenso.
- El modo thinking por defecto incrementa el consumo de tokens y la latencia; debe desactivarse (`enable_thinking=False`) en aplicaciones que prioricen velocidad.
- El contexto de 512K exige activar cuantización de caché KV en equipos con memoria limitada; sin ella, el consumo de memoria crece de forma significativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta cuantización no incluyen garantías de calidad para dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.
- Requiere llama.cpp >= v0.4.0 con soporte de la arquitectura `nanbeige`; versiones anteriores no cargarán el modelo.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/suryatmodulus/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Versión INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Versión INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Versión DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Ollama: https://ollama.com/nanbeige/Nanbeige4.3-3B
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
