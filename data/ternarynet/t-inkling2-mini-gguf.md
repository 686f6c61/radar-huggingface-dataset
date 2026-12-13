# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una compilación cuantizada en formato ternario del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por TernaryNet para su uso con una bifurcación específica de llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.072.434.176 parámetros totales (aproximadamente 26 mil millones), según los datos reales de safetensors. Esta versión reduce el checkpoint original NVFP4 de unos 20 GB a un archivo GGUF de 7,78 GB mediante el uso de códigos ternarios y de cinco niveles en los expertos enrutados, manteniendo atención, cabeza de salida y embeddings en Q5_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26B parámetros con contexto de hasta 1.048.576 tokens en hardware de consumo y profesional de gama alta, gracias a la compresión extrema de pesos. Sin embargo, requiere una bifurcación no oficial de llama.cpp (rama `inkling`, release `inkling-v1-036fa84`) que añade los tipos de peso T3_1 y P5_1, ausentes en el llama.cpp upstream. El modelo está pensado para generación de texto, razonamiento multi-paso y llamadas a herramientas, con un modo de "esfuerzo de pensamiento" configurable y un cabezal de borrador DSpark opcional para decodificación especulativa.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la dependencia de una bifurcación de llama.cpp sin binarios precompilados y con advertencias de estabilidad (problema de muestreo con múltiples slots) introduce riesgos operativos que deben considerarse antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con loop y pesos de posición relativa; cuantización ternaria y de cinco niveles en expertos enrutados |
| Parámetros totales | 26.072.434.176 (26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto propio del modelo) |
| Tipos de cuantización | T3_1 (ternario, 1,75 bits/peso), P5_1 (cinco niveles, 2,50 bits/peso), Q5_0 (5,5 bits/peso) para atención, cabeza de salida y embeddings; normas, router, loop y pesos de posición relativa en formato original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `T-Inkling2-Mini.gguf`, 7,78 GB; sha256 `1f933abc966868a8599554066e30ff24f8b371991364d69a1eee7f8b6a25dcfa`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura transformer con mezcla de expertos (MoE), según indican las etiquetas y la model card. La versión de TernaryNet conserva la estructura del modelo original, pero sustituye los pesos de los expertos enrutados por formatos empaquetados exactos: aproximadamente la mitad de los expertos usa códigos ternarios {-1, 0, 1} con una escala fp16 por cada 128 pesos (tipo T3_1, 1,75 bits/peso), y la otra mitad usa códigos de cinco niveles {-2..2} con una escala fp16 por cada 128 pesos (tipo P5_1, 2,50 bits/peso). La atención, la cabeza de salida y los embeddings se mantienen en Q5_0 (5,5 bits/peso), mientras que las normas, el router, los pesos de loop y de posición relativa conservan el formato original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta versión cuantizada no detalla esos aspectos. Como innovaciones técnicas destacables, el modelo incorpora un mecanismo de "loop" con pesos específicos, un modo de esfuerzo de pensamiento (`reasoning_effort`) con siete niveles (none, minimal, low, medium, high por defecto, xhigh, max), una técnica opcional llamada LoopCD que contrasta la pasada final del loop con la primera para acortar el razonamiento entre un 10 y un 25 % (a costa de un 9-14 % más de latencia en decodificación y un 12,5 % más de caché de atención), y un cabezal de borrador DSpark (`inkling2mini_dspark_q8_0.gguf`, 452.934.304 bytes) para decodificación especulativa con 3-4 tokens por paso.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento configurable mediante el campo `reasoning_effort` (siete niveles).
- Llamadas a herramientas (tool calling / function calling) a través de la API compatible con OpenAI que expone `llama-server` en `/v1/chat/completions`, sin necesidad de flag de plantilla de chat.
- Razonamiento extendido en tareas difíciles: la model card advierte que las respuestas en tareas de razonamiento complejas son largas y requieren al menos 64k tokens de salida.
- Decodificación especulativa opcional mediante el cabezal DSpark, que acelera la generación (hasta 344 tokens/s en RTX PRO 6000 frente a 234 sin él).
- Optimización opcional LoopCD para acortar el razonamiento y reducir el consumo de tokens de pensamiento.
- Capacidad multimodal: no disponible en esta release (texto únicamente; no incluye archivo de proyector de imágenes).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Asistentes conversacionales de contexto largo: el modelo soporta hasta 1.048.576 tokens de contexto, lo que permite gestionar conversaciones multi-turno extensas o documentos completos sin truncar, usando `-c` para dimensionar la caché del servidor según el número de slots.
- Razonamiento complejo en tareas de análisis: con el modo `reasoning_effort` en `high` o `xhigh`, el modelo puede emplearse en pipelines de resolución de problemas matemáticos, lógicos o de planificación, reservando al menos 64k tokens de salida para respuestas largas.
- Integración en pipelines con tool calling: al exponer una API compatible con OpenAI, puede conectarse a frameworks de agentes que invoquen funciones externas (consultas a bases de datos, APIs, calculadoras) sin necesidad de adaptadores adicionales.
- Despliegue en hardware de consumo de gama alta: con 7,78 GB de pesos, cabe en GPUs como la RTX PRO 6000 o incluso en Apple M2 Pro con Metal (32,5 tokens/s en decodificación), lo que permite prototipado local y pruebas sin infraestructura de datacenter.
- Servicio de inferencia de bajo coste en producción: en H100 alcanza 219 tokens/s de decodificación (280 con draft head) y en L40S 147 tokens/s (210 con draft head), lo que lo hace adecuado para servir cargas moderadas con una sola GPU.
- Aceleración de respuestas en tiempo real: el cabezal DSpark opcional permite decodificación especulativa con 3-4 tokens por paso, útil en aplicaciones interactivas donde la latencia de generación es crítica (chat en vivo, autocompletado).
- Investigación en cuantización extrema: el formato ternario y de cinco niveles empaquetado exacto sirve como banco de pruebas para estudiar el impacto de la compresión agresiva en modelos MoE de 26B parámetros.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad (tokens por segundo) en la bifurcación de llama.cpp, con prompt de 512 tokens y 128 tokens generados para `llama-bench`, y media de 12 prompts de 128 tokens para la columna del cabezal de borrador:

| Dispositivo | Prompt (tok/s) | Decode (tok/s) | Decode con LoopCD | Decode con draft head |
|---|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.609 | 234 | 202 | 344 |
| NVIDIA H100 | 6.044 | 219 | 192 | 280 |
| NVIDIA L40S | 6.438 | 147 | 126 | 210 |
| Apple M2 Pro (Metal) | 296 | 32,5 | 29,7 | 36,3 |

La model card menciona una comparación de benchmarks entre este archivo y el modelo original (Inkling 2 Mini en GGUF NVFP4 de 17,6 GB, con activaciones de 8 bits), pero los resultados numéricos de esa comparación no se incluyen en la información disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 7,78 GB; un slot de 262.144 tokens requiere 23,2 GB en RTX PRO 6000 (pesos incluidos), según la model card.
- GPU recomendadas: NVIDIA RTX PRO 6000 (234 tok/s decode), H100 (219 tok/s), L40S (147 tok/s); Apple M2 Pro con Metal (32,5 tok/s).
- Cabe en GPU de consumo: sí, en GPUs con al menos ~8-10 GB de VRAM para contextos pequeños; para contextos largos se necesita más memoria (23,2 GB para 262k tokens).
- Opciones de despliegue: exclusivamente la bifurcación de TernaryNet de llama.cpp (rama `inkling`, release `inkling-v1-036fa84`, solo código fuente, sin binarios precompilados). El llama.cpp upstream no puede cargar el archivo porque los tipos T3_1 y P5_1 no forman parte de upstream. Compilación con `-DGGML_CUDA=ON` o `-DGGML_METAL=ON` en Mac.
- Latencia y throughput: ver tabla de benchmarks; el modo LoopCD reduce la decodificación un 9-14 % y el draft head la acelera hasta un 47 % en RTX PRO 6000 (344 frente a 234 tok/s).
- Advertencia de estabilidad: con backend sampling (`-bs`) y más de un slot en uso, en el release `inkling-v1-036fa84` puede reutilizarse una muestra aleatoria obsoleta, lo que aumenta la probabilidad de repeticiones en respuestas largas; hasta que se publique el arreglo, definir `LLAMA_SCHED_SLOTS=0` en el entorno del servidor. El comando de inicio rápido sin `-bs` no se ve afectado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (este) | 26,07B | 1.048.576 | GGUF ternario/P5, 7,78 GB | Apache 2.0 | Bifurcación de llama.cpp, solo código fuente |
| Inkling 2 Mini (original) | 26,07B (base) | 1.048.576 | NVFP4 GGUF, 17,6 GB (checkpoint ~20 GB) | Apache 2.0 (según base) | GGUF NVFP4 en ggml-org; checkpoint publicado |
| Alternativas de 26B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (26B MoE con contexto de 1M tokens) en la documentación proporcionada. La comparación directa más relevante es con el propio modelo base Inkling 2 Mini en su versión NVFP4, que ocupa 17,6 GB frente a los 7,78 GB de esta versión, con una velocidad de decodificación no especificada en la información disponible.

## Limitaciones y advertencias

- Dependencia de una bifurcación no oficial de llama.cpp: el archivo no carga en llama.cpp upstream; requiere la rama `inkling` y el release `inkling-v1-036fa84`, sin binarios precompilados (solo código fuente), lo que añade fricción de despliegue y riesgo de falta de mantenimiento.
- Problema de estabilidad conocido: con backend sampling y múltiples slots, las respuestas largas pueden caer en repeticiones; se recomienda `LLAMA_SCHED_SLOTS=0` hasta que se publique el arreglo.
- Solo texto: esta release no incluye proyector de imágenes, por lo que no hay capacidades de visión.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación en la información disponible; al ser un modelo de razonamiento con respuestas largas, la verificación humana es recomendable en producción.
- Sesgos conocidos: no disponible (no se documentan sesgos en la model card).
- Limitaciones de idioma: no se especifican los idiomas soportados; no hay garantías documentadas para castellano u otras lenguas distintas del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base (thinkingmachines/Inkling-2-Mini) debe verificarse por separado, ya que la model card solo declara Apache 2.0 para esta compilación.
- Respuestas largas en tareas difíciles: se deben reservar al menos 64k tokens de salida, lo que incrementa el coste y la latencia en cargas de razonamiento.
- El modo LoopCD y el cabezal DSpark son opcionales y no producen salidas idénticas a las del modelo sin ellos (la verificación cambia la forma del batch en el caso del draft head).
- El campo `reasoning_effort` con valor `none` acorta el pensamiento pero no lo elimina por completo.
- Contexto efectivo limitado por la VRAM: aunque el modelo soporta 1.048.576 tokens, un slot de 262.144 tokens ya consume 23,2 GB en RTX PRO 6000, por lo que contextos completos requieren hardware de gama muy alta.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Bifurcación de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release de la bifurcación: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1-036fa84
- Documentación de la bifurcación: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
