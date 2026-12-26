# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una exportación cuantizada en bloque de punto flotante (block floating point, BFP) de Qwen/Qwen3-8B, publicada por Xylolabs y empaquetada específicamente en teselas (tiles) para las NPU Tensix de Tenstorrent. No es un modelo nuevo: reutiliza los pesos de Qwen3-8B (8.200 millones de parámetros, 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor) y los reorganiza en formatos `bfloat4_b` y `bfloat8_b` compatibles con las matrices de las NPU Tensix mediante `tt-metal`, `ttnn` y `tt-forge`, ejecutables con el runtime `tensix-runner` v0.2.0 o superior.

El problema que resuelve es la falta de formatos cuantizados nativos y empaquetados para hardware Tenstorrent: los pesos se distribuyen en carpetas preempaquetadas (`bfp4-packed` y `bfp8-packed`) listas para cargar en las NPU, sin necesidad de recompilar ni de aplicar la cuantización en el momento de la inferencia. Según la model card, la variante `bfp4-packed` ocupa 7,164 GB con un KL medio de 0,0342 frente al modelo original, mientras que `bfp8-packed` ocupa 9,881 GB con un KL medio de 0,0010, medidos sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante ahora porque el modelo base Qwen3-8B ofrece un contexto nativo de 32.768 tokens (ampliable a 131.072 con YaRN), soporte de cambio fluido entre modo de razonamiento (thinking) y modo directo, capacidades de agente y cobertura de más de 100 idiomas. Esta exportación traslada esas capacidades a un entorno de inferencia de bajo consumo energético (80,8 W en una sola NPU Blackhole p300c para la variante BFP4 a 68,86 tokens/s en generación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (sobre el modelo base Qwen3-8B), pesos empaquetados en teselas Tensix |
| Parametros totales | 8.200 millones (Qwen3-8B: 6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (según modelo base) |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b` y atención en `bfloat8_b` (variante `bfp4-packed`); atención y MLP en `bfloat8_b` (variante `bfp8-packed`); resto en `bf16` |
| Idiomas soportados | Mas de 100 idiomas y dialectos según el modelo base; el modelo card no detalla la lista para esta exportación |
| Licencia | Apache 2.0 (cambios documentados en NOTICE) |
| Formato de pesos | safetensors empaquetados en teselas Tensix (`bfp4-packed/`, `bfp8-packed/`); descomprimibles a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-8B original: un transformador causal denso de 36 capas con atención de consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor) y 8.200 millones de parámetros totales (6.950 millones sin embeddings). No hay mezcla de expertos ni parámetros activos condicionales. Qwen3 se entrenó en dos fases, preentrenamiento y post-entrenamiento, y fue alineado para preferencias humanas; la model card del modelo base cita mejoras en razonamiento, seguimiento de instrucciones, agentes y multilingüismo, pero no publica el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

La aportación específica de Xylolabs es el empaquetado en block floating point (BFP) alineado a las teselas matriciales de las NPU Tensix. En la variante `bfp4-packed`, las capas MLP se almacenan en `bfloat4_b` y la atención en `bfloat8_b`, con el resto de los tensores en `bf16`; en `bfp8-packed`, tanto atención como MLP usan `bfloat8_b`. El empaquetado reduce el tamaño del repositorio a 14,5 GB en conjunto (7,164 GB para `bfp4-packed` y 9,881 GB para `bfp8-packed`, según la model card) y evita la cuantización en tiempo de ejecución. El proyecto es independiente de Tenstorrent Inc. y no está afiliado ni patrocinado por ella.

## Capacidades

- Generación de texto en modo directo y en modo de razonamiento (etiquetas think), con cambio entre ambos dentro del mismo modelo.
- Razonamiento matemático y de sentido común, con mejoras declaradas por Qwen frente a QwQ y a los modelos instruct de Qwen2.5.
- Generación de código y seguimiento de instrucciones técnicas.
- Integración con herramientas externas (tool calling / function calling) en ambos modos, orientada a tareas de agente.
- Conversaciones multi-turno con contexto de 32.768 tokens nativos y hasta 131.072 con YaRN.
- Soporte multilingüe declarado de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa, role-play y alineación con preferencias humanas.
- Inferencia en NPU Tenstorrent Tensix (probada en Blackhole p300c) con tensor paralelismo TP2 y TP4.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con 32.768 tokens de contexto nativo, suficiente para incorporar historial largo y documentación de producto sin truncar; el modo directo reduce el coste por interacción frente al modo de razonamiento.
- Asistente de código en local: generación y revisión de código con tool calling para integrarse en flujos de CI/CD, operando sobre NPU Tenstorrent a 80 W en lugar de GPU de consumo.
- Agentes con uso de herramientas: ejecución de cadenas multi-paso que requieren razonamiento intermedio y llamadas a APIs; el modelo alterna entre etiquetas think y respuesta directa según la complejidad del paso.
- Traducción y procesamiento multilingüe: más de 100 idiomas y dialectos, con contexto largo para documentos completos o memorias de traducción.
- Razonamiento matemático y resolución de problemas: activando el modo de razonamiento para problemas de varias etapas, con cambio a modo directo para consultas rápidas.
- Inferencia de bajo consumo en borde o en clúster local: despliegue en TT-QuietBox 2 (Blackhole p300c) con 68,86 tokens/s a batch 1 en una NPU y 1,109 J/token, adecuado para entornos con restricciones energéticas.
- Análisis de documentos extensos: explotación de la ventana ampliada a 131.072 tokens con YaRN para resúmenes, extracción de datos y preguntas sobre corpus largos.
- Evaluación de cuantización: comparación de `bfp4-packed` y `bfp8-packed` en términos de divergencia KL (0,0342 frente a 0,0010) y throughput para elegir el punto de equilibrio precisión/rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización y de rendimiento en una NPU Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazados, `ttnn 0.83.0`, con paridad greedy 32/32 en 1 chip, TP2 y `bfp8-packed` TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 | 0,0342 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 | 0,0342 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 | 0,0342 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 | 0,0010 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 | 0,0010 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 | 0,0010 |

El KL medio se calculó sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). Las tablas completas están en el archivo BENCHMARKS.md del repositorio. No hay datos de benchmark de calidad de tarea (MMLU, HumanEval, GSM8K) para esta exportación cuantizada, ni comparativa con la versión bf16 en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c), con soporte declarado para configuraciones de 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- Tamaño de pesos: 7,164 GB para `bfp4-packed` y 9,881 GB para `bfp8-packed`; el repositorio completo ocupa 14,5 GB. La VRAM exacta necesaria no está disponible en la model card.
- Software: `tensix-runner` v0.2.0 o superior (repositorio XylolabsInc/tensix-runner), `ttnn 0.83.0` en las mediciones, `tt-metal`, `tt-forge`.
- Despliegue: el flujo indicado es `hf download` de la carpeta deseada seguido de `tensix-runner run <carpeta> "<prompt>"`; también admite desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` para usarlo en Transformers (Qwen3 requiere `transformers` 4.51.0 o superior).
- GPU de consumo: no disponible. La model card no documenta ejecución en GPU y las métricas son todas sobre NPU Blackhole p300c.
- Latencia y throughput: en una sola NPU, 68,86 tokens/s en generación (d0) para `bfp4-packed` y 53,64 tokens/s para `bfp8-packed`; prefill de 512 tokens a 3.864 y 3.594 tokens/s respectivamente. Con TP2 en `bfp4-packed` se alcanzan 109,79 tokens/s en generación. A contexto 4096 la generación baja a 60,61 tokens/s (BFP4) y 48,27 tokens/s (BFP8) en 1 chip.
- Consumo energético: entre 80,8 W y 239,1 W según configuración y precisión; el mínimo energético medido es 1,109 J/token en `bfp4-packed` con 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tensix-BFP4 (`bfp4-packed`) | 8,2 B | 32.768 (131.072 con YaRN) | Teselas Tensix, MLP `bfloat4_b`, atención `bfloat8_b` | Apache 2.0 | 68,86 tok/s en 1 NPU Blackhole p300c; KL 0,0342 |
| Xylolabs/Qwen3-8B-Tensix-BFP8 (`bfp8-packed`, misma familia) | 8,2 B | 32.768 (131.072 con YaRN) | Teselas Tensix, atención y MLP `bfloat8_b` | Apache 2.0 | 53,64 tok/s en 1 NPU; KL 0,0010; 9,881 GB |
| Qwen/Qwen3-8B (original) | 8,2 B | 32.768 (131.072 con YaRN) | `bf16` para Transformers | Apache 2.0 | No se publican números de throughput en la información disponible; servidor GPU/CPU convencional |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8,2 B | 32.768 (131.072 con YaRN) | No disponibles en esta ficha | Apache 2.0 (por herencia) | No disponible |

## Limitaciones y advertencias

- El modelo está empaquetado específicamente para NPU Tenstorrent Tensix; no es ejecutable directamente con `llama.cpp`, vLLM u Ollama, y para usar en Transformers hay que desempaquetar a `bf16` con la herramienta del repositorio `tensix-bfp-gptq`.
- La cuantización introduce degradación medible: divergencia KL media de 0,0342 en `bfp4-packed` frente a 0,0010 en `bfp8-packed`. El menor tamaño de la variante BFP4 (7,164 GB frente a 9,881 GB) viene acompañado de más pérdida de fidelidad.
- Los benchmarks miden fidelidad (paridad greedy y KL), no calidad de tarea; no hay evaluaciones de MMLU, HumanEval o GSM8K para la versión cuantizada, por lo que el efecto sobre razonamiento, código y matemáticas no está cuantificado.
- La información de idiomas de la tarjeta del modelo no se detalla para la exportación; el soporte de más de 100 idiomas corresponde al modelo base.
- Conserva los sesgos y el riesgo de alucinación inherentes a Qwen3-8B; el empaquetado no añade mitigaciones.
- Licencia Apache 2.0 con cambios documentados en NOTICE; conviene revisar el NOTICE antes de redistribuir el modelo.
- Proyecto de la comunidad, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` (versión usada en las mediciones); versiones anteriores pueden no ser compatibles.
- El repositorio indica 1 descarga y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria todavía limitada.
- La información del repositorio no verifica el recuento de parámetros; el tamaño de pesos no debe inferirse solo del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de empaquetado/desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Artículo arXiv citado (2309.00071): https://arxiv.org/abs/2309.00071
- Artículo arXiv citado (2505.09388): https://arxiv.org/abs/2505.09388
- Leku de la model card del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
