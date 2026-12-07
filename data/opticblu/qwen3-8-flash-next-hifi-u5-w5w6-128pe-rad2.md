# opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2

## Resumen

Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2 es una cuantización mixta calibrada del modelo multimodal Qwen/Qwen3.8-Flash-Next (arquitectura tipo `qwen4exp`, MoE con expertos enrutados), publicada por el usuario opticblu para el motor de inferencia Radiance. No es un modelo entrenado desde cero, sino un artefacto de pesos cuantizados en formato propietario RAD2 que preserva en BF16 el tronco no enrutado, la torre de visión, la tabla N-gram PLE y 128 expertos enrutados seleccionados por Hessiana, mientras comprime el resto de expertos enrutados con esquemas U5 trellis y W5NL/W6NL.

El interés técnico reside en su receta de cuantización: mezcla precisión por capas y por tipo de tensor, incluye una cabeza de decodificación especulativa MTP (`blk.48`) recalibrada y está optimizada para hardware AMD (ROCm, RDNA4, gfx1201). El contenedor ocupa 181,52 GiB, de los cuales 95,37 GiB corresponden a la tabla PLE respaldada en disco y 86,15 GiB a pesos no PLE, con una ventana de contexto nativa de 262.144 tokens.

Es relevante para quienes despliegan modelos MoE multimodales grandes en clústeres AMD y necesitan reducir huella de memoria sin degradar de forma apreciable la distribución de salida respecto a BF16: el autor reporta un 97,01 % de acuerdo top-1 y un cambio de perplejidad de +0,34 % en posiciones de asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (tipo `qwen4exp`) con atención/QSA, DeltaNet, HyperConnections, torre de visión y tabla N-gram PLE; incluye capa MTP de decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (`n_ctx_train: 262144`) |
| Tipos de cuantizacion | U5 trellis GPTQ, W5NL64A8H, W6NL64A8H, W4NL64A8H, U4 trellis, fp8_e4m3, u2 RTN, BF16 selectivo |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | RAD2 (51.489 tensores, 10 codificaciones, alineación de 4096 B) |
| Tamano del contenedor | 181,52 GiB (194.909.851.648 bytes) |
| Huella de pesos no PLE | 86,15 GiB (incluye 1,44 GiB de MTP `blk.48` y ~0,8 GiB de torre de visión) |
| Tabla PLE | 95,37 GiB en BF16 respaldada en disco (`blk.2.ple_ngram.weight`) |
| Modalidades | Texto e imagen (`image-text-to-text`, `language_model_only: 0`) |
| Motor de inferencia | Radiance (versiones basadas en v2.5.0 y v2.6.0 con parches locales) |
| SHA-256 | bd9a0f6f5ab7662e726924e1e816873931d078e56564d0a4b02c5785212aef7a |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con enrutamiento por expertos, atención con componentes QSA y DeltaNet, conexiones HyperConnections, expertos compartidos y una tabla de embeddings N-gram PLE. La cuantización mantiene en BF16 todo el tronco no enrutado, la atención, DeltaNet, los expertos compartidos, HyperConnections, `lm_head`, la torre de visión y la tabla PLE. Los expertos enrutados no protegidos se comprimen: gate y up en las capas L00–L47 con U5 trellis GPTQ de 5 bits (block 1x*, transformada FWHT128, damping 0,01); down en L00–L35 con W5NL64A8H (codebook no lineal de 5 bits, grupo 64, escala fp8_e4m3); y down en L36–L47 con W6NL64A8H de 6 bits. Se preservan en BF16 128 expertos enrutados distribuidos en 31 capas (entre 2 y 8 por capa), seleccionados mediante criterio Hessiano.

La calibración se realizó sobre Hessianas BF16 multidominio: 5,15 M de tokens para L00–L35 (excepto L04) y L47, compuestas por 4,64 M equilibradas entre chat, creatividad, agentes, código, razonamiento, contexto largo y multilingüe, más 513 K de StackExchange; y 7,06 M para L04 y L36–L46, añadiendo 1,91 M de tokens STEM, matemáticas, código y razonamiento. La capa MTP `blk.48` se calibró por separado con aproximadamente 961 K filas por rango extraídas de un corpus de 1,00 M de tokens en servicio especulativo BF16 real. El autor verificó disjunción a nivel de documento entre calibración y evaluación (0 de 109 documentos compartidos), aunque no auditó solapamiento a nivel de pasaje ni fuentes web comunes.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce respuestas textuales.
- Procesamiento de contexto largo: ventana nativa de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa integrada mediante la cabeza MTP `blk.48` con profundidad 3, que acelera la generación sin un modelo borrador externo.
- Razonamiento sobre código y matemáticas: el corpus de calibración incluye dominios STEM, matemáticas, código y razonamiento, lo que sugiere cobertura de estas tareas en el modelo base.
- Capacidades agénticas y multi-paso: el corpus de calibración incluye datos agenticos, aunque la model card no detalla soporte explícito de tool calling o function calling.
- Multilingüismo: el corpus de calibración incluye datos multilingües, pero no se especifica la lista de idiomas soportados.
- Visión: torre de visión preservada en BF16, lo que mantiene la calidad de la codificación visual respecto al modelo base.

## Casos de uso

- Despliegue de inferencia multimodal en clúster AMD: el artefacto está probado en 3× AMD Radeon AI PRO R9700 con tensor parallelism 3 y KV en i8, por lo que encaja en entornos ROCm/RDNA4 donde no se dispone de GPUs NVIDIA.
- Análisis de documentos largos con imágenes: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos junto con sus figuras en una sola pasada.
- Generación de código en pipelines internos: el modelo base cubre código y razonamiento, y la cuantización conserva un 97,01 % de acuerdo top-1, lo que reduce el riesgo de degradación en tareas de autocompletado y revisión.
- Asistentes conversacionales de contexto extenso: la decodificación especulativa MTP (135 tok/s en prosa, 189 tok/s en código en el host de referencia) mejora la latencia percibida en diálogos multi-turno.
- Investigación sobre cuantización: la receta mixta con protección Hessiana de expertos y las métricas de divergencia KL publicadas sirven como referencia para estudiar el impacto de la compresión en MoE.
- Evaluación comparativa de motores de inferencia: al estar ligado a Radiance, permite medir el rendimiento de este motor frente a vLLM o llama.cpp en hardware AMD con un modelo MoE multimodal de gran tamaño.
- Prototipado de aplicaciones image-text-to-text en entornos con memoria limitada: la separación entre pesos no PLE (86,15 GiB) y tabla PLE en disco permite ajustar el uso de VRAM y host según el presupuesto disponible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 vs BF16 (posiciones de asistente) | 97,01 % |
| Acuerdo top-1 vs BF16 (todas las posiciones) | 95,41 % |
| Divergencia KL forward agrupada, media (asistente) | 0,01529 |
| Divergencia KL forward agrupada, mediana (asistente) | 0,00143 |
| Divergencia KL forward agrupada, media (todas) | 0,03686 |
| Divergencia KL forward agrupada, mediana (todas) | 0,00221 |
| Cambio de perplejidad (asistente) | +0,34 % (40,98 vs 40,84) |
| Cambio de perplejidad (todas las posiciones) | +0,10 % (31,39 vs 31,35) |
| Throughput decodificación, prosa | 135,0 tok/s (mediana, single-stream, TP=3, KV i8, MTP 3) |
| Throughput decodificación, código | 189,0 tok/s (mismas condiciones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores comparan la cuantización con su referencia BF16, no con otros modelos.

## Requisitos de hardware

- VRAM estimada: 86,15 GiB solo para pesos no PLE; hay que añadir KV cache, activaciones y buffers temporales. La tabla PLE (95,37 GiB) puede residir en disco.
- GPU probadas: 3× AMD Radeon AI PRO R9700 con tensor parallelism 3, KV en i8 y MTP de profundidad 3.
- Hardware objetivo: ROCm sobre RDNA4 (gfx1201); no se documenta soporte para CUDA ni para GPUs NVIDIA.
- No cabe en GPUs de consumo convencionales: la huella de pesos no PLE supera los 80 GiB, por lo que requiere múltiples aceleradores o memoria unificada de gran capacidad.
- Despliegue: exclusivamente mediante el motor Radiance (versiones basadas en v2.5.0 y v2.6.0 con parches locales); no se ha probado con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 135 tok/s en prosa y 189 tok/s en código en decodificación single-stream en caliente sobre el host de referencia.
- Ajustes de memoria disponibles: `expert_tiered`, `host-pool-mib` y `vision-tower-placement: ram` para desplazar componentes a RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2 | no disponible | 262.144 | qwen-community-1.0 | RAD2 | Cuantización mixta para Radiance en AMD; 86,15 GiB no PLE |
| Qwen/Qwen3.8-Flash-Next (BF16) | no disponible | 262.144 | qwen-community-1.0 | safetensors (presumible) | Modelo base de referencia; mayor huella de memoria |
| Otras cuantizaciones del mismo base | no disponible | 262.144 | según autor | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas comparables de otros autores o familias en la documentación facilitada.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 (etiquetada como `other`) impone condiciones específicas de la comunidad Qwen; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El artefacto solo se ha probado con compilaciones de Radiance basadas en v2.5.0 y v2.6.0 con parches locales de despliegue; los binarios oficiales sin modificar y la ruta estándar de servicio de la cabeza borrador MTP `u2` no se probaron en vivo.
- El host de referencia usó una anulación específica de carga de trabajo (`RADIANCE_MTP_DISABLE_Q2`) para la cabeza borrador completa, lo que puede afectar a la reproducibilidad de las cifras de throughput.
- La verificación de disjunción entre calibración y evaluación es solo a nivel de documento; no se auditó solapamiento a nivel de pasaje, n-gramas ni fuentes web comunes, lo que podría inflar ligeramente las métricas de fidelidad.
- La cuantización introduce una degradación medible: 2,99 % de desacuerdo top-1 en posiciones de asistente y un aumento de perplejidad del 0,34 %; en tareas sensibles puede ser necesario validar contra BF16.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la model card.
- La huella de 86,15 GiB no PLE más KV cache y activaciones exige planificación cuidadosa de memoria; el despliegue en disco de la tabla PLE puede añadir latencia de E/S.
- El formato RAD2 es propietario del motor Radiance, lo que limita la portabilidad a otros stacks de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantización: https://huggingface.co/opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2/blob/main/qwen3.8-flash-next-hifi-u5-w5w6-128pe.recipe
- Licencia: https://huggingface.co/opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2/blob/main/LICENSE
