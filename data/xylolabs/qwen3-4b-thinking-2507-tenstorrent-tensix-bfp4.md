# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo original es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas, atención GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens, especializado exclusivamente en modo de razonamiento extendido.

La contribución de esta ficha no es el modelo base, sino el proceso de cuantización a formatos de bloque flotante propietarios de Tenstorrent: `bfloat4_b` y `bfloat8_b`, almacenados como tiles Tensix. Se distribuyen dos carpetas empaquetadas: `bfp4-packed/` (3,612 GB, KL medio de 0,04599 frente a BF16) y `bfp8-packed/` (5,428 GB, KL medio de 0,00087). El objetivo es habilitar la inferencia del modelo en hardware Tenstorrent (TT-QuietBox 2 con chips Blackhole p300c) mediante el runtime `tensix-runner`, con throughput medido de hasta 167,22 tok/s en decodificación sostenida con 2 chips en BFP4.

La relevancia de esta versión radica en que demuestra que un modelo de razonamiento de 4B puede ejecutarse en hardware no-GPU con consumo energético moderado (0,766 J/token en la configuración BFP4 de 2 chips), lo que abre la puerta a despliegues en entornos de borde o centros de datos con aceleradores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`); safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atención de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave-valor. Fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen, con mejoras específicas en razonamiento lógico, matemáticas, ciencia, código e instrucciones, además de capacidades de comprensión de contexto largo de 256K tokens. La versión 2507 incrementa la longitud de pensamiento respecto a Qwen3-4B Thinking original, y el modelo solo soporta modo thinking (no modo instruct). No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica de esta ficha es la cuantización a formatos de bloque flotante de Tenstorrent (`bfloat4_b` y `bfloat8_b`), que empaquetan los pesos en tiles Tensix para su ejecución directa en hardware Blackhole. El proceso de cuantización se realizó con la herramienta `tensix-bfp-gptq` (repositorio de Xylolabs), y las métricas de fidelidad se miden como divergencia KL frente a BF16 sobre 16.256 posiciones en inglés y coreano (plantilla plana y de chat). La carpeta BFP4 alcanza una KL media de 0,04599, mientras que BFP8 baja a 0,00087, lo que indica una pérdida de calidad muy reducida en BFP8 y moderada en BFP4. Las capas 0, 18 y 35 alcanzan un PCC ≥ 0,999941, y la generación greedy de 32 tokens coincide con Transformers en 32/32 para BFP4 (2 y 4 chips) y BFP8 (2 chips), y 31+1/32 para BFP8 (1 y 4 chips).

## Capacidades

- Generación de texto con razonamiento extendido (modo thinking obligatorio; el template de chat incluye la etiqueta think de apertura por defecto).
- Razonamiento lógico, matemáticas, ciencia y código, con mejoras significativas respecto a Qwen3-4B Thinking original según la model card.
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Uso de herramientas (tool calling) y seguimiento de instrucciones mejorados en la versión 2507.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; no se detalla la lista completa de idiomas soportados.
- No se menciona soporte de visión, audio ni otras modalidades en la información disponible.
- No se menciona soporte explícito de agentes multi-paso, aunque el razonamiento extendido y el tool calling lo hacen apto para flujos agénticos.

## Casos de uso

- Razonamiento matemático y científico en entornos de borde: el modelo puede resolver problemas de varios pasos con su modo thinking extendido y contexto de 262K tokens, ejecutándose en hardware Tenstorrent Blackhole con bajo consumo energético (0,766 J/token en BFP4 con 2 chips), lo que lo hace adecuado para despliegues en ubicaciones con restricciones de potencia.
- Generación de código en pipelines de CI/CD: con tool calling y razonamiento extendido, puede integrarse en flujos automatizados de revisión de código o generación de pruebas, ejecutándose en un TT-QuietBox 2 sin depender de GPUs NVIDIA.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens permite gestionar conversaciones multi-turno con historiales extensos y documentación de referencia, manteniendo coherencia en interacciones prolongadas.
- Análisis de documentos técnicos extensos: el modelo puede procesar manuales, informes o artículos de investigación de hasta 256K tokens y extraer conclusiones razonadas, aprovechando su modo thinking para tareas que requieren inferencia compleja.
- Evaluación y benchmarking de hardware Tenstorrent: esta versión cuantizada sirve como referencia para medir el rendimiento de chips Blackhole en cargas de razonamiento, con métricas publicadas de throughput (hasta 167,22 tok/s en decodificación sostenida) y eficiencia energética.
- Prototipado de agentes de razonamiento en entornos de investigación: investigadores que trabajen con aceleradores Tenstorrent pueden desplegar el modelo con `tensix-runner` para experimentar con cadenas de pensamiento largas y tool calling sin necesidad de infraestructura GPU.
- Inferencia de bajo consumo en centros de datos especializados: la configuración BFP8 con 1 chip alcanza 83,33 tok/s sostenidos con 71 W de consumo, adecuada para servicios de generación de texto con requisitos de eficiencia energética.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (comparados con Qwen3-30B-A3B Thinking y Qwen3-4B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |

Rendimiento de la versión cuantizada en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está diseñado para ejecutarse en aceleradores Tenstorrent Tensix, no en GPU. El tamaño empaquetado es de 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no disponibles para esta versión cuantizada; el runtime `tensix-runner` está orientado a hardware Tenstorrent.
- Hardware Tenstorrent compatible: Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips según la carpeta y el rendimiento deseado.
- Cabe en GPU de consumo: no aplica para esta versión; para el modelo base en BF16 se requerirían aproximadamente 8 GB de VRAM, pero esta ficha distribuye pesos en formato Tensix.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) para carga directa; `tensix-bfp-gptq` para desempaquetar los tiles a BF16 (`python -m tensix_bfp.packed unpack`).
- Latencia y throughput: según la tabla anterior, desde 83,33 tok/s (BFP8, 1 chip) hasta 167,22 tok/s (BFP4, 2 chips) en decodificación sostenida, con potencias entre 71 W y 218,2 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 (esta ficha) | 4,0B | 262.144 | Apache 2.0 | Hugging Face, formato Tensix | Cuantizado para Tenstorrent Blackhole |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Hugging Face, safetensors | Modelo original en BF16, requiere GPU o CPU |
| Qwen3-4B Thinking (versión anterior) | 4,0B | 32.768 (según versión original) | Apache 2.0 | Hugging Face | Sin las mejoras de razonamiento de 2507 |
| Qwen3-30B-A3B Thinking | 30,5B totales (3,3B activos, MoE) | 262.144 | Apache 2.0 | Hugging Face | Mayor rendimiento en benchmarks, pero requiere más recursos |

La comparativa se limita a modelos de la familia Qwen3, ya que no se dispone de información sobre alternativas cuantizadas para Tenstorrent de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta modo thinking; no existe modo instruct, y el template de chat incluye la etiqueta think de apertura por defecto, por lo que las salidas pueden contener solo la etiqueta de cierre.
- La cuantización BFP4 introduce una divergencia KL media de 0,04599 frente a BF16, lo que puede degradar ligeramente la calidad en tareas sensibles; BFP8 (KL 0,00087) es la opción recomendada cuando la fidelidad es crítica.
- La generación greedy en BFP8 con 1 y 4 chips coincide en 31+1/32 tokens con Transformers, lo que indica una pequeña discrepancia en decodificación determinista.
- El modelo está diseñado exclusivamente para hardware Tenstorrent Tensix; no es ejecutable directamente en GPU sin desempaquetar a BF16 y usar un runtime compatible con transformers.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni limitaciones de idioma más allá de la evaluación en inglés y coreano.
- El contexto de 262.144 tokens es nativo, pero el rendimiento en ventanas muy largas puede degradarse y no se han publicado métricas específicas de calidad en ese régimen para esta versión cuantizada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv: https://arxiv.org/abs/2505.09388
