# tablinum/Moon-Beam-1.5-8B-A1B-MLX

## Resumen
Moon-Beam 1.5 · 8B-A1B · MLX Beam Mix (Preview) es una conversión cuantizada para Apple Silicon (MLX) del modelo de mezcla de expertos Moon-Beam 1.5 (8B-A1B), desarrollado por el usuario `tablinum`. El modelo es una mezcla de expertos de 7,89B de parámetros totales con aproximadamente 1B de parámetros activos por token, construido a partir de Moon-Beam 1.0 (`merged-r2`). Emplea una arquitectura híbrida `bailing_hybrid` con 18 capas KDA y 6 capas MLA, 128 expertos enrutados con top-8 más 1 experto compartido.

Esta versión concreta es un paquete MLX de 4,93 GB (tamaño del repo: 4,9 GB) en el que los expertos enrutados están cuantizados a 4-bit afín g64 y la atención, expertos compartidos, embeddings y `lm_head` se mantienen a 8-bit afín g64. Está destinada a ejecutarse en hardware Apple Silicon mediante la librería MLX.

Su relevancia actual radica en que el autor publica un ecosistema de variantes (BF16 safetensors, GGUF con MTP, FP8, MLX 4/8b y MLX 8-bit) con licencia MIT y benchmarks medidos de una versión previa (`GRPO-R3`), orientados a razonamiento matemático, agentes y generación de código con modos de búsqueda como Adaptive Swarm y RalphLoop. La ficha se basa únicamente en la información disponible de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida `bailing_hybrid`: 18 capas KDA + 6 capas MLA, 128 expertos enrutados top-8 + 1 experto compartido |
| Parametros totales | 7,89B (recuento del autor) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Este repo: MLX Beam Mix 4-bit g64 (expertos enrutados) + 8-bit g64 (atención, expertos compartidos, embeddings, lm_head). Variantes del ecosistema: BF16, FP8 Block-128 (ue8m0), MLX 8-bit g64, GGUF (Q8_0 hasta 1-bit LB3-IQ1_S-Ultra-Healed) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`), librería `mlx` |

## Arquitectura y entrenamiento
Moon-Beam 1.5 (8B-A1B) es un transformer de mezcla de expertos con una arquitectura híbrida denominada `bailing_hybrid`, que combina 18 capas KDA (atención lineal) con 6 capas MLA (multi-head latent attention). El bloque MoE cuenta con 128 expertos enrutados con selección top-8 más 1 experto compartido, lo que da un total de 7,89B de parámetros con alrededor de 1B activos por token. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.

El modelo se construyó a partir de Moon-Beam 1.0 (`merged-r2`) y la versión publicada corresponde a un checkpoint etiquetado como `GRPO-R3` en estado de vista previa pública. La model card menciona RLVR (reinforcement learning con verificación) en relación con los benchmarks "RLVR RalphLoop" y GRPO (Group Relative Policy Optimization) por el sufijo `GRPO-R3`, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF/DPO convencionales. Como innovaciones destacables, la model card describe mecanismos de decodificación especulativa con una cabeza MTP en la capa 24 (en la variante GGUF, 0,55 GB), un sistema de precisión "Lite-Beam v3" con escalera de precisión y "PO2 smoothing", y modos de inferencia denominados Adaptive Swarm (múltiples generaciones con verificación en navegador y votación) y RalphLoop (razonamiento iterativo con 2K de contexto).

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático y de dominio científico: la model card reporta evaluaciones en MATH-500, AIME 24/26 y GPQA Diamond.
- Generación de código con verificación: el ejemplo de Orbit Editions muestra generación de código funcional en 22,6 s en una pasada única y 103,8 s con Adaptive Swarm, incluidas comprobaciones en navegador.
- Modos de razonamiento extendido: Adaptive Swarm (varias generaciones con comprobación y votación) y RalphLoop con contexto de 2K; la model card indica que el modelo usa un 31 % menos de tokens en una respuesta típica frente a una versión anterior.
- Decodificación especulativa mediante cabeza MTP (Layer-24) disponible en la variante GGUF.
- Capacidad multilingüe limitada al inglés según los metadatos (`language: en`).
- No hay información disponible sobre tool calling, function calling ni visión o audio.

## Casos de uso
- Asistentes de razonamiento matemático y científico en local: el modelo está evaluado en MATH-500, AIME 24/26 y GPQA Diamond, por lo que puede usarse para resolver problemas paso a paso en un Mac con Apple Silicon sin enviar datos a la nube.
- Generación de código frontend con verificación automática: el flujo Adaptive Swarm genera varias propuestas, las comprueba en un navegador y vota la secuencia correcta, lo que resulta útil para prototipos de interfaz donde hay que validar estados e interacciones.
- Agentes de razonamiento iterativo con contexto de 2K (RalphLoop): adecuado para tareas de varios pasos donde el modelo revisa y corrige su propia salida antes de responder.
- Inferencia local en portátiles Apple Silicon: el paquete MLX de 4,93 GB cabe en memoria unificada de equipos con 16 GB o más, permitiendo uso offline y privacidad de datos.
- Prototipado de pipelines de evaluación de modelos MoE: al publicarse variantes BF16, FP8, GGUF y MLX del mismo checkpoint, sirve para comparar precisión y rendimiento entre cuantizaciones en un mismo entorno de investigación.
- Despliegue de bajo coste en un Mac mini o Mac Studio como servidor de texto interno: la licencia MIT y el formato MLX facilitan la integración en aplicaciones propias con la librería `mlx`.

## Benchmarks y rendimiento
La model card menciona la existencia de benchmarks emparejados de la vista previa `GRPO-R3` (AdaptiveSwarm y RalphLoop a 2K sobre MATH-500, AIME 24/26 y GPQA Diamond, además de RLVR RalphLoop y W2-Hard retenidos), pero no incluye en la información proporcionada las cifras numéricas de esos resultados. Tampoco se detallan comparaciones numéricas frente a otros modelos.

No se han publicado resultados de benchmarks con valores numéricos en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo MLX ocupa 4,9 GB en disco (model card: 4,93 GB). Se recomienda al menos 8 GB de memoria unificada libre, y 16 GB para cargar el modelo con contexto amplio; la variante MLX 8-bit ocupa 8,88 GB y la BF16, 15,81 GB.
- GPU recomendadas: hardware Apple Silicon compatible con MLX (series M1, M2, M3 y M4). Para la variante GGUF la model card menciona un RTX 4050 Laptop como entorno de prueba del flujo Adaptive Swarm con Q4_K_M.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; en GPUs NVIDIA de consumo mediante las variantes GGUF (desde 2,57 GB en cuantizaciones bajas).
- Opciones de despliegue: librería MLX (este repo); llama.cpp para las variantes GGUF (la model card cita la build b13368 con caché KV Q4_0); no hay información disponible sobre vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible de forma sistemática; como referencia del flujo de ejemplo, generación de código funcional en 22,6 s en una pasada única y 103,8 s con Adaptive Swarm en Q4_K_M sobre RTX 4050 Laptop con temperatura 1,0 y caché KV Q4_0, excluyendo la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Rendimiento |
|---|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (MLX, este repo) | 7,89B totales / ~1B activos | No disponible | MIT | MLX (safetensors) | Benchmarks mencionados sin cifras numéricas en la información disponible |
| Moon-Beam 1.5 8B-A1B (BF16) | 7,89B totales / ~1B activos | No disponible | MIT | safetensors | Mismo checkpoint `GRPO-R3` |
| Moon-Beam 1.5 8B-A1B-GGUF | 7,89B totales / ~1B activos | No disponible | MIT | GGUF + MTP | Incluye decodificación especulativa Layer-24 |
| Moon-Beam 1.5 8B-A1B-FP8 | 7,89B totales / ~1B activos | No disponible | MIT | FP8 Block-128 | Layout compatible con `inclusionAI/Ling-3.0-tiny-fp8` según la model card |

No se dispone de datos suficientes en la información proporcionada para comparar el rendimiento frente a modelos de terceros de la misma categoría.

## Limitaciones y advertencias
- Estado de vista previa pública (`GRPO-R3`): el autor etiqueta el modelo como preview, por lo que el comportamiento puede cambiar en versiones futuras.
- Alucinación: no hay datos específicos en la información disponible sobre tasas de alucinación; conviene validar salidas en producción, especialmente en tareas verificables como código o matemáticas.
- Idioma: los metadatos indican únicamente inglés (`en`); no hay información sobre el rendimiento en castellano u otros idiomas.
- Contexto: la longitud máxima de contexto no está disponible; los benchmarks mencionan ejecuciones con ventana de 2K (RalphLoop @ 2K), lo que sugiere ventanas cortas en esos flujos.
- Licencia MIT: permisiva para uso comercial, siempre que se conserve el aviso de copyright y la licencia; no se detallan restricciones adicionales.
- Requiere código personalizado (`custom_code`): la arquitectura `bailing_hybrid` puede necesitar la implementación MLX específica del autor, lo que complica la portabilidad a otros motores.
- El modelo depende del ecosistema MLX para esta variante; en entornos fuera de Apple Silicon hay que recurrir a las variantes GGUF o FP8.
- La model card advierte de que el ejemplo de vidriera y tiempos corresponde a una única ejecución local con hardware y configuración concretos; no son garantías de rendimiento general.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Variante LLM completa BF16: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Variante GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Variante FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Variante MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Vídeo de demo Orbit Editions: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions.mp4
- CSV de votos de la demo: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions-votes.csv
- Referencia de layout FP8 citada: https://huggingface.co/inclusionAI/Ling-3.0-tiny-fp8
