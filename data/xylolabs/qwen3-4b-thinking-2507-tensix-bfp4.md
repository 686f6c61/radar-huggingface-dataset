# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantización del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix. El modelo base es un transformer denso de 4.411.424.256 parámetros (4,4 mil millones) especializado en razonamiento con modo thinking extendido, publicado originalmente en julio de 2025 como una actualización del Qwen3-4B orientada a tareas de razonamiento lógico, matemáticas, ciencia y código.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de despliegue: Xylolabs aplica cuantización de punto flotante por bloques (block floating point, BFP) sobre las capas de atención y MLP, generando dos variantes, BFP4 (bfloat4_b) y BFP8 (bfloat8_b), mientras el resto de tensores permanece en bf16. El resultado son pesos empaquetados de 2,822 GB (BFP4) y 4,639 GB (BFP8), pensados para cargarse directamente en hardware Tenstorrent mediante las librerías tt-metal y ttnn.

Es relevante porque demuestra una vía de cuantización agresiva a 4 bits por bloque con una divergencia KL medida frente a BF16 de 0,04599 (BFP4) y 0,00087 (BFP8) sobre 16.256 posiciones de texto en inglés y coreano, lo que permite ejecutar un modelo de razonamiento de 4B en aceleradores Tensix con huella de memoria reducida. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo thinking extendido |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (según model card del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención y MLP; BFP8 (bfloat8_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; también cargables vía transformers con dtype bfloat16) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de la familia Qwen3, con 4,4 mil millones de parámetros y una ventana de contexto de 256K tokens. La variante Thinking-2507 se entrenó para aumentar la longitud y profundidad del razonamiento, con mejoras declaradas en razonamiento lógico, matemáticas, ciencia, código, seguimiento de instrucciones y uso de herramientas. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de las fases de RLHF o DPO del modelo base.

La innovación técnica de este artefacto es la cuantización BFP por bloques aplicada con la herramienta tensix-bfp-gptq v0.1.0 de Xylolabs. Las capas de atención y MLP se convierten a bfloat4_b o bfloat8_b, mientras el resto de tensores se mantiene en bf16. Los pesos se empaquetan en formato TILE_LAYOUT para ttnn y se distribuyen en carpetas separadas por formato (bfp4/ y bfp8/), con scripts pack_tensix.py y verify_grid.py para empaquetado y verificación de ida y vuelta contra torch. La calidad de la cuantización se mide mediante divergencia KL frente a BF16 sobre 16.256 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generación de texto con modo thinking extendido, orientado a razonamiento profundo en tareas complejas.
- Razonamiento lógico, matemáticas, ciencia y resolución de problemas de nivel académico.
- Generación y comprensión de código.
- Seguimiento de instrucciones y alineación con preferencias humanas (según el modelo base).
- Uso de herramientas y function calling (declarado en el modelo base).
- Comprensión de contexto largo de hasta 256K tokens.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas del modelo base no está disponible en la información proporcionada.
- Despliegue en NPUs Tenstorrent Tensix mediante ttnn, tt-metal y tt-forge, además de carga estándar con transformers.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de varios pasos con cadenas de pensamiento largas, aprovechando el modo thinking extendido para tareas de competición o verificación de demostraciones.
- Generación de código en pipelines de desarrollo: integrable mediante transformers o sobre Tensix para autocompletado, refactorización y explicación de código, con soporte declarado de tool calling para encadenar con linters o ejecutores de tests.
- Análisis de documentos largos: con 256K tokens de contexto puede procesar informes, contratos o bases de código extensas en una sola pasada, resumiendo y extrayendo conclusiones.
- Despliegue en hardware Tenstorrent: la variante BFP4 (2,822 GB) permite ejecutar el modelo en NPUs Tensix con memoria limitada, útil en entornos de borde o servidores con aceleradores Tenstorrent.
- Asistente técnico especializado: fine-tuning o prompting sobre el modelo cuantizado para atención a desarrolladores en dominios como ciencia o ingeniería, donde el razonamiento profundo aporta valor.
- Evaluación de cuantización en producción: el artefacto sirve como referencia para medir el impacto de BFP4/BFP8 frente a BF16 en tareas de razonamiento, con métricas KL publicadas.
- Prototipado de agentes multi-paso: el modo thinking y el soporte de herramientas permiten construir agentes que planifican y ejecutan subtareas, aunque con la latencia añadida del razonamiento extendido.

## Benchmarks y rendimiento

La información proporcionada solo incluye métricas de fidelidad de cuantización (divergencia KL frente a BF16), no resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfloat4_b en atención y MLP) | 2,822 | 0,04599 |
| BFP8 (bfloat8_b en atención y MLP) | 4,639 | 0,00087 |

La KL se calcula sobre 16.256 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: BFP4 ocupa 2,822 GB empaquetados; BFP8, 4,639 GB. La carga vía transformers con dtype bfloat16 requiere aproximadamente 8,8 GB solo para pesos, más memoria para activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para la variante BFP4 en bf16 (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4); para BFP8 se recomienda 16-24 GB (RTX 4090, A100 40 GB, L40S).
- Cabe en GPU de consumo: sí, la variante BFP4 en una RTX 4070 Ti o superior; BFP8 en RTX 4090.
- Despliegue: transformers (carga estándar), ttnn/tt-metal/tt-forge para NPUs Tenstorrent Tensix. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4,4B | 256K | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 156 descargas |
| Qwen3-4B-Thinking-2507 (base) | 4,4B | 256K | bf16 original | Apache 2.0 | Hugging Face |
| Qwen3-4B (generico) | 4,4B | 128K (según familia Qwen3) | múltiples | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04599 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 reduce la divergencia a 0,00087.
- El modo thinking extendido incrementa la longitud de las respuestas y la latencia, lo que puede ser contraproducente en tareas simples.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios especializados y con contexto largo.
- La evaluación de cuantización solo cubre inglés y coreano; el rendimiento en otros idiomas no está validado.
- El artefacto está optimizado para hardware Tenstorrent Tensix; fuera de esa plataforma se pierde la ventaja de los formatos BFP y se carga como bf16.
- Aunque la licencia es Apache 2.0, se debe revisar el archivo NOTICE para conocer los cambios respecto al modelo base.
- No se han publicado benchmarks de tareas estándar para esta variante cuantizada, por lo que la comparación con el modelo base en tareas reales no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Chat Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
