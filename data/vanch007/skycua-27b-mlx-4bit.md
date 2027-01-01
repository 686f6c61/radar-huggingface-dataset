# vanch007/SkyCUA-27B-mlx-4bit

## Resumen

SkyCUA-27B-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Accio-Lab/SkyCUA-27B, un modelo de visión-lenguaje orientado a la actuación sobre interfaces gráficas (computer-use / GUI agent). Lo publica el usuario vanch007 en Hugging Face y está pensado para ejecutarse íntegramente sobre Apple Silicon sin PyTorch en inferencia, lo que permite desplegar un agente de computer-use en equipos Mac con memoria unificada.

El modelo base tiene 27.000 millones de parámetros y combina un backbone de lenguaje (con capas de atención lineal GDN) con una torre de visión en BF16, además de una superposición de política en FP32 que contiene cabezas, slots y adaptadores LoRA. La cuantización 4-bit con `group_size=64` afecta solo al backbone de lenguaje (unos 15 GB), mientras que la torre de visión y los parámetros sensibles de la política se mantienen en mayor precisión para preservar la exactitud de las coordenadas de clic.

Es relevante porque demuestra que un agente de computer-use de 27B puede ejecutarse en un Mac con 24-32 GB de RAM con una precisión de clic del 100 % en la rejilla de prueba y una latencia de unos 16 segundos por paso, lo que abre la puerta a automatización de escritorio local sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje con capas de atención lineal GDN y superposición de política (cabezas, slots, LoRA) |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX (`group_size=64`) para el backbone; BF16 para la torre de visión; FP32 para `linear_attn.A_log`, `linear_attn.norm.weight` y la política |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Accio-Lab/SkyCUA-27B) |
| Formato de pesos | safetensors (MLX), 3 shards en `backbone/` y 1 archivo en `policy/` |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de tipo visión-lenguaje: un backbone de lenguaje con capas de atención lineal GDN (atención lineal con decaimiento) más una torre de visión que procesa capturas de pantalla. Sobre el backbone se añade una superposición de política (`policy/model.safetensors`, 1,40 GB en FP32) que incluye cabezas de predicción, slots y adaptadores LoRA. La conversión mantiene en FP32 los parámetros `linear_attn.A_log` y `linear_attn.norm.weight` del backbone, presumiblemente por su sensibilidad numérica, y deja la torre de visión en BF16 sin cuantizar para no degradar la percepción visual.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones de entrenamiento más allá de los componentes mencionados. La conversión MLX sí documenta una innovación de inferencia: un modo opcional `--fast-lora-bf16` que cachea el cálculo del LoRA en BF16 manteniendo los pesos maestros en FP32, reduciendo la sobrecarga de prefill 4-bit en aproximadamente 1,38 s sin deriva de coordenadas (`dx=0.00`, `dy=0.00`) en las celdas probadas.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de capturas de pantalla (pipeline `image-text-to-text`).
- Actuación sobre interfaces gráficas (computer-use / GUI agent): predicción de clics y coordenadas sobre una rejilla de 16×16.
- Modo de razonamiento en cadena (CoT) con hasta 64 tokens, con un camino rápido (fast-path) sin CoT.
- Soporte de adaptadores LoRA conmutables en FP32 para la política.
- Ejecución nativa en Apple Silicon via MLX, sin dependencias de PyTorch en inferencia.
- Capacidades multilingües: no disponibles / no documentadas.
- Tool calling y function calling: no documentado.
- Despliegue multi-agente o multi-step reasoning: no documentado explícitamente más allá del bucle de actuación del agente.

## Casos de uso

- Automatización de escritorio en Mac: integrar el modelo en un bucle de captura de pantalla → predicción de acción → clic para automatizar tareas repetitivas en aplicaciones nativas, aprovechando que corre localmente en Apple Silicon sin GPU dedicada.
- Agentes de computer-use en entornos con requisitos de privacidad: al ejecutarse 100 % en local (MLX, sin PyTorch), las capturas de pantalla no salen del equipo, lo que es adecuado para procesar documentos o interfaces internas.
- Prototipado de agentes GUI en investigación: el modo LoRA BF16 cacheado reduces la latencia de prefill y facilita iterar sobre la política sin recompilar el backbone.
- Pruebas de regresión de interfaces: usar el agente para ejecutar flujos de clic sobre una rejilla de botones y validar que una UI responde en las coordenadas esperadas (la precisión documentada es 16/16 en la Click Grid).
- Evaluación de cuantización 4-bit en tareas sensibles a coordenadas: el repo sirve como banco de pruebas para medir la deriva de coordenadas al cuantizar un VLM de 27B a 4 bits frente al checkpoint BF16 original.
- Despliegue de asistentes de escritorio en Mac con 32 GB o más: usar el fast-path (sin CoT) para tareas de clic simples y el slow-path (CoT de 64 tokens) cuando la tarea requiere razonamiento antes de actuar.
- Enseñanza y demos: ejemplo práctico de cuantización MLX de un modelo multimodal con precisión mixta (4-bit/FP32/BF16) para explicar contratos de precisión en modelos grandes.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 Max 128 GB con la Click Grid 16×16 (1024×1024, LoRA FP32 conmutable sin fusionar, cero PyTorch):

| Métrica | Valor |
|---|---|
| Precisión Click Grid | 16/16 (100,0 %) |
| Latencia media fast-path | 16.203,32 ms (3,70 CPM) |
| Latencia slow-path CoT (64 tokens) | 24.754,79 ms (1,53× más lento que fast-path) |
| Memoria Metal pico | 18,91 GiB |
| Reducción de prefill con `--fast-lora-bf16` | ~1,38 s (sin deriva de coordenadas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 17,5 GB y la memoria Metal pico medida es de 18,91 GiB. Se recomienda 24 GB o más de RAM en Mac, y 32 GB o más para trabajar con holgura.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el benchmark se hizo en un M3 Max de 128 GB. No está pensado para GPU NVIDIA; para eso habría que usar el modelo base Original Accio-Lab/SkyCUA-27B.
- ¿Cabe en consumer GPU? No aplicable: el formato MLX es específico de Apple Silicon. En GPUs NVIDIA de consumo (RTX 4090, 24 GB) no se puede cargar este repo tal cual; habría que usar el modelo base en formato PyTorch con cuantización equivalente.
- Opciones de despliegue: MLX (librería `mlx` y `mlx_lm` / `mlx_vlm` según el pipeline image-text-to-text). No hay GGUF, Ollama ni vLLM documentados para este repo.
- Latencia y throughput: fast-path ~16,2 s por paso (3,70 clics por minuto); con CoT de 64 tokens, ~24,8 s. El flag `--fast-lora-bf16` ahorra ~1,38 s en prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/SkyCUA-27B-mlx-4bit | 27B (4-bit en backbone) | no disponible | 16/16 en Click Grid; ~16,2 s/paso (M3 Max) | Apache-2.0 | Hugging Face (MLX) |
| Accio-Lab/SkyCUA-27B (base) | 27B | no disponible | no disponible en la info | Apache-2.0 | Hugging Face |
| Alternativas de computer-use de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la única alternativa comparable identificable a partir de la información disponible es el modelo base del que deriva; no se han documentado otros modelos de la misma categoría y tamaño en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación en la generación de acciones: la cuantización 4-bit puede introducir deriva de coordenadas en tareas más complejas que la Click Grid de prueba; el autor solo verifica `dx=0.00, dy=0.00` en las celdas probadas con `--fast-lora-bf16`.
- Alcance limitado de la evaluación: el benchmark publicado cubre una única rejilla de 16×16 y un solo dispositivo (M3 Max 128 GB); no hay validación en otras resoluciones, tareas o hardware.
- Hardware: exclusivo de Apple Silicon (MLX). No es portable directamente a GPU NVIDIA ni a entornos Linux/x86.
- Idiomas: no se documenta ningún conjunto de idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero hereda las condiciones y posibles avisos del modelo base Accio-Lab/SkyCUA-27B; conviene revisar la licencia del base por si añade restricciones.
- Memoria: 24 GB de RAM es el mínimo recomendado; en configuraciones de 16 GB el modelo no cabe.
- Etiquetas think: la model card no menciona el uso de etiquetas think; el modo CoT se documenta como "slow-path CoT (64 tokens)" sin detallar el formato.
- Dependencias: la inferencia usa MLX sin PyTorch; algunos flujos de procesamiento de imágenes pueden requerir componentes específicos de `mlx_vlm` no detallados en la model card.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/vanch007/SkyCUA-27B-mlx-4bit
- Modelo base: https://huggingface.co/Accio-Lab/SkyCUA-27B
- Paper, blog, repositorios y demos: no disponibles en la información proporcionada.
