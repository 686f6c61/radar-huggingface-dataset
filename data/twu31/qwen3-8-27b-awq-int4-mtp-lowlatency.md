# Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency

## Resumen

Qwen3.8-27B-AWQ-INT4-MTP-LowLatency es una reconstrucción cuantizada del modelo multimodal Qwen3.8-27B, publicada por el usuario Twu31 en Hugging Face. El checkpoint combina pesos INT4 (W4A16, grupo simétrico de tamaño 128) generados con AutoRound y almacenados en formato compressed-tensors, una cabeza de salida en INT8, una torre de visión mantenida en BF16 y una cabeza borrador MTP (multi-token prediction) en BF16 integrada en el propio repositorio. El objetivo declarado es reducir la latencia de inferencia manteniendo la calidad del modelo base de 27 mil millones de parámetros.

El problema que aborda es el de la inferencia de baja latencia en un solo acelerador para modelos multimodales grandes: el autor reporta 171,64 tok/s en respuestas de 512 tokens en un flujo único sobre una RTX 6000 Ada de 48 GB, gracias a la decodificación especulativa opcional (MTP-2 integrado o un borrador DFlash2 INT4 separado) y a una planificación por tamaño de lote que pausa las propuestas de borrador por encima de seis peticiones simultáneas. En tráfico mixto, esa pausa reduce el P95 de finalización de respuestas cortas en un 14,4 % respecto a la configuración fija K7 mientras conserva el 99,35 % del throughput agregado.

Es relevante ahora porque los modelos Qwen3.x con capacidades de visión y contexto largo son cada vez más usados en despliegues de producción, y este tipo de cuantizaciones especializadas con decodificación especulativa incorporada permiten servirlos en hardware de gama alta profesional sin recurrir a clústeres multi-GPU. Todo el contenido de esta ficha proviene de la model card del autor y de los metadatos del repositorio; los datos que no aparecen en esa información se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5/Qwen3.8; el autor menciona además caché SSM (`--mamba-ssm-cache-dtype`), detalle de arquitectura interna no disponible |
| Parametros totales | 27B según el nombre y el modelo base Qwen/Qwen3.8-27B (recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens en la configuración de referencia del autor (límite máximo del modelo base no disponible) |
| Tipos de cuantizacion | INT4 W4A16 simétrico con group size 128 (rama `main`, AutoRound + compressed-tensors); ramas separadas AWQ y GPTQ; cabeza de salida en INT8; torre de visión en BF16; borrador DFlash2 INT4 opcional |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, con kernels Marlin en vLLM) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un modelo multimodal de la familia Qwen3.5/Qwen3.8 con pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto. La model card menciona explícitamente una caché SSM (`mamba-ssm-cache-dtype`), lo que sugiere componentes de estado recurrente en la arquitectura, pero no se detalla la estructura interna ni la proporción de capas de atención clásica frente a capas de estado. Tampoco se especifican la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO: esos datos pertenecen al modelo base y no aparecen en la información disponible.

La innovación técnica de este repositorio está en la cuantización y la decodificación especulativa. Los pesos de `main` se generan con AutoRound en INT4 simétrico W4A16 (grupo de 128) y se empaquetan con compressed-tensors para usar los kernels Marlin de vLLM. Se incluye una cabeza borrador MTP-2 en BF16 que permite decodificación especulativa sin depender de un modelo borrador separado, y se ofrece como opción complementaria un borrador DFlash2 en INT4. El autor valida además una configuración de especulación dinámica: siete tokens borrador con una a cinco peticiones programadas, y pausa automática de nuevas propuestas entre seis y ocho peticiones, con reanudación al bajar la demanda. Las mediciones se hicieron con vLLM 0.36.0rc1.dev521+g628f5ce85, Marlin, CUDA graphs completos y parciales, y prefix caching activado.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento opcional (activado o desactivado mediante `chat_template_kwargs` con `enable_thinking`; si se usan internamente, son etiquetas think).
- Comprensión de imágenes: la pipeline declarada es image-text-to-text y la torre de visión se conserva en BF16.
- Razonamiento y matemáticas: el modo thinking está soportado por el modelo base; no se publican métricas específicas en la información disponible.
- Soporte de prefijo y caché de prompts en vLLM (`--enable-prefix-caching`, `--prefix-match-unit 16`), útil para agentes con system prompts repetidos.
- Servido como endpoint compatible con OpenAI a través de `vllm serve` (`endpoints_compatible` en los tags).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.
- Decodificación especulativa integrada (MTP-2) o con borrador externo DFlash2, con planificación dinámica segmentada por tamaño de lote.

## Casos de uso

- Asistente conversacional de baja latencia en un solo motor: con 171,64 tok/s en flujo único para respuestas de 512 tokens, el modelo puede generar respuestas largas en torno a tres segundos sobre una estación de trabajo con RTX 6000 Ada, adecuado para interfaces interactivas con chunks de streaming rápidos.
- Atención al cliente con ráfagas de preguntas cortas: la configuración con pausa de borradores en seis peticiones reduce el P95 de finalización de respuestas cortas de 509,59 ms a 436,16 ms, por lo que es la opción recomendada cuando llegan picos de hasta ocho consultas simultáneas.
- Análisis de documentos con imágenes: al admitir entrada image-text-to-text, puede extraer información de capturas, escaneos o diagramas y redactar resúmenes; la cuantización solo afecta a los pesos del decodificador, mientras la torre de visión permanece en BF16.
- Backend de agentes y automatización: el servidor vLLM expuesto como endpoint compatible con OpenAI permite integrarlo con frameworks de agentes y flujos con prefijos largos repetidos, beneficiándose del prefix caching habilitado en la receta de referencia.
- Generación de texto en inglés y chino para productos bilingües: los dos idiomas oficiales del modelo cubren especialmente documentación técnica, soporte y localización.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye ramas separadas AWQ y GPTQ además de `main` con AutoRound, lo que permite medir en el mismo hardware y carga el efecto de cada algoritmo sobre throughput y latencia.
- Prototipado de decodificación especulativa en investigación: la combinación de MTP-2 en BF16 y un borrador DFlash2 INT4 con planificación adaptativa por batch ofrece un caso de estudio reproducible con los comandos y pesos exactos publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en una RTX 6000 Ada de 48 GB con 9 GiB de KV cache, por correo de 12 prompts y 512 tokens de salida:

| Configuración | Flujo único, 512 tokens (tok/s) | TTFT corto en tráfico mixto, P95 | Finalización corta en tráfico mixto, P95 | Peticiones/s agregadas |
|---|---:|---:|---:|---:|
| K7 fijo | 171,73 | 243,86 ms | 509,59 ms | 5,008 |
| Pausa en 2 | 171,73 | 242,58 ms | 437,30 ms | 4,764 |
| Pausa en 6 | 171,64 | 244,97 ms | 436,16 ms | 4,976 |

En el escenario de ocho peticiones activas, el P95 de finalización corta cayó de 513,48 ms a 438,39 ms con pausa en seis. La reducción frente a K7 fijo es de 73,43 ms con intervalo de confianza del 95 % emparejado de 57,73 a 89,00 ms. No hay datos comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el autor indica un checkpoint INT4 de 18,2 GB más torre de visión BF16 y cabeza de salida INT8; en la configuración medida se reservaron 9 GiB para KV cache con `max-model-len 12288` y `max-num-seqs 8`, dentro de una GPU de 48 GB con `gpu-memory-utilization 0.92`.
- GPU de referencia: RTX 6000 Ada de 48 GB, única GPU para todas las pruebas publicadas.
- Cabe en GPU de consumo: no hay una medición publicada para RTX 4090/5090; por el tamaño del checkpoint (18,2 GB en pesos INT4) y la caché KV configurada, no se garantiza que quepa en GPU de 24 GB con contexto largo sin reducir `max-model-len` o el número de secuencias. Debe validarse empíricamente.
- Despliegue: vLLM (versión mínima recomendada 0.29 o superior; los benchmarks usan una pre-versión de 0.36), con backend FLASH_ATTN, soporte de compilación CUDA graphs y caché Mamba en BF16. No se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: 171,64 tok/s en flujo único de 512 tokens con DFlash2 dinámico; P95 de primer token en tráfico mixto de unos 243-245 ms; alrededor de 5 peticiones/s agregadas en el escenario mixto.
- El uso con `--language-model-only` permite servir solo texto y evitar cargar la torre de visión si no se necesitan capacidades de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency | 27B (sin verificar) | 12.288 en config de referencia | Apache 2.0 | safetensors INT4 + compressed-tensors | 171,64 tok/s flujo único; 5 peticiones/s mixto (RTX 6000 Ada) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache 2.0 | safetensors BF16 | no disponible |
| Ramas AWQ y GPTQ del mismo repositorio | 27B (sin verificar) | no disponible | Apache 2.0 | safetensors AWQ / GPTQ | no disponible en la información proporcionada |

No se han identificado otros modelos cuantizados comparables en la información disponible. La comparación con el modelo base a nivel de calidad queda pendiente de mediciones que el autor no publica.

## Limitaciones y advertencias

- La cuantización INT4 (W4A16, grupo 128) puede degradar la calidad frente al modelo base BF16; el autor no publica evaluación de calidad comparando cuantizado y sin cuantizar más allá de comprobaciones funcionales de 48 respuestas cortas.
- El texto generado puede variar con el batching aunque se use temperatura cero, según advierte la propia model card.
- Los benchmarks de latencia se midieron en un entorno muy concreto: vLLM 0.36.0rc1.dev521+g628f5ce85, RTX 6000 Ada 48 GB, 9 GiB de KV cache, prompts fijos y `enable_thinking` desactivado. Cualquier variación de versión, hardware o carga puede alterar los resultados.
- La configuración con pausa de borradores solo está especificada para hasta ocho peticiones simultáneas (`[[1,5,7],[6,8,0]]`); por encima de ese límite no hay mediciones publicadas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada; como todo modelo de lenguaje, puede generar contenido incorrecto o inventado y debe verificarse su salida en aplicaciones críticas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y las atribuciones requeridas.
- Los pesos están pensados para vLLM con kernels Marlin y funcionalidades específicas (DFlash2, MTP); no se documenta compatibilidad con otros motores de inferencia ni con llama.cpp u Ollama.
- El nombre del repositorio conserva "AWQ" aunque `main` es AutoRound; es fácil confundir las ramas y el autor avisa de que el repo hermano de borrador lleva "INT8" en el nombre aunque su revisión INT4 sea la que se usa aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Rama AWQ (llmcompressor): https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency/tree/awq-llmcompressor
- Rama GPTQ (llmcompressor): https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency/tree/gptq-llmcompressor
- Borrador DFlash2 (revisión INT4): https://huggingface.co/Twu31/Qwen3.8-27B-DFlash2-INT8-LowLatency/tree/int4
- vLLM (commit usado en las pruebas): https://github.com/vllm-project/vllm/tree/628f5ce85be7dcb296b5d41c1b665ebff0ddea93
