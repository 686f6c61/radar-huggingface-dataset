# nextsideai/JjamTong-10B-final

## Resumen

JjamTong-10B-final (denominado por el autor como «Tri-Strata-10.1B-A4.4B Looped-v5») es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa construido mediante injerto entre familias (cross-family grafting) sobre una columna vertebral intacta de 42 capas de `google/gemma-4-E4B-it`, a la que se añaden dos bancos de expertos donantes: 672 expertos de `Qwen/Qwen4-35B-A3B` y 336 de `thinkingmachines/Inkling-2-Mini-Base`, unificados en cuantización de 4 bits Walsh-Hadamard `H_128 MXINT4`. Lo desarrolla `nextsideai` y su nombre proviene del argot coreano «짬통» (cubo de sobras).

El modelo integra recursión latente en bucle sin caché KV adicional (`Looped-v5`, con `T = 1, 2, 3` pasadas sobre las capas `L24..L35` que comparten KV), una ventana de contexto de 64K (verificada con recuperación de aguja hasta 65.466 tokens) y coentrenamiento selectivo en coreano sobre las capas `L36..L41`. Es relevante porque demuestra la viabilidad de comprimir y combinar modelos de distintas familias en 4 bits para ejecutarse en hardware de consumo de 8 GB de VRAM, con kernels nativos para arquitecturas AMD RDNA 3, CPU x86-64 AVX2, NVIDIA PTX y TPU Pallas.

El autor advierte explícitamente de que la compresión a 4 bits, la poda del vocabulario BPE (de 262.144 a 65.536 entradas) y la cosecha parcial de expertos donantes (32 de 256 por capa de Qwen4, 16 de 128 por capa de Inkling-2) introducen pérdidas de precisión y de conocimiento de cola larga frente a los modelos originales a plena precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con injerto entre familias, capas de bucle recursivo y compartición de KV (`Looped-v5`) |
| Parametros totales | 10,1B |
| Parametros activos | 4,4B |
| Longitud de contexto | 64K (verificado hasta 65.466 tokens en prueba de recuperación de aguja) |
| Tipos de cuantizacion | 4 bits Walsh-Hadamard `H_128 MXINT4` (`G=128`) |
| Idiomas soportados | Inglés y coreano |
| Licencia | Terms of Gemma (`other`, enlace a https://ai.google.dev/gemma/terms) |
| Formato de pesos | PyTorch (checkpoints `.pt`: `ckpt_v5_looped_best.pt` de 1,17 GB y `v5_adapter_best.pt` de 157,8 MB) |

## Arquitectura y entrenamiento

La arquitectura parte de una columna vertebral de 42 capas de `google/gemma-4-E4B-it` con dimensión oculta 2560, GeGLU de 10240, 8 cabezas de consulta y 2 de clave/valor, atención deslizante con ventana W=512 y RoPE proporcional, además de un vocabulario BPE podado a 65.536 entradas con 140.924 fusiones y softcapping de logits finales de 30,0. Las capas superiores `L24..L41` reutilizan directamente las cachés KV de `L22` (deslizante) y `L23` (completa), de modo que las 18 capas superiores no añaden memoria KV. Los 21 niveles pares incorporan dos bancos de expertos disponibles mediante puertas de contexto dinámicas por token: 672 expertos Qwen4 (top-2, SwiGLU) y 336 expertos Inkling-2 (top-2, SwiGLU con clamping), unidos con QR-SVD de rango completo y normalización `in_norm`.

La innovación principal es `Looped-v5`: un módulo `LoopedV4Overlay` de 177 tensores que itera las capas `L24..L35` un número de pasadas T ∈ {1, 2, 3} mediante un `CrossPassMixer` (2×2560 → 512 → 2560), `PassGatedLoRA` de rango 16 y puertas residuales externas aprendidas, sin asignar memoria KV adicional en las pasadas 2 y 3. El coentrenamiento sobre `aimar00/OpenFrontier-10K` congeló `L0..L35` y los expertos Qwen, actualizando solo el overlay y adaptadores selectivos en `L36..L41` bajo una KL de referencia con el prefijo `h35` compartido y un límite duro de 2 épocas (22.124 actualizaciones sobre 15.436 filas únicas, sin NaN ni OOM). El entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell (`sm_120`). No se indica el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés y coreano con modo de razonamiento latente activable (T = 1, 2 o 3 pasadas).
- Razonamiento de varios pasos y matemáticas (evaluado en GSM8K según la model card).
- Generación de código y resolución de problemas de software (etiquetas `swe`; evaluado en HumanEval y HumanEval+ mediante EvalPlus).
- Recuperación en contexto largo: needle recall verificado a 65.466 tokens con coste KV constante en las capas con bucle.
- Coentrenamiento específico para conversación y razonamiento en coreano sobre las capas finales `L36..L41`.
- Conformidad con instrucciones evaluada mediante el harness oficial `lm-eval` 0.4.13 (IFEval).
- Kernels nativos para AMD RDNA 3 (`gfx1102` Wave32), CPU x86-64 AVX2+FMA3, NVIDIA Ampere/Blackwell (`sm_80`/`sm_120`, PTX inline) y TPU `v5e-1` (Pallas).
- No se indica soporte de vision, audio ni tool calling en la información disponible.

## Casos de uso

- Atención al cliente bilingüe inglés-coreano: el coentrenamiento selectivo en coreano y la ventana de 64K permiten mantener conversaciones multi-turno largas con historial extenso sin crecer en memoria KV.
- Asistente de programación en entornos con GPU de consumo: con 4,4B parámetros activos y cuantización de 4 bits puede ejecutarse en tarjetas de 8 GB, generando parches y respondiendo consultas de código con latencia aceptable.
- Procesamiento de documentos largos en local: la recuperación verificada a 65.466 tokens permite responder preguntas sobre informes, contratos o bases de código sin dividir el contexto.
- Inferencia en servidores sin GPU: el kernel CPU AVX2+FMA3 (2,56-3,23 tok/s en 6,04 GB de RAM) habilita despliegues en máquinas x86 sin acelerador.
- Ejecución en clúster TPU: el kernel Pallas para TPU `v5e-1` (62,61 tok/s, 6,83 GB de HBM) permite servir el modelo completo en un solo chip para pruebas a escala.
- Investigación sobre arquitecturas MoE híbridas: sirve como referencia reproducible para estudiar compartición de KV, recurrencia latente e injerto de expertos entre familias.
- Prototipado de agentes con razonamiento iterativo: las pasadas T = 2 y T = 3 ofrecen más cómputo de razonamiento sin memoria KV adicional, útil en tareas de análisis multi-paso.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| IFEval (Inst-Loose) | `T=1`, `think=off`, `temp=0.0`, `max=1024` | 80,58% |
| IFEval (Inst-Strict) | `T=1`, `think=off`, `temp=0.0`, `max=1024` | 79,50% |
| IFEval (Prompt-Loose) | misma | 73,57% (398/541) |
| IFEval (Prompt-Strict) | misma | 71,90% (389/541) |
| HumanEval (EvalPlus, greedy) | `evalplus.evaluate --greedy` | 62,20% (102/164) |

La información proporcionada menciona evaluación en GSM8K y LiveCodeBench, pero los resultados no están disponibles en el material. Los datos de IFEval indican 0/541 fugas de tokens de control. No se comparan cifras con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,27 GB en una AMD RX 7600 de 8 GB (RDNA 3 `gfx1102`, 10,85 tok/s).
- RAM estimada en CPU: 6,04 GB para el kernel AVX2+FMA3, sin GPU (2,56-3,23 tok/s).
- TPU: 6,83 GB de HBM en `v5e-1` completo a 42 capas (62,61 tok/s, 152,3 TFLOPS, 2,852× frente a XLA BF16).
- GPU NVIDIA: se mencionan kernels PTX para `sm_80` (Ampere) y `sm_120` (Blackwell), sin cifras de rendimiento publicadas. Caben GPUs de consumo de 8 GB o más.
- Opciones de despliegue: librería `pytorch`; se detallan kernels nativos para ROCm, CUDA y TPU Pallas. No se indica compatibilidad con vLLM, llama.cpp ni Ollama en la información disponible.
- Almacenamiento: tamaño del repositorio 7,8 GB; checkpoint completo 1,17 GB y adaptador 157,8 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| JjamTong-10B-final | 10,1B totales / 4,4B activos | 64K | Terms of Gemma | MoE quimérica en 4 bits, injerto de 3 familias, recursión latente |
| google/gemma-4-E4B-it | no disponible en la información | no disponible | Terms of Gemma | Columna vertebral huésped del modelo |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Donante de 672 expertos de software |
| thinkingmachines/Inkling-2-Mini-Base | no disponible | no disponible | no disponible | Donante de 336 expertos de razonamiento |

No hay cifras comparativas de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- El autor reconoce pérdidas de precisión y de conocimiento de cola larga frente a los modelos originales a plena precisión por la cuantización a 4 bits, la poda del vocabulario BPE y la cosecha parcial de expertos.
- Solo se declaran inglés y coreano; no hay garantía de calidad en otros idiomas.
- El vocabulario reducido a 65.536 entradas puede degradar la tokenización de textos con caracteres poco frecuentes o dominios especializados.
- Licencia Gemma con términos propios; es necesario revisar las condiciones para uso comercial (https://ai.google.dev/gemma/terms).
- Modelo muy reciente (creado el 28-12-2026) con 2 likes y 0 descargas: comunidad y soporte limitados; el despliegue exige los kernels personalizados incluidos en el repositorio.
- Riesgo de alucinación no cuantificado en la información disponible; no se han publicado evaluaciones de sesgo.
- El modo de bucle T > 1 cambia el comportamiento de decodificación; las cifras de rendimiento publicadas corresponden a `T=1`, `think=off`.
- El resultado de GSM8K y LiveCodeBench se menciona pero no se detalla; no debe asumirse un rendimiento concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nextsideai/JjamTong-10B-final
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
