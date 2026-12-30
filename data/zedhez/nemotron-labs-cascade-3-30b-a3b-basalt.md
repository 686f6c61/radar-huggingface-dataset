# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Basalt es un empaquetado cuantizado en formato nativo BASALTMF v3 (`.basalt`) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicado por el usuario ZedHez. Se trata de una arquitectura híbrida Nemotron-H de 52 capas que combina 23 capas Mamba-2, 6 capas de atención NoPE y 23 capas MoE con 128 expertos enrutados (top-6, ReLU² sin puerta) más un experto compartido, con una longitud de contexto de 1 millón de tokens. El pack integra además el drafter especulativo DFlash 2 (`leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2`) para decodificación especulativa nativa.

La relevancia de este pack radica en su estrategia de cuantización mixta: los expertos MoE enrutados (aproximadamente el 83% de los parámetros totales) se cuantizan a NVFP4, mientras que las proyecciones densas (Mamba-2, atención, expertos compartidos, LM head y el drafter DFlash 2) se mantienen en MXFP8. El resultado es un archivo de 18,43 GiB que, según el autor, permite ejecutar el modelo completo con 1M de contexto sobre una única GPU RTX 5090 de 32 GB, con una divergencia KL de 0,0237 nats frente al checkpoint BF16 oficial y un 96,00% de acuerdo top-1.

El modelo está orientado a generación de texto y, según las etiquetas de la model card, a *agentic coding* y decodificación especulativa. La licencia es OpenMDW 1.1 (`other`), y el repositorio ocupa 19,8 GB en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida de 52 capas: 23 Mamba-2 + 6 atención NoPE + 23 MoE (128 expertos enrutados top-6 ReLU² sin puerta + 1 experto compartido) |
| Parametros totales | 30B (denominación A3B: ~3B activos por token) |
| Parametros activos | ~3B (MoE, top-6 de 128 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), MXFP8 (proyecciones densas y drafter), BF16 (routers y embeddings), FP32 (normas, conv/A_log/D/dt_bias de Mamba-2, biases de corrección del router) |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas; el corpus de evaluación incluye prompts multilingües) |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | BASALTMF v3 (`.basalt`), 18,43 GiB en disco |
| Drafter especulativo | DFlash 2 (5 capas, block size 8, mask token 18), MXFP8, 0,57 GiB |
| Libreria | basalt |
| Tamano del repo | 19,8 GB |

## Arquitectura y entrenamiento

La arquitectura es una Nemotron-H híbrida de 52 capas que alterna 23 capas Mamba-2 (SSM), 6 capas de atención NoPE (sin codificación posicional) y 23 capas MoE. Cada capa MoE contiene 128 expertos enrutados con activación ReLU² sin puerta y selección top-6, más un experto compartido. El modelo declara 30B parámetros totales con aproximadamente 3B activos por token (denominación A3B). La ventana de contexto es de 1M de tokens.

El pack se convirtió directamente desde el checkpoint BF16 oficial de NVIDIA y tiene adjunto el drafter DFlash 2 para decodificación especulativa integrada. La cuantización es mixta: NVFP4 (tipo 40, con blobs `[up | down]` y cola de escala FP32 de 16 bytes) para los expertos MoE enrutados (15,39 GiB); MXFP8 (tipo 46) para Mamba-2, atención, expertos compartidos, LM head y el drafter; BF16 para routers y embeddings; y FP32 para normas, parámetros de convolución/A_log/D/dt_bias de Mamba-2 y biases de corrección del router.

El autor justifica mantener las capas densas en MXFP8 en lugar de 4 bits porque los expertos enrutados concentran ~83% de los parámetros: cuantizarlos a NVFP4 captura casi todo el ahorro de VRAM (63,16 GB BF16 → 18,43 GiB) sin introducir la deriva numérica de la variante experimental `MlpNVFP4` (KLD 0,0631 frente a 0,0237 de este pack, 2,66× mayor; acuerdo top-1 93,45% frente a 96,00%). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 1M de tokens.
- Razonamiento y matemáticas (evaluado en GSM8K según la model card).
- Generación de código y *agentic coding* (etiqueta declarada; evaluado en HumanEval).
- Decodificación especulativa nativa mediante el drafter DFlash 2 adjunto (block size 8), verificada como sin pérdida: 0,00000 de diferencia KLD/logprob frente a `--spec 0` y salidas greedy idénticas byte a byte en 364/364 generaciones de benchmark.
- Modo *thinking*: la plantilla de chat se renderiza con `enable_thinking=True` (valor por defecto del modelo).
- Soporte multilingüe: el corpus de evaluación incluye 20 conversaciones multilingües, aunque la model card no enumera idiomas oficiales.
- Tool calling / function calling: el corpus de evaluación incluye 16 prompts de uso de herramientas, pero no se detalla el mecanismo de soporte.
- Procesamiento de documentos largos (prompts de hasta 2.078 tokens en la evaluación; contexto soportado de 1M).

## Casos de uso

- Generación de código en producción: el modelo está etiquetado como *agentic coding* y evaluado en HumanEval; con tool calling y decodificación especulativa DFlash 2 puede integrarse en pipelines de CI/CD para autocompletado, generación de tests o revisión de código con baja latencia (529 tok/s greedy a 1M de contexto en una RTX 5090 según el autor).
- Asistentes de programación con contexto de repositorio completo: la ventana de 1M tokens permite cargar ficheros, historial de commits y documentación extensa sin truncar, algo adecuado para tareas de refactorización o búsqueda semántica sobre codebases grandes.
- Atención al cliente automatizada multi-turno: el contexto de 1M tokens y el modo *thinking* permiten mantener conversaciones largas con historial extenso y razonamiento previo a la respuesta.
- Análisis de documentos largos: la evaluación del pack incluyó 12 conversaciones de documentos largos; el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o papers extensos.
- Razonamiento matemático y resolución de problemas: evaluado en GSM8K; útil en pipelines educativos o de verificación de cálculos con cadena de razonamiento.
- Despliegue en hardware de consumo: al caber en una única RTX 5090 de 32 GB con 1M de contexto (~25,5 GiB de memoria GPU en uso), es adecuado para prototipado local, investigación y entornos sin clústeres de datacenter.
- Agentes autónomos multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa lo hace viable para bucles de agente con múltiples llamadas a herramientas.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas de benchmarks (MMLU, HumanEval, GSM8K) sino métricas de fidelidad frente al BF16 oficial y velocidad de decodificación. Se recogen a continuación:

| Configuracion | KLD medio vs BF16 (nats) | Acuerdo top-1 | PPL | Ratio PPL vs BF16 |
|---|---|---|---|---|
| Baseline llama.cpp (`cascade3` GGUF, KV q8_0) | 0,0132 ± 0,0012 | 97,05% | 1,185 | 1,0118 (+1,2%) |
| Baseline llama.cpp con KV fp16 | 0,0119 ± 0,0011 | 97,30% | 1,183 | 1,0104 |
| Este pack (NVFP4 MoE + MXFP8 denso, `--spec 8`) | 0,0237 ± 0,0020 | 96,00% | 1,198 | 1,0231 (+2,3%) |
| Este pack con `--spec 0` (sin drafter) | 0,0237 ± 0,0020 | 96,00% | 1,198 | 1,0231 (+2,3%) |
| Variante `MlpNVFP4` (ablation, no en repo) | 0,0631 ± 0,0047 | 93,45% | 1,253 | 1,0704 (+7,0%) |

Metodología declarada: 120 conversaciones en 6 dominios (chat 24, código 24, matemáticas/razonamiento 24, multilingüe 20, tool-use 16, documento largo 12), 27.874 tokens de asistente generados en greedy por el BF16 oficial y evaluados por teacher-forcing. Referencia cruzada contra PyTorch FP32 oficial en 1.960 tokens: KLD 0,0021 nats y 98,37% de acuerdo top-1 (suelo de redondeo bf16). Error estándar por bootstrap a nivel de conversación (B=2.000).

Rendimiento de decodificación declarado a 1M de contexto en una RTX 5090: 529 tok/s en código greedy (2,66× llama.cpp) y 563 tok/s en código con t=1,0 / top_p=0,95 (2,51×).

## Requisitos de hardware

- VRAM estimada: 18,43 GiB de pack en disco; ~25,5 GiB de memoria GPU total en uso a 1M de contexto (según el autor, con KV cache en fp16).
- GPU recomendadas: RTX 5090 de 32 GB (verificada por el autor para 1M de contexto); GPUs de datacenter como A100/H100 no se mencionan explícitamente en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. No se confirma compatibilidad con GPUs de 24 GB.
- Opciones de despliegue: runtime Basalt (formato `.basalt` nativo, librería `basalt`); los baselines de comparación usan llama.cpp con GGUF. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 529 tok/s greedy y 563 tok/s con muestreo a 1M de contexto en RTX 5090 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Basalt, NVFP4+MXFP8) | 30B totales / ~3B activos | 1M | NVFP4 (MoE) + MXFP8 (denso) | OpenMDW 1.1 | Hugging Face (ZedHez) |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (BF16 oficial) | 30B totales / ~3B activos | 1M | BF16 (63,16 GB) | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` | 30B totales / ~3B activos | 1M | No disponible | No disponible | Hugging Face |
| Baseline `cascade3` GGUF (Q4_K_M, denso en BF16) | 30B totales / ~3B activos | 1M | Q5_0/Q5_1/IQ4_NL en expertos, BF16 en denso (21,23 GiB) | No disponible | No disponible |

No se dispone de comparativas con modelos de otras familias (Llama, Qwen, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Deriva numérica frente al BF16 oficial: KLD de 0,0237 nats y 96,00% de acuerdo top-1; el +2,3% de perplejidad implica diferencias medibles en la distribución de salida, aunque pequeñas.
- La variante `MlpNVFP4` (no incluida en este repo) muestra que cuantizar también Mamba-2 y expertos compartidos a 4 bits degrada sustancialmente la fidelidad (KLD 2,66× mayor); no debe confundirse con este pack.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni tasas de alucinación en la información disponible.
- Idiomas soportados no especificados oficialmente; el soporte multilingüe solo está evidenciado por 20 conversaciones en el corpus de evaluación.
- Restricciones de licencia: OpenMDW 1.1 (`other`); deben revisarse los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Dependencia del runtime Basalt: el formato `.basalt` no es estándar (safetensors/GGUF); la portabilidad a otros motores de inferencia no está garantizada.
- El modelo base pertenece a "Nemotron-Labs" y el pack lo publica un usuario tercero (ZedHez), no NVIDIA; la reproducibilidad de las métricas declaradas depende de la metodología del autor.
- No se detallan datos de entrenamiento (tokens, composición, RLHF/DPO), lo que limita la evaluación de sesgos y contaminación de benchmarks.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Modelo base oficial: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter DFlash 2: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
