# PCL-RSI-lab/Seshat-agent-pro

## Resumen
Seshat-agent-pro (también referido en su model card como Seshat-Engineer-Pro-v1) es un agente de software autoevolutivo desarrollado por PCL-RSI-lab, construido sobre el framework MetaEvo de mejora recursiva (Recursive Self-Improvement, RSI). Su propuesta no es tanto un modelo base propio comme un sistema que evoluciona agentes de codigo existentes (los datos citan Kimi K3, GLM-5.3 y DeepSeek V4-Pro 4-Bit como bases) mediante rondas iterativas de auto-mejora hasta elevar de forma sustancial sus tasas de resolucion en tareas reales de reparacion de repositorios.

La afirmacion central de la model card es un salto de 57.7% a 94.94% (694/731) en SWE-Bench Pro partiendo de Kimi K3, y de 59.3% (67/113) a 90.3% (102/113) en DeepSWE-v1.1 partiendo de GLM-5.3. El autor publica datasets de evidencia con parches y resultados por instancia para respaldar ambas cifras. La licencia declarada en el repositorio es Apache 2.0, pero el acceso real al modelo se presenta como beta privada con solicitud por correo y entrega de API key, lo que introduce una discrepancia relevante entre la licencia publicada y el mecanismo de acceso.

La información disponible en el repositorio no incluye datos de arquitectura, parametros, contexto ni cuantizaciones del propio modelo: la ficha debe leerse con esa limitacion, especialmente porque las puntuaciones reportadas proceden de configuraciones con modelos base de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura del modelo; se menciona un marco RSI llamado MetaEvo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se cita un modelo base "DeepSeek V4-Pro 4-Bit" en un benchmark, no cuantizaciones del propio Seshat) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (declarada en el repositorio); acceso por beta privada con solicitud por correo |
| Formato de pesos | No disponible (el repositorio declara `transformers` como librería, sin detallar si hay safetensors, GGUF u otros) |

## Arquitectura y entrenamiento
La model card no aporta detalles de arquitectura (transformer, MoE, SSM o hibrida), numero de tokens de entrenamiento, composicion de datos ni si se emplearon RLHF o DPO. Lo que si describe es el mecanismo: un framework de Recursive Self-Improvement denominado MetaEvo que, aplicado a un agente base ya existente, itera sobre su propio comportamiento para incrementar la tasa de resolucion de tareas. Las bases citadas son Kimi K3 (SWE-Bench Pro) y GLM-5.3 (DeepSWE-v1.1), con un tercer resultado sobre DeepSeek V4-Pro 4-Bit en CyberGym (41.2 -> 80.3). Esto indica que el sistema se acopla a modelos de terceros en lugar de exponer unos pesos base propios, extremo que la documentacion no aclara.

No se publican hiperparametros, numero de rondas de evolucion, presupuesto de computo, ni detalles de la funcion de recompensa o del bucle de auto-mejora. La curva de evolucion se muestra solo como imagen, sin datos numericos por ronda mas alla del punto inicial y el final. Tampoco se especifica si las mejoras se materializan como pesos actualizados, como memoria externa o como politicas de agente (prompts, herramientas, heuristica de descomposicion), lo que condiciona la reproducibilidad.

## Capacidades
- Reparacion de repositorios y resolucion de issues en estilo SWE-Bench: la evidencia publicada corresponde a parches y resultados por instancia.
- Agente de codigo con razonamiento iterativo multi-paso (bucle de auto-mejora RSI).
- Generacion de codigo (HumanEval 100.0 reportado en la figura de la model card) y tareas de programacion competitiva (LiveCodeBench 49.6).
- Razonamiento logico y sentido comun (StrategyQA 82.3, LogicBench 86.4).
- Razonamiento cientifico y resolucion de problemas cientificos (ScienceQA 98.0, SciCode 21.2).
- Coincidencia de patentes (PatentMatch 76.6).
- Ciberseguridad ofensiva/defensiva evaluada en CyberGym (80.3).
- Soporte de function calling y tool calling: no documentado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento extendido y etiquetas de razonamiento: no documentado en la informacion disponible.

## Casos de uso
- Reparacion automatizada de issues en repositorios grandes: el modelo esta orientado y evaluado en tareas de tipo SWE-Bench Pro y DeepSWE, donde se le pide generar parches que superen los tests de un proyecto real. Es el escenario mas cercano a su validacion empirica.
- Mantenimiento de codigo heredado en pipelines internos: permite encadenar rondas de auto-mejora sobre un agente base para atacar deuda tecnica repetitiva, comprobando cada candidato a parche contra la suite de tests antes de aceptarlo.
- Integracion en CI/CD como agente de correccion de fallos: colocado tras un fallo de build o de test, el agente propone un parche y re-ejecuta la validacion, aprovechando su bucle iterativo.
- Investigacion en agentes de auto-mejora (RSI): su uso declarado principal es la investigacion academica sobre agentes autoevolutivos; encaja en estudios que comparan estrategias de auto-mejora sobre un mismo modelo base.
- Auditoria de ciberseguridad sobre codebases propios: los resultados en CyberGym sugieren capacidad para tareas de deteccion y explotacion controlada, aplicables a pruebas de penetracion internas con supervision humana.
- Asistencia a analisis y clasificacion cientifica de documentos: los resultados en ScienceQA y SciCode indican capacidad de razonamiento cientifico, util por ejemplo para triaje de publicaciones o cuestionarios tecnicos.
- Busqueda de similitud en propiedad intelectual: el resultado en PatentMatch (76.6) apunta a un escenario de cotejo de patentes y reivindicaciones.

Nota: dado que el acceso es por beta privada y no se publican requisitos de contexto o latencia, estos casos deben considerarse planteamientos de uso, no capacidades verificadas por terceros.

## Benchmarks y rendimiento

Los datos siguientes proceden integramente de la model card y de las figuras adjuntas; no se dispone de reproduccion independiente.

| Benchmark | Seshat | Base de partida | Mejor baseline listado | Diferencia |
|---|---:|---|---:|---:|
| SWE-Bench Pro | 95.1 (evidencia oficial: 94.94%, 694/731) | Kimi K3: 57.7% (57.0 en la figura) | Claude Opus 5.5: 89.9 | +5.2 |
| DeepSWE-v1.1 | 90.3 (102/113) | GLM-5.3: 59.3% (67/113) | no disponible en la tabla | +31.0 puntos |
| CyberGym | 80.3 | DeepSeek V4-Pro 4-Bit: 41.2 | Claude Mythos: 83.1 / GPT-5.5: 81.8 | -2.8 / -1.5 |
| HumanEval | 100.0 | no disponible | Claude Sonnet 5: 98.8 | +1.2 |
| StrategyQA | 82.3 | no disponible | Hy3: 70.1 | +12.2 |
| LogicBench | 86.4 | no disponible | Gemma 3 27B: 84.0 | +2.4 |
| LiveCodeBench | 49.6 | no disponible | Doubao Seed 2.0: 41.6 | +8.0 |
| ScienceQA | 98.0 | no disponible | Doubao Seed 2.0: 97.3 | +0.7 |
| SciCode | 21.2 | no disponible | Claude Sonnet 5: 18.8 | +2.4 |
| PatentMatch | 76.6 | no disponible | Qwen3.5 27B: 74.1 | +2.5 |

Ganancia absoluta declarada: +37.24 puntos en SWE-Bench Pro y +31.0 puntos en DeepSWE-v1.1. El autor publica datasets de evidencia (SWE-Bench-Pro-Evaluation-Evidence y DeepSWE-v1.1-Evaluation-Evidence) con parches y resultados por instancia, lo que al menos permite auditar los resultados. No se aportan datos de MMLU, GSM8K ni de evaluaciones de seguridad estandar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. La model card no declara parametros; las cifras dependen enteramente del modelo base elegido (Kimi K3, GLM-5.3 o DeepSeek V4-Pro 4-Bit).
- GPU recomendadas: no disponibles. Todo indica que, al apoyarse en estos modelos base de gran escala, la inferencia en configuraciones plenas no es viable en hardware de consumo.
- Cabida en GPU de consumo: no disponible en la informacion proporcionada; ninguno de los modelos base citados es de tamano de consumo.
- Opciones de despliegue: el repositorio declara `transformers` y `endpoints_compatible`, ademas de acceso via API en los endpoints de la web del autor (seshat-ai.org/api_instruct). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una ficha tecnica de Seshat que permita compararla en parametros, contexto o licencias con modelos de codigo consolidados. La comparacion disponible es indirecta, tomando los baselines que la propia model card lista en sus tablas.

| Sistema | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Seshat-agent-pro | Agente RSI sobre modelos base de terceros | no disponible | Apache 2.0 declarada, beta privada efectiva | Solicitud por correo, API key |
| Kimi K3 | Modelo base empleado en SWE-Bench Pro | no disponible en la ficha | no disponible | no disponible |
| GLM-5.3 | Modelo base empleado en DeepSWE-v1.1 | no disponible en la ficha | no disponible | no disponible |
| Claude Opus 5.5 | Baseline en SWE-Bench Pro (89.9) | no disponible en la ficha | propietaria | accesible por API |

Conviene matizar la comparacion: los resultados de Seshat en SWE-Bench Pro y DeepSWE se obtienen sobre un modelo base concreto, por lo que la comparacion con "Claude Opus 5.5" o "Claude Sonnet 5" no es una comparacion modelo contra modelo puro, sino de un sistema agente anclado en un base externo frente a otro sistema. La atribucion del rendimiento entre el base y el componente MetaEvo no es separable con la documentacion publicada.

## Limitaciones y advertencias
- Discrepancia de acceso: la licencia declarada es Apache 2.0, pero la model card invita a solicitar acceso a una beta privada por correo con afiliacion y cargo, y a recibir una API key tras revision. La disponibilidad real de los pesos no esta confirmada, lo que puede limitar el uso comercial efectivo y la reproducibilidad.
- Ausencia de ficha tecnica: no se publican parametros, contexto, cuantizaciones ni datos de entrenamiento del modelo, por lo que no es posible verificar la validez interna de las cifras de rendimiento ni las condiciones de uso.
- Reclamos no verificados de forma independiente: las mejoras de +37 y +31 puntos porcentuales provienen de la propia organizacion; no constan evaluaciones de terceros ni sobre versiones abiertas del sistema.
- Riesgo de sobreajuste al benchmark: un salto de 57.7% a 94.94% en SWE-Bench Pro merece cautela; puede derivar de un bucle de auto-mejora fuertemente optimizado contra las señales de evaluacion (instancias, tests) y no necesariamente transferir a tareas nuevas.
- Rendimiento por debajo de los mejores baselines en CyberGym (80.3 frente a 83.1), lo que indica que la superioridad declarada no es uniforme en todos los dominios evaluados.
- Idiomas: no disponibles; no se documenta soporte multilingue ni calidad en español.
- Alucinacion y seguridad: no hay datos sobre tasas de alucinacion ni evaluaciones de seguridad en tareas de ciberseguridad (el uso ofensivo de un agente evaluado en CyberGym requiere supervision).
- Dependencia de modelos base de terceros: el rendimiento depende de Kimi K3, GLM-5.3 u otros modelos; cualquier limitacion de los bases (ventana de contexto, seguridad) traslada al agente.
- Nomenclatura inconsistente: el repositorio se llama Seshat-agent-pro, la model card habla de Seshat-Engineer-Pro-v1 y de Seshat a secas; esto complica trazar versiones y resultados concretos.
- Datos del repositorio: el modelo figura con 0 descargas en el momento de la consulta, y la fecha de actualizacion del repositorio es de finales de 2026; el numero de likes (21) es bajo, indicio de poca validacion por parte de la comunidad.
- Uso de evidencia por instancia: se recomienda auditar los datasets de evidencia publicados antes de aceptar los resultados, en especial en ausencia de reproduccion independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PCL-RSI-lab/Seshat-agent-pro
- Organizacion: https://huggingface.co/PCL-RSI-lab
- Dataset de evidencia SWE-Bench Pro: https://huggingface.co/datasets/PCL-RSI-lab/SWE-Bench-Pro-Evaluation-Evidence
- Dataset de evidencia DeepSWE-v1.1: https://huggingface.co/datasets/PCL-RSI-lab/DeepSWE-v1.1-Evaluation-Evidence
- Web oficial: https://seshat-ai.org/
- Guia de integracion de API: https://seshat-ai.org/api_instruct
- Contacto de la beta: seshat.ai2026@gmail.com
- Curva de evolucion (imagen): https://cdn-uploads.huggingface.co/production/uploads/642d1708c5f19fe0da06b4b7/ERQmh_hqVkZLK0gAzqdD0.png
- Figura de benchmarks multi-dominio: https://cdn-uploads.huggingface.co/production/uploads/642d1708c5f19fe0da06b4b7/JJ-WV3STxuOwyaelnTOti.png
