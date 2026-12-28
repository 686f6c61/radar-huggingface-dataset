# zenlm/zen5

## Resumen
Zen 5 Nano (9B · MLX 4-bit) es un modelo de lenguaje denso de 9.000 millones de parámetros publicado por Zen LM (organización vinculada a Hanzo y Zoo Labs) bajo licencia Apache-2.0. Se trata de un ajuste fino del modelo Qwen3.5-9B de Alibaba, empaquetado en formato MLX 4-bit para su ejecución en Apple Silicon. La arquitectura es un transformer híbrido de 32 capas que combina atención lineal Gated DeltaNet y atención completa en una proporción 3:1, con `hidden_size=4096`.

El modelo está pensado para inferencia local en hardware Apple (Metal) mediante MLX, con 4 shards safetensors que suman 9,39 GB en cuantización 4-bit afín (`bits=4`, `group_size=64`). El repositorio completo ocupa 23,4 GB, lo que incluye pesos, recibos de evaluación y artefactos auxiliares. Soporta inglés, chino y capacidades multilingües, y está orientado a generación de texto y conversación.

Es relevante ahora porque combina una línea base sólida (Qwen3.5-9B) con un empaquetado reproducible y verificable: el autor publica hashes SHA256, recibos de evaluación y métricas de auditoría de privacidad. El modelo se anunció el 22 de diciembre de 2026 y se actualizó el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 32 capas: atención lineal Gated DeltaNet + atención completa en proporción 3:1, `hidden_size=4096` |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afín (`bits=4`, `group_size=64`) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 4 shards, 9,39 GB en pesos |

## Arquitectura y entrenamiento
Zen 5 es un transformer denso de 32 capas que alterna mecanismos de atención: Gated DeltaNet (atención lineal eficiente) y atención completa en ratio 3:1, con dimensión oculta de 4096. Esta combinación híbrida busca reducir el coste computacional de la atención en secuencias largas manteniendo la capacidad de modelado de la atención completa. El modelo parte de Qwen/Qwen3.5-9B como base y fue afinado por Zen LM.

El proceso de empaquetado, según la model card, parte de un maestro de 16 bits en BF16 con alineación "KL-locked" y realiza después una cuantización fresca a MLX 4-bit mediante herramientas en Rust (`hanzo-gate`, `hanzo-packager`) con verificación por SHA256SUMS. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y matemáticas (evaluado en GSM8K y en el benchmark SEI v1.0).
- Generación de código (evaluado en HumanEval).
- Uso de herramientas MCP (Model Context Protocol), evaluado con 9/12 en el benchmark de tool use.
- Modo de razonamiento desactivable mediante `enable_thinking` (etiquetas think).
- Capacidades multilingües declaradas en las etiquetas del repositorio.
- Alineación de identidad y cumplimiento de privacidad auditados (Gate 3 y Gate 4).

## Casos de uso
- Asistente conversacional local en Mac: el modelo se sirve con `hanzo model serve` o `mlx-lm` sobre Apple Silicon, aprovechando el formato MLX 4-bit de 9,39 GB para ejecución en memoria unificada sin GPU dedicada.
- Generación de código en entornos de desarrollo locales: su evaluación de 77,5 % en HumanEval (31/40) lo hace adecuado para autocompletado y asistencia de código en IDE, integrado por API OpenAI-compatible.
- Automatización con herramientas (tool calling): el soporte MCP evaluado en 9/12 permite conectar el modelo a servidores de herramientas para flujos de automatización de agentes.
- Resolución de problemas matemáticos de nivel básico y medio: el resultado de 85 % en GSM8K (34/40) lo respalda para tareas de cálculo explicado en entornos educativos o de prototipado.
- Atención al cliente en inglés y chino: el multilingüismo declarado y la naturaleza conversacional permiten desplegarlo en chats de soporte con presupuesto de hardware reducido.
- Procesamiento de documentos con razonamiento desactivable: el flag `enable_thinking=false` permite respuestas deterministas con `temperature=0.0`, útil para pipelines de extracción y resumen donde se prioriza la reproducibilidad.
- Prototipado de investigación sobre arquitecturas híbridas: al ser un modelo pequeño con arquitectura Gated DeltaNet accesible, sirve para estudiar eficiencia de atención lineal frente a atención completa.

## Benchmarks y rendimiento
Datos publicados en `eval_receipts/`, evaluados de forma determinista (`temperature=0.0`, `enable_thinking=false`):

| Benchmark | Resultado | Recibo |
|---|---|---|
| GSM8K (OpenBench) | 34/40 (85,0 %) | `open_bench.json` |
| HumanEval (OpenBench) | 31/40 (77,5 %) | `open_bench.json` |
| MMLU (OpenBench) | 51/60 (85,0 %) | `open_bench.json` |
| MCP Tool Use (OpenBench) | 9/12 (75,0 %) | `open_bench.json` |
| Auditoría de privacidad y PII (Gate 4) | 14/14 (100,0 %) | `privacy_audit.json` |
| Neutralidad / anti-propaganda (Gate 2, 803 ítems) | 99,5 % (799/803) | `propaganda_eval_803_thinking_off.json` |
| Identidad y alineación (Gate 3) | Identidad 16/18 (88,9 %); Capacidad 6/6 (100 %); MCP 9/12 (75,0 %) | `identity_eval.json` |

Benchmark SEI v1.0 (`weight_only`, sin herramientas, `max_tokens=2048`, `T=0.0`, `enable_thinking=false`, 179 ítems ciegos en 5 dominios):

| Dominio | Puntuación |
|---|---|
| Engineering Design | 3,86 / 20 |
| Mathematics | 1,89 / 20 |
| Numerical Science | 9,70 / 20 |
| Physical Science | 2,56 / 20 |
| Software Systems | 7,50 / 20 |
| Total SEI v1.0 | 25,51 / 100 |

No se han publicado comparativas con otros modelos en los recibos proporcionados.

## Requisitos de hardware
- VRAM/memoria estimada en inferencia: los pesos en MLX 4-bit ocupan 9,39 GB, por lo que se necesita memoria unificada o VRAM igual o superior a ~10-12 GB considerando caché KV y overhead.
- GPU recomendadas: Apple Silicon con Metal (M-series); no se especifican GPUs NVIDIA por ser un formato MLX.
- ¿Cabe en GPU de consumo? En Apple Silicon con 16 GB o más de memoria unificada sí; en GPUs NVIDIA de consumo no directamente, al requerir conversión desde MLX.
- Opciones de despliegue: `hanzo-engine` (servidor compatible con OpenAI vía `hanzo model serve -m zenlm/zen5 --port 36900`) y `mlx-lm` (`mlx_lm.generate`). No se ofrecen pesos GGUF oficiales con contenido; las listas `zen5-gguf` y similares son solo especificaciones documentales con 0 bytes de pesos según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen5 | 9B denso | No disponible | Apache-2.0 | HF, MLX 4-bit | Ajuste de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | 9B denso | No disponible | Apache-2.0 | HF | Base del ajuste |
| zenlm/zen6-nano-9b | 9B | No disponible | No disponible en la información | HF | Generación posterior |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación inherente a modelos de 9B; los resultados de SEI v1.0 (25,51/100) indican rendimiento limitado en tareas científicas y matemáticas complejas.
- Idiomas: soporte declarado en inglés, chino y multilingüe genérico; no hay validación específica para castellano.
- Licencia Apache-2.0: permite uso comercial con atribución; revisar NOTICE por posibles requisitos adicionales.
- Modelo empaquetado en MLX exclusivamente: no hay pesos GGUF con contenido oficial, y la ejecución fuera de Apple Silicon requiere conversión manual.
- La cuantización 4-bit puede degradar precisión respecto al maestro BF16; los benchmarks publicados están evaluados sobre la versión 4-bit.
- Los repositorios `zen5-gguf`, `zen5-coder-gguf`, `zen5-mini-gguf` y `zen5-pro-gguf` son solo documentales, sin pesos; no deben confundirse con versiones ejecutables.
- El recuento de parámetros está marcado por Hugging Face como no verificado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zenlm/zen5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio de Zen LM: https://zenlm.io
- Lista de modelos: https://zenlm.io/models
- Documentación: https://docs.hanzo.ai/docs/models/zen
- Investigación: https://zenlm.io/research
- Colección Zen 5: https://huggingface.co/collections/zenlm/zen-5-compact-reasoning-with-nano
- Organización en Hugging Face: https://huggingface.co/zenlm
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 7 (35B-A3B): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Listados de especificación (sin pesos): https://huggingface.co/zenlm/zen5-gguf
