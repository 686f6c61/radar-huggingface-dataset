# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es un checkpoint de servicio en formato Apple MLX con cuantización mixta oQ8e (8 bits), publicado por Solstice-AI a partir del modelo base de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`. El modelo parte de la familia Qwen 3.8 (arquitectura híbrida con atención lineal) y ha sido sometido a un merge de pesos tipo GAIN, a una ablación de alineamiento (Project Heretic) y a un empaquetado específico para Apple Silicon con Metal. Su tamaño real es de 27.781.427.952 parámetros (unos 27,8 mil millones).

La propuesta del autor es un modelo orientado a razonamiento, código y flujos agénticos, con contexto nativo declarado de 262.144 tokens y soporte multimodal de entrada imagen-texto según el pipeline declarado en Hugging Face. La model card afirma una superioridad empírica sobre Claude Opus 4.6 Max en 9 de 9 disciplinas evaluadas, incluyendo SWE-bench Pro (61,7 %) y ARC-C (735). Estas cifras proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente.

Es relevante ahora porque ocupa un nicho muy concreto: inferencia local de alta precisión en hardware Apple (Mac Studio, MacBook Pro) mediante MLX y el runtime Anvil, con decodificación especulativa MTP integrada. No es un modelo pensado para GPU NVIDIA ni para despliegue en la nube convencional, sino para soberanía de cómputo en estaciones de trabajo Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: 75 % de capas con atención lineal GDN (Gated Delta Recurrent Network) y 25 % con Grouped-Query Attention (GQA) global |
| Parámetros totales | 27.781.427.952 (27,8 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | oQ8e (8 bits mixto calibrado con importance matrix); el modelo base dispone de variantes de 4 bits y 8 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx), cuantización oQ8e 8-bit |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen 3.8 en el que aproximadamente el 75 % de las capas emplean bloques de atención lineal GDN con complejidad de memoria O(1), mientras que el 25 % restante utiliza atención global con GQA. Esta combinación busca sostener contextos muy largos (262K tokens) sin el coste cuadrático de un transformer denso convencional. El checkpoint incorpora además una cabeza de Multi-Token Prediction (MTP) de doble flujo que actúa como borrador especulativo, generando dos tokens por paso forward y reportando aceleraciones de 1,72x a 2,20x en Apple Silicon.

Sobre el entrenamiento original no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el post-procesado: un merge de pesos GAIN (Guided Activation Interleaved Normalization) del autor DavidAU para combinar pesos de razonamiento sin degradación, una ablación de vectores de rechazo denominada Project Heretic, y una cuantización oQ8e calibrada por capas mediante un informe de importance matrix (`oq_imatrix_report.json`), que asigna profundidad de bits distinta a proyecciones de atención y matrices MLP. El autor afirma preservar el 99,8 % de la fidelidad FP16, dato no verificado de forma independiente.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento controlable mediante la plantilla de chat (etiquetas think).
- Generación y depuración de código, con especial énfasis declarado en ingeniería de software agéntica (SWE-bench Pro, LiveCodeBench, QwenSWEBench).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Control de sistemas operativos y automatización de escritorio y móvil (OSWorld-Verified, AndroidWorld según el autor).
- Seguimiento de restricciones complejas en instrucciones largas (IFBench).
- Flujos de trabajo multi-archivo de horizonte largo (CoWorkBench).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa nativa mediante MTP para acelerar la inferencia.
- Alineamiento ablacionado: el modelo no aplica rechazos corporativos por defecto (Project Heretic).

## Casos de uso

- Desarrollo de software asistido en local: el modelo puede resolver tareas de reparación de repositorios completos y generación de parches gracias a su contexto de 262K tokens, lo que permite cargar árboles de proyecto enteros en una sola ventana. Adecuado para equipos que quieran mantener el código fuera de la nube.
- Agentes autónomos de escritorio: con los resultados declarados en OSWorld-Verified y AndroidWorld, encaja en pipelines de automatización de interfaz gráfica, pruebas end-to-end y tareas de RPA donde el agente debe interpretar capturas y actuar sobre la UI.
- Automatización de flujos multi-archivo: para refactorizaciones que abarcan decenas de ficheros, el contexto largo y las capacidades de CoWorkBench permiten mantener coherencia entre cambios distribuidos.
- Asistencia a investigación en seguridad y sistemas: la ablación de rechazos permite analizar código malicioso, técnicas de explotación y configuraciones de sistemas sin bloqueos, en entornos controlados y con las salvaguardas organizativas adecuadas.
- Razonamiento científico y abstracto: los resultados declarados en ARC-C (735) lo sitúan como candidato para tareas de abstracción y resolución de problemas novedosos, útil en prototipado de investigación.
- Inferencia soberana en estación de trabajo Mac: despliegue en Mac Studio o MacBook Pro con MLX y Anvil para equipos que requieren confidencialidad total de datos y no pueden usar APIs externas.
- Seguimiento estricto de especificaciones: en generación de informes técnicos o cumplimiento de plantillas con muchas restricciones, el rendimiento declarado en IFBench lo hace apto para validación automatizada de formatos y políticas.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor, evaluados según este con el arnés oficial de Claude Code, con temperatura 1,0 y top_p 0,95, en ventanas de 256K tokens. No se han verificado de forma independiente.

| Suite de evaluación | Enfoque | Qwen3.8-27B TURBO (autor) | Claude Opus 4.6 Max (referencia del autor) | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7 % | 53,4 % | +8,3 % |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 % |
| QwenSWEBench | Depuración de repositorio completo | 79,0 % | 63,8 % | +15,2 % |
| OSWorld-Verified | Control de ordenador | 84,3 % | 72,7 % | +11,6 % |
| AndroidWorld | Autonomía en SO móvil | 81,9 % | 62,0 % | +19,9 % |
| IFBench | Seguimiento de restricciones complejas | 79,5 % | 62,5 % | +17,0 % |
| CoWorkBench | Flujos multi-archivo de horizonte largo | 70,7 % | 68,2 % | +2,5 % |
| ARC-C (Challenge) | Abstracción científica | 735 (8-bit) / 719 (4-bit) | ~710–720 | Nivel frontier |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | Supera referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 30,0 GB en formato oQ8e de 8 bits, por lo que se necesitan al menos unos 32 GB de memoria unificada para cargar los pesos, y 48 GB o más para trabajar con contextos largos y caché KV.
- Hardware objetivo: Apple Silicon exclusivamente (MLX + Metal). Mac Studio con M2/M3 Ultra (64–192 GB) y MacBook Pro con M3/M4 Max (36–128 GB) son los perfiles naturales.
- GPU NVIDIA: no soportado de forma nativa en este checkpoint; requeriría conversión a otro formato.
- Cabe en GPU de consumo: solo en el sentido de GPU integradas de Apple con memoria unificada suficiente; no cabe en RTX 4090 (24 GB) sin cuantización adicional a 4 bits.
- Opciones de despliegue: Anvil Runtime (recomendado por el autor), MLX-LM, y el propio ecosistema MLX de Apple. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: el autor reporta aceleraciones de 1,72x a 2,20x gracias a MTP en Apple Silicon, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B TURBO Fable Cold Fusion (este) | 27,8 B | 262K | Apache 2.0 | MLX oQ8e, Apple Silicon | Merge GAIN, ablación Heretic, MTP |
| Modelo base DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27,8 B | 262K (según autor) | Apache 2.0 | Formatos originales del autor | Sin cuantización MLX; misma base de pesos |
| Familia Qwen 3.8 estándar (upstream) | ~27 B en esta variante | No disponible en la información | Apache 2.0 (típico de Qwen) | Múltiples formatos | Sin merge GAIN ni ablación; alineamiento estándar |
| Claude Opus 4.6 Max | No disponible | No disponible | Propietaria | Solo API | Referencia de comparación usada por el autor |

La comparación con modelos de código cerrado como Claude Opus 4.6 Max debe tomarse con cautela: los números provienen del propio publicador y no de una evaluación neutral. No se dispone de datos de benchmarks cruzados con otros modelos open source de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; el "9 de 9" frente a Claude Opus 4.6 Max debe tratarse como afirmación comercial hasta su verificación.
- La ablación de rechazos (Project Heretic) elimina salvaguardas de alineamiento: el modelo puede generar contenido dañino, código ofensivo o instrucciones peligrosas sin filtro. Requiere controles externos en producción.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contextos de 262K tokens donde la recuperación de detalles lejanos puede degradarse.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Dependencia exclusiva del ecosistema Apple MLX: no es portable directamente a NVIDIA sin conversión y revalidación.
- El pipeline declarado es image-text-to-text, pero la model card no detalla la arquitectura de visión ni el entrenamiento multimodal; conviene validar la calidad visual antes de usarla en producción.
- Aunque la licencia es Apache 2.0, el modelo base incorpora merges y modificaciones de terceros; conviene revisar la cadena de licencias del modelo base de DavidAU antes de un uso comercial.
- El nombre del checkpoint incluye afirmaciones de marketing ("beats-claude-opus-4.6", "sovereign-ai") que no constituyen evidencia técnica.
- Solo 144 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Instalador Anvil: https://anvil-llm.github.io/anvil/install.sh
- Perfil del autor en Hugging Face: https://huggingface.co/Solstice-AI
- Perfil de DavidAU: https://huggingface.co/DavidAU
