# tablinum/Moon-Beam-8B-A1B-GGUF-Preview

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por tablinum, con 7.893.392.800 parámetros totales y aproximadamente 1.000 millones activos por token (la nomenclatura A1B del identificador así lo indica). Está diseñado para generación de texto en inglés, con soporte de razonamiento con etiquetas think y de llamada a herramientas, y se distribuye aquí en formato GGUF cuantizado para su uso con llama.cpp y con el runtime propio terrabeam.

Su rasgo diferencial es la integración con una "biblioteca" externa (el sistema que el autor denomina Engram): un índice de conocimiento descargable (unos 6,6 GB por defecto, 33,6 GB con el paquete de Wikipedia en inglés y 76 GB con el paquete completo) que el modelo puede consultar durante la generación. Según las cifras publicadas por el autor, en 1.000 preguntas de SimpleQA el modelo pasó de responder correctamente 30 con la biblioteca cerrada a 601 con la biblioteca abierta, con los mismos pesos. Es relevante ahora porque combina un modelo pequeño con recuperación estructurada para mitigar la falta de conocimiento factual, un patrón que reduce el coste de inferencia frente a modelos mucho mayores.

La ventana de contexto es de 131.072 tokens (128K), la licencia es MIT y el repositorio pesa 59,0 GB por incluir múltiples cuantizaciones. El autor avisa de que existe una versión más reciente, Moon-Beam 1.5 · 8B-A1B (Preview).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun los metadatos del repositorio; no se detalla la configuracion de capas |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1.000 millones (denominacion A1B); cifra exacta no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF en varios niveles; se mencionan Q4_K_M y variantes "Lite-Beam v3" de 1 bit (en la version 1.5); listado completo no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con version completa en safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible confirma una arquitectura de mezcla de expertos con unos 7,9 mil millones de parámetros totales y cerca de 1.000 millones activos, más una cabeza de predicción multi-token (MTP) empaquetada en un archivo GGUF independiente (`Moon-Beam-8B-A1B-MTP-Q4_K_M.gguf`) que llama.cpp utiliza como cabeza de borrador para decodificación especulativa (`--spec-type draft-mtp`, hasta 2 tokens de borrador). El modelo incorpora un modo de razonamiento activado por defecto, controlable mediante el parámetro de plantilla `enable_thinking`, y una capa de integración con la biblioteca de conocimiento (Engram) que puede activarse o desactivarse por petición (`"engram": false`) o dejarse en modo autónomo mediante la opción `--library-tool` de terrabeam.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni innovaciones adicionales más allá del mecanismo de recuperación Engram y la cabeza MTP. La model card tampoco describe la estrategia de enrutado de expertos ni el preentrenamiento.

## Capacidades

- Generación de texto en inglés conversacional, con soporte multi-turno.
- Modo de razonamiento (etiquetas think) activado por defecto, desactivable por petición.
- Llamada a herramientas y function calling, incluida la herramienta de búsqueda en la biblioteca.
- Consulta de una base de conocimiento local (Engram): biblioteca por defecto de 6,6 GB, paquete `wiki` con Wikipedia en inglés de 33,6 GB y paquete `full` de 76 GB.
- Memoria a largo plazo entre conversaciones mediante `--memory long-term`.
- Decodificación especulativa con cabeza MTP propia para reducir latencia en GPU.
- Integración con el runtime terrabeam, que expone una API compatible con OpenAI.
- No consta soporte de visión, audio ni generación de código específico más allá de lo que permita su entrenamiento general.

## Casos de uso

- Asistencia técnica con base de documentación local: con `--library-tool` el modelo puede buscar por sí mismo en la biblioteca descargable (por ejemplo, cómo cambiar un perfil de terminal en VS Code) antes de responder, lo que reduce alucinaciones en preguntas procedimentales.
- Preguntas factuales sobre problemas de programación y herramientas de software: la biblioteca por defecto de 6,6 GB cubre documentación técnica; el modelo consulta y cita antes de contestar, útil en entornos con poca o ninguna conexión.
- Agente local de escritorio o línea de comandos: terrabeam expone `http://127.0.0.1:8080/v1` compatible con OpenAI, por lo que el modelo se puede conectar a Claude Code, Cursor, Continue, Cline, opencode o Open WebUI sin cambios en el cliente.
- Búsqueda semántica sobre Wikipedia: con el paquete `--pack wiki` (33,6 GB) el modelo puede responder preguntas de cultura general en inglés usando SimpleQA como referencia, útil en entornos aislados.
- Memoria de asistente personal entre sesiones: `--memory long-term` permite recordar preferencias del usuario con una carga de memoria extra pequeña, adecuado para asistentes de escritorio.
- Resumen y listas largas con control de repeticiones: configurando `--repeat-penalty 1.05` y `max_tokens` limitado, puede emplearse en tareas de sumarización sobre documentos extensos apoyándose en una ventana de 131.072 tokens.
- Razonamiento paso a paso en pipelines internos: el modo con etiquetas think es útil para tareas de planificación donde se requiere traza de razonamiento, aunque conviene revisar el impacto en latencia.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son propios del autor sobre SimpleQA y EngramBench, sin comparación directa con modelos externos.

| Benchmark | Sin biblioteca | Con biblioteca | Notas |
|---|---|---|---|
| SimpleQA (1.000 preguntas) | 30 aciertos | 601 aciertos | Busqueda en Wikipedia como biblioteca |
| EngramBench (503 preguntas) | 12,1 % | 86,5 % | Mismo modelo y pesos, con y sin biblioteca |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estandar.

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_M pesa menos de 7 GB en disco; el runtime recomienda al menos 8 GB de VRAM para el modelo; sumar unos 6,6 GB si se descarga la biblioteca (en RAM o disco).
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM basta para Q4_K_M; en GPU de gama alta (H100, A100) se puede usar cuantización superior y aprovechar la cabeza MTP para decodificación especulativa.
- En GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; en tarjetas de 8 GB conviene Q4_K_M con `-ngld 99` y, si bien la model card no lo confirma, caber con Q4_K_M es probable en RTX 3070 o 4060 de 8 GB.
- Opciones de despliegue: llama.cpp (requiere build b12078 o superior), terrabeam (runtime del autor, multiplataforma), LM Studio y Ollama a través de la guía de terrabeam; la API es compatible con OpenAI y con clientes como Open WebUI, Claude Code, Cursor, Continue, Cline y opencode.
- Latencia y throughput: no se han publicado cifras; la cabeza MTP está pensada para acelerar la decodificación en GPU, pero el autor no ofrece números de tokens por segundo.

## Comparativa con modelos similares

No hay en la información proporcionada un listado de modelos comparables de autor o laboratorios externos. Las únicas referencias internas son la propia versión 1.5 (preview, con razonamiento un 31 % más corto y utilidades `RalphLoop` de autocomprobación) y la versión completa en safetensors, que contiene los mismos pesos sin cuantizar.

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B (GGUF) | 7,89 B totales / ~1 B activos | 131.072 | SimpleQA 30→601; EngramBench 12,1 %→86,5 % | MIT | GGUF y safetensors en Hugging Face |
| Moon-Beam 1.5 · 8B-A1B (Preview) | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Otros MoE de ~8B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; el uso en castellano no está soportado de forma explícita.
- El conocimiento factual depende fuertemente de que la biblioteca esté activa; sin ella, los resultados en SimpleQA son muy bajos (30 de 1.000). No es un modelo de conocimiento puro a los pesos.
- Riesgo de alucinación alto en preguntas factuales cuando la biblioteca está desactivada o no cubre el tema consultado.
- Con el modo de razonamiento desactivado, los resúmenes y listas largos pueden repetirse o extenderse sin control; conviene aplicar `repeat_penalty` de 1,05 y fijar `max_tokens`.
- La biblioteca y la memoria a largo plazo aumentan el espacio en disco y la RAM requeridos (6,6 GB, 33,6 GB o 76 GB según el paquete).
- La licencia es MIT (permite uso comercial), pero los datos de entrenamiento y sus procedencias no están documentados en la información disponible.
- Existe una versión 1.5 más nueva que corrige problemas conocidos (listas repetidas, cuantizaciones de 1 bit); conviene evaluar la migración si esas cuantizaciones son relevantes.
- El runtime de referencia (terrabeam) es un proyecto de autor único, con la versión 0.7.5 del 25 de diciembre de 2026; la estabilidad a largo plazo del ecosistema no está garantizada.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez adversarial.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF-Preview
- Versión 1.5 (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluación Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio del runtime terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guía de integración con clientes: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Versión del runtime (0.7.5): https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
