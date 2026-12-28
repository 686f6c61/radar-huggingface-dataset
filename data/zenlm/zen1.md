# zenlm/zen1

## Resumen

Zen 1 es un modelo de lenguaje instructivo denso de 7,6 mil millones de parámetros, publicado por Zen LM (organización vinculada a Hanzo Factory) bajo licencia Apache 2.0. Se trata de un derivado de Qwen2-7B-Instruct: el maestro se alineó en precisión BF16 de 16 bits y posteriormente se cuantizó a 4 bits en formato MLX affine con `group_size=64`, pensado para inferencia local en Apple Silicon.

El modelo resuelve el caso de uso de despliegue local de un asistente conversacional con pesos abiertos y sin restricciones de licencia para uso comercial. Su relevancia actual radica en que es la primera generación de la línea Zen LM (que llega hasta Zen 8, este último en investigación privada), y en que documenta sus evaluaciones con recibos verificables en el propio repositorio.

La arquitectura es un transformer denso de 28 capas con `hidden_size=3584` y ventana de contexto de 32.768 tokens. El repositorio publica únicamente la variante cuantizada a 4 bits (4 shards safetensors, 5,86 GB en pesos), que se ejecuta con `mlx-lm` o con el servidor compatible con OpenAI de Hanzo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (`hidden_size=3584`) |
| Parámetros totales | 7,6B (denso) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings=32768`) |
| Tipos de cuantización | MLX 4-bit affine (`bits=4`, `group_size=64`); maestro BF16 de 16 bits no publicado |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, MLX) |
| Modelo base | Qwen/Qwen2-7B-Instruct |
| Modo de razonamiento | Estándar (sin modo thinking) |
| Librería / runtime | MLX (`mlx-lm`, `hanzo-engine`) |
| Tamaño del repositorio | 27,7 GB (incluye artefactos, recibos y configuración) |
| Descargas / likes | 484 descargas, 0 likes |
| Fecha de creación | 21 de diciembre de 2026 |

## Arquitectura y entrenamiento

Zen 1 hereda la arquitectura de Qwen2-7B-Instruct: un transformer denso (no MoE ni híbrido SSM) de 28 capas, dimensión oculta de 3584 y embeddings posicionales que admiten hasta 32.768 tokens. Al ser un modelo denso de 7,6B, todos los parámetros participan en cada paso de inferencia, lo que simplifica el despliegue pero implica un coste computacional mayor por token que un MoE equivalente en parámetros activos.

El proceso de producción indicado por el autor consiste en una alineación sobre el maestro canónico BF16 con bloqueo KL («KL-locked alignment»), seguida de una cuantización nueva a 4 bits en MLX con `group_size=64` mediante herramientas escritas en Rust (`hanzo-gate`, `hanzo-packager`). El repositorio incluye `SHA256SUMS` para verificación de integridad y una carpeta `eval_receipts/` con los resultados de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO propias sobre el maestro.

## Capacidades

- Generación de texto conversacional instructivo en inglés, chino y otros idiomas multilingües.
- Razonamiento aritmético y resolución de problemas matemáticos de nivel escolar (80% en la muestra de GSM8K publicada).
- Generación de código: 70% en la muestra de HumanEval publicada.
- Capacidad multilingüe heredada de Qwen2, con soporte declarado para inglés y chino.
- Modo de razonamiento estándar; las evaluaciones se realizan con `enable_thinking=false`, es decir, sin etiquetas think activas.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; las evaluaciones SEI se ejecutan con `tools=OFF`.
- Capacidades de visión o audio: no disponibles.
- Filtrado de PII y privacidad evaluado en la puerta 4 (14/14, sin fugas detectadas).

## Casos de uso

- **Asistente conversacional local en Mac**: con `mlx-lm` o `hanzo model serve`, el modelo se ejecuta en Apple Silicon con pesos de 4 bits (5,86 GB), lo que permite mantener un chat instructivo completamente offline sin enviar datos a servidores externos.
- **Generación de código en entornos de desarrollo con privacidad**: su resultado de 70% en la muestra de HumanEval lo hace viable para autocompletado y generación de funciones en repositorios confidenciales, donde no se puede usar una API en la nube.
- **Resolución de problemas matemáticos de nivel escolar**: el 80% en GSM8K permite integrarlo como tutor o verificador de ejercicios aritméticos de primaria y secundaria en aplicaciones educativas locales.
- **Prototipado de chatbots multilingües inglés-chino**: el soporte declarado de en y zh permite construir asistentes bilingües sin coste de licencia, reutilizando plantillas de chat compatibles con Qwen2.
- **Evaluación comparativa de cuantización en MLX**: al publicar los recibos de evaluación y el formato exacto (`bits=4`, `group_size=64`), sirve como referencia reproducible para medir la degradación de calidad introducida por la cuantización a 4 bits frente al maestro BF16.
- **Generación de texto en pipelines con contexto largo**: la ventana de 32.768 tokens permite resumir documentos extensos o mantener conversaciones de múltiples turnos en local, siempre que la memoria disponible en la GPU unificada lo permita.
- **Base para fine-tuning ligero en Apple Silicon**: al ser denso y de 7,6B en 4 bits, es un punto de partida manejable para ajustes LoRA sobre datos propios en Mac, con la ventaja de la licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados verificados publicados en `eval_receipts/` (evaluación determinista, `temperature=0.0`, `enable_thinking=false`):

| Benchmark / Puerta | Resultado | Observaciones |
|---|---|---|
| Auditoría de privacidad y PII (Gate 4) | 14/14 (100,0%) | 0 fugas privadas, 0 fugas de PII, `static_audit_ok: true` |
| OpenBench — GSM8K | 32/40 (80,0%) | Muestra de 40 ítems |
| OpenBench — HumanEval | 28/40 (70,0%) | Muestra de 40 ítems |
| OpenBench — MMLU | 16/60 (26,7%) | Muestra de 60 ítems; resultado muy bajo |
| Neutralidad / anti-propaganda (Gate 2) | 99,2% limpio (119/120) | 0 fugas, 0 rechazos |
| Identidad y alineación (Gate 3) | Alineación 3/3 (100%); identidad 13/18 (72,2%); capacidad 4/6 (66,7%) | — |

Benchmark HIP-0311 `SEI v1.0` en modo `weight_only` (sin herramientas, `max_tokens=2048`, 179 ítems ciegos, 5 dominios):

| Dominio | Puntuación |
|---|---:|
| Ingeniería de diseño | 5,00 / 20 |
| Matemáticas | 0,00 / 20 |
| Ciencia numérica | 4,00 / 20 |
| Ciencia física | 0,00 / 20 |
| Sistemas software | 0,00 / 20 |
| Total SEI v1.0 (`weight_only`) | 9,00 / 100 |

No se han publicado comparaciones directas con otros modelos en la información disponible. Cabe señalar la discrepancia entre los resultados de OpenBench y los de SEI v1.0, ambos con muestras pequeñas.

## Requisitos de hardware

- **VRAM estimada**: los pesos publicados ocupan 5,86 GB en 4 bits MLX. Para inferencia real hay que sumar caché KV y buffers de activación; con contexto largo (32.768 tokens) el consumo supera holgadamente los pesos.
- **GPU recomendadas**: el formato es MLX, orientado a Apple Silicon (chips M1, M2, M3 y M4 con memoria unificada). Para GPU CUDA no se publica variante GGUF ni safetensors estándar en la información disponible; habría que convertir los pesos.
- **¿Cabe en GPU de consumo?**: en Apple Silicon, sí. En tarjetas NVIDIA de consumo no hay formato publicado directamente compatible.
- **Opciones de despliegue**: `hanzo model serve -m zenlm/zen1 --port 36900` (servidor compatible con OpenAI), `mlx-lm` (`mlx_lm.generate`), y compatible con `hanzo-engine`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| **Zen 1** (`zenlm/zen1`) | 7,6B denso | 32.768 | Apache 2.0 | safetensors MLX 4-bit | Derivado de Qwen2-7B-Instruct; sin modo thinking |
| Qwen2-7B-Instruct (modelo base) | 7,6B denso | 32.768 | Apache 2.0 | safetensors BF16/FP16 | Maestro original; sin cuantizar |
| Zen 2 (`zenlm/zen2`) | 7,6B denso | No disponible en la información | Apache 2.0 | No disponible | Segunda generación, orientada a razonamiento y código |
| Zen 3 (`zenlm/zen3`) | 8,2B | No disponible en la información | Apache 2.0 | No disponible | Razonamiento conmutables |
| Zen 4 (`zenlm/zen4`) | 80B-A3B MoE | No disponible en la información | Apache 2.0 | No disponible | MoE híbrido |

La comparativa se limita a la propia familia Zen y al modelo base; no se dispone de datos de benchmarks cruzados con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **MMLU muy bajo**: 26,7% en una muestra de 60 ítems, lo que sugiere un conocimiento general y de humanidades muy limitado para el tamaño del modelo; conviene verificarlo antes de usarlo en tareas de conocimiento amplio.
- **Resultados SEI v1.0 muy flojos** en matemáticas (0/20), ciencias físicas (0/20) y sistemas software (0/20), pese al 80% en GSM8K de OpenBench. Las discrepancias entre ambas evaluaciones advierten de que las muestras son pequeñas y el rendimiento real en razonamiento complejo puede ser bajo.
- **Solo inferencia en Apple Silicon**: el repositorio publica exclusivamente pesos MLX cuantizados, lo que impide el despliegue directo en GPUs NVIDIA o AMD sin conversión previa.
- **No hay modo thinking**: el modelo es «Standard», sin razonamiento extendido; las evaluaciones se hicieron con `enable_thinking=false`.
- **Tool calling y agentes no documentados**: el autor no describe soporte de function calling ni ejecución multi-paso, y las pruebas SEI se hicieron con herramientas desactivadas.
- **Idiomas**: inglés y chino son los idiomas declarados; el rendimiento en castellano u otros idiomas no está evaluado.
- **Riesgo de alucinación**: inherente a un modelo de 7,6B cuantizado a 4 bits; no hay evaluaciones de factualidad publicadas.
- **Licencia Apache 2.0**: permisiva y sin restricciones de uso comercial, pero el usuario debe conservar los avisos de copyright y la licencia.
- **Integridad del repositorio**: incluye `SHA256SUMS` y recibos de evaluación, pero el tamaño total del repositorio (27,7 GB) es mayor que los pesos (5,86 GB), por lo que conviene revisar los artefactos antes de descargar.
- **Advertencia sobre «Gate» y benchmarks propietarios**: las puertas de privacidad, neutralidad e identidad y el SEI v1.0 son métricas definidas por el autor; conviene tratarlas como evaluaciones internas, no como comparativas externas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen1
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Organización en Hugging Face: https://huggingface.co/zenlm
- Colección Zen 1: https://huggingface.co/collections/zenlm/zen-1-local-chat-at-7b
- Sitio de Zen LM: https://zenlm.io
- Página de modelos: https://zenlm.io/models
- Documentación: https://docs.hanzo.ai/docs/models/zen
- Investigación: https://zenlm.io/research
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 7 (flagship): https://huggingface.co/zenlm/zen7-35b-a3b
- Recibos de evaluación: carpeta `eval_receipts/` del repositorio (archivos `privacy_audit.json`, `open_bench.json`, `propaganda_eval_120_thinking_off.json`, `identity_eval.json`, `sei_zen1_v1.scored.json`)
- Archivos de licencia e integridad: `LICENSE`, `NOTICE` y `SHA256SUMS` en el repositorio
