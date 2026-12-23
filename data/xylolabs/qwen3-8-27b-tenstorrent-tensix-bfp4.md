# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una distribución cuantizada de los pesos de Qwen/Qwen3.8-27B, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es el mismo modelo base de 27.000 millones de parámetros, denso, multimodal (imagen, vídeo y texto), con los pesos de atención, DeltaNet y MLP convertidos a formatos de coma flotante en bloque `bfloat4_b` y `bfloat8_b`, mientras que el resto permanece en `bf16`.

Su relevancia es de despliegue, no de capacidad: permite ejecutar un modelo de 27B en hardware de Tenstorrent con un tamaño empaquetado de 19,414 GB en la variante BFP4 (frente a 32,770 GB en BFP8), con una degradación medida de KL media de 0,02894 en BFP4 y 0,00074 en BFP8 respecto al modelo original. El repositorio incluye dos carpetas de pesos (`bfp4-packed/` y `bfp8-packed/`), scripts de ejecución con `tensix-runner` y utilidades para desempaquetar a BF16.

El modelo base Qwen3.8-27B es un modelo causal de lenguaje con codificador visual, pensado para tareas de codificación, trabajo profesional, investigación y agentes de largo horizonte, con control flexible del modo de razonamiento y comprensión nativa de imágenes y vídeo de hasta una hora de duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador visual; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B (modelo base); tamaño del repo: 47,9 GB |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el servicio alojado de Qwen menciona 1M de contexto por defecto, pero no se confirma para los pesos locales) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atención, DeltaNet y MLP; `bf16` en el resto; LM head en `bfloat8_b` en la variante BFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

Otros datos del modelo base: dimensión oculta 5120, 64 capas, embedding de tokens de 248.320 (con padding).

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con codificador visual, que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Gated Attention clásica en un patrón repetido de 16 bloques: tres pares DeltaNet-FFN seguidos de un par Gated Attention-FFN. Esta mezcla reduce el coste de atención en secuencias largas manteniendo capacidad de recuperación exacta en las capas de atención completa. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

La contribución específica de este repositorio es la cuantización en coma flotante en bloque (block floating point) orientada al formato nativo de los núcleos Tensix: los tensores de atención, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b` con un exponente compartido por bloque, lo que reduce el tamaño de 32,770 GB (BFP8) a 19,414 GB (BFP4). El proceso se realiza con `tensix-bfp-gptq` y puede revertirse a BF16. La fidelidad se documenta con KL media frente al modelo original: 0,02894 para BFP4 y 0,00074 para BFP8. En la variante de 1 y 2 chips Blackhole, la decodificación greedy de 32 tokens coincide con transformers (32/32) con PCC por capa ≥ 0,999978.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento activado por defecto, desactivable por petición, con profundidad ajustable mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Comprensión nativa de imagen y vídeo (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Codificación y tareas de trabajo profesional e investigación, según las mejoras declaradas por Qwen para la generación 3.8.
- Ejecución agéntica de largo horizonte: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares del ecosistema Qwen.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible para los pesos locales; el servicio alojado de Qwen menciona herramientas integradas oficiales.
- Capacidades multilingües: no disponible.
- En el repositorio cuantizado, las ejecuciones con imagen y texto (`--image`) requieren `tensix-runner` v0.2.0 o superior.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole (TT-QuietBox 2): el paquete BFP4 permite servir el modelo de 27B en 1, 2 o 4 chips con 1.007,73 a 2.231,02 tokens/s de prefill (pp512) y 21,26 a 51,56 tokens/s de decodificación (tg128), lo que lo hace adecuado para entornos con hardware Tenstorrent y restricciones de memoria.
- Análisis de documentos y diagramas técnicos: el codificador visual nativo procesa diagramas STEM y documentos escaneados, útil para extracción de información estructurada en pipelines de I+D.
- Comprensión de vídeo de larga duración: el modelo base admite vídeos de hasta una hora, aplicable a resumen de reuniones, revisión de material audiovisual o análisis de grabaciones de vigilancia.
- Agentes autónomos de múltiples pasos: el control de `reasoning_effort` y `preserve_thinking` permite ajustar el coste de razonamiento por petición y mantener el hilo de razonamiento entre turnos en tareas de planificación largas.
- Asistencia a la codificación en local: un modelo denso de 27B con mejoras específicas en coding puede integrarse en entornos de desarrollo sin depender de API externa, siempre que se disponga de hardware Tensix o de los pesos desempaquetados a BF16.
- Evaluación de cuantización BFP: investigadores que comparan BFP4 frente a BFP8 pueden usar las dos carpetas del repositorio y la métrica KL publicada (0,02894 frente a 0,00074) para medir el impacto de la cuantización en sus propias tareas.
- Despliegue en infraestructura propia con Apache 2.0: la licencia permisiva permite uso comercial y modificación, con las modificaciones documentadas en `NOTICE`.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole p300c (límite de placa 180 W), batch 1, decodificación trazada simple (MTP desactivado), medido con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad de la cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención, DeltaNet y MLP `bfloat4_b`; LM head `bfloat8_b`; resto `bf16` | 19,414 | 0,02894 |
| `bfp8-packed/` | Atención, DeltaNet y MLP `bfloat8_b`; resto `bf16` | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c con TT-QuietBox 2 de 1, 2 y 4 chips).
- Tamaño de pesos empaquetados: 19,414 GB en BFP4 y 32,770 GB en BFP8; el repositorio completo ocupa 47,9 GB.
- VRAM estimada para inferencia en GPU convencional: no disponible; el paquete está orientado a Tensix y requiere desempaquetado a BF16 para otros backends.
- GPU recomendadas: no disponible para este paquete; el modelo base en BF16 (27B parámetros) requiere del orden de 54 GB solo en pesos, por lo que no cabe en GPU de consumo sin cuantización adicional.
- Cabe en GPU de consumo: no con los formatos empaquetados de este repositorio; requeriría conversión a GGUF u otro formato cuantizado.
- Opciones de despliegue: `tensix-runner` (con `tensix-kernels`) para Tensix; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed tras desempaquetar a BF16. Desempaquetado con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Latencia y throughput: ver tabla de benchmarks; en 1 chip Blackhole, 21,26 tokens/s de decodificación con 3,550 J/tok; en 4 chips, 51,56 tokens/s con 4,781 J/tok (BFP4) o 38,72 tokens/s con 6,564 J/tok (BFP8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tenstorrent-Tensix-BFP4 (este) | 27B denso | no disponible | Imagen, vídeo, texto | Apache 2.0 | Pesos empaquetados para Tensix; 58 descargas |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible (1M en servicio alojado) | Imagen, vídeo, texto | Apache 2.0 | Pesos oficiales en Transformers, vLLM, SGLang |
| Xylolabs BFP8 (misma familia) | 27B denso | no disponible | Imagen, vídeo, texto | Apache 2.0 | 32,770 GB, KL 0,00074, 38,72 tok/s en 4 chips |

No se dispone de datos de benchmarks de calidad para comparar frente a alternativas de otros fabricantes; la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base Qwen3.8 no documenta aquí sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo pensamiento desactivado.
- La cuantización BFP4 introduce una degradación medible (KL media 0,02894 frente a 0,00074 en BFP8); para tareas sensibles a precisión conviene evaluar BFP8 o el modelo en BF16.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; las modificaciones deben documentarse en `NOTICE`.
- El paquete está acoplado al stack de Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner`, `tensix-kernels`); no es directamente ejecutable en GPU NVIDIA o AMD sin desempaquetar a BF16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las ejecuciones con imagen requieren `tensix-runner` v0.2.0 o superior.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo alojado en Qwen Cloud (1M de contexto, herramientas integradas) es un servicio distinto y no equivale a estos pesos locales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
