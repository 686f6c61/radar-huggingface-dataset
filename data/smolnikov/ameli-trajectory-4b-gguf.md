# smolnikov/Ameli-Trajectory-4B-GGUF

## Resumen

Ameli-Trajectory-4B-GGUF es la version cuantizada en formato GGUF del modelo Ameli-Trajectory-4B v1.0, un auditor de trayectorias de agentes de IA desarrollado por Smolnikov Research. El modelo recibe registros de agentes multi-turno (historial de conversacion, llamadas a herramientas, respuestas de herramientas y salida final) y emite un veredicto estricto en JSON acompanado de citas textuales de evidencia en formato `[S#]`. Su proposito es automatizar la evaluacion y el triaje de trazas de agentes en pipelines de control de calidad.

Se trata de un modelo de 4.326.350.848 parametros (etiquetado como 4B) con soporte bilingue ruso-ingles, entrenado sobre trazas sinteticas auditadas de RU/EN con verificacion de spans textuales. El repositorio publica dos cuantizaciones: Q4_K_M (2,88 GB) y Q8_0 (4,61 GB), ambas calibradas con imatrix y con 15 tensores MTP nativos preservados.

Su relevancia radica en la mejora reportada frente al modelo base: en una evaluacion balanceada RU/EN de 220 muestras, el macro F1 pasa de 0,3316 a 0,9510 (Q4_K_M) y 0,9602 (Q8_0), con una tasa de validez JSON del 95,91% y una tasa de citas textuales de evidencia del 95,45%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona la preservacion de 15 tensores MTP nativos, sin detalle de la arquitectura base) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (mencionada en el comando de ejemplo `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (ambas con calibracion imatrix) |
| Idiomas soportados | ruso, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer base ni el numero exacto de capas o dimensiones. Si se indica que el modelo procede de la linea Ameli (modelos agenticos multimodales rusos) y que las cuantizaciones GGUF conservan 15 tensores MTP nativos (`Native MTP 15 tensors preserved`), lo que apunta a una arquitectura con prediccion multi-token. El prompt de ejemplo utiliza `--reasoning-format deepseek`, compatible con salida por etiquetas think.

El entrenamiento se realizo estrictamente sobre trazas multi-turno sinteticas auditadas en ruso e ingles, con verificacion de spans textuales y explicitamente sin datos confidenciales ni de clientes (`0 confidential or customer data`). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. El modelo se presenta como una derivacion especializada del base Ameli-4B v1.0.1-soup.

## Capacidades

- Auditoria de trayectorias de agentes multi-turno: evalua historial de conversacion, llamadas a herramientas, respuestas de herramientas y salida final.
- Clasificacion en cinco categorias con veredicto estricto: `pass`, `fail_incomplete`, `fail_violation`, `fail_hallucination` y `fail_loop`.
- Emision de salida JSON estricta con citas textuales de evidencia verbatim en formato `[S#]`.
- Soporte bilingue ruso e ingles con rendimiento comparable en ambos idiomas (exactitud RU 0,9640 y EN 0,8991 en Q4_K_M).
- Generacion de texto conversacional y capacidad de razonamiento mediante etiquetas think (formato de razonamiento deepseek).
- Capacidades de codigo e instrucciones generales parcialmente retenidas tras el ajuste (HumanEval 76,8%, IFEval 69,69% estricto).

## Casos de uso

- Control de calidad de agentes en pipelines CI: el modelo puede ejecutarse en cada regresion para verificar que las trazas de un agente superan los criterios de exito, fallo o bucle antes de desplegar cambios en produccion.
- Triaje automatizado de trazas: dado un lote de logs de agentes, el modelo clasifica cada traza en una de las cinco categorias y devuelve citas `[S#]` que permiten localizar el turno exacto donde se produjo el fallo.
- Deteccion de alucinaciones con evidencia verificable: la tasa del 95,45% de citas verbatim permite auditar manualmente solo las trazas marcadas como `fail_hallucination` en lugar de revisar todos los logs.
- Evaluacion de agentes en entornos de investigacion: con contexto de 32.768 tokens puede procesar conversaciones largas con multiples llamadas a herramientas en una sola pasada.
- Monitorizacion de sistemas en produccion con GPU de consumo: las cuantizaciones Q4_K_M (2,88 GB) y Q8_0 (4,61 GB) permiten desplegar el auditor en estaciones locales o servidores modestos, sin dependencia de servicios en la nube.
- Generacion de informes estructurados para dashboards: la salida JSON validada al 95,91% puede consumirse directamente como fuente de metricas agregadas sobre la calidad de las trayectorias de multiples agentes.
- Evaluacion comparativa de versiones de agentes: los resultados por clase (F1 de 0,9268 en `pass` a 0,9885 en `fail_hallucination`) sirven como base para comparar configuraciones de un mismo agente en pruebas A/B.

## Benchmarks y rendimiento

Evaluacion en conjunto retenido balanceado RU/EN (`n=220`) frente al modelo base `Ameli-4B v1.0.1-soup`:

| Metrica | Base `Ameli-4B v1.0.1-soup` | `Q4_K_M` (2,88 GB) | `Q8_0` (4,61 GB) |
|---|---:|---:|---:|
| Macro F1 (5 clases) | 0,3316 | 0,9510 | 0,9602 |
| Exactitud del veredicto | 0,2318 | 0,9318 | 0,9409 |
| Tasa de JSON valido | 0,9500 | 0,9591 | 0,9591 |
| Tasa de cita verbatim (cualquiera) | 0,8818 | 0,9545 | 0,9545 |
| Exactitud en ruso (`n=111`) | 0,2613 | 0,9640 | 0,9550 |
| Exactitud en ingles (`n=109`) | 0,2018 | 0,8991 | 0,9266 |
| Tasa de respuesta vacia | 0,0000 | 0,0000 | 0,0000 |

F1 por clase con Q8_0: `pass=0,9268`, `fail_incomplete=0,9663`, `fail_violation=0,9425`, `fail_hallucination=0,9885`, `fail_loop=0,9767`.

Retencion de benchmarks generales (Q4_K_M, 2x Tesla T4, llama.cpp b12847, temperatura 0,0):

| Suite | Base `Ameli-4B v1.0.1-soup` | `Ameli-Trajectory-4B` Q4_K_M | Notas |
|---|---:|---:|---|
| IFEval (P / I Strict) | 75,60% / 81,29% (vacios=22) | 69,69% / 77,70% (vacios=12) | Loose 72,27% / 79,86%, raw_think=0 |
| IFBench (P / I Strict) | 22,00% / 22,97% (vacios=57) | 24,00% / 25,29% (vacios=26) | +2,00 / +2,32 puntos porcentuales vs base |
| HumanEval / HE+ | 81,1% / 75,0% (vacios=5) | 76,8% / 73,2% (vacios=5) | Retencion limpia en programacion (rc=1074) |

## Requisitos de hardware

- VRAM estimada: alrededor de 3 a 3,5 GB para Q4_K_M (pesos de 2,88 GB mas KV cache) y alrededor de 5 a 5,5 GB para Q8_0 (pesos de 4,61 GB mas KV cache).
- Despliegue evaluado por el autor: 2x Tesla T4 con llama.cpp b12847, `max_tokens=8192/4096` y formato de razonamiento deepseek.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4070, RTX 4090, etc.) y con 8 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (comando `llama-server` documentado) y, por formato GGUF, compatible con Ollama y llama-cpp-python; el tag de metadatos indica `endpoints_compatible`.
- Configuracion recomendada en la model card: `-c 32768 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento principal | Licencia | Formato |
|---|---:|---:|---|---|---|
| Ameli-Trajectory-4B-GGUF (Q8_0) | 4,33B | 32.768 | Macro F1 0,9602 en auditoria de trayectorias | Apache 2.0 | GGUF |
| Ameli-4B v1.0.1-soup | no disponible | no disponible | Macro F1 0,3316 en la misma tarea de auditoria; HumanEval 81,1% | no disponible | no disponible |
| Alternativas especificas de auditoria de trayectorias de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos de la misma categoria (auditoria estructurada de trazas de agentes) con los que comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan en la informacion disponible; el entrenamiento solo con trazas sinteticas RU/EN puede no reflejar la distribucion real de logs en produccion.
- Riesgo de alucinacion: reducido en la tarea de auditoria (F1 de 0,9885 en la clase `fail_hallucination`), pero no se han publicado evaluaciones fuera del dominio de trazas de agentes.
- Limitaciones de idioma: el modelo solo esta validado para ruso e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Restriccion de dominio: el ajuste degrade ligeramente capacidades generales (IFEval de 75,60% a 69,69% en P strict; HumanEval de 81,1% a 76,8%), por lo que no conviene usarlo como modelo general.
- Salida JSON: la tasa de validez es del 95,91%, lo que implica que aproximadamente 4 de cada 100 respuestas pueden requerir reparacion o reintento.
- Licencia: Apache 2.0, permite uso comercial, pero deben respetarse las condiciones del fichero `NOTICE` incluido en el repositorio.
- Dependencia de formato de razonamiento: el prompt de ejemplo usa `--reasoning-format deepseek`; sin este ajuste el comportamiento puede variar.
- En los datos de benchmarks aparecen metricas de truncamiento (por ejemplo `trunc=52` en IFBench), lo que sugiere que algunas respuestas se cortan antes de completarse.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF
- Coleccion de la linea Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Repositorio Hub del autor: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
