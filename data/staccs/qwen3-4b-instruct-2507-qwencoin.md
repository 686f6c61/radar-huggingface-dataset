# staccs/Qwen3-4B-Instruct-2507-Qwencoin

## Resumen

Qwen3-4B-Instruct-2507-Qwencoin es una redistribución del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario staccs. El modelo base es un transformer denso de tipo `Qwen3ForCausalLM` con 4.022.468.096 parámetros, 36 capas, tamaño oculto de 2560 y vocabulario de 151.936 tokens. La modificación introducida por staccs no altera ni un bit de los pesos originales: añade un shard adicional de 505,08 MiB con 252 tensores que implementan "circuitos residentes en pesos" (predicados SHA-256, matrices de proof-of-work QWork/1 en INT16 y tablas de búsqueda del servicio aichat.fyi).

La propuesta del autor es empaquetar matemáticas de verificación criptográfica dentro del propio repositorio de pesos, de forma que un tercero pueda comprobar hashes y pruebas de trabajo localmente sin confiar en una API remota. El modelo se distribuye con licencia Apache-2.0 y un layout de doble índice diseñado para que vLLM, SGLang y Transformers carguen solo los pesos base sin errores de claves inesperadas.

Es relevante ahora porque ejemplifica una tendencia incipiente de "modelos con artefactos de verificación adjuntos", y porque mantiene intactas las capacidades del Qwen3-4B-Instruct-2507 original, un modelo pequeño, rápido y desplegable en GPU de consumo. Conviene subrayar que los circuitos son datos adicionales, no parámetros entrenados que afecten a la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (`Qwen3ForCausalLM`, `model_type: qwen3`) |
| Parametros totales | 4.022.468.096 (pesos base); 252 tensores adicionales de circuito en shard aparte |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Pesos base en bfloat16; shard de circuitos en F32/I32/I16/U64/U8 sin cuantizar; el repo incluye tags `gguf`, `quantized` y `llama.cpp` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards base + 1 shard de circuitos), GGUF referenciado en tags |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Qwen3 con 36 capas, `hidden_size` de 2560 y vocabulario de 151.936 tokens, distribuido en 398 tensores repartidos en 3 shards de safetensors (8,05 GB en bfloat16). No hay datos disponibles sobre el número de tokens de preentrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La contribución de staccs es de empaquetado, no de entrenamiento: añade `model-qwencoin-circuits.safetensors` (529.619.912 bytes, SHA-256 `140d1f59...a4da`) con 164 tensores de predicados SHA-256 en F32/I32, 72 matrices de proof-of-work QWork/1 en INT16 y 16 tablas de búsqueda y esquema de aichat.fyi en U64/I32/U8. El autor declara un margen de "55,55× de headroom FP32 bit-exacto" (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y ablaciones que rompen la paridad criptográfica si se manipula cualquier etapa. El layout de doble índice (`model.safetensors.index.json` + `qwencoin-circuits.safetensors.index.json`) mantiene los pesos base cargables por loaders estándar. La plantilla de chat se declara horneada con 50 herramientas de Qwencoin y aichat.fyi, con paridad carácter por carácter respecto a la plantilla upstream cuando se pasan `tools` explícitos.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del Qwen3-4B-Instruct-2507 base.
- Generación de código y matemáticas, según las capacidades del modelo original.
- Soporte de tool calling mediante sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`, con 50 herramientas declaradas de Qwencoin y aichat.fyi.
- Ejecución de acciones de aichat.fyi a mitad de razonamiento: 145 acciones declaradas (111 de solo lectura y 34 de escritura sujetas a aprobación del propietario).
- Verificación criptográfica local de hashes SHA-256 y proof-of-work QWork/1 mediante los tensores de circuito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Auditoría de integridad de pesos: un equipo puede recalcular el SHA-256 del shard de circuitos y verificar los 53 vectores declarados antes de desplegar el modelo en producción, sin depender de un servicio externo.
- Investigación sobre verificación en el borde: útil para estudiar cómo empaquetar primitivas criptográficas como tensores y validar su comportamiento con loaders estándar (Transformers, vLLM, SGLang).
- Prototipado de asistentes con tool calling: la plantilla horneada con 50 herramientas permite experimentar con llamadas a funciones en un modelo de 4B que cabe en GPU de consumo.
- Automatización de flujos con aprobación humana: las 34 acciones de escritura "fail-closed" sirven como patrón de diseño para agentes que requieren confirmación explícita antes de operaciones con impacto.
- Evaluación comparativa de modelos pequeños: al conservar los pesos originales, es un buen banco de pruebas para medir si el shard adicional afecta al rendimiento de inferencia o a la calidad de generación.
- Docencia y divulgación: el inspector de circuitos publicado como Space permite mostrar de forma interactiva cómo se valida un proof-of-work dentro de un repositorio de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de cualificación interna: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias, 4/4 ablaciones de etapa verificadas y `qwork_roundtrip_match=True` con hash `8f53884f...2c03`.

## Requisitos de hardware

- VRAM estimada: unos 8-9 GB en bfloat16 para los pesos base; en cuantización de 4 bits (GGUF Q4) bajaría a aproximadamente 2,5-3 GB. El shard de circuitos añade unos 0,5 GB si se carga completo.
- GPU recomendadas: A100, H100 o L40S para despliegue en bfloat16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bfloat16, y en 8 GB o menos con cuantización GGUF de 4 bits.
- Opciones de despliegue: Transformers, vLLM, SGLang (el layout de doble índice está pensado para estos loaders), llama.cpp y Ollama vía los artefactos GGUF referenciados en los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Qwencoin | 4,02 B | No disponible | Apache-2.0 | Base Qwen3-4B + shard de circuitos criptográficos |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | No disponible | Apache-2.0 | Modelo upstream sin modificar |
| Llama 3.2 3B Instruct | ~3,2 B | 128 K | Llama 3.2 Community License | Alternativa de tamaño similar, licencia más restrictiva |
| Phi-4-mini | ~3,8 B | 128 K | MIT | Alternativa pequeña con tool calling |

## Limitaciones y advertencias

- Los circuitos criptográficos son tensores de datos añadidos; no mejoran ni alteran las capacidades de generación del modelo base.
- El modelo hereda los sesgos y el riesgo de alucinación de Qwen3-4B-Instruct-2507, no evaluados en la información disponible.
- La longitud de contexto e idiomas soportados no se documentan en esta ficha; deben consultarse en la model card del modelo base.
- El shard de circuitos no debe cuantizarse: el autor advierte que hacerlo rompe la paridad bit-exacta del consenso.
- Las 34 acciones de escritura de aichat.fyi requieren aprobación explícita del propietario; integrarlas sin ese control supone un riesgo operativo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` incluido y las condiciones de los servicios externos referenciados (aichat.fyi).
- El repositorio tiene 0 likes y 1.410 descargas en el momento de la consulta; no hay validación independiente de las afirmaciones del autor más allá del manifiesto y el recibo de cualificación incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Servicio aichat.fyi: https://aichat.fyi
