# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Xylolabs/Pine-1-Preview, un MoE de 35B parámetros totales con 3B activos, derivado de Qwen/Qwen4-35B-A3B y ajustado por Xylolabs para razonamiento, programación y uso de herramientas, con soporte añadido de coreano. El repositorio ocupa 36,15 GB e incluye el codificador de visión en BF16, fragmentos PLE n-gram de capa 2 y un drafter MTP de 8 bits.

El modelo base emplea 40 capas híbridas (Gated DeltaNet más atención dispersa), 256 expertos y una tabla n-gram de 20B parámetros, e incorpora decodificación especulativa nativa mediante MTP. Esta versión cuantizada está pensada para ejecutarse en Macs de Apple Silicon de 48-64 GB o más, con una pérdida de fidelidad medida frente al modelo en BF16 de solo 0,032 de KL en WikiText-2 y un 92,38% de acuerdo top-1.

Su relevancia actual radica en que permite desplegar localmente un MoE multimodal de 35B con capacidades de agente y visión en hardware de consumo de Apple, algo que la versión BF16 no permite, manteniendo una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con 40 capas híbridas (Gated DeltaNet + atención dispersa), 256 expertos, codificador de visión y MTP nativo |
| Parametros totales | 35B (modelo base Pine-1-Preview 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX: expertos enrutados 4/5-bit afín (group_size=64), PLE 4-bit, atención/DeltaNet/embeddings/lm_head 8-bit, normas/routers/visión BF16/FP32; drafter MTP 8-bit |
| Idiomas soportados | no disponibles (la model card del base menciona soporte de coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 36,15 GB con model-vision.safetensors (893 MB) y model-mtp.safetensors (913 MB) |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview es un MoE multimodal de 35B parámetros con 3B activos, ajustado a partir de Qwen/Qwen4-35B-A3B (commit a9d6b78afa0d). Su arquitectura combina 40 capas híbridas que alternan Gated DeltaNet con atención dispersa, 256 expertos enrutados, una tabla PLE n-gram de 20B parámetros y un codificador de visión. Incluye además un drafter MTP (multi-token prediction) nativo para decodificación especulativa.

Esta versión MLX-4bit aplica una cuantización selectiva: los expertos enrutados usan cuantización afín de 4/5 bits con group_size=64, el PLE se cuantiza a 4 bits, mientras que atención, DeltaNet, embeddings y lm_head se mantienen en 8 bits, y normas, routers y visión permanecen en BF16/FP32 para preservar precisión. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y matemáticas avanzadas (AIME 2026, GPQA Diamond, MMLU-Pro).
- Generación de código y resolución de problemas de programación (LiveCodeBench v6, HumanEval+).
- Visión: procesamiento multimodal mediante codificador de visión en BF16 incluido en el repo.
- Uso de herramientas y agentes: automatización de flujos (AutomationBench) y seguimiento de instrucciones (IFEval, IFBench).
- Capacidades multilingües, con soporte específico de coreano (benchmarks CLIcK, KMMLU-Pro, KoBALT).
- Decodificación especulativa mediante MTP nativo para acelerar la inferencia.
- Modo de despliegue optimizado para Apple Silicon con mlx-lm y oMLX (con offload PLE a SSD en Macs de 48 GB).

## Casos de uso

- Asistentes de programación locales en Mac: el modelo puede atender tareas de generación y revisión de código (92,1% en HumanEval+) en un portátil de Apple Silicon a través de mlx-lm u oMLX, sin envío de datos a la nube.
- Automatización de agentes con herramientas: integrable en flujos tipo Zapier o CLI mediante su capacidad de function calling, evaluada en AutomationBench.
- Análisis de documentos con imágenes: el codificador de visión permite extraer información de capturas, gráficos o documentos escaneados en un flujo local.
- Razonamiento matemático y científico asistido: útil en entornos educativos o de investigación para resolver problemas de nivel matemático superior con verificación razonada.
- Procesamiento de texto en coreano: tareas de traducción, resumen o seguimiento de instrucciones en coreano con métricas competitivas frente a otros modelos regionales.
- Prototipado de investigación en Apple MLX: entorno de referencia para experimentar con cuantización de MoE y con MTP decoding sin requerir GPUs dedicadas.

## Benchmarks y rendimiento

Los benchmarks del modelo base Pine-1-Preview (extraídos de la model card):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parámetros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 53,7% / 92,1% | 71,4% / 94,5% | 55,4% / 95,1% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak | 8,7% | 13,7% | 28,1% | 59,4% |

Rendimiento de la cuantización frente al modelo en BF16 (medido en PyTorch en fp32 sobre WikiText-2, chat y texto reservado):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,011627 | 95,37% | 0,013437 | 0,011742 | 95,90% |
| MLX-4bit | 36,15 GB | 0,032334 | 92,38% | 0,035053 | 0,038608 | 92,31% |

## Requisitos de hardware

- VRAM/RAM estimada: 36,15 GB de pesos en 4-bit; cabe en Macs de Apple Silicon de 48-64 GB o más (la model card recomienda MLX-8bit en Macs de 96 GB+).
- GPU recomendadas: Apple Silicon (M-series) exclusivamente; se requiere mlx >= 0,32.5 y mlx-lm (PR 2140) u oMLX >= 0.8.6rc1.
- Opciones de despliegue: mlx-lm para texto; oMLX para visión, offload PLE a SSD (en Macs de 48 GB) y decodificación MTP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Pine-1-Preview-MLX-4bit | 35B-A3B (MoE, cuantizado) | Apache-2.0 | Hugging Face (MLX) | Multimodal, MTP, foco en coreano |
| Pine-1-Preview-MLX-8bit | 35B-A3B (MoE, 8-bit) | Apache-2.0 | Hugging Face | Requiere 96 GB+ en Mac |
| Qwen4-35B-A3B | 35B-A3B | no disponible | Hugging Face | Modelo base original |
| Solar Mini 4.5 | 34B-A3B | no disponible | no disponible | Mejor en LiveCodeBench, IFEval y coreano en benchmarks reportados |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad frente a BF16 (KL 0,032 en WikiText-2, top-1 92,38%), lo que puede afectar tareas de alta precisión.
- Riesgo de alucinación inherente a modelos generativos; se recomienda verificación en casos sensibles.
- Restricción de plataforma: solo funciona en Apple Silicon con mlx >= 0,32.5 y versiones pre-release o forks de mlx-lm/oMLX; no hay releases estables que soporten Qwen4 según la model card.
- En Macs de 48 GB es necesario activar offload PLE a SSD, lo que puede penalizar la latencia.
- Idiomas soportados no documentados oficialmente; el soporte de coreano proviene de la model card del base.
- Longitud de contexto no disponible; evaluar antes de usarlo en flujos con prompts muy largos.
- Los benchmarks reportados por el autor incluyen correcciones recientes (2026-12-22 a 2026-12-24); algunas puntuaciones podrían variar con configuraciones equitativas.

## Enlaces

- [Hugging Face: Xylolabs/Pine-1-Preview-MLX-4bit](https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit)
- [Modelo base: Xylolabs/Pine-1-Preview](https://huggingface.co/Xylolabs/Pine-1-Preview)
- [Cuantización 8-bit: Xylolabs/Pine-1-Preview-MLX-8bit](https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [PR 2140 de mlx-lm](https://github.com/ml-explore/mlx-lm/pull/2140)
- [Sitio de Xylolabs](https://xylolabs.com/en/)
