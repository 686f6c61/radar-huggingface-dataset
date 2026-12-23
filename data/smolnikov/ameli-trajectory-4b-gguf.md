# smolnikov/Ameli-Trajectory-4B-GGUF

## Resumen

Ameli-Trajectory-4B es un modelo de lenguaje de 4.326.350.848 parametros (~4,3B) desarrollado por Smolnikov Research, especializado en la auditoria de trazas de agentes de IA. Su funcion es recibir registros multi-turno de agentes (historial de conversacion, llamadas a herramientas, respuestas de herramientas y salida final) y emitir un veredicto en JSON estricto acompanado de citas textuales de evidencia con el formato `[S#]`.

El modelo esta disenado para un nicho concreto: la evaluacion automatizada de trayectorias de agentes en entornos de control de calidad, integracion continua y triaje de trazas. Es bilingue (ruso e ingles) y se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q8_0, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp.

Su relevancia actual radica en que cubre una tarea que los modelos generalistas resuelven mal: clasificar trayectorias de agentes en cinco clases (`pass`, `fail_incomplete`, `fail_violation`, `fail_hallucination`, `fail_loop`) con citas verificables. Segun la model card, el modelo parte de una base `Ameli-4B v1.0.1-soup` y mejora drasticamente el macro F1 en una evaluacion balanceada RU/EN de `n=220`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ameli-4B; se mencionan tensores MTP nativos) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de `llama-server -c 32768`; no se especifica como limite oficial) |
| Tipos de cuantizacion | Q4_K_M (2,88 GB), Q8_0 (4,61 GB); calibracion `imatrix` en Q4_K_M |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Ameli-4B mas alla de indicar que es un modelo de generacion de texto con tensores MTP (multi-token prediction) nativos preservados en los ficheros GGUF (15 tensores). No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas, dimensiones o cabezas de atencion.

En cuanto al entrenamiento, la model card indica que el modelo se construyo estrictamente sobre trazas sinteticas auditadas multi-turno en ruso e ingles, con verificacion de spans textuales y sin datos confidenciales ni de clientes. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales aparte de la preservacion de los tensores MTP y el uso de `--reasoning-format deepseek` en el ejemplo de despliegue, lo que sugiere soporte de etiquetas think.

## Capacidades

- Auditoria de trayectorias de agentes: clasifica registros multi-turno en cinco clases (`pass`, `fail_incomplete`, `fail_violation`, `fail_hallucination`, `fail_loop`).
- Salida en JSON estricto con veredicto y citas textuales de evidencia con formato `[S#]`.
- Verificacion de evidencia verbatim: el modelo cita fragmentos textuales de la traza como justificacion.
- Procesamiento bilingue ruso-ingles de trazas de agentes.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de modo de razonamiento mediante `--reasoning-format deepseek` en llama.cpp (etiquetas think).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling generativo ni agentes multi-paso mas alla de la tarea de auditoria.

## Casos de uso

- Control de calidad de agentes en integracion continua: el modelo puede analizar las trazas generadas por un agente en cada ejecucion de un pipeline CI y emitir un veredicto JSON que bloquee o apruebe el despliegue segun la clase detectada (`fail_violation`, `fail_hallucination`, etc.). Su formato de salida estricto facilita el parseo automatico.
- Triaje automatizado de trazas en produccion: ante un volumen alto de registros de agentes, el modelo clasifica cada traza y adjunta citas `[S#]` que permiten a un operador humano localizar rapidamente el punto exacto del fallo sin revisar el log completo.
- Deteccion de bucles en agentes: la clase especifica `fail_loop` permite identificar trayectorias donde el agente repite llamadas o respuestas, un fallo comun en sistemas con tool calling.
- Deteccion de alucinaciones en respuestas de agentes: la clase `fail_hallucination` (F1 de 0,9885 en Q8_0 segun la model card) permite marcar trayectorias donde la salida del agente no esta respaldada por las respuestas de las herramientas.
- Auditoria de cumplimiento en entornos bilingues: al soportar ruso e ingles, es adecuado para equipos que operan agentes en ambos idiomas y necesitan un auditor unico con precisión equilibrada (0,9640 en ruso y 0,8991 en ingles con Q4_K_M).
- Evaluacion offline de nuevos agentes: antes de desplegar un agente, se puede pasar un conjunto de trazas historicas por el modelo para obtener metricas de calidad y comparar versiones.
- Despliegue local en estaciones de trabajo: con Q4_K_M (2,88 GB) el modelo cabe en GPU de consumo y puede ejecutarse con llama.cpp sin depender de servicios en la nube, lo que encaja con pipelines de QA self-hosted.

## Benchmarks y rendimiento

La model card publica resultados sobre una evaluacion balanceada RU/EN de `n=220` (111 en ruso, 109 en ingles) en modo held-out, comparando el modelo base `Ameli-4B v1.0.1-soup` con las dos cuantizaciones:

| Metrica | Baseline (`Ameli-4B v1.0.1-soup`) | `Ameli-Trajectory-4B` Q4_K_M (2,88 GB) | `Ameli-Trajectory-4B` Q8_0 (4,61 GB) |
|---|---:|---:|---:|
| Macro F1 (5 clases) | 0,3316 | 0,9510 | 0,9602 |
| Verdict accuracy | 0,2318 | 0,9318 | 0,9409 |
| JSON valid rate | 0,9500 | 0,9591 | 0,9591 |
| Verbatim evidence quote rate (any) | 0,8818 | 0,9545 | 0,9545 |
| Russian accuracy (`n=111`) | 0,2613 | 0,9640 | 0,9550 |
| English accuracy (`n=109`) | 0,2018 | 0,8991 | 0,9266 |
| Empty response rate | 0,0000 | 0,0000 | 0,0000 |

F1 por clase con Q8_0: `pass=0,9268`, `fail_incomplete=0,9663`, `fail_violation=0,9425`, `fail_hallucination=0,9885`, `fail_loop=0,9767`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 2,88 GB en disco y Q8_0 ocupa 4,61 GB; con overhead de contexto y KV cache (el ejemplo usa `-ctk q8_0 -ctv q8_0` con `-c 32768`) se recomienda al menos 4-6 GB de VRAM para Q4_K_M y 6-8 GB para Q8_0.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es apto para GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090; y para GPU de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6 GB o mas y con Q8_0 en tarjetas de 8 GB o mas, segun la estimacion anterior (no confirmado por el autor).
- Opciones de despliegue: llama.cpp (`llama-server`), segun el ejemplo oficial con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`. No se documentan otras opciones como vLLM, Ollama o TGI, aunque el formato GGUF es compatible con Ollama y otros runners de llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base `Ameli-4B v1.0.1-soup`, incluido en la tabla de benchmarks anterior. No se conocen modelos comparables de auditoria de trayectorias de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: el modelo esta disenado precisamente para detectar alucinaciones en trazas de agentes, pero no se documenta su propia tasa de alucinacion en las citas de evidencia; la tasa de citas verbatim validas es del 95,45 %, lo que implica que en torno al 4,5 % de las respuestas podrian no incluir una cita verificable.
- Limitaciones de contexto o idioma: solo soporta ruso e ingles; no se documenta comportamiento en otros idiomas. El contexto de 32.768 tokens aparece en el ejemplo de despliegue, no como limite oficial verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: la evaluacion se realizo sobre trazas sinteticas auditadas (`n=220`), por lo que el rendimiento en trazas reales de produccion con distribuciones distintas no esta validado. La tasa de JSON valido es del 95,91 %, lo que implica que aproximadamente 1 de cada 24 respuestas podria no ser JSON parseable y requiere manejo de errores en el pipeline. El modelo esta orientado a una tarea muy especifica de clasificacion y no debe usarse como modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
