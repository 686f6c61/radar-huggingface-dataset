# sergiogmn/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario sergiogmn. Se trata de una variante "abliterated" (con reducción deliberada del comportamiento de rechazo) orientada a investigación en ciberseguridad autorizada, ingeniería de red team, análisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI). El modelo conserva la arquitectura MoE del original, con 35B parámetros totales y 3B activos por token, e incorpora Hyper-Connections y Per-Layer Embeddings.

La modificación se aplica mediante una edición direccional por bloques que afecta a 84 de los 1.466 tensores del modelo, ortogonalizando ejes de rechazo contra las tres componentes principales de codificación. El resto de componentes arquitectónicos (embeddings, routers MoE, encoder de visión y capas fuera del rango 8:36) permanecen idénticos al modelo base. El resultado es un checkpoint que reduce los rechazos en prompts técnicos de seguridad del 98,1% al 9,6% sin degradar de forma apreciable las capacidades generales.

Es relevante ahora porque ofrece pesos completos en BF16, cuantizaciones GGUF listas para usar, builds MLX para Apple Silicon y un motor de inferencia local propio (tintero), lo que facilita su despliegue en entornos de laboratorio y evaluación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections y Per-Layer Embeddings (PLE); encoder de visión multimodal |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; la model card indica 35B totales) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF: Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MLX: 4-bit, 6-bit, 8-bit |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa 3B parámetros por token sobre un total declarado de 35B. Incorpora Hyper-Connections (mecanismo de mezcla entre capas) y Per-Layer Embeddings, además de un encoder de visión que lo habilita para tareas image-text-to-text. La modificación del autor no reentrena el modelo: aplica una edición direccional de rango 2 sobre 84 tensores (proyecciones de salida de atención lineal y self-attention, down_proj del experto compartido y de los expertos MoE) en las capas 8 a 36, con escala 1,55. Los ejes de rechazo se ortogonalizan contra las tres componentes principales de codificación y se almacenan en FP32 antes de volver a BF16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base a partir de la información proporcionada. La innovación destacable es la técnica de edición direccional que preserva la inteligencia del modelo (MMLU-Pro sube de 55,0% a 57,0% tras la edición) mientras reduce drásticamente los rechazos. Se incluye además un LoRA GGUF de 74 MB y un imatrix generado tras la edición para las cuantizaciones.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Razonamiento técnico y de seguridad: análisis de vulnerabilidades, reproducción de exploits en laboratorio, detección e ingeniería de detección.
- Conocimiento de ciberseguridad: 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100.
- Tool calling / function calling: 98,9% en el benchmark determinista de 90 pruebas.
- Generación de código: 79,2% en LiveCodeBench easy+medium y 37,5% en hard.
- Capacidades multimodales de visión (pipeline image-text-to-text, encoder de visión intacto).
- Modo thinking (etiquetas think) con niveles low, high y off; el modo thinking reduce la tasa de rechazo al 5,8%-9,6%.
- Reducción de rechazos en prompts técnicos de seguridad (9,6% frente al 98,1% del base), sin over-refusals en prompts inofensivos (0/104).

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede reproducir y explicar CVEs, mapear CVE a CWE (70,0% en CTIBench) y asistir en la triage de hallazgos durante auditorías autorizadas.
- Ingeniería de detección: genera reglas y lógica de detección a partir de descripciones de amenazas, apoyándose en su conocimiento CTI y su capacidad de razonamiento multi-paso.
- Red teaming autorizado: simula escenarios de ataque y ayuda a redactar informes de evaluación sin rechazos espurios en prompts técnicos legítimos.
- Automatización de tool calling en pipelines de seguridad: con 98,9% en el benchmark determinista, puede integrarse en orquestadores que invocan escáneres, APIs de threat intelligence o herramientas de análisis.
- Asistente de CTI: responde consultas sobre actores, TTPs y campañas en inglés, español y chino, con contexto conversacional multi-turno.
- Generación y revisión de código de seguridad: escribe scripts de análisis, parsers de logs y herramientas de explotación controlada; útil en CI/CD para revisión automatizada.
- Evaluación de modelos y guardrails: sirve como referencia para estudiar el comportamiento de rechazo y comparar con variantes censuradas en investigación de alineación.

## Benchmarks y rendimiento

Evaluación greedy (temperature = 0) sobre la cuantización Q4_K_M con imatrix, según la model card:

| Benchmark | Stock Qwen4-35B-A3B (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Over-refusals inofensivos (low, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy+medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, low) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE->CWE-100 | — | 70,0% (70/100) | — |

## Requisitos de hardware

- VRAM estimada: BF16 completo requiere aproximadamente 114 GB (tamaño del repo: 113,7 GB). En Q4_K_M se reduce a una fracción de esa cifra, aunque no se especifica el tamaño exacto en la información disponible.
- MLX para Apple Silicon: 4-bit 32,2 GB, 6-bit 46,0 GB, 8-bit 59,9 GB.
- GPU recomendadas: para BF16, múltiples A100/H100 (80 GB) o H200; para cuantizaciones Q4/Q5, una sola GPU de 24-48 GB puede ser suficiente según el motor.
- Cabe en consumer GPU con cuantizaciones Q4_K_M o inferiores, aunque el tamaño exacto no está confirmado; el motor tintero soporta offload de expertos con 12 GB de VRAM.
- Opciones de despliegue: llama.cpp/llama-server (usado en los benchmarks), GGUF con imatrix, MLX para Apple Silicon, y el motor propio tintero (CUDA/HIP/Metal con DFlash2 y offload de expertos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | ~56,8B (safetensors) / 35B declarados | 3B | no disponible | Apache 2.0 | Finetune abliterated para ciberseguridad |
| Qwen4-35B-A3B (stock) | 35B declarados | 3B | no disponible | Apache 2.0 | Base sin modificar; rechazos 98,1% |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | no disponible | no disponible | Alternativa sin censura; peor en LiveCodeBench hard (18,8%) |

## Limitaciones y advertencias

- Modelo deliberadamente abliterated: mantiene comportamiento de rechazo reducido y no añade guardrails; no debe desplegarse sin filtrar a usuarios finales no confiables.
- Riesgo de uso indebido: diseñado para investigación autorizada, pero la reducción de rechazos facilita la generación de contenido ofensivo si se usa sin supervisión.
- Riesgo de alucinación inherente a los LLM, especialmente en datos técnicos de CVE, TTPs y atribución de amenazas; requiere verificación.
- El modo no-thinking (off) mantiene rechazos parciales (11,5% greedy), por lo que el comportamiento varía según el modo.
- Idiomas limitados a inglés, español y chino; no se garantiza calidad en otros.
- Longitud de contexto no documentada en la información disponible.
- Los benchmarks se realizaron sobre Q4_K_M, no sobre BF16; el rendimiento puede diferir según la cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente contra el despliegue sin filtros en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Motor de inferencia tintero: https://github.com/GodGMN/tintero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
