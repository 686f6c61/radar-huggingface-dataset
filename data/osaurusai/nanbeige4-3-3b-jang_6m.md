# OsaurusAI/Nanbeige4.3-3B-JANG_6M

## Resumen

Nanbeige4.3-3B-JANG_6M es una cuantización de 6 bits por peso (con capas selectivas en 8 bits) del modelo Nanbeige4.3-3B, publicada por OsaurusAI para su ejecución nativa en Apple Silicon mediante el runtime Osaurus y la librería MLX. El modelo base, desarrollado por Nanbeige, es un transformer con arquitectura "looped": 22 capas de decoder que se ejecutan dos veces sobre pesos compartidos, dando una profundidad efectiva de 44. Está orientado a tareas de programación, uso de terminal, tool calling y razonamiento, con soporte bilingüe inglés-chino y una ventana de contexto de 524.288 tokens.

La relevancia de esta ficha radica en que el bundle reduce el modelo BF16 de 7,77 GiB a 3,84 GiB en un único shard, manteniendo un 96,21% de acuerdo top-1 con el original en un conjunto multi-dominio reservado y un 97,67% sobre trazas de razonamiento nativas. El autor reporta además una velocidad de decodificación de aproximadamente 114,8 tok/s en `vmlx-swift`, lo que lo sitúa como una opción práctica para inferencia local en Mac con memoria unificada.

El modelo tiene 4.169.800.704 parámetros totales según safetensors (3B no-embedding), licencia Apache-2.0, y requiere el runtime Osaurus 1.0.19 o superior, ya que la gestión del bucle (doble pasada de capas, 44 slots de caché KV y normalización final por iteración) no está soportada por runtimes genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas de decoder ejecutadas 2 veces, profundidad efectiva 44) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Afín MLX, group size 32, escalas/biases/norms en bfloat16; attention 8-bit, MLPs interiores 6-bit, MLPs de frontera de bucle 8-bit, `lm_head` 8-bit, `embed_tokens` 6-bit |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, un único shard de 513 tensores) |

## Arquitectura y entrenamiento

El modelo base es un Looped Transformer con 22 capas de decoder que se aplican dos veces sobre los mismos pesos (`num_loops = 2`), resultando en 44 slots de caché KV (`slot = layer_idx + loop_idx * num_hidden_layers`). La normalización final (`model.norm`) se ejecuta al término de cada bucle (`skip_loop_final_norm = false`), un detalle que impide plegarla en la cuantización. Usa atención con 48 cabezas Q y 8 KV, `head_dim` de 128, `rope_theta` de 120.000.000 y rotación NeoX de media vuelta. El modelo soporta modo "thinking" híbrido activable o desactivable y llamadas a herramientas en XML nativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card del bundle cuantizado no detalla el proceso de entrenamiento del modelo base; solo documenta el proceso de calibración de la cuantización: 970.511 tokens de forward (905.370 de prompt más 65.141 tokens generados nativamente en BF16), repartidos entre coding (26 lenguajes), uso agéntico de herramientas XML, terminal/CLI, razonamiento y conversación en/zh, con un 54% en modo thinking-on y un 46% en thinking-off. Se empleó escalado AWQ de potencia de dos plegado en las layer norms y búsqueda de rangos por grupo con matrices Hessianas ponderadas por activación.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking activable (`enable_thinking=True` por defecto) y desactivable para respuestas rápidas.
- Generación y comprensión de código en múltiples lenguajes (la calibración cubrió 26).
- Uso de terminal y comandos CLI.
- Tool calling / function calling nativo en formato XML (`<tool_call><function=...><parameter=...>`) y también en JSON (`tool_call_format="json"`).
- Razonamiento multi-paso y flujos agénticos con preservación del bloque de razonamiento entre turnos (`preserve_thinking=True`).
- Contexto largo de hasta 524.288 tokens para conversaciones y documentos extensos.
- Capacidad bilingüe en y zh, sin soporte declarado de otros idiomas.

## Casos de uso

- Agente de coding en local: el modelo puede generar, revisar y refactorizar código en múltiples lenguajes dentro de un IDE o pipeline, aprovechando el modo thinking y la ventana de 512K tokens para mantener el contexto de un repositorio completo.
- Automatización de terminal y CLI: puede interpretar la salida de comandos, proponer comandos correctivos y encadenar operaciones en un bucle agéntico, adecuado para tareas de administración de sistemas asistida.
- Asistente de tool calling en producción: con tool calls XML nativos y `preserve_thinking` activado, encaja en orquestadores que necesitan mantener el razonamiento entre llamadas a herramientas en conversaciones multi-turno.
- Atención al cliente bilingüe en/zh: la ventana de 512K tokens permite gestionar historiales largos y documentación de referencia sin truncar, con respuestas en inglés o chino.
- Análisis de documentos extensos: resumen y extracción de información sobre contratos, informes o bases de código de cientos de miles de tokens en una sola pasada.
- Inferencia local en Mac para prototipado: al ocupar 3,84 GiB y decodificar a ~115 tok/s en `vmlx-swift`, permite desarrollar y validar agentes en un portátil Apple Silicon antes de desplegar en servidores.
- Evaluación de razonamiento con trazas: útil para investigación que requiera inspeccionar cadenas de razonamiento nativas, dado el alto acuerdo top-1 (97,67%) con el modelo BF16 en trazas reservadas.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Bundle | Tamano | Bits/peso | KL reservado ↓ | Top-1 reservado ↑ | KL trazas ↓ | Top-1 trazas ↑ | Decode Swift (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B (BF16) | 7,77 GiB | 16,0 | 0 | 100% | 0 | 100% | — |
| JANG_8M | 4,37 GiB | 9,00 | 0,0261 | 97,28% | 0,0019 | 98,15% | 109,0 |
| JANG_6M | 3,84 GiB | 7,90 | 0,0396 | 96,21% | 0,0029 | 97,67% | 114,8 |
| RTN 6M g64 sin calibrar | 3,38 GiB | 6,96 | 0,1118 | 92,34% | 0,0118 | 94,67% | — |

Desglose por dominio para JANG_6M (KL medio · top-1):

| Dominio | Posiciones | KL · top-1 |
|---|---:|---|
| Razonamiento | 9.691 | 0,0065 · 97,41% |
| Conversación en/zh | 14.316 | 0,0209 · 96,40% |
| Coding | 15.247 | 0,0387 · 96,68% |
| Terminal / CLI | 3.275 | 0,0476 · 96,79% |
| Agéntico / herramientas XML | 18.076 | 0,0712 · 94,92% |
| Trazas de razonamiento nativas | 14.504 | 0,0029 · 97,67% |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 3,84 GiB para los pesos en el bundle JANG_6M; en la práctica se requiere margen adicional para el caché KV (44 slots) y el estado del runtime.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el runtime Osaurus y `vmlx-swift` son específicos de Apple Silicon. No se documenta soporte para A100, H100 ni RTX 4090 en esta información.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon; no se declara compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: Osaurus 1.0.19 o superior y `vmlx-swift` (runtime nativo que implementa `NanbeigeModel` y lee el bloque `jang_runtime` de `config.json`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~114,8 tok/s de decodificación en `vmlx-swift` (`BatchEngine`), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-JANG_6M | 4,17B | 524.288 | Apache-2.0 | safetensors MLX / Osaurus | Cuantizado 6-8 bit, 3,84 GiB |
| Nanbeige4.3-3B-JANG_8M | 4,17B | 524.288 | Apache-2.0 | safetensors MLX / Osaurus | Cuantizado 8-9 bit, 4,37 GiB, mayor fidelidad |
| Nanbeige4.3-3B (BF16) | 4,17B | 524.288 | Apache-2.0 | safetensors BF16 | Referencia sin cuantizar, 7,77 GiB |

No se dispone de información sobre otros modelos comparables de la misma categoría (looped transformer orientado a agentes y coding) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del runtime Osaurus 1.0.19 o superior; no funciona en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- La arquitectura looped requiere 44 slots de caché KV y ejecución de `model.norm` al final de cada bucle; un runtime genérico produciría resultados incorrectos.
- Solo soporta inglés y chino; no hay cobertura declarada de castellano ni otros idiomas.
- La cuantización introduce degradación medible: 96,21% de top-1 en el conjunto reservado y 94,92% en el dominio agéntico, el más afectado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que limita la comparación objetiva con otros modelos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B y del runtime Osaurus por separado.
- El tokenizador requiere `add_special_tokens=False` al procesar prompts renderizados, y el token de parada es `<|im_end|>` (166101); un manejo incorrecto puede truncar o duplicar respuestas.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/OsaurusAI/Nanbeige4.3-3B-JANG_6M
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante JANG_8M: https://huggingface.co/OsaurusAI/Nanbeige4.3-3B-JANG_8M
- Runtime Osaurus: https://osaurus.ai
