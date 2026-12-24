# PCL-RSI-lab/Seshat-agent

## Resumen
Seshat-agent es un agente de ingenieria de software autonomo basado en un framework de mejora recursiva (Recursive Self-Improvement, RSI) llamado MetaEvo, publicado por PCL-RSI-lab. Su propuesta no es un peso de modelo convencional, sino un sistema que toma como base agentes propietarios de terceros (Kimi K3 en SWE-Bench Pro y GLM-5.3 en DeepSWE-v1.1) y los "evoluciona" mediante rondas de auto-mejora, elevando la tasa de resolucion de problemas de 57,7% a 94,94% en SWE-Bench Pro y de 59,3% a 90,3% en DeepSWE-v1.1.

El repositorio se publica bajo licencia Apache 2.0 y etiqueta transformers como libreria, pero el acceso al modelo se gestiona mediante beta privada con solicitud de correo electronico. La model card no documenta arquitectura de red, numero de parametros, longitud de contexto ni proceso de entrenamiento en sentido clasico; la informacion disponible se centra en resultados de evaluacion y en la metodologia RSI.

Es relevante ahora porque propone un paradigma alternativo al escalado de pesos: aplicar meta-knowledge y mejora iterativa sobre un agente base para obtener ganancias grandes en tareas de reparacion de repositorios (SWE-Bench), compitiendo en sus benchmarks contra sistemas como Claude Opus 5.5 o GPT-5.5. No obstante, la ausencia de especificaciones tecnicas y de verificacion independiente exige cautela al interpretar las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe un framework de agente RSI, MetaEvo; no se detalla la arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria declarada: transformers; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento
No se documenta una arquitectura neuronal concreta (transformer, MoE, SSM o hibrida). El componente descrito es MetaEvo, un framework de Recursive Self-Improvement que opera sobre un agente base externo (Kimi K3 o GLM-5.3) y aplica rondas sucesivas de auto-mejora guiadas por meta-conocimiento (meta-knowledge). El modelo se presenta como un agente de software engineering orientado a resolver problemas de repositorios en estilo SWE-Bench, SWE-Bench Pro y DeepSWE.

Tampoco hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. Como innovacion tecnica destacada se menciona unicamente la evolucion recursiva (RSI) como mecanismo para transferir ganancias entre dominios (codigo, razonamiento, ciencia y emparejamiento de patentes). No se describen tecnicas de decodificacion especulativa ni attention linear.

## Capacidades
- Resolucion de tareas de ingenieria de software en repositorios: generacion y aplicacion de parches, identificacion de fallos y reparacion de pruebas, evaluada en SWE-Bench Pro y DeepSWE-v1.1.
- Generacion de codigo y razonamiento de codigo: HumanEval, LiveCodeBench y SciCode.
- Razonamiento logico y de sentido comun: StrategyQA y LogicBench.
- Razonamiento cientifico: ScienceQA.
- Emparejamiento de patentes: PatentMatch.
- Ciberseguridad ofensiva/defensiva: CyberGym (ejecutado sobre DeepSeek V4-Pro 4-Bit).
- Soporte de agentes y razonamiento multi-paso mediante el bucle RSI de auto-mejora.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo thinking: no disponible.

## Casos de uso
- Reparacion automatizada de repositorios en CI/CD: el agente puede recibir un issue o un test fallido y producir parches; sus resultados en SWE-Bench Pro (94,94%) sugieren adecuacion para tareas de bug fixing complejas con multiples archivos.
- Replicacion de experimentos de RSI: investigadores pueden tomar un agente base como Kimi K3 o GLM-5.3 y aplicar el framework MetaEvo para medir ganancias de mejora recursiva en sus propios benchmarks.
- Generacion de parches para software legado: la capacidad de resolver 102/113 instancias en DeepSWE-v1.1 indica utilidad en tareas de reparacion de repositorios con contexto diverso.
- Evaluacion de seguridad de codigo: sobre CyberGym obtiene 80,3, lo que lo hace relevante como componente en pipelines de analisis y endurecimiento de codigo en entornos controlados.
- Analisis y emparejamiento de patentes: PatentMatch con 76,6 lo sitúa como apoyo en tareas de busqueda y comparacion de patentes.
- Razonamiento cientifico asistido: ScienceQA (98,0) y SciCode (21,2) permiten usarlo como asistente en resolucion de problemas cientificos y prototipado de codigo cientifico.
- Generacion de codigo en produccion: HumanEval (100,0) y LiveCodeBench (49,6) lo respaldan para asistencia de codigo, aunque la ausencia de datos de contexto y latencia obliga a validacion propia.

## Benchmarks y rendimiento

| Benchmark | Seshat | Mejor baseline listado | Diferencia | Notas |
|---|---:|---:|---:|---|
| SWE-Bench Pro | 95,1 | Claude Opus 5.5 (89,9) | +5,2 | Evidencia oficial de envio: 94,94% (694/731) |
| DeepSWE-v1.1 | 90,3 | GLM-5.3 zero-shot (59,3) | +31,0 | 102/113; evidencia en dataset |
| CyberGym | 80,3 | Claude Mythos (83,1) / GPT-5.5 (81,8) | −2,8 / −1,5 | MetaEvo sobre DeepSeek V4-Pro 4-Bit; base 41,2 |
| HumanEval | 100,0 | Claude Sonnet 5 (98,8) | +1,2 | |
| StrategyQA | 82,3 | Hy3 (70,1) | +12,2 | |
| LogicBench | 86,4 | Gemma 3 27B (84,0) | +2,4 | |
| LiveCodeBench | 49,6 | Doubao Seed 2.0 (41,6) | +8,0 | |
| ScienceQA | 98,0 | Doubao Seed 2.0 (97,3) | +0,7 | |
| SciCode | 21,2 | Claude Sonnet 5 (18,8) | +2,4 | |
| PatentMatch | 76,6 | Qwen3.5 27B (74,1) | +2,5 | |

Nota: todas las cifras proceden de la model card y de sus datasets de evidencia asociados; no se ha verificado de forma independiente.

## Requisitos de hardware
- VRAM para inferencia: no disponible (no se declara tamano de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; se menciona acceso mediante API key en beta privada y guia de integracion de API, pero no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota practica: al depender de un agente base externo (Kimi K3, GLM-5.3 o DeepSeek V4-Pro 4-Bit), los requisitos reales de computo vendrian determinados por ese modelo base, cuyas especificaciones no se detallan aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-Bench Pro | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Seshat (PCL-RSI-lab) | no disponible | no disponible | 94,94% (694/731) | apache-2.0 | Beta privada con solicitud por email |
| Agente Kimi K3 (baseline) | no disponible | no disponible | 57,7% | no disponible | no disponible en la informacion |
| Agente GLM-5.3 (baseline) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Claude Opus 5.5 | no disponible | no disponible | 89,9% (referencia citada) | propietaria | comercial |

## Limitaciones y advertencias
- No se publican parametros, arquitectura, contexto ni datos de entrenamiento: es imposible estimar coste de inferencia o requisitos de despliegue.
- Las mejoras se miden sobre un agente base ajeno (Kimi K3, GLM-5.3, DeepSeek V4-Pro 4-Bit): los resultados no son atribuibles por completo a un peso descargable del repositorio.
- El acceso es mediante beta privada con solicitud por correo electronico y API key; el modelo no puede utilizarse directamente desde Hugging Face.
- Las cifras proceden del autor y de sus datasets de evidencia; no se ha encontrado verificacion independiente ni publicacion revisada por pares.
- Riesgo de sobreajuste a los benchmarks de evaluacion (SWE-Bench Pro, DeepSWE), dado que las cifras reportadas son muy altas y basadas en rondas de auto-mejora sobre metricas conocidas.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del sistema.
- Aunque la licencia declarada es Apache 2.0, el acceso restringido a traves de API privada puede implicar condiciones adicionales no reflejadas en el repositorio.
- Para produccion, se recomienda evaluar el agente en el codigo propio y verificar la reproducibilidad de las cifras antes de adoptarlo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PCL-RSI-lab/Seshat-agent
- Organizacion: https://huggingface.co/PCL-RSI-lab
- Evidencia SWE-Bench Pro: https://huggingface.co/datasets/PCL-RSI-lab/SWE-Bench-Pro-Evaluation-Evidence
- Evidencia DeepSWE-v1.1: https://huggingface.co/datasets/PCL-RSI-lab/DeepSWE-v1.1-Evaluation-Evidence
- Sitio web oficial: https://seshat-ai.org/
- Guia de integracion de API: https://seshat-ai.org/api_instruct
- Contacto beta privada: seshat.ai2026@gmail.com
