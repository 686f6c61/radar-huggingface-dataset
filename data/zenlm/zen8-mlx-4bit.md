# zenlm/zen8-mlx-4bit

## Resumen
Zen 8 Genesis (`zenlm/zen8-mlx-4bit`) es la variante cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo fundacional Zen 8 Genesis, desarrollado por Hanzo AI, Inc. (San Francisco) junto con Zoo Labs Foundation. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture-of-Experts dispersa: 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens (1M).

El modelo deriva del maestro BF16 `zenlm/zen8`, a su vez modificado de Qwen4-35B-A3B (Alibaba Cloud, Apache 2.0), y se publica bajo licencia Apache 2.0 con atribución de código abierto. Su propuesta diferencial es la "expansión autónoma de expertos" (de 256 a 264 o más expertos) sin FLOPs adicionales de inferencia, junto con un modo de memoria adaptativa que permite ejecutar pesos en NVMe mediante mmap con 0 GiB de VRAM.

Es relevante ahora porque ofrece pesos abiertos verificables criptográficamente (ledger post-cuántico ML-DSA-65) y una versión 4-bit de 29 GiB pensada para ejecutarse en Apple Silicon vía MLX, lo que facilita la investigación y el desarrollo de agentes con contexto muy largo en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa multimodal (image-text-to-text); 40 capas: 30 Gated DeltaNet + 10 Query-Sparse Attention en proporción 3:1; top-8 expertos activos por token |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | MLX 4-bit (esta versión); BF16 maestro; NVFP4 (W4A4) y ternario PTQ1_0 GGUF (1.75 bpw) en pipeline |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX 4-bit (7 shards, 29 GiB); repo de 31.6 GB |

## Arquitectura y entrenamiento

Zen 8 Genesis emplea un backbone híbrido de 40 capas que combina 30 capas Gated DeltaNet (atención lineal de estado) con 10 capas Query-Sparse Attention en una proporción 3:1, lo que permite sostener un contexto nativo de 1M tokens con coste subcuadrático. La capa MoE tiene dos superficies evolutivas: expertos enrutados compartidos (L24..39 / L32..39) y proyecciones densas de razonamiento (L24..35), fusionadas en BF16 canónico. Soporta expansión autónoma de capacidad de 256 a 264+ expertos mediante splits hijos de 48 MiB en BF16, preservando la función y sin FLOPs extra de inferencia.

El régimen de entrenamiento es "16-bit BF16-first": entrenamiento primario en BF16 y recuperación mediante QAT con profesor BF16 (toolchain pura en Rust: `hanzod`, `hanzo-engine`, `mugen-runner`, `zen7-qat`, `hanzo-evo`, `hanzo-packager`, `hanzo-gate`, `gen-bench`) solo para formatos de baja precisión extremos. Las etiquetas del modelo indican RLVR y RLVR distribuido. Existe un modo opcional de memoria adaptativa (`adaptive_zen8`) con banco `.plebank` firmado con ML-DSA-65, BitDelta de 1 bit y mmap sobre NVMe con 0 GiB de VRAM.

## Capacidades
- Generación de texto multimodal (entrada imagen + texto, salida texto).
- Razonamiento de largo horizonte gracias al contexto de 1M tokens.
- Programación agéntica (tag `agentic-coding`) y llamada a herramientas / function calling.
- Integración con MCP (Model Context Protocol) según las etiquetas del modelo.
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingües (inglés, chino y multilingüe según la model card).
- Modo de memoria adaptativa con ejecución desde NVMe (`.plebank`, mmap).
- Expansión autónoma de expertos (256 → 264+).
- Etiquetas think mencionadas en la model card para razonamiento explícito.

## Casos de uso
- Agente de programación en local sobre Apple Silicon: el modelo soporta tool calling y MCP, y con 3B parámetros activos puede ejecutarse en MLX 4-bit en Macs con memoria unificada de 32 GB o más para tareas de edición de código multi-archivo.
- Análisis de documentos e imágenes de gran extensión: la ventana de 1M tokens permite cargar libros, repositorios completos o informes con capturas en una sola pasada sin fragmentar el contexto.
- Asistente conversacional multilingüe: cubre inglés y chino, adecuado para atención al cliente en organizaciones con usuarios en esos idiomas.
- Investigación en RLVR comunitario: pesos abiertos bajo Apache 2.0 pensados para que operadores de nodos comunitarios entrenen y contribuyan splits de expertos y BitDelta de 1 bit.
- Evaluación de memoria adaptativa: el modo `adaptive_zen8` con mmap sobre NVMe permite probar inferencia con 0 GiB de VRAM en escenarios con restricciones de memoria.
- Prototipado de agentes de razonamiento largo: el contexto de 1M tokens y el modo think permiten trazas de razonamiento extendidas para tareas de planificación.
- Despliegue en estaciones de trabajo Apple: la cuantización MLX 4-bit de 29 GiB encaja en Mac Studio con memoria unificada de 64 GB o superior, ofreciendo una alternativa local a APIs en la nube.

## Benchmarks y rendimiento
La model card declara las siguientes puntuaciones (no se detallan metodologías ni comparativas):

| Benchmark | Resultado | Notas |
|---|---|---|
| RSI-I v1.0 Grand Pareto | 95.67 | Declarado por el autor |
| adaptive_zen8 | 70.45 | Verificado según la model card, con 0.0 GiB VRAM vía NVMe-mmap |
| Recibo SEI v1.0 | En curso | Receipts previos en cuarentena en `RETRACTION_LEDGER.json` por digests idénticos / veredicto INCONCLUSIVE |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 29 GiB para los pesos MLX 4-bit (7 shards); el maestro BF16 ocupa 106 GiB (33 shards).
- Hardware objetivo de esta versión: Apple Silicon con Metal (`hanzo-engine`, `mlx-lm`); se recomienda memoria unificada de 32-64 GB para inferencia cómoda y 64 GB o más para contexto largo.
- No está pensada para GPUs NVIDIA en esta variante; la versión NVFP4 (W4A4) para Blackwell/Hopper está en pipeline.
- Opciones de despliegue: MLX / `mlx-lm`, `hanzo-engine`; el pipeline también contempla GGUF ternario para 12-16 GB de GPU/unified memory y vLLM/TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zen 8 Genesis MLX 4-bit | 35B totales / 3B activos | 1M | Apache 2.0 | Esta ficha; multimodal, expansión de expertos |
| Qwen4-35B-A3B | 35B / 3B activos | No disponible en la información | Apache 2.0 | Modelo base upstream del que deriva Zen 8 |
| zenlm/zen7-35b-a3b | 35B / 3B activos | No disponible en la información | Apache 2.0 | Maestro BF16 intermedio del que se cuantiza esta versión |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información; es esperable que herede sesgos de Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado; el contexto de 1M no elimina el riesgo en tareas de razonamiento factual.
- Idiomas: la model card declara inglés, chino y multilingüe sin detallar cobertura por idioma; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 permite uso comercial con atribución; es obligatorio preservar la atribución de Alibaba Cloud en NOTICE.
- Certificación en curso: los receipts SEI v1.0 previos fueron retirados y puestos en cuarentena por digests idénticos y veredicto INCONCLUSIVE; la certificación de las capas L24..39 está pendiente.
- Benchmarks propietarios: RSI-I v1.0 y adaptive_zen8 son métricas del propio autor, no estándar, por lo que no son directamente comparables con MMLU o HumanEval.
- Exclusividad de plataforma: esta versión MLX 4-bit solo funciona en Apple Silicon; no es utilizable en CUDA.
- Repo con 0 descargas y 0 likes en el momento de la consulta: madurez del ecosistema aún por validar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen8-mlx-4bit
- Organización en Hugging Face: https://huggingface.co/zenlm
- Maestro BF16: https://huggingface.co/zenlm/zen8
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Zen LM: https://zenlm.io
- Benchmarks en vivo: https://zenlm.io/benchmarks
- Hanzo Benchmarks: https://hanzo.ai/benchmarks
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Model Registry: https://api.hanzo.ai/v1/zoo
- Hanzo Mugen: https://git.hanzo.ai/hanzoai/mugen
