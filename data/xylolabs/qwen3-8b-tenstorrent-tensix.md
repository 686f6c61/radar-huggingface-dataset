# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen
Xylolabs/Qwen3-8B-Tenstorrent-Tensix es una exportación cuantizada de Qwen/Qwen3-8B, empaquetada en *tiles* y formato de coma flotante por bloques (block-floating-point) para su ejecución sobre aceleradores Tensix de Tenstorrent (Blackhole, Wormhole). La publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc., y requiere su runtime `tensix-runner` (commit `e4361257` o posterior). El modelo base Qwen3-8B es un transformer causal denso de 8,2 mil millones de parámetros (6,95B sin embeddings), 36 capas, atención con GQA (32 cabezas Q / 8 KV) y contexto nativo de 32.768 tokens, ampliable a 131.072 con YaRN.

El valor de esta ficha está en que traslada un modelo de razonamiento y agentes de referencia a hardware NPU no-GPU, con dos niveles de precisión: `bfp4-packed` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) y `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en `bf16`). El autor reporta pérdidas de calidad medidas como KL medio frente al modelo base (0,0342 y 0,0010 respectivamente) y benchmarks de rendimiento y consumo energético en Blackhole p300c.

Es relevante ahora porque demuestra que la cuantización por bloques a 4 y 8 bits puede mantener la paridad greedy (32/32 en 1 chip, TP2 y TP4) en un modelo de 8B, abriendo la inferencia de LLM con decodificación de bajo consumo (80-240 W) fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), atención GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block-floating-point en tiles Tensix: `bfloat4_b` (MLP) + `bfloat8_b` (atención) en `bfp4-packed`; `bfloat8_b` en atención y MLP en `bfp8-packed`; resto en `bf16` |
| Idiomas soportados | El modelo base Qwen3-8B declara soporte de más de 100 idiomas y dialectos; la model card de esta exportación no especifica lista de idiomas (no disponible) |
| Licencia | Apache 2.0 (heredada del modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); el repo ocupa 14,5 GB en total |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-8B, un transformer causal denso de 36 capas con atención grouped-query (32 cabezas de query y 8 de key/value), entrenado en dos fases (pretraining y post-training) por el equipo Qwen. La model card del base no detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible; sí documenta soporte de modo *thinking* y *non-thinking* conmutables dentro del mismo modelo, y mejoras en razonamiento, seguimiento de instrucciones y capacidades de agente respecto a QwQ y Qwen2.5.

La innovación específica de esta exportación es la cuantización en coma flotante por bloques sobre tiles Tensix: cada bloque comparte un exponente y los elementos se almacenan en `bfloat4_b` o `bfloat8_b`, lo que reduce el espacio de pesos a 7,164 GB (`bfp4-packed`) o 9,881 GB (`bfp8-packed`) frente a ~16 GB en bf16. El autor reporta KL medio de 0,0342 (`bfp4`) y 0,0010 (`bfp8`) sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano), y paridad greedy 32/32 en 1 chip, TP2 y TP4. El runtime `tensix-runner` soporta trazado de kernels (`--kernels`) y tensor parallel (TP2/TP4) sobre Blackhole p300c.

## Capacidades
- Generación de texto en modo *thinking* (razonamiento complejo, matemáticas y código) y *non-thinking* (diálogo general eficiente), conmutables en el mismo modelo.
- Razonamiento matemático y generación de código, con mejoras declaradas sobre QwQ (thinking) y Qwen2.5-Instruct (non-thinking).
- Soporte de tool calling / function calling en ambos modos, orientado a tareas de agente.
- Razonamiento multi-paso y ejecución de agentes con integración de herramientas externas.
- Capacidades multilingües: el modelo base declara más de 100 idiomas y dialectos, con seguimiento de instrucciones y traducción.
- Alineación con preferencias humanas: escritura creativa, role-playing y diálogos multi-turno.
- Contexto largo: 32.768 tokens nativos, ampliable a 131.072 con YaRN.
- Ejecución en NPU Tensix (Blackhole/Wormhole) mediante `tensix-runner`, con tensor parallel (TP2/TP4) y decodificación trazada.

## Casos de uso
- **Asistente de razonamiento en entornos de bajo consumo**: desplegar `bfp4-packed` en un Blackhole p300c (80,8 W a batch 1, 1,109 J/token) para tareas de razonamiento y matemáticas en nodos con presupuesto energético restringido, donde una GPU no es viable.
- **Generación de código en pipelines locales**: usar el modo *thinking* para resolver problemas de programación y el modo *non-thinking* para autocompletado rápido, aprovechando el soporte de tool calling para integrar linters o ejecutores de tests.
- **Agentes multi-paso con herramientas**: el modelo base declara capacidades de agente y function calling; en esta exportación se puede ejecutar en NPU con TP2 (109,79 tok/s en `tg128 d0`) para orquestar llamadas a APIs y flujos de varios pasos.
- **Atención al cliente multi-turno**: con 32.768 tokens de contexto nativo (131.072 con YaRN) se pueden mantener conversaciones largas con historial extenso y documentos de referencia en el prompt.
- **Traducción y procesamiento multilingüe**: el base soporta más de 100 idiomas; útil para traducción y seguimiento de instrucciones multilingües en despliegues edge o on-premise.
- **Evaluación de cuantización en hardware no-GPU**: investigadores que comparan `bfp4-packed` frente a `bfp8-packed` pueden medir el compromiso calidad/rendimiento/energía con las métricas KL y los benchmarks publicados, y desempaquetar a `bf16` para validar en Transformers.
- **Prototipado con tensor parallel en TT-QuietBox 2**: con 4 chips (TP4) se alcanzan 7.859 tok/s en pp512 (`bfp4`), adecuado para servir cargas de prefill intensivas en un nodo de 4 NPUs.
- **Escritura creativa y role-playing**: el post-training del base está optimizado para alineación con preferencias humanas y diálogos naturales, aprovechable en aplicaciones conversacionales.

## Benchmarks y rendimiento
El autor publica benchmarks en Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Métricas de calidad de la cuantización (KL medio sobre 16.240 posiciones en inglés y coreano, WikiText-2 y Wikipedia coreana):

| Carpeta | Precisión | Tamaño (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`, resto `bf16` | 9,881 | 0,0010 |

No se publican en la información disponible resultados de benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K) en esta model card; el autor remite a BENCHMARKS.md y al blog de Qwen3.

## Requisitos de hardware
- **VRAM/espacio de pesos**: `bfp4-packed` ocupa 7,164 GB y `bfp8-packed` 9,881 GB; el repositorio completo descarga 14,5 GB.
- **Hardware objetivo**: NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2); la model card también menciona soporte general Tensix (Blackhole, Wormhole).
- **GPU consumer**: no aplica directamente; los pesos están empaquetados en tiles Tensix y requieren `tensix-runner` o desempaquetado a `bf16` (con `python -m tensix_bfp.packed unpack`) para ejecutarse en Transformers sobre GPU.
- **Configuraciones multi-chip**: TP2 y TP4 sobre Blackhole p300c; TP2 rinde 109,79 tok/s en `tg128 d0` (`bfp4`) y TP4 alcanza 7.859 tok/s en pp512 (`bfp4`).
- **Despliegue**: `tensix-runner` (commit `e4361257` o posterior) para ejecución nativa en NPU; Transformers tras desempaquetado a `bf16`; no se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- **Consumo y latencia**: 80,8-239,1 W según carpeta y número de chips; energía de 1,109 J/token (1 chip, `bfp4`) hasta 2,343 J/token (4 chips, `bfp8`).
- **Requisitos de runtime**: `ttnn 0.83.0`; el comando de arranque es `tensix-runner run Qwen3-8B-Tenstorrent-Tensix/bfp4-packed "What is the capital of France?"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix | 8,2B | 32.768 (131.072 YaRN) | `bfloat4_b`/`bfloat8_b` tiles Tensix | Apache 2.0 | NPU Tensix (Blackhole) | Hugging Face, 29 descargas |
| Qwen/Qwen3-8B (base) | 8,2B | 32.768 (131.072 YaRN) | bf16 safetensors | Apache 2.0 | GPU (CUDA) / CPU | Hugging Face, ampliamente descargado |
| Qwen3-8B GGUF (cuantizaciones comunitarias) | 8,2B | 32.768+ | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | CPU / GPU consumer | Hugging Face, múltiples repos |
| Qwen3-4B | ~4B | 32.768 (131.072 YaRN) | bf16 | Apache 2.0 | GPU / CPU | Hugging Face |

No se dispone de datos comparativos de rendimiento (tok/s o benchmarks de calidad) de los modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto, formato y licencia. El modelo base y sus cuantizaciones GGUF comparten la misma arquitectura y licencia, pero solo esta exportación está optimizada para NPU Tensix.

## Limitaciones y advertencias
- **Dependencia de hardware específico**: los pesos están empaquetados en tiles Tensix y solo se ejecutan con `tensix-runner`; para usarlos en GPU o CPU hay que desempaquetar a `bf16`, perdiendo el ahorro de memoria de la cuantización.
- **Pérdida de calidad por cuantización**: `bfp4-packed` tiene un KL medio de 0,0342 frente a 0,0010 de `bfp8-packed`; en tareas sensibles a precisión (matemáticas, código) conviene validar el impacto antes de producción.
- **Madurez del proyecto**: es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., con 29 descargas y 0 likes; el ecosistema de herramientas (`tensix-runner`, `tensix-bfp-gptq`) es joven y requiere una versión concreta del runtime.
- **Riesgo de alucinación**: inherente al modelo base Qwen3-8B; no hay evaluación específica de alucinación en la información disponible.
- **Idiomas**: la model card de esta exportación no lista idiomas soportados; las métricas KL se midieron solo en inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- **Contexto**: 32.768 tokens nativos; el uso de 131.072 requiere activar YaRN y puede degradar la calidad si no se configura correctamente.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe conservarse el `LICENSE` y revisarse el `NOTICE` con los cambios respecto al modelo base.
- **Trademarks**: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el proyecto no está respaldado por dicha empresa.
- **Benchmarks limitados**: las cifras de rendimiento son a batch 1 y decodificación simple; no se publican resultados con batching alto ni en cargas de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
