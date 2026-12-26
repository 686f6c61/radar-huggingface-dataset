# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 2 8B-A1B MLX 8-bit es una cuantizacion en 8 bits, publicada por tablinum, del modelo base tablinum/Moon-Beam-2-8B-A1B, empaquetada especificamente para Apple Silicon mediante la libreria MLX de Apple. El modelo es una mezcla de expertos (MoE) con aproximadamente 8.000 millones de parametros totales y cerca de 1.000 millones activos por token, con una ventana de contexto declarada de 3.145.728 tokens.

El problema que aborda es el de la recuperacion de informacion en conversaciones muy largas: segun la model card, el modelo aislado resuelve 8 de 100 tareas del benchmark Staircase, pero acierta 99 de 100 cuando se le entrega directamente el pasaje relevante, lo que indica que su limitacion no es la lectura a esa longitud sino la localizacion del pasaje. Para cerrar esa brecha, el autor publica en paralelo terrabeam, un proxy que mantiene un registro de sesion (session ledger) con el que Moon-Beam 2 resuelve 77 de 100 tareas de Staircase en conversaciones de hasta 3 millones de tokens.

Es relevante ahora porque permite ejecutar localmente en un Mac con Apple Silicon un MoE de 8B con contexto de millones de tokens y pesos de 8,87 GB, frente a las alternativas basadas en GPU de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `bailing_hybrid`; pesos en formato MLX (safetensors), con codigo personalizado (`custom_code`) |
| Parametros totales | 8B (segun nomenclatura del modelo) |
| Parametros activos | Aproximadamente 1B por token (A1B) |
| Longitud de contexto | 3.145.728 tokens |
| Tipos de cuantizacion | 8 bits para MLX; existe build GGUF publicada aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors; tamano del repositorio 8,9 GB (la model card indica 8,87 GB para los pesos) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos cuya etiqueta de arquitectura figura como `bailing_hybrid`. La model card solo detalla el reparto de parametros (8B totales, ~1B activos por token), el contexto de 3.145.728 tokens y que esta publicado como cuantizacion 8-bit para MLX del modelo base tablinum/Moon-Beam-2-8B-A1B; no se describen en la informacion disponible el numero de expertos, el enrutador, la composicion del dataset, el volumen de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

Si se documenta una fase de entrenamiento en contexto largo: la model card menciona que el "Checkpoint 1" es Moon-Beam 2 antes del entrenamiento de contexto largo, y que sobre los pesos finales se repitieron los dos tests de GSM8K y AA-LCR con puntuaciones coincidentes. Tambien se describe que el modelo emite etiquetas think con el modo de razonamiento activado por defecto y que este puede desactivarse con `enable_thinking: false` en los argumentos de plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles, tarea para la que esta etiquetado (`text-generation`, `conversational`).
- Razonamiento con modo de pensamiento (thinking) activado por defecto mediante etiquetas think, desactivable en inferencia.
- Razonamiento matematico de varios niveles, incluido MATH-500, AIME y GSM8K.
- Uso de contexto muy largo de hasta 3.145.728 tokens, con capacidad declarada para resolver 99 de 100 tareas de Staircase cuando se le entrega el pasaje correcto directamente.
- Integracion con un registro de sesion externo (terrabeam proxy con formato `tablinum` y opcion `--keep-reasoning`) para tareas de recuperacion sobre conversaciones largas.
- Servidor compatible con API estilo OpenAI a traves de `mlx_lm.server`.
- Soporte de funcionamiento en Apple Silicon con Metal y MLX.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes de multiples pasos.

## Casos de uso

- Analisis de conversaciones empresariales largas en local: el modelo admite hasta 3,1 millones de tokens, y con el session ledger de terrabeam resuelve 77 de 100 tareas del benchmark Staircase sobre conversaciones que crecen y cambian, por lo que es adecuado para resumir o consultar hilos de negocio de horas de duracion.
- Asistente de preguntas y respuestas sobre documentos extensos en un Mac con Apple Silicon: con los pesos de 8,87 GB en MLX se puede servir con `mlx_lm.server` y exponer la API en `127.0.0.1:8000`, sin depender de GPU de servidor.
- Automatizacion de tareas de oficina: el benchmark WorkBench (432 tareas entre 8K y 256K tokens) pasa de 27,3 % a 89,6 % cuando se activa el ledger, por lo que el conjunto es aplicable a flujos de trabajo de oficina automatizados con contexto largo.
- Resolucion de problemas matematicos de competicion y calculo razonado: con modo thinking activado y ajustes de muestreo `--temp 1.0 --top-p 0.95 --top-k 20`, el modelo obtiene 95,4 % en GSM8K y 87,4 % en MATH-500 sobre implementaciones de referencia, util para tutoria o generacion de soluciones paso a paso.
- Evaluacion local de prototipos en investigacion de memoria en contexto: el par modelo mas ledger permite reproducir experimentos de recuperacion sobre conversaciones de hasta 3 millones de tokens en un solo equipo, sin infraestructura cloud.
- Integracion en aplicaciones que requieren API compatible con OpenAI: al exponer `mlx_lm.server` detras del proxy de terrabeam en `127.0.0.1:8090/v1`, se puede asociar a clientes existentes y usar el nombre de modelo `tablinum/Moon-Beam-2-8B-A1B-MLX-8bit`.

## Benchmarks y rendimiento

Los datos corresponden al "Checkpoint 1" (Moon-Beam 2 antes del entrenamiento de contexto largo), comparado con Moon-Beam 1, y figuran en la imagen de "standard tests" de la model card. La model card indica que sobre los pesos finales solo se repitieron los dos tests de GSM8K y AA-LCR, con puntuaciones coincidentes.

| Benchmark | Moon-Beam 1 | Moon-Beam 2 (Checkpoint 1, dos pasadas) |
|---|---|---|
| GSM8K-Platinum | 98,10 % | 97,77 % |
| GSM8K | 95,53 % | 95,38 % |
| MATH-500 | 86,00 % | 87,40 % |
| AIME 2024 | 72,08 % | 75,42 % |
| AIME 2026 | 60,83 % | 64,17 % |
| AIME 2025 | 55,00 % | 60,00 % |
| GPQA Diamond | 54,17 % | 60,86 % |
| HMMT Feb 2025 | 52,92 % | 43,75 % |
| HMMT Feb 2026 | 31,82 % | 34,09 % |
| IMO-AnswerBench | 18,75 % | 32,00 % |
| Humanity's Last Exam | 5,89 % | 6,81 % |

| Benchmark de contexto largo | Sin ledger | Con ledger |
|---|---|---|
| Staircase (100 tareas, 8K a 3M tokens) | 8/100 | 77/100 |
| Staircase con pasaje relevante dado | 99/100 | no aplica |
| WorkBench (432 tareas, 8K a 256K tokens) | 27,3 % | 89,6 % |

No se han publicado en la informacion disponible resultados de AA-LCR numericos, mas alla de la afirmacion de coincidencia al repetir el test sobre los pesos finales.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 8,87 GB en MLX 8-bit, por lo que se necesita al menos esa cantidad de memoria unificada mas margen para la cache KV; la model card no cuantifica la cache KV a 3,1 millones de tokens.
- Equipo objetivo: Mac con Apple Silicon (Metal/MLX). No se documenta soporte para GPU NVIDIA en este repositorio.
- Despliegue: `mlx-lm>=0.32.2` con `mlx_lm.generate` o `mlx_lm.server --port 8000`; opcionalmente terrabeam como proxy con ledger (`--ledger auto --format tablinum --keep-reasoning`).
- Almacenamiento adicional: el primer arranque de terrabeam descarga una biblioteca de referencia de 6,6 GB para preguntas de hechos, evitable con `--no-engram`.
- Ajustes obligatorios recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`; sin ellos, la decodificacion codiciosa puede entrar en bucles de repeticion y se truncan a 100 tokens en `generate` y 512 en `server`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos publicados en la informacion disponible sobre modelos comparables de la misma categoria (MoE de ~8B con contexto de millones de tokens empaquetados para MLX). La comparacion posible se limita a las variantes del propio modelo publicadas por el mismo autor:

| Modelo | Formato | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tablinum/Moon-Beam-2-8B-A1B-MLX-8bit | MLX safetensors 8-bit | 8B totales, ~1B activos | 3.145.728 tokens | MIT | Hugging Face, 78 descargas |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | GGUF | 8B totales, ~1B activos | 3.145.728 tokens | MIT | Hugging Face |
| tablinum/Moon-Beam-2-8B-A1B | Pesos completos | 8B totales, ~1B activos | 3.145.728 tokens | MIT | Hugging Face |

## Limitaciones y advertencias

- La model card advierte de que, sin los ajustes de muestreo recomendados, la decodificacion codiciosa puede enviar respuestas largas a bucles de repeticion; tambien hay truncado implicito de 100 tokens en `generate` y 512 en `server` si no se fija `--max-tokens`.
- Unica lengua soportada: ingles. No hay validacion para castellano.
- El modelo aislado puede leer contexto de millones de tokens, pero falla en localizar el pasaje: solo 8 de 100 tareas de Staircase sin el ledger frente a 99/100 cuando el pasaje se proporciona directamente. En produccion, la fiabilidad en contexto largo depende del integrador y del proxy terrabeam.
- El ledger solo actua sobre peticiones de 8.192 caracteres o mas, y arrancarlo implica descargar una biblioteca de 6,6 GB salvo que se use `--no-engram`.
- Los resultados de benchmarks publicados en el repositorio corresponden al Checkpoint 1 previo al entrenamiento de contexto largo; solo se repitieron GSM8K y AA-LCR sobre los pesos finales.
- La licencia MIT permite uso comercial, pero la libreria MLX esta restringida a hardware Apple Silicon, lo que limita el despliegue en infraestructura GPU convencional.
- La model card no documenta sesgos, tasa de alucinacion ni evaluaciones independientes; el autor recomienda usar la build GGUF para la mayoria de usuarios por su despliegue en un solo comando.
- El modelo requiere `custom_code`: es necesario confiar en codigo remoto del repositorio al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- terrabeam (repositorio): https://github.com/chadstthomas-svg/terrabeam
- terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
