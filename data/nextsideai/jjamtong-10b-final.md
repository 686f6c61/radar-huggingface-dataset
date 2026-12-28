# nextsideai/JjamTong-10B-final

## Resumen
JjamTong-10B-final es un modelo de lenguaje de tipo MoE disperso "quimera" developed por nextsideai, publicado en Hugging Face el 28 de diciembre de 2026. Combina una columna vertebral completa de 42 capas de `google/gemma-4-E4B-it` con bancos de expertos injertados de `Qwen/Qwen4-35B-A3B` (672 expertos SWE) y de `thinkingmachines/Inkling-2-Mini-Base` (336 expertos de razonamiento e ingeniería), todo cuantizado en 4 bits con Walsh-Hadamard `H_128 MXINT4` (grupo 128). El resultado es un modelo de 10,1 mil millones de parámetros totales con 4,4 mil millones activos.

El modelo incorpora recurrencia latente "Looped-v5" sobre las capas L24-L35 con `T = 1, 2, 3` pasadas sin coste adicional de KV cache, ventana de contexto de 64K tokens (verificada con recuperación de aguja en 65.466 tokens), co-entrenamiento selectivo en coreano para las capas L36-L41 y un conjunto de kernels nativos para cuatro arquitecturas de hardware (AMD RDNA 3, x86-64 AVX2, NVIDIA PTX y TPU Pallas). Está pensado para despliegue en hardware de consumo de 8 GB de VRAM, con soporte de 4 bits y vocabulario BPE podado de 65.536 tokens.

La relevancia actual radica en su enfoque de compresión extrema para hardware limitado y en la publicación de resultados de benchmarks verificados con hashes y salidas sin procesar, algo poco habitual. No obstante, el propio autor advierte de pérdidas residuales de precisión y conocimiento de cola larga frente a los modelos base sin modificar.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE disperso ("chimera"), columna vertebral Gemma-4-E4B de 42 capas y recurrencia latente "Looped-v5" |
| Parámetros totales | 10,1 B |
| Parámetros activos | 4,4 B |
| Longitud de contexto | 64K tokens (verificado en 65.466 tokens) |
| Tipos de cuantización | 4-bit Walsh-Hadamard `H_128 MXINT4` (grupo G=128) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | `other` con nombre `gemma` (enlace: https://ai.google.dev/gemma/terms) |
| Formato de pesos | PyTorch (checkpoints `.pt`: `ckpt_v5_looped_best.pt` de 1,17 GB y `v5_adapter_best.pt` de 157,8 MB) |
| Modelos base | `google/gemma-4-E4B-it`, `Qwen/Qwen4-35B-A3B`, `thinkingmachines/Inkling-2-Mini-Base` |
| Dataset de entrenamiento | `aimar00/OpenFrontier-10K` |
| Tamaño del repositorio | 7,8 GB |

## Arquitectura y entrenamiento
La arquitectura parte de una columna vertebral intacta de 42 capas de `google/gemma-4-E4B-it` (`d_host = 2560`, `h_host = 10240` GeGLU, 8 cabezas Q y 2 KV, atención deslizante 5:1 con `W=512`, `hd=256`/`hd=512` y RoPE proporcional 0.25 × 7, `PLE` de 256d en 4 bits, vocabulario BPE podado de 65.536 tokens con 140.924 merges y `final_logit_softcapping = 30.0`). Sobre esta base se injertan dos bancos de expertos extranjeros en 21 capas pares: Donor A de Qwen4-35B-A3B (21 capas × 32 expertos = 672 expertos, `top-2`, `2048d / 512h`, SwiGLU) y Donor B de Inkling-2-Mini-Base (21 capas × 16 expertos = 336 expertos, `top-2`, `2304d / 1152h`, Clamped SwiGLU). El puente entre familias se realiza mediante Full-Rank QR-SVD, `in_norm` con RMS unitaria y puertas de contexto dinámicas por token (`v3 Token-Dynamic Context Gates`), con valores medios reportados de `|γ_Q|=0.01518`, `|γ_I|=0.02856` y `|strata_gate|=0.01742`.

Las capas L24-L41 forman una espina superior sin KV propio: reutilizan las cachés de L22 (deslizante) y L23 (completa), añadiendo 0 bytes de memoria KV adicional en las 18 capas superiores. L23 incluye un `TriStrataHub` (`Z_C=512`, `Z_R=64`) consultado mediante `StrataCrossMLA`. La recurrencia `Looped-v5` (`LoopedV4Overlay`, 177 tensores) repite las 12 capas L24-L35 entre `T = 1, 2, 3` pasadas latentes usando `CrossPassMixer` (2×2560 → 512 → 2560), `PassGatedLoRA(r=16)` y puertas residuales externas aprendidas (`λ_outer = [+0.01129, +0.00264]`), sin coste extra de KV cache en las pasadas T=2 y T=3 incluso a 65.466 tokens. El co-entrenamiento selectivo `v5` congela L0-L35 y todos los expertos `qwen_bank`, y entrena únicamente `LoopedV4Overlay` (177 tensores) y adaptadores selectivos de lectura y coreano en L36-L41 (64 tensores), con una KL de referencia compartida de prefijo `h35`, `kl_weight ≥ 0.06` y un límite estricto de `max_epochs = 2` (22.124 actualizaciones sobre 15.436 filas únicas, sin NaN ni OOM). El autor declara una mejora de "+134% en sensación coreana" mediante este co-entrenamiento selectivo.

## Capacidades
- Generación de texto en inglés y coreano con ventana de contexto de 64K tokens.
- Razonamiento latente multi-paso mediante recurrencia `Looped-v5` con hasta 3 pasadas sobre las capas L24-L35 sin incremento de KV cache.
- Capacidades de programación e ingeniería (expertos SWE de Qwen4 e ingeniería de Inkling-2), con kernels nativos que incluyen PTX.
- Recuperación de aguja en contexto largo (verificada a 65.466 tokens).
- Conversación multi-turno en coreano con adaptadores específicos en las capas L36-L41.
- Ejecución en CPU x86-64 (AVX2+FMA3), GPU AMD RDNA 3 (`gfx1102`), GPU NVIDIA Ampere/Blackwell (`sm_80`/`sm_120`) y TPU `v5e`/`v6e` mediante Mosaic Pallas.
- Capacidad de modo "thinking" configurable (el benchmark IFEval se ejecutó con `think=off`; la model card menciona dicha opción pero no detalla su funcionamiento).
- No se menciona soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso
- Inferencia en GPU de consumo de 8 GB: el modelo está optimizado para ejecutarse en 5,27 GB de VRAM (RX 7600 a 10,85 tok/s), lo que permite desplegar un MoE de 10B en tarjetas de gama media sin necesidad de servidores.
- Despliegue en CPU sin GPU: los kernels AVX2+FMA3 permiten ejecutar el modelo en 6,04 GB de RAM a 2,56-3,23 tok/s, útil para entornos sin acelerador o pruebas locales en portátiles.
- Atención al cliente y conversación en coreano: los adaptadores coreanos en L36-L41 y el co-entrenamiento selectivo están orientados a conversación multi-turno en coreano, con contexto de 64K para historiales largos.
- Recuperación de información en documentos extensos: la ventana de 64K tokens verificada a 65.466 tokens permite procesar contratos, informes técnicos o documentación de API completos en una sola pasada.
- Generación y revisión de código: los 672 expertos SWE injertados de Qwen4-35B-A3B y los adaptadores de ingeniería de Inkling-2 están orientados a tareas de programación y razonamiento técnico, aplicables en pipelines de revisión o asistencia en IDE.
- Razonamiento multi-paso con presupuesto de memoria fijo: la recurrencia `Looped-v5` permite incrementar las pasadas de razonamiento (T=1, 2 o 3) sin aumentar la memoria KV, útil en entornos con VRAM muy ajustada.
- Experimentación en investigación sobre arquitecturas quimera y kernel nativo: el repositorio incluye checkpoints auditables, scripts de evaluación y kernels para cuatro arquitecturas, lo que facilita la reproducción y el estudio de injertos entre familias de modelos.
- Inferencia en TPU de Google Cloud: los kernels Mosaic Pallas permiten desplegar el modelo en TPU `v5e`/`v6e` para cargas en la nube.

## Benchmarks y rendimiento

Datos verificados publicados en la model card (salidas sin procesar en `eval_results/` y hashes en `SHA256SUMS.txt`):

| Benchmark | Modo de servicio / decodificación | Resultado |
|---|---|---|
| IFEval (`lm-eval 0.4.13`, 541/541) | `T=1`, `think=off`, `temp=0.0`, `max=1024` | 80,58 % Inst-Loose · 79,50 % Inst-Strict · 73,57 % Prompt-Loose (398/541) · 71,90 % Prompt-Strict (389/541) |
| HumanEval (EvalPlus, 164/164) | `evalplus.evaluate --greedy` | 62,20 % Base (102/164) |
| HumanEval+ (EvalPlus, 164/164) | `evalplus.evaluate --greedy` | 57,32 % Plus (94/164) |

Notas de auditoría publicadas: 672/834 instrucciones en modo loose y 663/834 en estricto, con 0/541 fugas de tokens de control; caída de Base a Plus de 4,88 puntos porcentuales (descrita en la model card como "80× Edge-Test Plus drop" en pruebas de borde). No se han publicado resultados de MMLU, GSM8K ni LiveCodeBench en la información disponible, pese a figurar en la descripción general como harnesses empleados.

## Requisitos de hardware
- VRAM en inferencia 4-bit: aproximadamente 5,27 GB en GPU AMD RX 7600 (8 GB) con kernel RDNA 3 Wave32.
- RAM en inferencia CPU: aproximadamente 6,04 GB con kernel x86-64 AVX2+FMA3.
- GPU compatibles declaradas: NVIDIA `sm_80` (Ampere) y `sm_120` (Blackwell); AMD RDNA 3 `gfx1102`; TPU `v5e`/`v6e`.
- Cabe en GPU de consumo de 8 GB (RX 7600, y por equivalencia de memoria en GPU NVIDIA con 8 GB o más con kernel PTX).
- Rendimiento declarado: 10,85 tok/s en RX 7600; 2,56-3,23 tok/s en CPU AVX2 sin GPU.
- Opciones de despliegue: kernels nativos propios (ASM RDNA 3, ASM AVX2, PTX inline, Mosaic Pallas para TPU). No se menciona integración con vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `nextsideai/JjamTong-10B-final` | 10,1 B (MoE) | 4,4 B | 64K | `other` (gemma) | Quimera de Gemma 4, Qwen4 y Inkling-2 en 4-bit |
| `Qwen/Qwen4-35B-A3B` | 35 B (MoE) | 3 B | no disponible | no disponible | Donante de los 672 expertos SWE; precisión completa |
| `google/gemma-4-E4B-it` | no disponible | E4B | no disponible | gemma | Columna vertebral completa; precisión completa |
| `thinkingmachines/Inkling-2-Mini-Base` | no disponible (Mini) | no disponible | no disponible | no disponible | Donante de 336 expertos de razonamiento e ingeniería; precisión completa |

La model card incluye una figura comparativa `SOLAR-10.7B DUS vs JjamTong-10B-final` en `assets/jjamtong_vs_solar_dus.svg`, pero no se proporcionan números concretos de SOLAR-10.7B en la información disponible. El autor advierte de pérdidas residuales de precisión y de conocimiento de cola larga frente a los tres modelos base sin modificar.

## Limitaciones y advertencias
- Compresión agresiva: la cuantización 4-bit `H_128 MXINT4`, la poda de vocabulario de 262.144 a 65.536 tokens y la cosecha parcial de expertos (32/256 por capa de Qwen4, 16/128 por capa de Inkling-2) implican pérdidas residuales de precisión y de conocimiento de cola larga frente a los modelos base de precisión completa.
- Licencia: `other` con nombre `gemma`; las condiciones de uso comercial vienen determinadas por los términos de Gemma de Google (https://ai.google.dev/gemma/terms). Deben revisarse antes de cualquier despliegue comercial, especialmente por ser una quimera con pesos derivados de tres modelos distintos.
- Idiomas: solo inglés y coreano; no hay soporte declarado de otros idiomas, incluido el español.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como modelo de 4 bits con poda de vocabulario y expertos, debe validarse en dominio antes de usar en producción.
- Autoría: el modelo ha sido publicado por un autor individual con 0 descargas y 0 likes en el momento de la ficha, y no se indica proceso de revisión por pares de los resultados.
- Co-entrenamiento limitado: solo 15.436 filas únicas y un máximo de 2 épocas, lo que restringe la cobertura de la adaptación coreana y de los adaptadores L36-L41.
- Sin soporte declarado de tool calling, visión o audio.
- Los resultados de MMLU, GSM8K y LiveCodeBench no están publicados en la información disponible, pese a mencionarse sus harnesses en la descripción.

## Enlaces
- Hugging Face: https://huggingface.co/nextsideai/JjamTong-10B-final
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
