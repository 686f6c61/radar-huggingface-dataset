# tablinum/Moon-Beam-8B-A1B-NPU

## Resumen

Moon-Beam 1 · 8B-A1B · Hexagon NPU es una distribucion cuantizada en formato GGUF de un modelo de mezcla de expertos (MoE) desarrollado por tablinum, empaquetada especificamente para ejecutarse en la NPU Hexagon de los portatiles con procesador Qualcomm Snapdragon X bajo Windows 11. El modelo base cuenta con aproximadamente 8.000 millones de parametros totales y alrededor de 1.000 millones activos por token, y ocupa un unico archivo de 4,71 GB.

El modelo esta entrenado para responder a partir de pasajes recuperados de una biblioteca consultable, un patron de recuperacion aumentada (RAG). Esa dependencia es medible: con la biblioteca disponible respondio 601 de 1.000 preguntas de SimpleQA, frente a 30 sin ella. Incluye modo de razonamiento (etiquetas think) y soporte de tool calling, y esta pensado para flujos conversacionales y de agentes.

Su relevancia actual es practica: demuestra que un MoE de 8B puede servir como asistente local con consumo bajo. Segun las cifras del autor, con un presupuesto de 30 Wh diarios de bateria, la NPU en modo balanced procesa 589 millones de tokens al ano frente a 158 millones en CPU (3,7x), lo que reduce el coste electrico estimado a 1,27 $/ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador; pesos en GGUF |
| Parametros totales | 7.893.392.800 (~8B) |
| Parametros activos | ~1B por token (segun el autor) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue (`--nctx 4096`) |
| Tipos de cuantizacion | Q4_0 (build publicado, 4,71 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado para NPU Qualcomm Hexagon (GenieX) |

## Arquitectura y entrenamiento

Moon-Beam 1 emplea una arquitectura de mezcla de expertos con unos 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Esta variante concreta es un build cuantizado en Q4_0 y adaptado para la NPU Hexagon mediante el ecosistema GenieX de Qualcomm y el puente para Unsloth Studio publicado por el autor.

El modelo esta entrenado para un regimen de respuesta basada en recuperacion: recibe pasajes de una biblioteca consultable y responde a partir de ellos. El autor publica el conjunto `tablinum/tablinum-3` como biblioteca asociada (6,6 GB en su descarga por defecto) y el proxy `terrabeam` como capa de recuperacion delante del servidor. No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think); desactivable por lanzamiento (`--think=false`) o por peticion (`chat_template_kwargs.enable_thinking = false`).
- Soporte de tool calling y function calling.
- Flujos de agentes y razonamiento multi-paso, con mención explicita en la version posterior a "swarm" y autocomprobacion (`RalphLoop`).
- Respuesta aumentada por recuperacion: entrenado para contestar a partir de pasajes que le suministra una biblioteca buscable.
- Compatibilidad de API estilo OpenAI en `http://127.0.0.1:18181/v1`, lo que permite conectarlo a Open WebUI, Continue, Claude Code, Cline y similares a traves del proxy `terrabeam`.
- Ejecucion en NPU con modos de energia configurables (`power_saver`, `balanced`, `high_performance`, `sustained_high_performance`, `burst`).
- No se documentan capacidades de vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Asistente local con RAG en portatil Snapdragon X: arrancando `terrabeam` delante de GenieX, el modelo recibe pasajes recuperados de la biblioteca y responde con citas, aprovechando la mejora documentada en SimpleQA (601/1000 con biblioteca frente a 30/1000 sin ella).
- Atencion al cliente on-device en ingles: el modelo gestiona conversaciones multi-turno con una ventana de 4096 tokens y ejecucion en NPU, lo que permite atender consultas sin enviar datos a la nube y con un coste marginal cercano al electrico.
- Automatizacion de agente con tool calling: integrado como backend OpenAI-compatible, puede encadenar llamadas a funciones y razonamiento paso a paso en tareas de busqueda y sintesis dentro de herramientas como Cline o Continue.
- Generacion asistida en editor de codigo local: su soporte de function calling y su formato GGUF permiten usarlo como autocompletado y asistente en IDE con modelos alojados en el propio equipo, sin GPU dedicada.
- Investigacion y prototipado de RAG: el emparejamiento entre el modelo, la biblioteca `tablinum/tablinum-3` y el proxy `terrabeam` sirve como banco de pruebas reproducible de pipelines de recuperacion con un checkpoint publico y licencia permisiva.
- Despliegue en entornos con restricciones de energia o privacidad: para usuarios que trabajan en avion, campo o en instalaciones sin conexion, la NPU en modo balanced amplia la autonomia de procesamiento (589M tokens/ano con 30 Wh/dia segun el autor).
- Evaluacion comparativa de backends CPU frente a NPU: el repositorio incluye cifras de rendimiento y consumo por modo, utiles para estudios de eficiencia energetica en inferencia local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| SimpleQA | 601 / 1000 | Con biblioteca RAG activa |
| SimpleQA | 30 / 1000 | Sin biblioteca RAG |

Datos de eficiencia energetica publicados por el autor (presupuesto de 30 Wh/dia, ratio de lectura/escritura de 9:1):

| Backend / modo | Tokens/ano | Multiplicador vs CPU | Energia para 589M tokens | Coste electrico anual a 0,17 $/kWh |
|---|---|---|---|---|
| CPU (sin NPU) | 158M | 1,00x | 28,03 kWh | 4,76 $/ano |
| NPU burst | 410M | 2,60x | 10,78 kWh | 1,83 $/ano |
| NPU balanced | 589M | 3,74x | 7,50 kWh | 1,27 $/ano |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Modelo empaquetado en un archivo GGUF Q4_0 de 4,71 GB; el requisito principal es una NPU Qualcomm Hexagon en un portatil Snapdragon X con Windows 11.
- Ejecucion mediante GenieX (runner oficial de Qualcomm para la NPU), instalable con `winget install --id Qualcomm.GenieX.CLI`. No requiere el modo de firmado de pruebas de Windows.
- Para cualquier otro equipo se recomienda el build GGUF generico (`tablinum/Moon-Beam-8B-A1B-GGUF`), ejecutable sobre CPU/GPU con llama.cpp u Ollama.
- El proxy `terrabeam` anade la capa de recuperacion; su primera ejecucion descarga 6,6 GB de biblioteca por defecto.
- No se especifican requisitos de VRAM ni GPU dedicada, ya que el objetivo de este build es la NPU integrada; no hay datos de latencia ni throughput por token en la informacion disponible.
- Modos de energia para ajustar rendimiento frente a autonomia: `power_saver`, `balanced`, `high_performance`, `sustained_high_performance`, `burst`.
- Parametros recomendados de muestreo: temperatura 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma objetivo |
|---|---|---|---|---|
| Moon-Beam 1 8B-A1B Hexagon NPU (este) | 8B totales / ~1B activos | 4096 | MIT | NPU Qualcomm Hexagon (Snapdragon X) |
| Moon-Beam 1 8B-A1B (GGUF generico) | 8B totales / ~1B activos | No disponible | MIT | CPU/GPU (llama.cpp) |
| Moon-Beam 1.5 8B-A1B (Preview) | 8B totales / ~1B activos | No disponible | No disponible | General; GGUF y otros formatos |
| Moon-Beam 8B-A1B (pesos completos) | 8B totales / ~1B activos | No disponible | MIT | Reentrenamiento y cuantizacion |

No se dispone en la informacion proporcionada de comparativas frente a modelos de terceros como Mistral, Qwen o Llama; los datos anteriores son variantes del mismo linaje publicadas por el autor.

## Limitaciones y advertencias

- El modelo esta entrenado para responder desde pasajes recuperados; sin biblioteca RAG su rendimiento en preguntas factuales cae drasticamente (30/1000 en SimpleQA frente a 601/1000 con biblioteca).
- Soporte exclusivo de ingles; no se documenta multilinguismo.
- Ventana de contexto de 4096 tokens en el ejemplo de despliegue, insuficiente para documentos extensos o conversaciones largas sin gestion externa de memoria.
- Dependencia de plataforma: este build concreto solo funciona en Snapdragon X con Windows 11 y GenieX; en otros equipos hay que usar el GGUF generico.
- El modo de pensamiento (etiquetas think) esta activo por defecto y aumenta el consumo de tokens generados; conviene desactivarlo cuando no se necesite razonamiento explicito.
- Ya existe una version posterior (Moon-Beam 1.5, preview) con pensamiento un 31% mas corto, mejor autocomprobacion y GGUFs de 1 bit reparados, por lo que este checkpoint es de referencia antigua.
- El proxy `terrabeam` anade dependencias externas y descarga una biblioteca de 6,6 GB en el primer arranque; es necesario planificar espacio en disco y red.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados, lo que dificulta la comparacion objetiva con otros modelos.
- Riesgo de alucinacion no cuantificado fuera del escenario de RAG; no se documentan sesgos concretos.
- Licencia MIT permisiva para uso comercial, pero el software de ejecucion (GenieX) impone sus propios terminos de Qualcomm.

## Enlaces

- Modelo (este build NPU): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version 1.5 Preview: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Build GGUF generico: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Proxy de recuperacion terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Puente NPU para Unsloth Studio: https://github.com/chadstthomas-svg/unsloth-qualcomm-npu-bridge
