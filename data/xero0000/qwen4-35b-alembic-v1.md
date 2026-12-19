# xero0000/Qwen4-35B-Alembic-v1

## Resumen

Qwen4-35B-Alembic-v1 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario xero0000 y está especializado en ingeniería de sistemas de IA/ML, kernels de GPU (CUDA, Triton y epílogos híbridos cuBLAS) y runtimes de inferencia de LLM.

El modelo se entrena mediante SFT verificado en dos etapas y un proceso de auto-mejora recursiva híbrida verificada en GPU (RSI). La adaptación se limita al backbone compartido mediante LoRA de rango 64 (222,1 millones de parámetros entrenables), manteniendo congelados los 256 expertos enrutados del MoE y las capas de visión. El resultado es un especialista que mejora de forma sustancial al modelo base en la generación de kernels GPU verificables (KernelBench L1+L2).

Es relevante porque demuestra una metodología reproducible de especialización sobre un MoE grande con un coste de entrenamiento modesto (491,52 CU, unas 39,8 horas en una sola RTX PRO 6000 Blackwell) y porque publica checkpoints intermedios, controles negativos e informe técnico, lo que facilita la evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atención QSA + indexer, Gated DeltaNet (atención lineal), Hyper-Connections y Engram PLE |
| Parametros totales | 35B (aproximado, según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (los experimentos se evalúan con prompts de 4K y 8K tokens) |
| Tipos de cuantizacion | GGUF (etiqueta `gguf` e `imatrix` en la model card); cuantizaciones específicas no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B totales y ~3B activos con atención QSA, Gated DeltaNet (atención lineal), Hyper-Connections y proyecciones Engram PLE. La adaptación entrena únicamente 222,1 millones de parámetros LoRA (r=64, alpha=128) sobre el backbone compartido, repartidos en 19 familias de módulos compartidos (atención QSA e indexer, Gated DeltaNet, MLP del experto compartido y su gate, Hyper-Connections y proyecciones clave/valor de Engram PLE). Los 256 expertos enrutados y las capas de visión permanecen congelados al 100 % para preservar el razonamiento general, la alineación de seguridad y la estabilidad del enrutamiento.

El entrenamiento tiene dos fases. La etapa 1 es un SFT limpio con 38.555 filas verificadas (incluidas 100 soluciones escritas a mano y verificadas en PyTorch sobre arquitecturas ML, post-entrenamiento, cuantización, sistemas distribuidos y matemáticas de investigación), con el `chat_template.jinja` exacto de Qwen4 y enmascarado de pérdida solo en tokens del asistente; la pérdida de validación converge de forma monótona en 10 checkpoints (0,5373 → 0,4775). Las etapas 2 a 8 aplican RSI híbrida acumulativa verificada en GPU sobre un banco de 1.496 problemas estrictamente descontaminado (kernels GPU L1 y L2 híbridos, 25 motores de inferencia de producción como DeepGEMM, FlashMLA, FlashInfer, FA3/FA4, TurboQuant, ExLlamaV3, llama.cpp, sglang, vLLM, TensorRT-LLM, LMCache, DeepEP y ESE, matemáticas verificables y sistemas PyTorch/CUDA). La verificación se hace en subprocesos aislados con perturbaciones ocultas de 5 modos, pruebas de lanzamiento de kernels personalizados y medición honesta con eventos CUDA frente a `min(eager_ms, torch.compile_ms)`. El ajuste final usa RPO-DPO iterativo acumulativo sin deriva (`loss_type=["sigmoid","sft"]`, `loss_weights=[1.0, 0.15]`) sobre 1.851 pares verificados, y el champion final es un LoRA Soup de 3 vías (55 % etapa 8 ckpt-156, 25 % etapa 6, 20 % etapa 7).

## Capacidades

- Generación de texto y razonamiento técnico especializado en sistemas de IA/ML.
- Generación de kernels GPU en CUDA, Triton y esquemas híbridos cuBLAS/cuDNN con epílogos personalizados.
- Conocimiento de 25 motores de inferencia de producción (vLLM, sglang, TensorRT-LLM, llama.cpp, ExLlamaV3, DeepGEMM, FlashMLA, FlashInfer, FA3/FA4, TurboQuant, LMCache, DeepEP, ESE, entre otros).
- Razonamiento matemático verificable y sistemas PyTorch/CUDA.
- Modo de esfuerzo configurable (`effort="low"` y `effort="high"`): en `low` responde de forma instantánea sin cadena de pensamiento; en `high` genera cadenas de razonamiento extensas.
- Auto-reparación en dos turnos (2-turn self-repair) para corregir errores de compilación y de rendimiento.
- Capacidad de visión heredada del modelo base, aunque las capas de visión permanecen congeladas durante el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente demostrado mediante el bucle de auto-reparación de dos turnos; no se documenta un framework de agentes completo.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Generación de kernels CUDA/Triton en producción: el modelo produce kernels compilables y verificables (79 % de compilación en KernelBench L1+L2 en un solo intento, 89 % con auto-reparación en dos turnos), por lo que puede integrarse en pipelines que propongan y validen kernels frente a una referencia de PyTorch.
- Optimización de motores de inferencia: con conocimiento de vLLM, sglang, TensorRT-LLM, llama.cpp y ExLlamaV3, puede asistir en la configuración, depuración y extensión de runtimes de despliegue de LLM.
- Ajuste de rendimiento con epílogos híbridos: el entrenamiento premia explícitamente soluciones que combinan cuBLAS/cuDNN con epílogos Triton/CUDA, útil para equipos que optimizan operaciones frente a `torch.compile`.
- Revisión y reparación de código de sistemas: el modo de auto-reparación en dos turnos permite detectar errores de compilación y proponer correcciones sucesivas en pipelines de CI.
- Asistencia en investigación de cuantización y post-entrenamiento: el SFT incluye 100 soluciones verificadas sobre cuantización, post-entrenamiento y sistemas distribuidos, adecuado para consultas técnicas de diseño.
- Generación rápida en modo `effort="low"`: responde sin cadena de pensamiento con una mediana de 2.520 caracteres de código, útil para autocompletado o sugerencias de baja latencia en entornos de desarrollo.
- Evaluación de técnicas de RSI y DPO: al publicar checkpoints intermedios y controles negativos, sirve como referencia reproducible para investigadores que estudian auto-mejora con verificación objetiva.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto oficial KernelBench L1+L2 (n=200, Pass@1 en un solo intento, contexto de 8K, GPU Blackwell G4 de 97,9 GB):

| Modelo (KernelBench L1+L2, n=200) | Compilado | `fast_0` oficial 1e-2 (L1 / L2) | `fast_0` estricto 1e-4 | `fast_1_eager` (L1 / L2) | `fast_1_min` vs `torch.compile` |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Base (8K) | 42,5 % | 38,5 % (34 % / 43 %) | 29,5 % | 25,5 % (12 % / 39 %) | 16,0 % |
| Alembic-v1 Stage 5 (4K) | 62,0 % | 47,5 % (46 % / 49 %) | 38,5 % | 27,5 % (15 % / 40 %) | 14,0 % |
| Alembic-v1 Stage 6 (8K) | 71,0 % | 60,5 % (59 % / 62 %) | 52,0 % | 26,5 % (24 % / 29 %) | 12,5 % (22 % L1) |
| Alembic-v1 Stage 7 (8K) | 67,5 % | 59,0 % (55 % / 63 %) | 46,0 % | 31,0 % (17 % / 45 %) | 13,5 % (16 % L2) |
| Alembic-v1 Pass@1 Run 1 (8K) | 79,0 % | 69,5 % (74 % / 65 %) | 54,5 % | 35,0 % (23 % / 47 %) | 16,5 % (17 % / 16 %) |
| Alembic-v1 Pass@1 Run 2 (8K) | 79,0 % | 73,0 % (66 % / 80 %) | 59,5 % | 40,0 % (24 % / 56 %) | 19,0 % (19 % / 19 %) |
| Alembic-v1 2-Turn Self-Repair (8K) | 89,0 % | 82,0 % (74 % / 90 %) | 68,5 % | 47,0 % (28 % / 66 %) | 24,0 % (22 % / 26 %) |

Escalado de cómputo en test-time (n=200, 8K, mismo prompt R6 y mismo verificador):

| Configuración | Mediana de caracteres de pensamiento | Mediana de caracteres de código | Compilado | `fast_0` 1e-2 verificado (0 fallbacks) | Estricto 1e-4 | `fast_1_eager` (L1 / L2) | `fast_1_min` |
|---|---|---|---|---|---|---|---|
| Base Qwen4-35B-A3B (`effort="high"`) | 20.047 | 0 (más del 50 % truncado) | 42,5 % | 30,5 % (18 % / 43 %) | 29,5 % | 25,5 % (12 % / 39 %) | 16,0 % |
| Alembic-v1 (`effort="low"`) | 0 | 2.520 | 61,5 % | 45,5 % (42 % / 49 %) | 34,0 % | 21,0 % (12 % / 30 %) | 10,5 % |
| Alembic-v1 (`effort="high"`, media de 2 ejecuciones) | 5.655 | 3.312 | 79,0 % | 67,5 % (62,5 % / …) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 288,4 GB, lo que refleja múltiples formatos y checkpoints, no el peso de una única cuantización. Con 35B totales, una cuantización de 4 bits rondaría los 18-20 GB y una de 8 bits los 35-40 GB, pero son estimaciones no verificadas en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA RTX PRO 6000 Blackwell; las evaluaciones de KernelBench se ejecutaron en una GPU Blackwell G4 de 97,9 GB.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; depende de la cuantización GGUF elegida.
- Opciones de despliegue: la model card menciona compatibilidad con llama.cpp, ik_llama.cpp, vLLM, sglang, TensorRT-LLM, ExLlamaV3 y LMCache como motores conocidos por el modelo; no se documenta una receta de despliegue concreta.
- Latencia y throughput: no disponibles. En modo `effort="low"` el modelo responde sin cadena de pensamiento (0 caracteres de pensamiento), lo que reduce la latencia frente al modo `high`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KernelBench L1+L2 `fast_0` 1e-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v1 | 35B totales / ~3B activos | no disponible | 69,5 %-73,0 % Pass@1; 82,0 % con 2-turn self-repair | Apache 2.0 | Hugging Face (xero0000) |
| Qwen4-35B-A3B Base | 35B totales / ~3B activos | no disponible | 38,5 % | Apache 2.0 (heredada) | Hugging Face (Qwen) |
| SelfForge-35B | 35B totales / ~3B activos (warm start) | no disponible | no disponible | no disponible | Hugging Face (joshuaswarren) |
| Alembic-v1 Stage 6 (checkpoint intermedio) | 35B totales / ~3B activos | no disponible | 60,5 % | Apache 2.0 | Hugging Face (xero0000) |

La comparativa se limita a variantes de la misma familia porque no se han proporcionado datos de modelos externos de la misma categoría (especialistas en kernels GPU sobre MoE de 35B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre un modelo base en inglés, hereda los sesgos de Qwen4-35B-A3B.
- Riesgo de alucinación: el modelo puede generar kernels o APIs de motores de inferencia plausibles pero incorrectas; la propia metodología exige verificación objetiva en subprocesos aislados, por lo que en producción debe validarse la compilación y la corrección numérica.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada y las evaluaciones se hicieron con 4K y 8K tokens. El modelo base trunca más del 50 % de las respuestas en modo `effort="high"`, problema que Alembic-v1 mitiga pero no elimina por completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B y del warm start SelfForge-35B, ya que las condiciones pueden variar.
- Caveats para producción: el recuento de parámetros está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; los benchmarks publicados son del propio autor y se centran exclusivamente en KernelBench, sin datos de MMLU, HumanEval ni GSM8K; el modo `effort="low"` sacrifica calidad de razonamiento (45,5 % frente a 67,5 % en `fast_0` 1e-2).

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Checkpoints intermedios y controles negativos: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1-checkpoints
- Informe técnico (Markdown): paper/PAPER.md (relativo al repositorio)
- Informe técnico (PDF): paper/Qwen4-35B-Alembic-v1-Technical-Report.pdf (relativo al repositorio)
- Fuente LaTeX: paper/alembic_v1_paper.tex (relativo al repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Warm start: https://huggingface.co/joshuaswarren/SelfForge-35B
