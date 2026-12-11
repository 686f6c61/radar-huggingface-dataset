# PCL-RSI-lab/Seshat-agent

## Resumen

Seshat-agent es un agente de ingenieria de software basado en el paradigma de mejora recursiva de si mismo (RSI, por sus siglas en ingles recursive self-improvement), desarrollado por PCL-RSI-lab y publicado bajo licencia Apache 2.0. El repositorio no contiene un modelo de lenguaje entrenado desde cero, sino una configuracion de agente que se apoya en modelos base de terceros (Kimi K3 y GLM-5.3 en los experimentos reportados) y aplica un bucle de auto-evolucion denominado MetaEvo para mejorar la tasa de resolucion de tareas de reparacion de repositorios.

El resultado que justifica la publicacion es el salto de rendimiento reportado: sobre SWE-Bench Pro, el agente base Kimi K3 pasa de un 57,7 % a un 94,94 % de resolucion (694 de 731 instancias), y sobre DeepSWE-v1.1, un agente GLM-5.3 pasa del 59,3 % al 90,3 % (102 de 113). Son incrementos absolutos de 37,24 y 31,0 puntos porcentuales respectivamente, acompanados de conjuntos de datos de evidencia con parches y resultados por instancia.

La relevancia del proyecto reside en su propuesta metodologica: no se trata de un modelo mayor, sino de un procedimiento de evolucion que se transfiere entre modelos base y entre dominios (codigo, razonamiento, ciencia y emparejamiento de patentes). La model card anuncia ademas el lanzamiento de las variantes Seshat-agent-pro-v1 y Seshat-agent-mini-v1 para el 12 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente sobre modelo base de terceros (Kimi K3, GLM-5.3); no se especifica la arquitectura interna del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona DeepSeek V4-Pro 4-Bit en el contexto de CyberGym) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio etiquetado con library_name: transformers; no se detalla el formato de los artefactos) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red neuronal propia. Seshat se presenta como un agente que envuelve un modelo base (Kimi K3 o GLM-5.3 en los experimentos publicados) y aplica un proceso de evolucion recursiva denominado MetaEvo. El mecanismo consiste en rondas sucesivas de auto-mejora sobre el agente, de modo que la politica del agente se refina a partir de su propio desempeno en las tareas de evaluacion. La model card incluye una curva de evolucion que muestra la trayectoria desde la linea base zero-shot hasta el rendimiento final, con lineas de referencia de otros sistemas.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el algoritmo concreto de MetaEvo (busqueda, destilacion, memoria de experiencias o combinacion de varios). La evidencia empirica se limita a los resultados de evaluacion por instancia publicados en los dos conjuntos de datos de evidencia enlazados.

## Capacidades

- Reparacion de repositorios de software: resolucion de issues reales sobre bases de codigo, medida con SWE-Bench Pro y DeepSWE-v1.1.
- Razonamiento de multiples pasos orientado a agentes: el paradigma RSI implica planificacion y refinamiento iterativo de la solucion.
- Generacion y edicion de codigo, con resultados reportados en HumanEval (100,0) y LiveCodeBench (49,6).
- Razonamiento logico y estrategico: StrategyQA (82,3) y LogicBench (86,4).
- Razonamiento cientifico: ScienceQA (98,0) y SciCode (21,2).
- Ciberseguridad: CyberGym (80,3) sobre DeepSeek V4-Pro 4-Bit.
- Emparejamiento de patentes: PatentMatch (76,6).
- Transferencia de mejoras entre modelos base distintos (Kimi K3 y GLM-5.3) y entre dominios.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reparacion automatizada de issues en repositorios de produccion: el agente recibe un issue y el arbol del repositorio, genera un parche y lo valida contra la suite de tests; los resultados reportados en SWE-Bench Pro (94,94 %) lo situan como candidato para triaje y resolucion de incidencias de baja y media complejidad con supervision humana.
- Integracion en pipelines de CI/CD: dado su enfoque en parches verificables, puede ejecutarse como paso de correccion automatica tras fallos de test, con el parche propuesto sometido a revision antes de fusion.
- Migracion y refactorizacion de codigo a gran escala: la capacidad de razonar sobre repositorios completos y de iterar sobre su propia solucion encaja con tareas de actualizacion de dependencias o cambios de API repetidos.
- Investigacion en agentes auto-evolutivos: el repositorio y los conjuntos de evidencia permiten reproducir el bucle MetaEvo y estudiar la transferencia de mejoras entre modelos base.
- Auditoria de seguridad de codigo: el resultado en CyberGym (80,3) sugiere utilidad en deteccion y explotacion controlada de vulnerabilidades dentro de programas de bug bounty o pruebas de penetracion autorizadas.
- Analisis de literatura cientifica y tecnica: los resultados en ScienceQA y SciCode permiten su uso en asistentes de revision de experimentos y verificacion de calculos cientificos.
- Busqueda y comparacion de patentes: PatentMatch (76,6) lo hace adecuado para tareas de emparejamiento entre reivindicaciones y documentos tecnicos en departamentos de propiedad intelectual.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Benchmark | Seshat | Base zero-shot | Mejor linea base comparada | Diferencia |
|---|---:|---:|---:|---:|
| SWE-Bench Pro | 95,1 (evidencia oficial 94,94 %, 694/731) | 57,7 (Kimi K3) | Claude Opus 5.5 (89,9) | +5,2 |
| DeepSWE-v1.1 | 90,3 (102/113) | 59,3 (GLM-5.3, 67/113) | no disponible | +31,0 |
| CyberGym | 80,3 | 41,2 (DeepSeek V4-Pro 4-Bit) | Claude Mythos (83,1) | -2,8 |
| HumanEval | 100,0 | no disponible | Claude Sonnet 5 (98,8) | +1,2 |
| StrategyQA | 82,3 | no disponible | Hy3 (70,1) | +12,2 |
| LogicBench | 86,4 | no disponible | Gemma 3 27B (84,0) | +2,4 |
| LiveCodeBench | 49,6 | no disponible | Doubao Seed 2.0 (41,6) | +8,0 |
| ScienceQA | 98,0 | no disponible | Doubao Seed 2.0 (97,3) | +0,7 |
| SciCode | 21,2 | no disponible | Claude Sonnet 5 (18,8) | +2,4 |
| PatentMatch | 76,6 | no disponible | Qwen3.5 27B (74,1) | +2,5 |

Nota: la model card declara el puesto numero 1 en HumanEval, StrategyQA, LogicBench, LiveCodeBench, ScienceQA, SciCode y PatentMatch dentro del conjunto de sistemas comparados. No se aportan detalles sobre el protocolo de evaluacion de estos benchmarks auxiliares ni sobre el numero de ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al depender de modelos base de terceros (Kimi K3, GLM-5.3), los requisitos vienen determinados por el modelo base elegido y su cuantizacion, no por el agente.
- GPU recomendadas: no disponible para el agente; para los modelos base se desconoce el tamano, por lo que no puede estimarse.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio esta etiquetado como compatible con endpoints (endpoints_compatible) y con library_name transformers; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Cabe esperar una latencia superior a la de una inferencia simple, dado que el bucle de agente implica multiples pasos por tarea, pero no se aportan mediciones.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | SWE-Bench Pro | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Seshat-agent | Agente RSI sobre modelo base | no disponible | no disponible | 94,94 % (694/731) | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 | Modelo propietario | no disponible | no disponible | 89,9 | Propietaria | API |
| Claude Mythos | Modelo propietario | no disponible | no disponible | no disponible (CyberGym 83,1) | Propietaria | API |
| GPT-5.5 | Modelo propietario | no disponible | no disponible | no disponible (CyberGym 81,8) | Propietaria | API |
| Kimi K3 (base) | Modelo base | no disponible | no disponible | 57,7 | no disponible | no disponible |
| GLM-5.3 (base) | Modelo base | no disponible | no disponible | no disponible (DeepSWE 59,3) | no disponible | no disponible |

La comparacion es incompleta porque la informacion proporcionada no incluye parametros, contexto ni condiciones de licencia de los sistemas de referencia. La ventaja declarada frente a Claude Opus 5.5 en SWE-Bench Pro es de 5,2 puntos, mientras que en CyberGym Seshat queda por detras de Claude Mythos y GPT-5.5.

## Limitaciones y advertencias

- Los resultados proceden de la propia model card y de conjuntos de evidencia publicados por el mismo laboratorio; no se ha identificado una evaluacion independiente.
- El repositorio tiene 0 descargas y 21 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- El modelo se apoya en modelos base de terceros (Kimi K3, GLM-5.3) cuyas condiciones de licencia y disponibilidad no se detallan; el uso comercial del agente puede quedar condicionado por dichos modelos base.
- No se especifican sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez o seguridad.
- Riesgo de alucinacion inherente a los agentes de codigo: los parches generados deben validarse con tests y revision humana antes de aplicarse en produccion.
- La curva de evolucion y las cifras de benchmarks auxiliares (HumanEval, StrategyQA, LogicBench, etc.) no van acompanadas de protocolo de evaluacion ni de numero de ejecuciones, por lo que su reproducibilidad es limitada.
- Las variantes pro y mini estan anunciadas para el 12 de octubre de 2026; hasta esa fecha la informacion sobre la version estable es parcial.
- No se declaran capacidades multilingues ni limites de contexto, lo que impide garantizar su comportamiento fuera del ingles tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PCL-RSI-lab/Seshat-agent
- Organizacion: https://huggingface.co/PCL-RSI-lab
- Evidencia de evaluacion SWE-Bench Pro: https://huggingface.co/datasets/PCL-RSI-lab/SWE-Bench-Pro-Evaluation-Evidence
- Evidencia de evaluacion DeepSWE-v1.1: https://huggingface.co/datasets/PCL-RSI-lab/DeepSWE-v1.1-Evaluation-Evidence
- Contacto: seshat.ai2026@gmail.com
