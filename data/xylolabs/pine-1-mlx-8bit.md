# Xylolabs/Pine-1-MLX-8bit

## Resumen
Pine-1-MLX-8bit es la build cuantizada a 8 bits en formato MLX del modelo Pine-1, desarrollado por Xylolabs. Pine-1 es un modelo MoE de 35B parametros totales con 3B activos (35B-A3B), derivado de Qwen4-35B-A3B mediante entrenamiento adicional orientado a razonamiento, codigo y coreano. Esta variante concreta empaqueta los pesos en 8 bits para su ejecucion en Apple Silicon mediante mlx-lm, con un tamano de repositorio de 61,15 GB.

La relevancia de esta publicacion radica en que permite ejecutar localmente en Mac equipadas con memoria unificada (recomendado 96 GB o mas) un MoE de 35B con ventana de contexto de 1M tokens, soporte de vision, cabecera MTP nativa y modo de pensamiento configurable. La cuantizacion a 8 bits mantiene una fidelidad alta respecto al BF16 original: KL medio de 0,00677 y acuerdo top-1 del 95,99% en las pruebas publicadas por el autor.

Al tratarse de una cuantizacion, no introduce capacidades nuevas respecto a Pine-1: hereda su comportamiento y sus limitaciones. Su interes practico es reducir el coste de memoria y habilitar despliegue local en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4 |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE 35B-A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits (MLX); el repo tambien incluye pesos de vision en BF16 y cabecera MTP en 8 bits |
| Idiomas soportados | No disponible de forma explicita; la model card menciona entrenamiento para coreano y resultados en benchmarks coreanos y en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (mlx-lm) |
| Tamano del repositorio | 61,15 GB |
| Modelo base | Xylolabs/Pine-1 |
| Relacion con el base | quantized |
| Modalidad | texto y vision (los pesos de vision solo son utilizables si el runtime los carga; mlx-lm actual solo ejecuta texto) |

## Arquitectura y entrenamiento
Pine-1 es un transformer con arquitectura Mixture of Experts de tipo sparse: 35B parametros totales y 3B activos por token. Se entrena a partir de Qwen4-35B-A3B (modelo de Qwen), por lo que hereda la base arquitectonica de Qwen4, adaptada con entrenamiento posterior orientado a razonamiento, codigo y coreano. Incluye una cabecera MTP (multi-token prediction) nativa, utilizable en flujos de decodificacion especulativa, aunque en esta build MLX la cabecera se incluye aparte en 8 bits y `mlx-lm` actual no la aprovecha en la generacion de texto.

El rinon de la cuantizacion: el autor publica medidas de fidelidad frente a BF16 del propio Pine-1, con KL sobre WikiText-2 de 0,00795, KL en chat de 0,00381 y KL en held-out de 0,00854, frente a valores superiores en las builds de 6, 4 y 3 bits (KL medio 0,00853, 0,01880 y 0,04729 respectivamente). El detalle de datos de entrenamiento (tokens, composicion del dataset y si hubo RLHF o DPO) no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional y razonamiento en modo thinking, con niveles `low`, `high` y `xhigh` configurables.
- Modo sin razonamiento explicito mediante `enable_thinking: false`.
- Razonamiento matematico y competitivo (resultados publicados en AIME 2026 y MATH-500 en BF16).
- Generacion de codigo y evaluacion automatizada (HumanEval+, LiveCodeBench v6).
- Seguimiento de instrucciones (IFEval, IFBench).
- Tool calling y function calling (BFCL v4).
- Uso en agentes y automatizacion multi-paso (AutomationBench 1.0 y 1.5).
- Capacidad multimodal de vision: el repositorio incluye pesos de vision en BF16 (`model-vision.safetensors`), pero `mlx-lm` actual solo ejecuta texto y no los utiliza; el model card lo advierte.
- Capacidades en coreano destacadas (CLIcK, KMMLU-Pro, KoBALT-700, HAE-RAE 1.1, prueba CSAT coreana).
- Contexto de 1M tokens, adecuado para tareas de documentos extensos y conversaciones de largo recorrido.
- Cabecera MTP nativa incluida en el repositorio (`model-mtp.safetensors`, 8 bits) para decodificacion especulativa en runtimes que la soporten.

## Casos de uso
- Atencion al cliente y asistentes conversacionales en coreano: el modelo ofrece resultados competitivos en baterias coreanas (KoBALT-700 60,1; KMMLU-Pro 71,4; HAE-RAE 1.1 69,0), lo que lo hace adecuado para soporte en ese idioma con conversaciones multi-turno.
- Agentes que llaman herramientas: BFCL v4 de 80,6 y buen rendimiento en AutomationBench (41,7 en la version 1.0) lo hacen apto para agentes que coordinan APIs y flujos internos con multiples pasos.
- Generacion de codigo asistida: HumanEval+ 91,8 y LiveCodeBench v6 58,9 en BF16 permiten integrarlo como asistente de codificacion en entornos con memoria unificada amplia.
- Analisis de documentos largos y libros tecnicos: la ventana de 1M tokens permite ingestas extensas sin trocear, especialmente en tareas de resumen y extraccion estructurada.
- Asistencia a razonamiento matematico y tutorial: MATH-500 84,3 con modo thinking configurable permite elegir entre respuestas rapidas y cadenas de razonamiento largas segun la búsqueda de latencia.
- Procesamiento de imagenes y documentos escaneados (si se usa un runtime con soporte de vision): los pesos de vision estan en el repo en BF16 y MMMU-Pro 69,7 en BF16 indica capacidad multimodal razonable; requerira un runtime distinto de `mlx-lm`.
- Despliegue en Mac Studio o MacBook Pro de alta gama para pruebas locales: el modo 8 bits equilibra 61,15 GB de disco frente a KL medio 0,00677 respecto a BF16, util en desarrollos que necesitan privacidad de datos sin salir del portatil.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a Pine-1 BF16 (reportada por el autor, nativo en `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | KL medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99% | 0,00381 | 0,00854 | 0,00677 |
| MLX-6bit | 47,98 GB | 0,00962 | 95,75% | 0,00479 | 0,01117 | 0,00853 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71% | 0,00949 | 0,02629 | 0,01880 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31% | 0,02356 | 0,06698 | 0,04729 |

Benchmarks de Pine-1 en BF16 (no de los ficheros MLX), con prompts identicos y decoding greedy:

| Benchmark | Pine-1 | Qwen4 | Solar 4.5 | Mi:dm 3.0 | Raon-1 | EXAONE-4.5 | Kanana-2 Think |
|-|-:|-:|-:|-:|-:|-:|-:|
| AIME 2026 | 85,6 | 93,3 | 90,0 | 93,3 | 96,7 | 73,3 | 60,0 |
| GPQA Diamond | 84,6 | 85,1 | 86,9 | 80,3 | 79,8 | 78,3 | 61,1 |
| MATH-500 | 84,3 | 81,0 | 79,0 | 88,2 | 91,2 | 86,8 | 86,4 |
| HLE (texto) | 16,8 | 17,8 | 31,2 | 14,0 | 13,2 | 11,4 | 11,0 |
| MMLU-Pro | 82,6 | 84,6 | 82,7 | 80,4 | 80,1 | 79,2 | 74,8 |
| SuperGPQA | 61,8 | 66,5 | 59,8 | 59,8 | 58,2 | 53,4 | 49,7 |
| LiveCodeBench v6 | 58,9 | 56,6 | 71,4 | 55,4 | 57,7 | 59,4 | 41,7 |
| HumanEval+ | 91,8 | 91,8 | 94,5 | 95,1 | 91,5 | 89,6 | 90,2 |
| IFEval | 88,4 | 89,6 | 96,3 | 86,7 | 93,8 | 74,8 | 83,7 |
| IFBench | 47,7 | 45,9 | 86,9 | 81,1 | 77,3 | 48,0 | 48,0 |
| BFCL v4 | 80,6 | 77,8 | 75,4 | 65,1 | 82,1 | 78,6 | 80,6 |
| AutomationBench 1.0 | 41,7 | 46,7 | 13,3 | 1,7 | 10,0 | - | - |
| AutomationBench 1.5 | 53,3 | 82,2 | - | - | - | - | - |
| MMMU-Pro | 69,7 | 72,3 | - | - | - | - | - |
| CLIcK | 82,2 | 82,7 | 90,8 | 84,9 | 83,1 | 81,0 | 74,2 |
| KMMLU-Pro | 71,4 | 72,2 | 75,6 | 72,5 | 72,5 | 68,0 | 61,4 |
| KoBALT-700 | 60,1 | 60,1 | 65,4 | 58,9 | 53,0 | 48,9 | 36,1 |
| HAE-RAE 1.1 | 69,0 | 66,6 | 68,2 | 71,5 | 65,2 | 62,3 | - |
| 2027 CSAT (de 352,5) | 315,5 | 304,4 | 327,7 | 303,7 | 304,1 | 263,5 | 217,8 |

## Requisitos de hardware
- Memoria unificada recomendada por el autor: 96 GB o mas en Apple Silicon (la build ocupa 61,15 GB en disco; a ello se suma el margen de inferencia y del resto del sistema).
- Compatible con Mac con Apple Silicon (M-series). No esta disenada para GPUs con memoria dedicada: el formato es MLX y la libreria es `mlx-lm`.
- No cabe en consumer GPU tipo RTX 4090 (24 GB) ni en configuraciones similares; el modelo en 8 bits supera ampliamente la VRAM disponible. Solo las cuantizaciones de 3 y 4 bits (29,56 GB y 36,15 GB) se acercan a configuraciones de escritorio muy amplias, y aun asi fuera de un 4090.
- Runtime recomendado: `mlx-lm` desde el PR 2140 del repositorio `ml-explore/mlx-lm` (instalacion via git pin a commit `7b35ab57159442082a64f0a8282ea61b4940cd17`), porque ninguna release hasta la fecha (la mas reciente referida en el card es 0.32.2) reconoce Qwen4.
- Parametros de sampling recomendados: thinking con `temp 0.6` y `top-p 0.95`; sin thinking con `temp 0.7` y `top-p 0.80`.
- Opciones de despliegue: `mlx-lm` (CLI o API Python). No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la build esta orientada a Apple Silicon via MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-MLX-8bit (este repo) | 35B-A3B MoE | 1M | KL medio 0,00677 vs BF16; BFCL v4 80,6 en BF16 | Apache-2.0 | Hugging Face, formato MLX |
| Pine-1-MLX-6bit / 4bit / 3bit | 35B-A3B MoE | 1M | KL medios 0,00853 / 0,01880 / 0,04729 | Apache-2.0 | Mismo autor, formatos MLX |
| Qwen4-35B-A3B (modelo fuente) | 35B-A3B MoE | No disponible | Supera a Pine-1 en AIME, SuperGPQA y AutomationBench segun los datos del autor | No disponible | Hugging Face |
| Solar 4.5 / Mi:dm 3.0 / Raon-1 / EXAONE-4.5 | No disponibles | No disponible | Liderazgo variado en benchmarks coreanos y generales | No disponible | No disponible en esta ficha |

Nota: los benchmarks de Pine-1 publicados son del BF16 original, no de los ficheros MLX; la comparativa de rendimiento en tareas debe leerse como referencia del modelo base.

## Limitaciones y advertencias
- La cuantizacion a 8 bits degrada ligeramente la fidelidad frente a BF16 (KL medio 0,00677, top-1 95,99%), aceptable pero no identica al original.
- `mlx-lm` actual solo ejecuta texto y no usa los pesos de vision ni la cabecera MTP; el soporte multimodal requiere un runtime alternativo no descrito en la card.
- Requiere instalar `mlx-lm` desde un PR de git (commit especifico), no desde una release estable: riesgo de roturas, cambios de API y reproducibilidad fragil.
- Tamano elevado (61,15 GB) y requisito de 96 GB de memoria unificada; no apto para la mayoria de portatiles Apple Silicon de gama baja.
- Rendimiento inferior a Solar 4.5, Mi:dm 3.0, Raon-1, Qwen4 o EXAONE-4.5 en varias pruebas; el autor señala que Solar lidera en 9 de 19 filas y Pine-1 en ninguna.
- En AutomationBench 1.5 queda en 53,3 frente a 82,2 de Qwen4: los flujos de agentes mas exigentes pueden requerir alternativas.
- Riesgo de mezcla de idiomas: el card muestra una imagen especifica sobre caracteres chinos en respuestas en coreano, lo que sugiere incidents documentados de language mixing.
- VHL/HLE bajo (16,8 en texto): no es fiable en preguntas de conocimiento muy avanzado o de nicho.
- Idioma: no se declara una lista cerrada de idiomas soportados; fuera de coreano e ingles la calidad no esta garantizada por los datos publicados.
- Riesgo de alucionacion estandar de los LLM; el modelo no incluye mecanismos de atribucion verificable.
- Licencia Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) permite uso comercial, pero debe revisarse el `NOTICE` del repositorio por si hay atribuciones adicionales.
- Para produccion: no se proporcionan datos de latencia, throughput ni consumo energetico; es necesario medirlos en el hardware objetivo antes de dimensionar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base Pine-1: https://huggingface.co/Xylolabs/Pine-1
- Modelo fuente Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX-6bit: https://huggingface.co/Xylolabs/Pine-1-MLX-6bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit
- Build MLX-3bit: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- PR de mlx-lm para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Commit de mlx-lm referenciado: https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17
- Web del autor: https://xylolabs.com/en/
