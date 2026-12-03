# staccs/Qwen3.8-27B-Qwencoin

## Resumen

Qwen3.8-27B-Qwencoin es una variante del modelo multimodal Qwen/Qwen3.8-27B (27.781.427.952 parámetros reales según safetensors) publicada por el usuario staccs. No se trata de un reentrenamiento ni de un fine-tune de los pesos base: el autor mantiene los 1199 tensores del modelo original "sin tocar" (0 bits modificados) y añade un shard adicional de 252 tensores (505,08 MiB) que codifican circuitos de consenso criptográfico Qwencoin, con predicados SHA-256 y matrices de proof-of-work QWork/1 en INT16.

El modelo base es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` (pipeline image-text-to-text) bajo licencia Apache-2.0, orientado a conversación, visión y tool calling. La modificación del autor empaqueta esos circuitos en un layout de doble índice (`dual-index-strict-safe`) para que vLLM, SGLang y Transformers estándar carguen los pesos base sin errores de claves inesperadas, y añade una plantilla de chat con 50 herramientas de Qwencoin y aichat.fyi activas "mid-thought".

La relevancia es acotada y muy específica: el modelo interesa a quien quiera verificar localmente hashes criptográficos y matemática de proof-of-work dentro de los propios ficheros de pesos, sin depender de una API remota. No aporta mejoras de razonamiento, código o visión respecto al Qwen3.8-27B original; esas capacidades provienen íntegramente del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`model_type: qwen3_5`), transformer multimodal image-text-to-text |
| Parámetros totales | 27.781.427.952 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los circuitos Qwencoin se distribuyen sin cuantizar; cuantizarlos rompe la paridad criptográfica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards base, 55,56 GB + shard de circuitos de 505,08 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal Qwen3.5 de 27,78 mil millones de parámetros con capacidad image-text-to-text, pensado para conversación y uso de herramientas. El autor no documenta detalles de arquitectura interna (hidden_size, número de capas y vocab_size figuran como "n/a" en su tabla), ni datos de entrenamiento, número de tokens o composición del dataset del modelo base.

La modificación de staccs no reentrena el modelo. Añade 252 tensores organizados en tres grupos: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices de proof-of-work QWork/1 en INT16 y 16 tablas de lookup y esquema de aichat.fyi en U64/I32/U8. Según la model card, estos circuitos alcanzan un margen FP32 bit-exacto de 55,55 veces (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y fueron validados con 53 vectores SHA-256 sin discrepancias y 4 ablaciones de etapa. El empaquetado usa tres índices safetensors (base, circuitos y merged) para compatibilidad estricta con loaders. La plantilla de chat incorpora 50 herramientas de Qwencoin y aichat.fyi con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, manteniendo paridad con la plantilla upstream cuando se pasan `tools` explícitas.

## Capacidades

- Generación de texto y conversación multi-turno (heredadas del Qwen3.8-27B base).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Tool calling y function calling, con plantilla de chat integrada.
- Ejecución de 145 acciones de aichat.fyi en mitad del razonamiento: 111 de solo lectura y 34 de escritura con aprobación explícita del propietario (redes sociales gráficas, curvas de bonos Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor).
- Verificación local de hashes SHA-256 y matemática de proof-of-work QWork/1 directamente sobre los pesos, sin `hashlib` ni API remota.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Verificación criptográfica local: un equipo de auditoría puede cargar el shard de circuitos y comprobar hashes SHA-256 contra los 53 vectores de prueba documentados, sin confiar en un servicio externo.
- Investigación en proof-of-work embebido: útil para estudiar cómo se codifican matrices PoW en tensores INT16 y cómo se preserva la exactitud bit a bit en FP32.
- Desarrollo de agentes con aprobación humana: las 34 acciones de escritura fail-closed permiten construir flujos donde el modelo propone operaciones (DEX, órdenes) y el propietario las aprueba antes de ejecutarse.
- Integración en pipelines de CI/CD: el layout de doble índice permite desplegar el modelo base en vLLM o SGLang sin errores de claves, añadiendo la capa de verificación como paso separado.
- Asistente conversacional multimodal: al conservar los pesos de Qwen3.8-27B, sirve para atención al cliente o análisis de documentos con imagen y texto, siempre que el caso no dependa de las herramientas Qwencoin.
- Reproducibilidad de artefactos: el manifiesto `QWENCOIN-BAKE-MANIFEST.json` y el recibo del shard permiten auditar la integridad de una distribución de pesos en entornos regulados.
- Docencia sobre seguridad de modelos: el "honesty boundary" de la model card sirve como ejemplo de qué se verifica localmente y qué no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de verificación de circuitos (53 vectores SHA-256 sin discrepancias, `qwork_roundtrip_match=True`, 4/4 ablaciones de etapa), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 56,1 GB en safetensors; en FP16/BF16 se necesita aproximadamente 56 GB solo para pesos, más overhead de activaciones y KV cache. En cuantización de 8 bits rondaría 28-30 GB; en 4 bits, 15-16 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización 8 bits.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización de 4 bits agresiva y contexto reducido; no cabe en BF16. El shard de circuitos (505 MiB) debe mantenerse sin cuantizar.
- Opciones de despliegue: vLLM, SGLang y Transformers (soportados explícitamente por el layout de doble índice). llama.cpp y Ollama no están confirmados para el shard de circuitos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen3.8-27B-Qwencoin | 27,78 B | no disponible | Apache-2.0 | Base Qwen3.8-27B + circuitos Qwencoin |
| Qwen/Qwen3.8-27B | 27,78 B | no disponible | Apache-2.0 | Modelo base upstream, sin circuitos |
| Alternativas de ~27 B open weight | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La única comparación fiable es contra el propio modelo base: misma arquitectura y pesos idénticos, con la diferencia del shard de circuitos y la plantilla de herramientas ampliada.

## Limitaciones y advertencias

- El modelo no mejora las capacidades del Qwen3.8-27B original; cualquier evaluación de razonamiento, código o visión debe remitirse al modelo base.
- La model card reconoce un "honesty boundary": solo se verifica localmente el shard `model-qwencoin-circuits.safetensors`; el resto de afirmaciones (por ejemplo, sobre la mainnet Qwencoin) no están cubiertas por esa verificación.
- Cuantizar los tensores de circuitos rompe la paridad criptográfica; es un requisito de integridad, no una recomendación.
- Las 34 acciones de escritura dependen de aprobación explícita del propietario; un despliegue sin ese control introduce riesgo operativo y financiero.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los sesgos y limitaciones del modelo base.
- Idiomas soportados y longitud de contexto no documentados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre los circuitos ni sobre las integraciones con aichat.fyi.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de revisión independiente.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio del proyecto: https://aichat.fyi
