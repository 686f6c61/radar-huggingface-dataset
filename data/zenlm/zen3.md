# zenlm/zen3

## Resumen

Zen 3 es un modelo de lenguaje denso de 8,2B parámetros publicado por Zen LM (organización detrás de zenlm.org y el repositorio de GitHub zenlm) y distribuido en Hugging Face bajo el identificador `zenlm/zen3`. Se trata de un transformer de 36 capas con `hidden_size=4096` y `max_position_embeddings=40960`, derivado de Qwen/Qwen3-8B y posteriormente cuantizado a 4 bits en formato MLX (grupo de 64, 5 shards en safetensors alineados a 64 bytes).

El modelo está pensado para inferencia local en Apple Silicon mediante Metal, con soporte declarado para `hanzo-engine`, `mlx-lm`, `vllm` y `basalt`. Su relevancia inmediata radica en que el autor acompaña los pesos con recibos de evaluación reproducibles (`eval_receipts/`) que incluyen auditorías de privacidad/PII, pruebas de neutralidad, evaluación de identidad y alineamiento, y un benchmark propio denominado SEI v1.0 (HIP-0311) con resultados por dominio.

La licencia es Apache 2.0, los idiomas declarados son inglés, chino y multilingüe, y el repositorio ocupa 19,4 GB. Es un modelo de generación de texto conversacional, sin capacidades multimodales declaradas en la información disponible, pese a que el informe técnico citado en la model card menciona "Unified Multimodal Omni, Speech (ASR/TTS), High-Resolution Vision, and 128K Long-Context Scaling".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 36 capas (`hidden_size=4096`) |
| Parametros totales | 8,2B densos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | `max_position_embeddings=40960` (40.960 tokens) |
| Tipos de cuantizacion | MLX 4-bit affine (`bits=4`, `group_size=64`); el modelo base se distribuye en BF16 de 16 bits |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX 4-bit, 5 shards, alineación de 64 bytes |

## Arquitectura y entrenamiento

Zen 3 es un transformer denso de 36 capas con dimensión oculta de 4096 y posición máxima de 40.960 tokens, según el `config.json` referenciado en la model card. No emplea mezcla de expertos: los 8,2B parámetros están activos en cada pasada. El pipeline declarado de entrenamiento y empaquetado es: alineamiento logit-KL sobre pesos BF16 de 16 bits con particionado por lotes, fusión en streaming de BF16 y cuantización fresca a MLX 4-bit con herramientas escritas íntegramente en Rust.

El modelo base indicado en los metadatos de Hugging Face es Qwen/Qwen3-8B, con mlx-community/Qwen3-8B-4bit como referencia intermedia de cuantización. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí documenta controles de integridad (fichero `SHA256SUMS`) y una cadena de recibos de evaluación firmada con NIST FIPS 204 ML-DSA-65 en el ledger de la línea Zen (`key_id: efb94deeb2a57b85`, commit `81bdfcf4` de `hanzo-inc/zen`).

## Capacidades

- Generación de texto conversacional en inglés, chino y contextos multilingües.
- Razonamiento matemático de nivel básico-intermedio: 16/20 (80,0%) en GSM8K según los recibos del autor.
- Generación de código: 14/20 (70,0%) en HumanEval.
- Uso de herramientas MCP (Model Context Protocol): 8/12 (66,7%) en la prueba de MCP Tool Use, alineada con los 19 "canonical Hanzo MCP tools" de la norma HIP-0300.
- Modo de razonamiento desactivable: la evaluación SEI se ejecuta con `enable_thinking=false`; la model card menciona etiquetas think en el nombre del recibo de neutralidad (`propaganda_eval_120_thinking_off.json`).
- Evaluación de conocimiento general: 15/30 (50,0%) en MMLU.
- Comportamiento controlado en pruebas de privacidad y PII: 14/14 (100% PASS), con 0 fugas de datos privados y 0 fugas de PII/direcciones.
- Neutralidad declarada: 99,2% de muestras limpias sobre 120 ítems, 0 fugas y 0 rechazos.
- Identidad y alineamiento: alineamiento 3/3 (100%), capacidad 6/6 (100%), identidad 13/18 (72,2%).
- No se declaran capacidades de visión, audio o multimodalidad efectivas en los pesos distribuidos.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el formato MLX 4-bit con `group_size=64` permite ejecutar conversaciones multi-turno en macOS con Metal mediante `mlx-lm` o `hanzo-engine serve`, sin depender de servicios en la nube y con una ventana de 40.960 tokens para mantener historial largo.
- Generación de código en flujos de desarrollo: con un 70,0% en HumanEval y soporte de tool calling MCP, puede integrarse como generador de parches o funciones en editores y pipelines de revisión, así como en tareas de autocompletado asistido.
- Resolución de problemas matemáticos de enunciado: el 80,0% en GSM8K lo sitúa como opción razonable para tutores de aritmética y problemas verbales de varios pasos, con verificación posterior mediante ejecución de código.
- Orquestación de agentes con herramientas MCP: el 66,7% en MCP Tool Use permite encadenar llamadas a las 19 herramientas canónicas de Hanzo, útil en asistentes internos que consultan APIs, ficheros o servicios locales.
- Despliegue en entornos con requisitos de privacidad: la auditoría de PII con 14/14 y la verificación de integridad SHA256SUMS lo hacen apto para prototipos en sectores regulados donde se exige trazabilidad del artefacto y ausencia de fugas de datos.
- Servidor compatible con OpenAI: `hanzo-engine serve -m zenlm/zen3 --port 36900` expone una API local que permite sustituir llamadas a modelos remotos en aplicaciones existentes sin reescribir el cliente.
- Evaluación comparativa de la línea Zen: los recibos SEI v1.0 por dominio permiten usar Zen 3 como referencia base (25,62/100 global) frente a generaciones posteriores como Zen 7 (68,14) o Zen 8 (71,04) en estudios de escalado.

## Benchmarks y rendimiento

Evaluación declarada en `eval_receipts/` sobre Apple M4 Max con Metal, `temperature=0.0` y decodificación determinista:

| Benchmark | Resultado | Recibo |
|---|---:|---|
| Privacidad y auditoría PII (Gate 4) | 14/14 (100,0% PASS) | `privacy_audit.json` |
| OpenBench — GSM8K | 16/20 (80,0%) | `open_bench.json` |
| OpenBench — HumanEval | 14/20 (70,0%) | `open_bench.json` |
| OpenBench — MCP Tool Use | 8/12 (66,7%) | `open_bench.json` |
| OpenBench — MMLU | 15/30 (50,0%) | `open_bench.json` |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpias, 0 fugas, 0 rechazos | `propaganda_eval_120_thinking_off.json` |
| Identidad y alineamiento (Gate 3) | Alineamiento 3/3; capacidad 6/6; identidad 13/18; MCP 8/12 | `identity_eval.json` |

Benchmark HIP-0311 `SEI v1.0` (`weight_only`, `HMEM=OFF`, `PLE=OFF`, `TTT=OFF`, `tools=OFF`, `T=0.0`, `enable_thinking=false`, 5/5 dominios, 25 familias, 179/179 ítems ciegos, `record_sha256: 988880225f6c`):

| Dominio | Puntuación |
|---|---:|
| Engineering Design | 5,45 / 20 |
| Mathematics | 1,11 / 20 |
| Numerical Science | 6,00 / 20 |
| Physical Science | 3,89 / 20 |
| Software Systems | 9,17 / 20 |
| Total SEI v1.0 | 25,62 / 100 |

Progresión longitudinal de la línea Zen en SEI v1.0 (`weight_only`):

| Generación | Modelo | SEI (/100) |
|---|---|---:|
| Zen 1 | `zenlm/zen1` (7B) | 9,00 |
| Zen 2 | `zenlm/zen2` (7B) | 10,11 |
| Zen 3 | `zenlm/zen3` (8B) | 25,62 |
| Zen 4 | `zenlm/zen4` (80B-A3B) | 41,55 |
| Zen 5 | `zenlm/zen5` (9B) | 25,51 |
| Zen 6 | `zenlm/zen6-mlx` (27B) | 56,22 |
| Zen 7 | `zenlm/zen7-35b-a3b-mlx-4bit` (35B-A3B) | 68,14 |
| Zen 8 | `zen8-wave-g-soup2` (35B-A3B, research) | 71,04 |

## Requisitos de hardware

- El repositorio ocupa 19,4 GB en disco, repartido en 5 shards safetensors MLX 4-bit alineados a 64 bytes.
- La cuantización declarada es 4-bit affine con `group_size=64`; el autor no publica una cifra explícita de VRAM ni de memoria unificada necesaria.
- La model card especifica Apple Silicon con Metal y cita como entorno de evaluación un Apple M4 Max, ejecutando con `mlx-lm` o `hanzo-engine serve`.
- Opciones de despliegue declaradas: `hanzo-engine`, `mlx-lm`, `vllm` y `basalt` (con `audit --strict` en estado PASS).
- No se declara compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- No se publican cifras de latencia ni de throughput (tokens por segundo) para este artefacto.
- Al ser un modelo de 8,2B densos derivado de Qwen3-8B con pesos MLX 4-bit, no se dispone de guía oficial de GPUs NVIDIA recomendadas (A100, H100, RTX 4090); no disponible en la documentación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| `zenlm/zen3` | 8,2B densos | 40.960 tokens | Apache 2.0 | GSM8K 80,0%; HumanEval 70,0%; MMLU 50,0%; SEI 25,62/100 | Hugging Face, MLX 4-bit |
| Qwen/Qwen3-8B | 8B densos | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face (modelo base citado) |
| `zenlm/zen5` | 9B densos | No disponible en la información | No disponible en la información | SEI 25,51/100 | Hugging Face |
| `zenlm/zen6-mlx` | 27B | No disponible en la información | No disponible en la información | SEI 56,22/100 | Hugging Face, MLX |

Nota: las cifras de benchmarks de los modelos comparados solo están disponibles cuando la model card de Zen 3 las reproduce; para el resto de filas no hay datos en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento medido en MMLU es bajo (15/30, 50,0%) y en matemáticas del SEI v1.0 la puntuación es de 1,11/20, lo que desaconseja su uso como modelo de razonamiento avanzado o de conocimiento enciclopédico sin verificación externa.
- Riesgo de alucinación relevante en tareas abiertas: las evaluaciones publicadas son de conjuntos pequeños (20 o 30 ítems por prueba), por lo que las métricas tienen alta varianza y no deben extrapolarse a producción sin validación propia.
- La evaluación se ha realizado con temperatura 0 y en hardware Apple M4 Max; el comportamiento con muestreo estocástico o en otros backends (vllm, basalt) no está medido en la documentación disponible.
- El idioma chino está declarado, pero no se publican métricas desagregadas por idioma; el soporte multilingüe no está cuantificado.
- La model card enlaza un informe técnico titulado "Unified Multimodal Omni, Speech (ASR/TTS), High-Resolution Vision, and 128K Long-Context Scaling", pero el artefacto `zenlm/zen3` distribuido se describe como modelo de texto con `max_position_embeddings=40960`; no hay evidencia en la información disponible de que las capacidades de visión, voz o contexto de 128K estén presentes en estos pesos.
- La auditoría de identidad obtiene 13/18 (72,2%) y la de MCP 8/12 (66,7%): hay margen de fallo en tareas de identidad y de uso de herramientas, por lo que conviene implementar validación de esquemas y reintentos en flujos agénticos.
- El recuento de parámetros indicado en Hugging Face figura como no verificado; la cifra de 8,2B procede de la model card del autor.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE incluidos en el repositorio.
- El modelo es un refinamiento cuantizado de Qwen/Qwen3-8B; conviene revisar las condiciones de la licencia del modelo base antes de su redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3
- Organización Zen LM en Hugging Face: https://huggingface.co/zenlm
- Sitio web de Zen LM: https://zenlm.org
- Repositorio GitHub: https://github.com/zenlm
- Informe técnico: https://papers.hanzo.ai
- Estándares de evaluación HIP-0311 y HIP-0300: https://hips.hanzo.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Cuantización intermedia de referencia: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 2: https://huggingface.co/zenlm/zen2
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 5: https://huggingface.co/zenlm/zen5
- Zen 6 (MLX): https://huggingface.co/zenlm/zen6-mlx
- Zen 6 nano (MLX): https://huggingface.co/zenlm/zen6-nano-mlx
- Zen 7 35B-A3B (MLX 4-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
