# swbiggart/Qwen4-35B-A3B-UTQ-3.92bpw-16G

## Resumen

Qwen4-35B-A3B-UTQ-3.92bpw-16G es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario swbiggart. No es un modelo nuevo entrenado desde cero, sino una redistribución de pesos comprimidos mediante UTQ (Unified Trellis Quantization, versión `utq.v1`), una técnica de cuantización de tipo trellis con códecs `gauss128_i8` y `gauss1024_i8`. El resultado pesa 37,485 GiB en disco, con una precisión efectiva declarada de 3,9174 bpw en el decodificador y 3,6657 bpw en las capas MoE enrutadas.

La relevancia de esta ficha está en el objetivo de despliegue: el checkpoint está diseñado para caber en un presupuesto de 16 GB de VRAM (medido: 15,979 GiB en GPU) manteniendo una tabla PLE (predictive layer embeddings) en FP8 de 19,074 GiB en RAM del host. Eso exige al menos 32 GB de memoria de sistema además de la GPU. La ventana de contexto de referencia es de 256K tokens en BF16 (5,78 GiB de KV cache), aunque en una GPU de 24 GB. La arquitectura subyacente es `Qwen4MoeForConditionalGeneration`, es decir, un modelo de mezcla de expertos.

Es relevante ahora porque demuestra una ruta viable para servir un MoE de 35B con decodificación interactiva sobre hardware consumer de gama alta, con métricas de fidelidad publicadas (95,22% de fidelidad, 92,00% de coincidencia top-1) y compatibilidad verificada con vLLM, `transformers`, Apple Silicon vía MLX y el runtime propio `utq`. La licencia es Apache 2.0, lo que permite uso comercial bajo los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (MoE) |
| Parametros totales | no disponible (etiqueta de nombre "35B-A3B": no verificado por el autor del repo) |
| Parametros activos | no disponible (nombre del base modelo sugiere 3B activos; no verificado) |
| Longitud de contexto | 256K tokens objetivo con KV en BF16 (5,78 GiB) |
| Tipos de cuantizacion | UTQ `utq.v1` (trellis), tensores entre 2,5 y 6,0 bpw (media ponderada 3,79 bpw; efectiva 5,67 bpw en pesos); códecs `gauss128_i8` (120 tensores) y `gauss1024_i8` (339 tensores); PLE en FP8 en RAM; passthrough `int8_gs64` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | UTQ `utq.v1` con safetensors: 42 shards UTQ (15,296 GiB) + 12 shards passthrough (22,189 GiB); 1437 tensores passthrough; 342 tensores cuantizados (221 dense, 1 embedding, 120 MoE) |

Datos adicionales de empaquetado: `packaging_mode = complete`, `min_reader_version = 1`, tamaño total del directorio de checkpoint 37,512 GiB (pesos + 0,028 GiB de metadatos y tokenizador). Alineación a 16 KB en 44 de 54 shards. Byte-count de pesos: 40.248.747.522 bytes.

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo: publica una cuantización del modelo base Qwen/Qwen4-35B-A3B (revisión base `sha256:d6e5a4b8cf9722c9`). La arquitectura heredada es `Qwen4MoeForConditionalGeneration`, un transformer de mezcla de expertos con una tabla PLE de embeddings predictivos tipo n-gram que se mantiene fuera de la GPU en formato FP8. La cuantización se aplica de forma conjunta a tensores densos y a expertos enrutados, con un reparto específico de bits por tensor: 27 tensores a 2,5 bpw, 81 a 3,0 bpw, 111 a 3,5 bpw, 117 a 4,0 bpw, 25 a 4,5 bpw y 221 a 6,0 bpw.

La procedencia del cuantizador está documentada: `block_ldl=8`, `damp=0,001`, `encoder_tag=c05597651ee3`, `scope=all`, `shrink_alpha=50`, `used_hessian=true` y `warm_steps=128`, es decir, calibración basada en Hessiano con 128 pasos de calentamiento y un esquema de bloques LDL. Las características requeridas por el runtime son `lsb_ring`, `packed_1bit_u32_signs`, `embedding`, `per_expert_bpw` e `int8_gs64`. El autor indica que toda la calibración y selección de receta se hizo con validación en clean-room con conjuntos apartados, sin usar las filas de QuantMark.

El checkpoint declara compatibilidad verificada con `utq 0.2.0` y `utq 0.3.0` mediante `--strict-align --check-sha256`, y todos los tensores cuantizados están a 6,0 bpw o menos, sin necesidad de la función `rate_high`. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO: esos detalles corresponderían al modelo base, no a este repositorio.

## Capacidades

- Generación de texto autoregresiva y uso conversacional (`pipeline_tag: text-generation`, con etiquetas `conversational`).
- Soporte de capas MoE enrutadas cuantizadas, con precisión específica por experto (`per_expert_bpw`).
- Ejecución en GPU NVIDIA CUDA `sm_80`–`sm_120` y en Apple Silicon mediante Metal 3.2 o Metal 4 con macOS 15 o superior.
- Carga en `transformers >= 5.0` tras registrar el runtime (`utq.hf.register()`) y en vLLM 0.35.0 con `--quantization utq`.
- Despliegue de MoE a lo largo de TP=1 en vLLM; multi-GPU marcado como experimental.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código o visión: no disponibles en la información proporcionada. La evaluación KL publicada es solo de texto y el autor advierte explícitamente que no mide la calidad del codificador visual, lo que implica que el modelo base es multimodal o condicional.

## Casos de uso

- Despliegue interactivo de un MoE de 35B en una GPU de 16 GB: el checkpoint está empaquetado para 15,979 GiB de VRAM con la tabla PLE de 19,074 GiB en RAM del host, lo que permite servir generación de texto en una única GPU consumer de gama alta en lugar de requerir un nodo con decenas de GB de VRAM.
- Ventanas de contexto muy largas en una GPU de 24 GB: con KV en BF16 y 5,78 GiB disponibles para la caché, se pueden cubrir hasta 256K tokens en una RTX 4090 o una RTX 5090 con el resto de las asignaciones ya dentro del presupuesto.
- Servidores de inferencia con vLLM: la ruta `vllm serve --quantization utq` con TP=1 encaja en despliegues locales o de borde donde no se dispone de clúster multi-GPU y se prioriza el coste por token frente a la latencia mínima.
- Prototipado en estaciones de trabajo Apple Silicon: `utq mlx generate` y `utq mlx serve` permiten ejecutar el modelo en un Mac con macOS 15 o superior y Metal 3.2, útil para desarrollo offline antes de pasar a producción en CUDA.
- Evaluación de fidelidad frente al modelo original: las métricas KL de QuantMark (`0,04479` en `fast_core` y `0,04897` en `full_standard`) y el 92,00% de coincidencia top-1 permiten usar el checkpoint para comparar coste/calidad frente al base en prompts representativos.
- Reducción de huella de almacenamiento y distribución: los pesos ocupan 37,485 GiB frente a un modelo BF16 de 35B (que rondaría los 70 GB), lo que facilita distribuir y versionar el artefacto en espejos de Hugging Face o entornos con cuotas de disco.
- Escenarios con memoria de host abundante y GPU restringida: la arquitectura de offload de la tabla PLE está pensada para servidores donde se puede asignar 32 GB o más de RAM de sistema a cambio de no ampliar la GPU.

## Benchmarks y rendimiento

Los únicos resultados publicados son de cuantización (QuantMark `full_standard`, 210 filas, `exact_full_vocab`, profesor BF16 `Qwen/Qwen4-35B-A3B@c93e56b8`, medido con QuantMark sin modificar `2f70372` sobre NVIDIA RTX PRO 6000 de 96 GB el 2026-12-30). No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---|
| Precision efectiva del decodificador | 3,9174 bpw |
| Precision MoE enrutado | 3,6657 bpw |
| Huella VRAM en GPU | 15,9787 GiB |
| Offload de PLE en RAM del host | 19,074 GiB |
| Huella total | 35,05 GiB |
| KL QuantMark `fast_core` (70 filas) | 0,04479 |
| KL QuantMark `full_standard` (210 filas) | 0,04897 |
| Fidelidad | 95,22% |
| Coincidencia de token top-1 | 92,00% |
| Repetición `verify-fast` | `verified` (`max_abs_row_kl_diff=0.0`, 6/6 hashes de logits exactos) |

Desglose de precisión por tensor: 2,5 bpw (27 tensores), 3,0 bpw (81), 3,5 bpw (111), 4,0 bpw (117), 4,5 bpw (25) y 6,0 bpw (221).

## Requisitos de hardware

- VRAM en inferencia: 15,979 GiB medidos en GPU para el decodificador con el reparto documentado.
- RAM del sistema: 19,074 GiB adicionales para la tabla PLE en FP8; el autor recomienda planificar 32 GB o más de RAM de host.
- Distribución de pesos en disco: 37,485 GiB (18,411 GiB no PLE + 19,074 GiB de tabla PLE).
- GPU de 24 GB (RTX 4090, RTX 5090, RTX PRO) con contexto objetivo de 256K: 15,98 GiB de decodificador más 5,78 GiB de KV en BF16.
- GPU de 16 GB: encaje con margen ajustado, según el autor ("tight-headroom 16 GB VRAM fit").
- Compatibilidad de compute capability: `sm_80`–`sm_120`, lo que cubre A100, H100, H200 y las Blackwell y Ada correspondientes.
- Apple Silicon: macOS 15 o superior con Metal 3.2 o Metal 4.
- Opciones de despliegue documentadas: `utq.hf.load()` (CUDA o CPU), `AutoModelForCausalLM.from_pretrained()` con `transformers >= 5.0` previo registro, `vllm serve --quantization utq` (vLLM 0.35.0, TP=1 recomendado), y `utq mlx generate`/`utq mlx serve`.
- Nota: el repositorio tiene 72,0 GB de tamaño total, aunque los pesos declarados suman 37,485 GiB; no se especifica la diferencia en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-3.92bpw-16G | 35B nominales, A3B (no verificado) | 256K con KV BF16 | KL 0,04897 (QuantMark `full_standard`), top-1 92,00% | Apache 2.0 | Hugging Face, `utq.v1` |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Profesor BF16 de referencia en QuantMark | Apache 2.0 (según hereda el repo) | Hugging Face, safetensors |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | No disponible en la información proporcionada | Apache 2.0 | no disponible |

No hay datos de terceros en la información proporcionada para una comparación cuantitativa con alternativas de la misma categoría; los únicos valores numéricos disponibles corresponden a este checkpoint y a su profesor BF16.

## Limitaciones y advertencias

- Requisito de memoria de host: la tabla PLE en FP8 ocupa 19,074 GiB dedurante la ejecución; no basta con una GPU de 16 GB, se necesita además un sistema con 32 GB de RAM o más.
- Fidelidad incompleta: el 92,00% de coincidencia top-1 implica que aproximadamente 8 de cada 100 tokens pueden diferir del modelo BF16, lo que puede alterar comportamiento en tareas sensibles.
- Las métricas KL publicadas son solo de texto: el autor advierte que no miden la calidad del codificador visual.
- La cuantización cambia las probabilidades de token; el autor recomienda verificar el comportamiento sobre prompts representativos del caso de uso.
- Idioma y sesgos: no disponibles; las etiquetas de idioma del repositorio están vacías, por lo que no se puede asumir cobertura multilingüe.
- Compatibilidad estricta con el runtime: requiere las características `lsb_ring`, `packed_1bit_u32_signs`, `embedding`, `per_expert_bpw` e `int8_gs64` y versiones específicas (`utq 0.2.0`/`0.3.0`, `transformers >= 5.0`, vLLM 0.35.0). Por debajo de esas versiones el checkpoint no es utilizable.
- Multi-GPU: el soporte en vLLM para más de una GPU está marcado como experimental; además, hay 10 de 54 shards sin alineación a 16 KB.
- Licencia: Apache 2.0, con los avisos `LICENSE` del modelo original empaquetados; conviene revisar las condiciones del modelo base antes de uso comercial.
- Ausencia de uso y tracción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- Tamaño real del repositorio (72,0 GB) frente a los pesos declarados (37,485 GiB): la diferencia no está explicada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-3.92bpw-16G
- Repositorio UTQ en GitHub: https://github.com/swbiggart/utq
- Modelo base: Qwen/Qwen4-35B-A3B (revisión base `sha256:d6e5a4b8cf9722c9`, profesor QuantMark `Qwen/Qwen4-35B-A3B@c93e56b8`)
- QuantMark (herramienta de evaluación, revisión `2f70372`): sin URL en la información proporcionada
- Informe técnico o paper: no disponible
- Demos: no disponible
