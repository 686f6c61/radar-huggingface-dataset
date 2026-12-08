# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores NPU Tenstorrent Tensix mediante el stack tt-metal y ttnn. El modelo original es un transformer denso de 4.000 millones de parámetros, preentrenado sobre 36 billones de tokens en 119 idiomas, y esta variante aplica cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de atención y MLP para reducir el peso en memoria y acelerar la inferencia en hardware Tensix.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos se distribuyen en dos carpetas (bfp4 y bfp8) con el resto de tensores en bf16, y se acompañan de scripts para empaquetar matrices en formato nativo de Tensix. Esto lo convierte en una pieza útil para quienes despliegan LLMs en aceleradores Tenstorrent, no para quienes buscan un modelo listo para chat o instrucciones.

Es importante subrayar que se trata del modelo *base* (no instruction-tuned): continúa texto y no sigue instrucciones de forma fiable. El tokenizador conserva la plantilla de chat del modelo base, pero el comportamiento conversacional no está garantizado. La licencia Apache 2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con cuantización block floating point para Tensix |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (extensión de entrenamiento del modelo base en la etapa 3; la model card no declara contexto de inferencia específico para esta variante) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la model card de esta variante; el modelo base cubre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice de pesos y metadatos JSON de cuantización por capa) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer denso de la familia Qwen3. Según la model card upstream, Qwen3 se preentrenó en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera centrada en modelado de lenguaje general y conocimiento, la segunda en razonamiento (STEM, código, lógica) y la tercera en comprensión de contexto largo, extendiendo las secuencias de entrenamiento hasta 32.000 tokens. La arquitectura incorpora qk layernorm en todas las capas y ajuste de hiperparámetros guiado por estudios de scaling law, con learning rate y batch size calibrados por separado para modelos densos y MoE.

La contribución de Xylolabs es la cuantización para Tensix: las capas de atención y MLP se almacenan en bfloat4_b o bfloat8_b, mientras el resto de tensores permanece en bf16. La carpeta bfp4 pesa 2,822 GB empaquetada y presenta una divergencia media de KL de 0,04765 frente a bf16; la carpeta bfp8 pesa 4,639 GB con una KL media de 0,00126. La métrica KL se calculó sobre 8.184 posiciones de texto en inglés y coreano (test de WikiText-2 y Wikipedia en coreano). El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices en formato TILE_LAYOUT y verificar el round-trip en dispositivo Tensix.

## Capacidades

- Generación de texto autoregresiva y continuación de texto (modelo base, no instruct).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Capacidades de código, STEM y matemáticas derivadas de la etapa 2 de preentrenamiento (sin garantía de formato instruct).
- Multilingüismo: el modelo base cubre 119 idiomas; esta variante no declara lista propia.
- Ejecución en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b).
- No dispone de tool calling ni function calling entrenados explícitamente (es un modelo base).
- No dispone de modo thinking ni capacidades de visión o audio.
- No soporta agentes multi-paso de forma nativa (requiere prompting o fine-tuning posterior).

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4 o bfp8 en una NPU Tensix para ejecutar inferencia de un LLM de 4B con menor huella de memoria que bf16 (2,8 GB frente a ~8 GB), útil en entornos con aceleradores Tenstorrent disponibles.
- Investigación en cuantización BFP: comparar la degradación KL de bfp4 (0,04765) y bfp8 (0,00126) frente a bf16 sobre el mismo modelo, como referencia para estudiar el impacto de la cuantización de bloque en calidad.
- Generación de texto en lote para tareas de continuación: dado que es un modelo base, encaja en pipelines de completado de texto, resumen extractivo o generación de datos sintéticos donde no se requiere seguir instrucciones.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia Apache 2.0, sirve como punto de partida para SFT o DPO orientados a una tarea concreta antes de cuantizar de nuevo para Tensix.
- Evaluación de toolchains tt-metal/ttnn: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el pipeline de empaquetado y la fidelidad numérica del hardware Tensix con un modelo real.
- Prototipado de asistentes multilingües: el modelo base cubre 119 idiomas, por lo que puede usarse para experimentos de generación en idiomas distintos del inglés antes de aplicar instrucción.
- Benchmarking de throughput en NPU: medir latencia y tokens por segundo de un transformer de 4B en Tensix con bfp4 frente a bfp8 para dimensionar despliegues.

## Benchmarks y rendimiento

La model card de esta variante solo publica métricas de fidelidad de cuantización (divergencia KL media frente a bf16), no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuación los datos disponibles:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a bf16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | Atención y MLP en bfloat4_b; resto bf16 | 2,822 | 0,04765 |
| Xylolabs BFP8 (`bfp8/`) | Atención y MLP en bfloat8_b; resto bf16 | 4,639 | 0,00126 |

La KL se calculó sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la carpeta bfp4 ocupa 2,822 GB empaquetada y la bfp8 4,639 GB; el repositorio completo son 16,1 GB. El modelo base en bf16 rondaría los 8 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (stack tt-metal, ttnn, tt-forge). No está pensado para GPU convencional, aunque los pesos safetensors pueden cargarse en GPU/CPU con transformers en bf16 (la model card muestra un ejemplo con `device_map="auto"` y `dtype="bfloat16"`).
- GPU consumer: al ser un modelo de 4B, en bf16 cabría en GPUs con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, etc.) usando transformers; no obstante, la cuantización BFP4/BFP8 es específica de Tensix y no se aprovecha en GPU.
- Opciones de despliegue: ttnn sobre Tensix (nativo); transformers para carga en bf16; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix | 4B denso | 32k (entrenamiento) | safetensors BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (166 descargas) |
| Qwen/Qwen3-4B-Base | 4B denso | 32k | safetensors bf16 | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-4B | 4B denso | 32k | safetensors bf16 | Apache 2.0 | Hugging Face (instruction-tuned) |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento frente a otras familias. Frente a Qwen3-4B-Base, esta variante añade cuantización BFP para Tensix y scripts de empaquetado, pero no altera la arquitectura ni añade instrucción. Frente a Qwen3-4B (instruct), carece de ajuste por instrucciones, por lo que no es intercambiable en tareas conversacionales.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes en formato chat.
- La cuantización BFP4 introduce una divergencia KL media de 0,04765 frente a bf16, lo que puede degradar la calidad en tareas sensibles; BFP8 (0,00126) es más conservador.
- La cuantización está diseñada para Tensix; en GPU o CPU se pierde la ventaja de formato y hay que cargar en bf16.
- Riesgo de alucinación inherente a un modelo de 4B preentrenado, sin RLHF ni DPO que lo mitiguen.
- Sesgos heredados del corpus de preentrenamiento de Qwen3 (36 billones de tokens, 119 idiomas); no se documentan evaluaciones de sesgo específicas para esta variante.
- La lista de idiomas soportados no está declarada en esta model card; solo se hereda del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- No se documentan benchmarks de tareas ni latencias, por lo que la evaluación de calidad en producción queda a cargo del usuario.
- El repositorio tiene pocas descargas (166) y ningún like, lo que sugiere adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- README upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
