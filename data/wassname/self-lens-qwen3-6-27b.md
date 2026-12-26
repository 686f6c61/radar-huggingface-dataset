# wassname/self-lens-qwen3.6-27b

## Resumen
Self-Lens es un conjunto de artefactos de interpretabilidad mecanística para Qwen/Qwen3.6-27B, publicado por wassname (Michael J. Clark). No es un modelo entrenado desde cero ni un fine-tune en el sentido convencional: es un paquete de vectores de steering precalculados, dosis calibradas por modo y operadores jacobianos de trayectoria de rango completo que mapean direcciones internas que influyen en la generación 64-128 tokens después de aplicarse.

La motivación es que las lentes jacobianas clásicas miden cómo un empujón de activación afecta al token inmediatamente siguiente. Self-Lens promedia el jacobiano de trayectoria sobre 512 prompts con retardo de 64 a 128 tokens, mostrando direcciones que sostienen estilos de razonamiento, voces y cambios de longitud de "thinking" sin colapsar en bucles.

Es relevante para investigadores de interpretabilidad y control de modelos de razonamiento que quieran intervenir la trayectoria de pensamiento a largo plazo en inferencia (en 4-bit PyTorch o mediante vLLM con vllm-lens) sin reentrenar el modelo base. El repositorio ocupa 0,7 GB y contiene 1238 vectores de steering unitarios (float32, D=5120) en capas 16, 24, 32 y 48.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: conjunto de vectores de steering y operadores jacobianos para Qwen/Qwen3.6-27B. Arquitectura del modelo base: no disponible |
| Parámetros totales | No disponible para el artefacto; el modelo base es Qwen/Qwen3.6-27B (27B según el ID, no confirmado en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El código de ejemplo usa 4-bit con bitsandbytes (~18 GB VRAM) y FP8 en vLLM |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (modes.safetensors, M_key_layers_n512.safetensors, think_vs_answer_n48_l32.safetensors, multilag_n8_l32.safetensors) y PyTorch .pt (multilayer_kv_n512.pt) |

## Arquitectura y entrenamiento
No hay entrenamiento de un modelo nuevo. Self-Lens calcula el jacobiano de trayectoria medio con retardo 64-128 tokens sobre 512 prompts (N=512, 16 chunks), descompone las 56 capas de escritura en eigenmodos y produce 1238 vectores de steering unitarios de dimensión 5120 (float32) etiquetados por coordenada del explorador, junto con dosis calibradas `alpha_think` y `alpha_ans` por modo. Los operadores jacobianos se ofrecen en tres grupos: medias de rango completo 5120x5120 en bfloat16 para capas 16, 24, 32 y 48; operadores de fase en la capa 32 (`M_short_L32`, `M_think_L32`, `M_answer_L32`, N=48); y operadores de transferencia multi-lag en capa 32 (`lag_1_8`, `lag_16_32`, `lag_64_128`, `lag_128_256` y `nyquist_64`, N=8).

Los datos sobre entrenamiento del modelo base (tokens, composición, RLHF/DPO) no están disponibles en la información. Como innovación destacable, el análisis multi-lag reporta que un modo ultraslow conserva el 85% de su fuerza a 256 tokens mientras que los modos de puntuación decaen al 9%. Se citan las definiciones matemáticas siguiendo Ostrow et al. (2026), con apéndice en el README de GitHub.

## Capacidades
- Aplicación de steering a largo plazo (64-128 tokens) sobre Qwen/Qwen3.6-27B en capas 16, 24, 32 y 48.
- Carga directa de 1238 vectores unitarios con dosis calibradas (`alpha_think`, `alpha_ans`) por coordenada del explorador.
- Modos conceptuales y fijados, incluido el ejemplo `L32:tok:+15804` ("conscious-garbage-truck"), y otros como `L32:hankel1+`, `L32:hubsink2+`, `L32:sym+4+`.
- Ajuste de la longitud del bloque de razonamiento (thinking) y del estilo de respuesta mediante hooks de forward en PyTorch o con SteeringVector en vLLM.
- Exploración interactiva de 379 direcciones calibradas en un mapa web.
- Suministro de operadores jacobianos de rango completo para análisis de dinámica interna (separación pensar/responder, transferencia entre retardos y espectro de decaimiento temporal).
- No es un modelo de propósito general: no se describen capacidades propias de generación, tool calling, agentes o multilingüismo más allá de las del modelo base, que no están disponibles.

## Casos de uso
- Investigación en interpretabilidad mecanística: cargar `M_key_layers_n512.safetensors` y `multilayer_kv_n512.pt` para analizar eigenmodos, rangos efectivos y cosenos split-half en las 56 capas de escritura.
- Control experimental de estilos de razonamiento: aplicar un vector de capa 32 con su `alpha_think` calibrado mediante un forward hook y comparar salidas frente a línea base para estudiar cambios de voz y de longitud de thinking.
- Servido en producción con vLLM: integrar vllm-lens y pasar el SteeringVector en cada petición para ofrecer variantes controladas del mismo modelo base sin desplegar copias independientes.
- Evaluación en 4-bit: probar direcciones concretas en una GPU con ~18 GB de VRAM usando bitsandbytes y el script de chat multi-turno proporcionado.
- Estudio de efectos a largo plazo: usar los operadores `lag_64_128` y `lag_128_256` para cuantificar qué direcciones mantienen influencia hasta 256 tokens y descartar las que colapsan en bucles.
- Reproducción de experimentos: el mapa interactivo (379 direcciones) y las coordenadas `hf:...@n512#L32:...` permiten a otros grupos replicar exactamente el punto de steering y la dosis usados.
- Docencia y demostraciones: el explorador por capas, con vectores conceptuales fijados, sirve para ilustrar cómo se mueve la trayectoria de un modelo de razonamiento bajo perturbaciones internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye figuras (rendimiento de steering por familia de modos frente a la línea base J++ next-token y controles aleatorios; curvas de decaimiento del jacobiano multi-lag) sin valores numéricos en el texto extractado, salvo el 85% a 256 tokens y el 9% de decaimiento de los modos de puntuación.

## Requisitos de hardware
- VRAM estimada: ~18 GB en 4-bit con bitsandbytes según la model card; el despliegue en vLLM usa el ejemplo con `--quantization fp8`, sin cifra de VRAM indicada.
- GPU recomendadas: no disponibles de forma explícita; ~18 GB de VRAM en 4-bit permite tarjetas de 24 GB (RTX 4090, L4, A10G) sin margen para contexto muy largo; para FP8 o precisión mayor se requiere hardware con soporte FP8 (H100, L40S) o varias GPU.
- ¿Cabe en consumer GPU?: sí, en las de 24 GB con cuantización 4-bit; el espacio adicional para la KV cache y el contexto activo no está cuantificado.
- Opciones de despliegue: PyTorch + Transformers + bitsandbytes (ejemplo de chat por consola con forward hooks); vLLM con vllm-lens (servidor `vllm serve Qwen/Qwen3.6-27B --quantization fp8` y SteeringVector en cliente). No se menciona integración con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Aspecto | Self-Lens (este repo) | Qwen/Qwen3.6-27B | vllm-lens |
|---|---|---|---|
| Tipo | Artefactos de steering e interpretabilidad | Modelo base de generación | Infraestructura de steering en vLLM |
| Parámetros | 1238 vectores D=5120; operadores 5120x5120 | 27B (según ID, no confirmado) | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Rendimiento | figuras sin cifras; 85% a 256 tokens en un modo ultraslow | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | Hugging Face (0 descargas), explorador web, repo de GitHub | Hugging Face | GitHub (UKGovernmentBEIS/vllm-lens) |

No se conocen otros paquetes comparables de lenses jacobianas de largo retardo (lag 64-128) para el mismo modelo base a partir de la información disponible.

## Limitaciones y advertencias
- Es un paquete de investigación con 0 descargas y 0 likes, creado el 22-12-2026; no está validado en producción.
- Las figuras de rendimiento y decaimiento no incluyen valores completos en el texto disponible; hay que consultar las imágenes y el repo para cifras.
- La dosis calibrada (`alpha_think`) se describe como con umbral de descomposición al 0,67x; aplicar dosis mayores puede degradar la coherencia y provocar bucles.
- Las direcciones son específicas de Qwen/Qwen3.6-27B y de sus pesos concretos; no son portables a otras versiones ni a otros modelos.
- Los idiomas soportados y el comportamiento multilingüe de los vectores no están disponibles; los experimentos citados no aclaran cobertura lingüística.
- El ejemplo usa `enable_thinking=True` y etiquetas think del modelo base; la división de la salida en el código depende de esas etiquetas y puede fallar si cambia el formato.
- Licencia MIT del artefacto, pero el uso comercial depende también de las condiciones del modelo base Qwen/Qwen3.6-27B, no disponibles aquí.
- La inferencia en FP8 en vLLM o en 4-bit en PyTorch puede alterar las direcciones aplicadas respecto a la calibración original (no se especifica con qué precisión se calcularon las dosis).
- Los modos pueden introducir sesgos o estilos concretos (por ejemplo, el concepto "conscious-garbage-truck"): no deben incorporarse a sistemas de usuario final sin evaluación.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wassname/self-lens-qwen3.6-27b
- Mapa interactivo (379 direcciones calibradas): https://wassname.github.io/self-lens/
- Código y apéndice matemático: https://github.com/wassname/self-lens
- Colección Self-Lens: https://huggingface.co/collections/wassname/self-lens-6b2b0df8b432f49de2885f00
- vllm-lens: https://github.com/UKGovernmentBEIS/vllm-lens
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
