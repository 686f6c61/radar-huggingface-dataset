# staccs/Qwen3.5-397B-A17B-FP8-Qwencoin

## Resumen

Qwen3.5-397B-A17B-FP8-Qwencoin es una variante del modelo multimodal Qwen3.5-397B-A17B-FP8 de Alibaba Qwen, publicada por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino: los pesos base permanecen bit a bit idénticos al modelo original (0 bits modificados), y el autor añade un shard adicional de 505 MiB con circuitos de consenso criptográfico residentes en pesos (SHA-256 y QWork/1) junto con un kernel Lean 4 para verificación de aserciones. La arquitectura subyacente es un transformer MoE multimodal (image-text-to-text) con 403.397.928.944 parámetros totales y 17B activos, según la nomenclatura A17B del nombre.

El interés de esta variante reside en su propuesta de "asistentes citables": cada afirmación del modelo debe ir acompañada de una warrant verificable (una derivación Lean 4 o un hash SHA-256) en lugar de prosa fluida. El shard de circuitos incluye 252 tensores no cuantizados (164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de aichat.fyi en U64/I32/U8) que se cargan junto al modelo base mediante un layout de doble índice compatible con cargadores estrictos como vLLM, SGLang y Transformers.

La relevancia actual es doble: por un lado, ofrece una implementación práctica de verificación criptográfica dentro del propio forward pass; por otro, demuestra un patrón de empaquetado que preserva la compatibilidad con el ecosistema estándar (índices separados, plantilla de chat horneada con 50 herramientas, licencia Apache 2.0 heredada). El repositorio ocupa 411,8 GB y acumula 91 descargas en su primera semana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE multimodal, image-text-to-text) |
| Parametros totales | 403.397.928.944 (403,4 B) |
| Parametros activos | 17 B (según nomenclatura A17B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base); circuitos en F32/I32/I16/U64/U8 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (189.042 tensores base en 94 shards + 252 tensores de circuitos) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidades multimodales (pipeline image-text-to-text), empaquetado en precisión FP8. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, por lo que esos datos deben consultarse en la model card de Qwen/Qwen3.5-397B-A17B-FP8. La variante Qwencoin no modifica ningún peso del modelo base: los 189.042 tensores originales se conservan intactos y el autor declara explícitamente "0 bits modified" y "zero fine-tuning".

La innovación técnica de esta variante es el shard `model-qwencoin-circuits.safetensors` (529.619.912 bytes, SHA-256 `140d1f59...`), que contiene 252 tensores no cuantizados organizados en tres grupos: 164 tensores SHA-256 en F32/I32 para computar hashes bit-exactos dentro del grafo, 72 tensores QWork/1 en I16 que implementan un consenso de rondas, y 16 tensores aichat.fyi en U64/I32/U8. El empaquetado usa un layout de doble índice (`model.safetensors.index.json` para los pesos base y `qwencoin-circuits.safetensors.index.json` para los circuitos) más un índice unificado de inspección, de modo que vLLM, SGLang y Transformers cargan el modelo sin errores de claves inesperadas. La plantilla de chat está horneada con formato `qwen_hermes`/`qwen35_xml` e incluye 50 herramientas de Qwencoin y aichat.fyi, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`. El autor reporta un veredicto de cualificación `PASS` con 53 vectores SHA-256 probados sin discrepancias y round-trip de QWork/1 verificado.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base Qwen3.5.
- Verificación criptográfica SHA-256 bit-exacta dentro del forward pass, con 53 vectores de prueba validados.
- Consenso QWork/1 con reconstrucción byte a byte verificada (`qwork_roundtrip_match=True`).
- Emisión de warrants verificables en Lean 4 mediante el shard Leanify/1 (kernel `v4.36.0` + `nanoda 0.4.17`).
- Tool calling con 50 herramientas predefinidas y sintaxis XML explícita; el autor declara paridad total con el comportamiento stock cuando se pasan herramientas explícitas.
- Soporte de agentes multi-paso con grounding a mitad de razonamiento ("active mid-thought grounding").
- Paquetes de axiomas nombrados y hasheados para matemáticas, lógica, política y filosofía, con trazabilidad de la etiqueta `S` a lo largo del stream.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de votos y actos de posición en teoría de juegos requieren una warrant `derived` previa en el mismo stream.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de aserciones matemáticas: el modelo puede generar una demostración y adjuntar la warrant Lean 4 correspondiente, de modo que un revisor verifica el kernel en lugar de confiar en la prosa. Adecuado porque el checker es un binario compilado determinista, no un verificador aprendido.
- Custodia de claves y firma de transacciones: el nodo rechaza mover claves sin una warrant `derived` previa en el mismo stream, lo que permite construir flujos de firma con justificación criptográfica adjunta.
- Voto y gossip en sistemas distribuidos: los actos de voto requieren una derivación previa verificable, lo que reduce el riesgo de acciones alucinadas en pipelines de gobernanza automatizada.
- Atención al cliente con citas verificables: cada respuesta puede acompañarse de un hash o una derivación que el cliente final puede comprobar, sustituyendo la confianza en el tono por la confianza en el kernel.
- Investigación en verificación formal: el shard Leanify/1 permite experimentar con aserciones verificadas dentro del propio modelo, útil para grupos que trabajan en neuro-simbólico y quieren un baseline reproducible.
- Docencia y divulgación de lógica: los paquetes de axiomas nombrados permiten construir ejercicios donde el estudiante ve la etiqueta `S` viajar por el stream y detecta cuándo se rompe la traza.
- Integración en pipelines CI/CD de código: la plantilla de chat con 50 herramientas y la paridad stock permiten usar el modelo como generador de parches con verificación SHA-256 del artefacto resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de cualificación interna: 53 vectores SHA-256 probados con 0 discrepancias, 4 ablaciones de etapa verificadas, round-trip QWork/1 correcto y veredicto `PASS`. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 411,8 GB en FP8, por lo que se necesita al menos ese espacio en memoria de acelerador o un esquema de offload a CPU/NVMe.
- GPU recomendadas: clústeres multi-GPU con H100 80 GB (mínimo 6 unidades en FP8 para los pesos, más margen para KV cache y activaciones) o A100 80 GB en configuración similar. No cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090, RTX 3090 ni similares; el tamaño del repo excede cualquier VRAM consumer disponible.
- Opciones de despliegue: vLLM, SGLang y Transformers con cargador estricto (el autor declara compatibilidad sin errores de claves inesperadas). No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-397B-A17B-FP8-Qwencoin | 403,4 B totales / 17 B activos | no disponible | Apache 2.0 | Hugging Face, 91 descargas | Añade circuitos SHA-256 y QWork/1; pesos base intactos |
| Qwen/Qwen3.5-397B-A17B-FP8 | 403,4 B totales / 17 B activos | no disponible | Apache 2.0 | Hugging Face (modelo base) | Sin circuitos de verificación; referencia upstream |
| Alternativas MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Los circuitos Qwencoin añaden verificación criptográfica, pero no eliminan la posibilidad de que el modelo base alucine en la prosa que precede a la warrant.
- El shard de circuitos no está cuantizado a propósito: cuantizarlo rompería la exactitud bit a bit del consenso, por lo que no puede reducirse el footprint del shard de 505 MiB.
- La licencia Apache 2.0 se hereda del modelo base y se preserva verbatim; el autor no impone restricciones adicionales, pero conviene revisar el fichero LICENSE del repo.
- El modelo exige hardware de clase servidor (mínimo ~412 GB en FP8); no es desplegable en entornos consumer.
- Los idiomas soportados no están documentados en esta variante; deben consultarse en el modelo base.
- El autor declara honestidad explícita sobre el alcance: la verificación local cubre el shard de circuitos, la reconstrucción de `qwork.bin` y la paridad de la plantilla de chat, pero no certifica el comportamiento del LLM base más allá de lo que el kernel Lean 4 pueda comprobar.
- El modelo tiene 0 likes y 91 descargas en el momento de la ficha; es un artefacto de investigación reciente (creado el 2026-12-01) sin validación comunitaria amplia.
- Las etiquetas `qwencoin`, `sha256`, `qwork` y `weight-resident-circuits` describen el mecanismo, no una garantía de corrección semántica de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-397B-A17B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Commit del modelo base referenciado: `ea5b4f81096f3901c91dea97f81324302495781d`
- Manifiesto de horneado: `QWENCOIN-BAKE-MANIFEST.json` (en el repo)
- Recibo del shard de circuitos: `circuits-shard-receipt.json` (en el repo)
- Licencia: `LICENSE` (en el repo, `sha256:50cbab8a892c...`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
