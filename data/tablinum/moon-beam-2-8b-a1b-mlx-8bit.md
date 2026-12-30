# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 2 · 8B-A1B · MLX 8-bit es una cuantización en 8 bits para Apple MLX del modelo Moon-Beam 2, una mezcla de expertos (MoE) desarrollada por el usuario tablinum. El modelo combina 8.000 millones de parámetros totales con aproximadamente 1.000 millones de parámetros activos por token, lo que permite ejecutarlo en equipos con Apple silicon con un peso en disco de 8,87 GB en el repositorio.

Su principal interés reside en la ventana de contexto declarada de 3.145.728 tokens (unos 3 millones) y en el diseño orientado a tareas de memoria de largo plazo: el propio autor indica que el modelo, de forma aislada, resuelve pocas tareas del conjunto Staircase (8 de 100), pero alcanza 77 de 100 cuando se combina con el "session ledger" de terrabeam, una capa externa que gestiona el historial de conversaciones largas. Este dato es relevante porque separa la capacidad de lectura del modelo (99 de 100 cuando se le da el fragmento relevante) de la capacidad de recuperación de información en contextos masivos.

La ficha de este repositorio corresponde exclusivamente a la variante MLX 8-bit; el autor recomienda el build GGUF para la mayoría de usuarios y ofrece también los pesos completos. El modelo está distribuido bajo licencia MIT y declara soporte exclusivo para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiquetada como `bailing_hybrid` en los tags del repositorio |
| Parámetros totales | 8 mil millones (según la model card y el nombre del modelo; recuento sin verificar) |
| Parámetros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | 3.145.728 tokens |
| Tipos de cuantización | 8 bits (MLX); el autor ofrece además GGUF con cuantizaciones 1-bit (Lite-Beam v3, en la versión 1.5) y pesos completos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (`mlx`), con librería `mlx-lm` |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B |
| Tamaño del repositorio | 8,9 GB (peso en 8 bits: 8,87 GB) |
| Pipeline | text-generation |
| Requisitos de ejecución | Apple silicon con MLX (`mlx-lm>=0.32.2`) |

## Arquitectura y entrenamiento

Moon-Beam 2 emplea una arquitectura de mezcla de expertos con 8.000 millones de parámetros totales y alrededor de 1.000 millones activos por token. El tag `bailing_hybrid` sugiere una variante híbrida derivada de la familia Bailing, aunque la model card no detalla la composición exacta de las capas híbridas (atención completa frente a mecanismos lineales o recurrentes). El modelo declara etiquetas de "pensamiento" (thinking) activadas por defecto, que pueden desactivarse mediante `enable_thinking: false` en los argumentos de la plantilla de chat.

Los datos de entrenamiento no están descritos en la información proporcionada: no se indica el número de tokens, la composición del corpus ni si se aplicaron fases de RLHF o DPO. El autor compara el modelo con su versión Moon-Beam 1 (evaluada en dos pases) en las pruebas matemáticas y científicas, y menciona una versión posterior, Moon-Beam 1.5, con razonamiento de un solo pase, capacidades de enjambre y autocomprobación (`RalphLoop`), que reduce el tiempo de pensamiento un 31%. No se documenta ninguna innovación arquitectónica adicional en la model card más allá de la mencionada.

Un detalle operativo relevante: el autor advierte de que con decodificación voraz (greedy) las respuestas largas pueden entrar en bucles de repetición, por lo que recomienda usar muestreo con temperatura 1,0, top-p 0,95, top-k 20 y un máximo de 32.768 tokens.

## Capacidades

- Generación de texto conversacional en inglés con soporte de modo de pensamiento (etiquetas think) activado por defecto y desactivable por petición.
- Razonamiento matemático: el autor publica resultados en GSM8K, GSM8K-Platinum, MATH-500 y AIME 2024, 2025 y 2026.
- Razonamiento científico en GPQA Diamond.
- Procesamiento de contextos extremadamente largos, hasta 3.145.728 tokens, con capacidad de lectura de fragmentos concretos (99 de 100 en Staircase cuando se le proporciona el pasaje relevante).
- Integración con el harness terrabeam, que aporta un "session ledger" y una biblioteca de referencia de 6,6 GB para preguntas factuales.
- Servidor compatible con la API de OpenAI expuesto por `mlx_lm.server` en `/v1`.
- Soporte de plantilla de chat con parámetros como `enable_thinking`.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de conversaciones empresariales de largo plazo: el modelo puede procesar hilos que crecen hasta millones de tokens y responder preguntas sobre tramos concretos, sobre todo si se combina con el session ledger de terrabeam que gestiona la recuperación de pasajes.
- Asistente local en Mac con Apple silicon: el build MLX 8-bit (8,87 GB) permite ejecutar el modelo en un único equipo sin GPU dedicada, con un servidor compatible con OpenAI para integrarlo en aplicaciones existentes.
- Evaluación de tareas de memoria en contextos largos: el conjunto Staircase (10 tareas en cada longitud entre 8K y 3M tokens) sirve como banco de pruebas para medir recuperación de información frente a modelos de ventana corta.
- Automatización de tareas de oficina en conversaciones medianas y largas: en WorkBench (432 tareas, 8K a 256K tokens), el modelo pasa del 27,3% sin ledger al 89,6% con el ledger, lo que lo hace candidato para flujos documentales donde el historial crece progresivamente.
- Resolución asistida de problemas matemáticos de competición: con los ajustes de muestreo recomendados (temperatura 1,0, top-p 0,95, top-k 20, hasta 32.768 tokens), el modelo es adecuado para problemas tipo AIME y GSM8K en entornos locales.
- Investigación sobre decodificación especulativa y bucles de repetición: la advertencia del autor sobre la decodificación voraz convierte al modelo en objeto de estudio para técnicas de muestreo y control de repeticiones en modelos MoE pequeños.
- Prototipado de razonamiento en inglés con modo "think" desactivable: permite comparar coste y calidad entre modo con y sin pensamiento mediante un simple cambio en la plantilla de chat.

## Benchmarks y rendimiento

Los siguientes datos provienen de las cifras publicadas por el autor en la model card. Las cifras de "Moon-Beam 1" corresponden al modelo anterior y las de "Checkpoint 1" a una versión intermedia de Moon-Beam 2 (la imagen de origen describe "Moon-Beam 1, then for Checkpoint 1 with two passes").

| Prueba | Moon-Beam 1 | Checkpoint 1 (dos pases) |
|---|---|---|
| GSM8K-Platinum | 98,10% | 97,77% |
| GSM8K | 95,53% | 95,38% |
| MATH-500 | 86,00% | 87,40% |
| AIME 2024 | 72,08% | 75,42% |
| AIME 2025 | 55,00% | 60,00% |
| AIME 2026 | 60,83% | 64,17% |
| GPQA Diamond | 54,17% | 60,86% |

Resultados de memoria y contexto:

| Conjunto | Condición | Resultado |
|---|---|---|
| Staircase (100 tareas, 8K a 3M tokens) | Moon-Beam 2 solo | 8 de 100 |
| Staircase (100 tareas, 8K a 3M tokens) | Moon-Beam 2 con session ledger | 77 de 100 |
| Staircase | Con el pasaje relevante dado directamente | 99 de 100 |
| WorkBench (432 tareas, 8K a 256K tokens) | Sin ledger | 27,3% |
| WorkBench (432 tareas, 8K a 256K tokens) | Con ledger | 89,6% |

No se han publicado resultados de benchmarks comparativos con modelos externos en la información disponible, ni datos de MMLU, HumanEval ni otros conjuntos generalistas.

## Requisitos de hardware

- El repositorio contiene 8,9 GB de pesos en formato MLX 8-bit (el autor indica 8,87 GB), por lo que la memoria unificada del equipo debe alojar esa cifra más el espacio de trabajo de la ventana de contexto.
- Requisito de plataforma: Mac con Apple silicon. El modelo no está pensado para GPUs NVIDIA.
- No se dispone de cifras de VRAM ni de memoria unificada mínima recomendada más allá del tamaño de los pesos.
- Opciones de despliegue: `mlx_lm.generate` para inferencias puntuales y `mlx_lm.server` para un servidor compatible con OpenAI en el puerto 8000.
- Para aprovechar el contexto largo se necesita además terrabeam, instalable mediante script, que actúa como proxy en el puerto 8090 y descarga en el primer arranque una biblioteca de referencia de 6,6 GB (evitable con `--no-engram`).
- Latencia y throughput no disponibles.
- El autor advierte de que los valores por defecto de `mlx_lm` (decodificación voraz, límite de 100 tokens en `generate` y 512 en `server`) no son adecuados para este modelo; se deben fijar temperatura, top-p, top-k y `max-tokens`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Observaciones |
|---|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B · MLX 8-bit (este repositorio) | 8B totales, ~1B activos | 3.145.728 tokens | MIT | MLX 8-bit, Apple silicon | Thinking activado por defecto; requiere muestreo no voraz |
| Moon-Beam 2 · 8B-A1B (pesos completos) | 8B totales, ~1B activos | 3.145.728 tokens | MIT | safetensors | Mismo modelo sin cuantizar |
| Moon-Beam 2 · 8B-A1B GGUF | 8B totales, ~1B activos | 3.145.728 tokens | MIT | GGUF | Recomendado por el autor para la mayoría de usuarios; activa el ledger de forma automática |
| Moon-Beam 1.5 · 8B-A1B (Preview) · MLX 8-bit | 8B totales, ~1B activos | no disponible | MIT | MLX 8-bit | Versión posterior con razonamiento de un solo pase, enjambre y `RalphLoop`; reduce el pensamiento un 31% |
| Moon-Beam 1 | no disponible | no disponible | no disponible | no disponible | Evaluado en dos pases en las mismas pruebas matemáticas |

No hay en la información disponible comparaciones con modelos de terceros de tamaño o categoría equivalentes.

## Limitaciones y advertencias

- Soporte de idiomas limitado al inglés; no se documenta capacidad multilingüe.
- Riesgo de alucinación no cuantificado, pero el propio autor incorpora una biblioteca de referencia de 6,6 GB en terrabeam para preguntas factuales, lo que sugiere debilidad en conocimiento cerrado.
- La resolución de tareas de memoria en contexto largo depende críticamente del harness externo: sin ledger, el modelo solo resuelve 8 de 100 tareas de Staircase frente a 77 con ledger.
- La decodificación voraz puede provocar bucles de repetición en respuestas largas; es obligatorio fijar los parámetros de muestreo recomendados.
- Los límites por defecto de `mlx_lm` (100 tokens en `generate`, 512 en `server`) truncan las respuestas si no se ajustan manualmente.
- El modelo está restringido a Apple silicon con MLX; no se distribuye en este repositorio un formato para GPUs NVIDIA ni para despliegue en servidores x86 convencionales.
- La etiqueta de arquitectura `bailing_hybrid` y la inclusión de código personalizado (`custom_code`) implican que la ejecución depende de la librería correspondiente y de la versión mínima `mlx-lm>=0.32.2`.
- Los resultados de benchmarks publicados son del modelo o de checkpoints intermedios y fueron generados por el autor; no hay verificación independiente en la información disponible.
- La model card menciona una cuantización de 1 bit en GGUFs ("Lite-Beam v3") solo para la versión 1.5; no hay datos de su calidad.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial dentro de la licencia MIT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Versión 1.5 (Preview) MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Formatos disponibles de Moon-Beam 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Última release de terrabeam citada (0.7.5): https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
