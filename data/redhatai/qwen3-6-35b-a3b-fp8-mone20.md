# RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20

## Resumen

RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 es una variante comprimida del modelo multimodal Qwen/Qwen3.6-35B-A3B, desarrollada por Red Hat AI en colaboración con Nebius Group y Nvidia sobre la arquitectura Qwen3_5MoeForConditionalGeneration de Alibaba Cloud. Combina dos técnicas de compresión: cuantización FP8 en bloques (attention linears, router experts y shared experts) y poda de expertos mediante MoNE (Mixture of Novices and Experts) con una tasa de esparsidad del 20 %, aplicada sobre un modelo Mixture-of-Experts de 35B parámetros totales y 3B activos (según el identificador A3B).

El problema que resuelve es doble: reducir el tamaño del checkpoint para que quepa en menos GPUs y disminuir el número de expertos que se ejecutan en tiempo de inferencia, liberando además espacio de KV cache. Frente a alternativas como REAP, MoNE sustituye expertos completos por aproximaciones de bajo coste calibradas, lo que permite ganancias de throughput sin degradar gravemente la precisión en tareas agénticas.

Es relevante ahora porque demuestra que la esparsidad estructurada de expertos es compatible con cuantización FP8 y despliegue en vLLM, con una recuperación del 97 % en GPQA Diamond y del 99,1 % en SWE-bench Verified respecto al modelo base. Su entrada es multimodal (texto, imagen y vídeo) con salida de texto, lo que amplía los casos de uso más allá del código y el razonamiento puro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (Mixture-of-Experts, transformer) |
| Parámetros totales | 35B (indicado en el identificador del modelo; recuento sin verificar por la ficha) |
| Parámetros activos | 3B (indicado en el identificador del modelo; recuento sin verificar por la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 en bloques (attention linears, router experts y shared experts); poda MoNE con esparsidad 0,20 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Modalidad de entrada | Texto, imagen y vídeo |
| Modalidad de salida | Texto |
| Librería | transformers |
| Tamaño del repositorio | 61,3 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Fecha de lanzamiento | 2026-12-25 (versión 1.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts con atención estándar y capa MTP (multi-token prediction). Sobre ese checkpoint se aplica una receta de compresión en una sola pasada (*oneshot*) ejecutada con el modificador `MoNePruningModifier(sparsity=0.2)` de LLM-Compressor. La receta combina cuantización FP8 en bloques de las lineales de atención, del router y de los expertos compartidos, junto con poda MoNE, que calibra el modelo y sustituye los expertos enrutados menos importantes por aproximaciones de bajo coste, reduciendo el número de expertos completos que se computan en cada paso. La cuantización MTP también aparece listada en la model card, aunque sin detalle del método.

La calibración se realizó sobre una mezcla de 2.172 muestras (≈4,73 millones de tokens): 2.048 muestras (2.226.489 tokens) de inferencia-optimization/RazorCal, orientado a razonamiento general, y 124 muestras (2.500.064 tokens) de inference-optimization/qwen3.6-35b-a3b-swesmith-traces, trazas de resolución de problemas tipo SWE-bench. El autor advierte que MoNE es sensible a esta mezcla: con estos datos se preserva muy bien el comportamiento agéntico y de razonamiento, pero se pierde algo más de conocimiento factual (MMLU-Pro). No se documenta en la información disponible un proceso posterior de RLHF o DPO sobre esta variante.

## Capacidades

- Generación de texto con razonamiento avanzado, orientado tanto a problemas de conocimiento como a tareas agénticas.
- Procesamiento multimodal de entrada: texto, imagen y vídeo, con salida de texto (pipeline image-text-to-text).
- Resolución de problemas de conocimiento científico y de dominio, con caída moderada respecto al modelo base.
- Generación y edición de código, con recuperación especialmente alta en tareas de ingeniería del software (SWE-bench Verified recupera el 99,1 %).
- Ejecución en modo agéntico gracias al soporte de vLLM y al diseño MoNE para minimizar la inflación de tokens.
- Compatible con compressed-tensors, lo que permite servir el checkpoint sin decompresión previa.
- Es un modelo derivado (poda + cuantización), no un modelo base con datos de entrenamiento propios; las capacidades heredadas son las del Qwen3.6-35B-A3B.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Agentes de código en CI/CD: el modelo ejecuta bucles de razonamiento y edición de parches manteniendo el 99,1 % de la precisión del base en SWE-bench Verified, y su esparsidad reduce la latencia por paso, lo que lo hace adecuado para pipelines de revisión automática y generación de parches.
- Atención de razonamiento científico: con el 97,0 % de recuperación en GPQA Diamond, puede usarse como asistente de análisis para preguntas de biología, física y química dentro de herramientas de apoyo a la investigación.
- Análisis multimodal de documentos e imágenes: al aceptar imagen y vídeo como entrada, encaja en flujos de extracción de información de capturas, documentos escaneados o fotogramas de vídeo, generando resúmenes y respuestas en texto.
- Despliegue en producción con FP8: al estar cuantizado en FP8 en bloques y soportar compressed-tensors, se sirve directamente en vLLM (idealmente con la build que incluye vLLM#77731) reduciendo el número de GPUs necesarias respecto al modelo base.
- Aumento de throughput en servidores compartidos: la reducción del número de expertos activos libera espacio de KV cache y reduce TTFT (16,8 s frente a 17,8 s en concurrencia 256), así que es útil como sustituto en servidores con alta concurrencia.
- Evaluación comparativa de investigaciones sobre esparsidad de expertos: como checkpoint reproducible con receta LLM-Compressor documentada y script público, sirve de baseline para comparar otras técnicas de poda (REAP, etc.).
- Moderación de contenido multimodal: el modelo puede clasificar y describir contenido en imagen o vídeo y devolver etiquetas en texto, encajando en servicios de moderación que requieren latencia baja por petición.

## Benchmarks y rendimiento

Evaluación de precisión (recuperación frente al modelo base):

| Benchmark | Qwen/Qwen3.6-35B-A3B | RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 | Recuperación |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 83,3 % | 80,8 % | 97,0 % |
| MMLU-Pro (pass@1) | 85,5 % | 78,0 % | 91,0 % |
| SWE-bench Verified (pass@1) | 65,4 % | 64,8 % | 99,1 % |

Inflación de tokens (media de tokens de salida, mediana entre paréntesis):

| Workload | Modelo base | Modelo MoNE | Inflación |
|---|---:|---:|---:|
| GPQA Diamond | 8733 (5750) | 9359 (5972) | +7 % (+4 %) |
| MMLU-Pro | 3278 (2540) | 3517 (2646) | +7 % (+4 %) |
| SWE-bench Verified | 13802 (11478) | 13959 (12283) | +1 % (+7 %) |

Rendimiento medido en 1×B200 sin decodificación especulativa:

| Cuantización | Tput prefill pico (base → MoNE) | TTFT mediano c=1 | TTFT mediano c=256 |
|---|---:|---:|---:|
| FP8 | 123,5k → 130,8k tok/s (+5,9 %) | 95 → 91 ms (−4,0 %) | 17,8 → 16,8 s (−5,8 %) |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 61,3 GB y los pesos en FP8 sugieren una carga razonable en una sola GPU de 80 GB, pero la ficha no publica cifras de VRAM verificadas.
- GPU recomendadas: la evaluación se realizó en 1×B200, sin decodificación especulativa. Para despliegue real conviene hardware Blackwell para sacar partido a los kernels FP8 y al soporte de MoNE en vLLM.
- Ajuste en GPU de consumo: no disponible; la información no indica qué GPUs de consumo (RTX 4090, etc.) admiten el checkpoint.
- Opciones de despliegue: vLLM con la build que incorpora vLLM#77731 (recomendada para rendimiento óptimo); transformers con `Qwen3_5MoeForConditionalGeneration` y kernels `flash-attn2`; el modelo es compatible con el pipeline de compressed-tensors y con el formato safetensors comprimido, por lo que no requiere descompresión previa.
- Latencia y throughput estimados: TTFT de 91 ms con concurrencia 1 y 16,8 s con concurrencia 256 en 1×B200; prefill pico de 130,8k tok/s. La decodificación se detalla en las gráficas publicadas por el autor, cuyos valores numéricos no se reproducen en la model card.
- Instalación consta en la model card original con instrucciones concretas: crear un worktree desde el PR 77731 de vLLM y montar un entorno `python3.12`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks relevantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | GPQA 83,3; MMLU-Pro 85,5; SWE-bench V 65,4 | Apache-2.0 | Hugging Face |
| RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20 | 35B (con poda MoNE 20 %) | no disponible | GPQA 80,8; MMLU-Pro 78,0; SWE-bench V 64,8 | Apache-2.0 | Hugging Face (7 descargas) |
| Alternativas de poda de expertos (REAP, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se recogen en la información disponible otros modelos comparables con cifras verificables; la única comparación directa documentada es contra el propio modelo base Qwen/Qwen3.6-35B-A3B.

## Limitaciones y advertencias

- La precisión depende fuertemente de la mezcla de calibración: con los datos empleados se recupera el 97 % en GPQA Diamond, pero el 91 % en MMLU-Pro, lo que indica pérdida en conocimiento factual. Recalibrando con datasets representativos del dominio de destino puede mitigarse este efecto.
- Mayor riesgo de alucinación en preguntas factuales que el modelo base por la poda de expertos y la cuantización.
- Inflación de tokens: +7 % de media en GPQA y MMLU-Pro, aunque solo +1 % en SWE-bench Verified. En tareas no agénticas puede generar respuestas más largas de lo esperado respecto al base.
- Licencia Apache-2.0, sin restricciones documentadas de uso comercial en la información disponible.
- El recuento de parámetros (35B totales / 3B activos) proviene del identificador del modelo y no está verificado por la ficha de Hugging Face; cualquier estimación de hardware debe considerarse aproximada.
- Requiere builds específicas de vLLM (vLLM#77731) para el mejor rendimiento; sin esa integración es posible que no se explote la ganancia de MoNE.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible; no conviene asumirlos a partir del modelo base.
- Advertencia de la ficha: muchos valores de rendimiento se han medido únicamente en 1×B200, por lo que no se extrapolan directamente a otros aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-FP8-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Artículo MoNE: https://arxiv.org/abs/2507.00390
- Otros artículos referenciados: https://arxiv.org/abs/2504.21798 y https://arxiv.org/abs/2609.30465
- Script de compresión: https://github.com/vllm-project/llm-compressor/pull/3745
- Build de vLLM recomendada: https://github.com/vllm-project/vllm/pull/77731
- Blog de Nebius sobre poda de expertos MoNE: https://nebius.com/blog/posts/mone-expert-pruning-vllm
- Dataset de calibración RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset de calibración SWE-smith traces: https://huggingface.co/datasets/inference-optimization/qwen3.6-35b-a3b-swesmith-traces
- Red Hat AI Innovation: https://www.redhat.com/en/artificial-intelligence
- Nebius: https://huggingface.co/nebius
- Nvidia: https://huggingface.co/nvidia
