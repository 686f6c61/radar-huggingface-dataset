# tablinum/Moon-Beam-2-8B-A1B-MLX

## Resumen

Moon-Beam 2 · 8B-A1B · MLX 4-bit mix es una cuantización en formato MLX para Apple Silicon del modelo Moon-Beam 2 8B-A1B, desarrollado por el usuario tablinum. Se trata de un modelo de mezcla de expertos (MoE) de 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos por token, empaquetado en un único archivo de 4,92 GB con expertos enrutados en 4 bits y el resto de pesos en 8 bits.

Su rasgo más distintivo es una ventana de contexto de 3.145.728 tokens, muy por encima de la media de los modelos de su tamaño. El autor lo presenta como un modelo de conversación y generación de texto orientado a recuperación en conversaciones muy largas, con un modo de razonamiento (etiquetas think) activado por defecto y desactivable por plantilla de chat.

La relevancia de esta variante concreta radica en que permite ejecutar el modelo en Macs con chip Apple Silicon mediante la librería mlx-lm, incluyendo servidor compatible con la API de OpenAI, lo que facilita integrarlo en aplicaciones locales sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `bailing_hybrid` según la model card |
| Parámetros totales | 8B |
| Parámetros activos | ~1B por token |
| Longitud de contexto | 3.145.728 tokens |
| Tipos de cuantización | 4 bits en expertos enrutados, 8 bits en el resto (precisión mixta) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

Moon-Beam 2 es un transformer con arquitectura de mezcla de expertos de tipo `bailing_hybrid`: 8B parámetros totales de los cuales aproximadamente 1B se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso equivalente. La variante publicada en este repositorio aplica cuantización mixta sobre el modelo base `tablinum/Moon-Beam-2-8B-A1B`: los expertos enrutados se almacenan en 4 bits y los demás componentes en 8 bits, dando lugar a un único archivo de 4,92 GB.

El autor indica que el modelo soporta un modo de razonamiento (etiquetas think) activo por defecto. El prompting recomendado requiere temperatura 1.0, top-p 0.95 y top-k 20 con hasta 32.768 tokens de generación; sin estos ajustes, la decodificación voraz de mlx-lm puede derivar en bucles de repetición. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, con modo de razonamiento desactivable.
- Razonamiento matemático: los resultados publicados incluyen GSM8K, GSM8K-Platinum, MATH-500, AIME 2024, AIME 2025, AIME 2026 y HMMT.
- Resolución de tareas sobre conversaciones de hasta 3M de tokens, aunque el autor indica que la recuperación de pasajes largos depende de la herramienta externa terrabeam (session ledger).
- Servidor local con API compatible con OpenAI vía `mlx_lm.server`.
- Contexto extremadamente largo (3.145.728 tokens) como capacidad central del modelo.
- Integración con el ecosistema MLX de Apple para inferencia en chips Apple Silicon.
- No se mencionan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Atención al cliente con historiales muy largos: el modelo puede procesar conversaciones de hasta 3,1M tokens, lo que permite mantener en contexto semanas de interacciones con un mismo cliente; en pruebas del autor con el session ledger de terrabeam resolvió 77 de 100 tareas Staircase en conversaciones de hasta 3M tokens.
- Análisis de documentos extensos en local: informes, manuales o expedientes que superan ampliamente los 128K tokens pueden cargarse en el contexto sin trocear. El modelo, con el pasaje correcto delante, resolvió 99 de 100 consultas Staircase según el autor.
- Asistentes de oficina sobre conversaciones largas: en WorkBench (432 tareas de oficina en conversaciones de 8K a 256K tokens) el ledger llevó al modelo del 27,3% al 89,6% de acierto, lo que lo hace viable para tareas administrativas en contexto.
- Inferencia local en Mac para desarrollo: con mlx-lm instalado y un solo comando se levanta un servidor OpenAI-style en `http://127.0.0.1:8000/v1`, útil para probar prototipos de chat en un portátil Apple Silicon sin CUDA.
- Tutoría y resolución de problemas matemáticos: sus resultados en MATH-500, AIME y GSM8K lo hacen adecuado para corregir ejercicios y explicar razonamientos paso a paso en inglés.
- Resumen y seguimiento de reuniones o hilos largos: el modo think y la ventana de 3M tokens permiten condensar hilos de conversación muy extensos manteniendo trazabilidad del contenido.
- Procesado por lotes en Mac Studio: el archivo único de 4,92 GB y la cuantización mixta facilitan ejecuciones desatendidas en hardware Apple sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Moon-Beam 1 y Checkpoint 1 de Moon-Beam 2 (este último con dos pasadas). Los valores son porcentajes de acierto.

| Benchmark | Moon-Beam 1 | Checkpoint 1 (dos pasadas) |
|---|---|---|
| GSM8K-Platinum | 98,10% | 97,77% |
| GSM8K | 95,53% | 95,38% |
| MATH-500 | 86,00% | 87,40% |
| AIME 2024 | 72,08% | 75,42% |
| AIME 2026 | 60,83% | 64,17% |
| AIME 2025 | 55,00% | 60,00% |
| GPQA Diamond | 54,17% | 60,86% |

El dato de HMMT figura truncado en la información disponible, por lo que no se reproduce.

Resultados específicos sobre contexto largo (según el autor):

| Test | Sin ledger | Con session ledger |
|---|---|---|
| Staircase (100 tareas, hasta 3M tokens) | 8/100 | 77/100 |
| Staircase con el pasaje correcto dado | 99/100 | no aplica |
| WorkBench (432 tareas, 8K-256K tokens) | 27,3% | 89,6% |

## Requisitos de hardware

- Requiere hardware Apple Silicon (Mac con chip de la serie M); no es ejecutable en GPU CUDA con este formato.
- El repositorio ocupa 4,9 GB y la model card cifra el archivo en 4,92 GB; la RAM necesaria para cargarlo debe superar ese tamaño con margen para el contexto KV, que a 3M tokens puede ser considerable.
- Herramientas necesarias: `mlx-lm>=0.32.2` (instalable con pip).
- Opciones de despliegue: `mlx_lm.generate` para generación puntual y `mlx_lm.server` para servidor compatible con API de OpenAI.
- El session ledger opcional (terrabeam, versión 0.7.5 el 25 de diciembre de 2026) añade una descarga de 6,6 GB para la biblioteca de referencia de preguntas factuales, evitable con `--no-engram`.
- No se han publicado cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B MLX (este) | 8B totales / ~1B activos | 3.145.728 tokens | MIT | HF, solo Apple Silicon (MLX) | Cuantización mixta 4/8 bits, 4,92 GB |
| Moon-Beam 2 8B-A1B GGUF | 8B totales / ~1B activos | 3.145.728 tokens | MIT | HF, multiplataforma vía GGUF | Recomendado por el autor para la mayoría de usuarios |
| Moon-Beam 2 8B-A1B (pesos completos) | 8B totales / ~1B activos | 3.145.728 tokens | MIT | HF | Modelo base sin cuantizar |
| Moon-Beam 1.5 8B-A1B (Preview) MLX | 8B totales / ~1B activos | no disponible | MIT | HF | Razonamiento en una pasada, 31% menos de pensamiento según el autor |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara inglés; no hay garantía de calidad en castellano ni en otros idiomas.
- Cuantización mixta: los expertos en 4 bits introducen pérdida de precisión respecto a los pesos completos; para máxima calidad debe usarse el repositorio base.
- Dependencia del ledger: la ventaja en contexto largo (77/100 frente a 8/100 en Staircase) depende de la herramienta externa terrabeam, no del modelo por sí solo.
- Decodificación: sin los ajustes recomendados (temp 1.0, top-p 0.95, top-k 20, max-tokens 32768) mlx-lm usa decodificación voraz que puede entrar en bucles de repetición, y trunca a 100 tokens en `generate` o 512 en `server`.
- Hardware: exclusivo de Apple Silicon; no puede desplegarse en GPUs NVIDIA/AMD con este formato.
- El aviso de la model card recomienda usar el build GGUF para la mayoría de usuarios, lo que sugiere que esta variante está pensada para quien ya trabaja con MLX.
- Riesgo de alucinación en preguntas factuales: por eso el ledger descarga una biblioteca de referencia de 6,6 GB para ese tipo de consultas.
- Licencia MIT: permite uso comercial sin restricción de atribución más allá de la propia licencia, pero conviene verificar la licencia del modelo base.
- No se han publicado datos sobre sesgos, número de tokens de entrenamiento ni proceso de alineación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF recomendado: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo previo Moon-Beam 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Formatos disponibles del modelo base: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
