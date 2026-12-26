# tablinum/Moon-Beam-2-8B-A1B-MLX

## Resumen

Moon-Beam 2 8B-A1B-MLX es una distribucion cuantizada en formato MLX del modelo Moon-Beam 2, desarrollado por tablinum, un modelo de mezcla de expertos (MoE) disenado para ejecutarse en Macs con Apple Silicon a traves del framework MLX. El modelo combina 8.000 millones de parametros totales con aproximadamente 1.000 millones de parametros activos por token, y una ventana de contexto de 3.145.728 tokens, una cifra muy por encima de los modelos tipicos de su rango de tamano.

Esta publicacion concreta se dirige a equipos que trabajan con MLX: empaqueta los pesos en un unico archivo safetensors de 4,9 GB en el que los expertos enrutados se almacenan en 4 bits y el resto de capas en 8 bits. El modelo base sin cuantizar esta disponible por separado, al igual que una version GGUF orientada a llama.cpp, que el propio autor recomienda para la mayoria de usuarios de Mac.

Su relevancia actual radica en la arquitectura híbrida `bailing_hybrid`, el contexto de 3M tokens y la integracion con terrabeam, un sistema de "ledger" de sesion que actua como memoria externa del harness. Segun los datos del autor, con ese ledger el modelo resuelve 77 de 100 tareas del benchmark Staircase, frente a 8 sin el, y eleva el resultado en WorkBench del 27,3% al 89,6%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre arquitectura hibrida (`bailing_hybrid`); transformador con expertos enrutados, detalle completo no disponible |
| Parametros totales | 8B (segun la model card); alcance del recuento en HF no verificado |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 3.145.728 tokens |
| Tipos de cuantizacion | 4 bits para expertos enrutados, 8 bits para el resto |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX; tamano del repo 4,9 GB; archivo unico de 4,92 GB |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea una arquitectura híbrida etiquetada como `bailing_hybrid`, combinando mecanismos de atencion con un bloque MoE en el que, del total de 8B parametros, solo aproximadamente 1B se activa por token. El modelo base es `tablinum/Moon-Beam-2-8B-A1B`, y la version MLX es una cuantizacion mixta (4 bits en expertos, 8 bits en el resto) generada a partir de el. El contexto nominativo es de 3.145.728 tokens.

El modelo cuenta con un modo de razonamiento activado por defecto, controlable mediante etiquetas think y desactivable con `enable_thinking: false` en los argumentos de la plantilla de chat. La documentacion menciona una fase final de entrenamiento en contexto largo: Checkpoint 1 corresponde a los pesos antes de ese entrenamiento y, sobre los pesos finales, el autor indica que repitio las pruebas GSM8K y AA-LCR con resultados coincidentes. Los detalles sobre dataset, numero de tokens y tecnicas de alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento activado por defecto (etiquetas think), desactivable por peticion.
- Razonamiento matematico avanzado, con resultados en GSM8K, MATH-500, AIME 2024/2025/2026, HMMT, IMO-AnswerBench y Humanity's Last Exam.
- Procesamiento de conversaciones de hasta 3.145.728 tokens, con recuperacion de informacion dependiente de un ledger externo proporcionado por terrabeam.
- Integracion como servidor compatible con la API de OpenAI via `mlx_lm.server` en `/v1`.
- Ejecucion en Apple Silicon mediante MLX con decodificacion local.
- Soporte de preguntas factuales apoyado por una biblioteca de referencia de 6,6 GB opcional del ecosistema terrabeam.
- Sin capacidad de vision, audio ni tool calling documentada en la informacion disponible.

## Casos de uso

- Asistencia sobre conversaciones muy largas: con 3.145.728 tokens de ventana y el ledger de terrabeam, el modelo puede seguir el hilo de transcripciones, registros de soporte o historiales de negocio de cientos de miles de tokens sin reentrenar.
- Resolucion de problemas matematicos en local: sus resultados en GSM8K (95,53% segun la grafica del autor) y MATH-500 (86,00%) permiten usar el modelo como verificador o generador de soluciones en entornos sin conexion.
- Analisis de corpus documentales extensos: el benchmark Staircase plantea tareas sobre conversaciones de negocio en crecimiento; con el ledger, el modelo localiza pasajes relevantes y responde, resolviendo 77 de 100 tareas.
- Automatizacion de tareas de oficina: en WorkBench (432 tareas en conversaciones de 8K a 256K tokens), el ledger eleva el resultado del 27,3% al 89,6%, lo que hace viable el uso sobre flujos administrativos reales.
- Desarrollo de herramientas para Mac: el servidor OpenAI-compatible en `http://127.0.0.1:8000/v1` permite conectar editores, IDEs y scripts con la API estandar sin GPU dedicada.
- Entornos de investigacion sobre memoria externa en LLM: la pareja modelo-ledger sirve de banco de pruebas para estudiar fallos de recuperacion (8/100 sin ledger frente a 77/100 con ledger).

## Benchmarks y rendimiento

Resultados publicados en la grafica de la model card. Cada columna muestra los resultados de Moon-Beam 1 y, a continuacion, los de Checkpoint 1 de Moon-Beam 2 con dos pasadas (pesos anteriores al entrenamiento en contexto largo).

| Prueba | Moon-Beam 1 | Checkpoint 1 (dos pasadas) |
|---|---|---|
| GSM8K-Platinum | 98,10% | 97,77% |
| GSM8K | 95,53% | 95,38% |
| MATH-500 | 86,00% | 87,40% |
| AIME 2024 | 72,08% | 75,42% |
| AIME 2026 | 60,83% | 64,17% |
| AIME 2025 | 55,00% | 60,00% |
| GPQA Diamond | 54,17% | 60,86% |
| HMMT Feb 2025 | 52,92% | 43,75% |
| HMMT Feb 2026 | 31,82% | 34,09% |
| IMO-AnswerBench | 18,75% | 32,00% |
| Humanity's Last Exam | 5,89% | 6,81% |

| Prueba de contexto largo | Sin ledger | Con ledger (terrabeam) |
|---|---|---|
| Staircase (100 tareas, 8K a 3M tokens) | 8/100 | 77/100 |
| Staircase con pasaje correcto dado directamente | 99/100 | no aplica |
| WorkBench (432 tareas, 8K a 256K tokens) | 27,3% | 89,6% |

## Requisitos de hardware

- Apple Silicon obligatorio para esta publicacion: la libreria MLX solo funciona en Macs con chip Apple (M1 o posterior). Repo de 4,9 GB, archivo unico de 4,92 GB.
- Sustituye el calculo de VRAM por el requisito de memoria unificada del Mac; el autor no publica cifras de memoria unificada minima. No se infiere a partir del alcance de parametros.
- Las versiones descargables via terrabeam anaden 6,6 GB adicionales (biblioteca de referencia) salvo que se use `--no-engram`.
- Opciones de despliegue: `mlx_lm.generate` para pruebas y `mlx_lm.server` para API OpenAI; requiere `mlx-lm>=0.32.2`. La version GGUF del modelo esta disponible para llama.cpp y otros runners de Mac.
- Ajustes recomendados por el autor: `temp 1.0`, `top-p 0.95`, `top-k 20`, `max-tokens 32768`. Sin ellos, la decodificacion voraz puede caer en bucles de repeticion y los limites por defecto son 100 tokens en `generate` y 512 en `server`.
- Latencia y throughput no disponibles en la documentacion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento). La comparativa interna disponible es con la generacion anterior, Moon-Beam 1, y con Checkpoint 1 de Moon-Beam 2 en las tablas de benchmarks y resultados del punto anterior.

| Aspecto | Moon-Beam 2 MLX 4-bit | Version GGUF | Pesos completos |
|---|---|---|---|
| Formato | MLX safetensors | GGUF | safetensors |
| Tamano | 4,92 GB | no disponible | no disponible |
| Ledger de sesion | manual | activado por defecto | manual |
| Uso recomendado | equipos MLX | Mac con un comando | entrenamiento o investigacion |

## Limitaciones y advertencias

- Solo soporta ingles como idioma, segun la model card.
- Sin el ledger de terrabeam, el modelo resuelve solo 8 de 100 tareas en Staircase: la recuperacion de pasajes en contexto largo no es fiable por si sola en estas tareas.
- El uso por defecto de decodificacion voraz en `mlx-lm` provoca bucles de repeticion; hay que fijar `temp 1.0`, `top-p 0.95` y `top-k 20`.
- Código personalizado (`custom_code`): requiere confiar en la implementacion del repositorio al cargarlo.
- El modo de razonamiento (etiquetas think) esta activado por defecto, lo que incrementa tokens generados y latencia.
- Riesgo de alucinacion en preguntas factuales: el propio autor necesita una biblioteca de referencia de 6,6 GB para mitigarlo.
- No hay evidencia en la documentacion de tool calling ni de uso como agente con ejecucion de herramientas.
- Licencia MIT: permite uso comercial, con la obligacion de excluir garantias y conservar el aviso de copyright.
- El autor advierte que esta version esta pensada para equipos MLX; para uso general en Mac recomienda la version GGUF.

## Enlaces

- Repo del modelo: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Version GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repo terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
