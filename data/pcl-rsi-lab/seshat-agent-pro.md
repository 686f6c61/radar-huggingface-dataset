# PCL-RSI-lab/Seshat-agent-pro

## Resumen

Seshat-agent-pro es un agente de software engineering con capacidad de auto-evolución recursiva (RSI, Recursive Self-Improvement) desarrollado por PCL-RSI-lab y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se apoya en un sistema denominado MetaEvo que, según la model card, permite a un agente base mejorar su tasa de resolución de problemas de reparación de repositorios mediante rondas sucesivas de auto-mejora. La ficha corresponde al repositorio PCL-RSI-lab/Seshat-agent-pro, etiquetado como text-generation y compatible con la librería transformers.

El dato más destacado que reporta el autor es el salto de rendimiento en SWE-Bench Pro: partiendo de un agente base Kimi K3 con un 57,7 % en zero-shot, la evolución con Seshat alcanza un 94,94 % (694 de 731 instancias), lo que supone una ganancia absoluta de 37,24 puntos porcentuales. En DeepSWE-v1.1, partiendo de GLM-5.3 con un 59,3 % (67 de 113), la evolución llega al 90,3 % (102 de 113), una ganancia de 31,0 puntos. La model card indica que las versiones Seshat-agent-pro-v1 y Seshat-agent-mini-v1 se publicarían oficialmente el 12/10/2026.

No se proporcionan en la información disponible datos sobre arquitectura interna, número de parámetros, longitud de contexto, cuantizaciones ni idiomas soportados. Toda la documentación disponible se centra en el paradigma de evolución y en los resultados de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo (transformer, MoE, SSM o híbrida), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Lo que sí se documenta es el mecanismo de evolución: Seshat se presenta como un agente de RSI auto-evolutivo impulsado por MetaEvo, un sistema que aplica rondas sucesivas de auto-mejora sobre un agente base preexistente. Los resultados reportados muestran que el agente base no es un modelo propio de PCL-RSI-lab, sino que se emplean modelos de terceros como Kimi K3 y GLM-5.3 como punto de partida, sobre los que Seshat aplica su proceso de evolución.

La model card menciona etiquetas relacionadas con meta-knowledge, self-evolving y recursive-self-improvement, y describe una curva de evolución en la que el rendimiento asciende desde la línea base zero-shot hasta la puntuación final. No se detalla el algoritmo concreto de MetaEvo, ni el número de rondas de evolución, ni el coste computacional asociado. Tampoco se especifica si el resultado es un conjunto de pesos ajustados, un agente con prompts y herramientas, o una combinación de ambos.

## Capacidades

- Generación de texto orientada a tareas de ingeniería de software y reparación de repositorios.
- Agente de código con capacidad de resolver problemas de tipo SWE-Bench, SWE-Bench Pro y DeepSWE.
- Auto-evolución recursiva (RSI) mediante MetaEvo, con rondas sucesivas de mejora sobre un agente base.
- Transferencia de ganancias de RSI a otros dominios: la model card reporta mejoras en razonamiento (StrategyQA, LogicBench), ciencia (ScienceQA, SciCode), código (HumanEval, LiveCodeBench) y emparejamiento de patentes (PatentMatch).
- Capacidad de ciberseguridad evaluada en CyberGym (80,3 tras evolución sobre DeepSeek V4-Pro 4-Bit, partiendo de 41,2).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido más allá de lo que implica el propio paradigma de agente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reparación automática de repositorios (SWE-Bench Pro / DeepSWE): el modelo está diseñado específicamente para resolver instancias de reparación de código en repositorios reales, con tasas reportadas del 94,94 % y 90,3 % respectivamente, lo que lo hace adecuado para pipelines de mantenimiento automatizado de bases de código.
- Investigación en agentes auto-evolutivos: sirve como banco de pruebas para estudiar RSI, meta-conocimiento y estrategias de mejora iterativa sobre agentes base de terceros.
- Evaluación comparativa de agentes de código: al reportar resultados en múltiples benchmarks (HumanEval, LiveCodeBench, SciCode), puede emplearse como referencia en estudios comparativos de agentes de programación.
- Generación y verificación de parches: en un flujo de integración continua, un agente con estas tasas de resolución puede proponer parches que luego se validan con la suite de tests del repositorio antes de fusionar.
- Análisis de seguridad de código (CyberGym): la puntuación de 80,3 en CyberGym sugiere utilidad en tareas de identificación y reparación de vulnerabilidades, aunque la model card no detalla el protocolo.
- Razonamiento y preguntas de sentido común: los resultados en StrategyQA (82,3) y LogicBench (86,4) indican que el agente mantiene capacidades de razonamiento más allá del código, aprovechables en asistentes de análisis técnico.
- Emparejamiento de patentes (PatentMatch, 76,6): aplicable a búsqueda y comparación de documentación técnica o de propiedad intelectual, según el benchmark reportado.

## Benchmarks y rendimiento

Los datos proceden de la model card y de las figuras publicadas por el autor. Las cifras de SWE-Bench Pro y DeepSWE-v1.1 cuentan con datasets de evidencia enlazados; el resto proviene de una figura sin dataset de evidencia asociado en la información disponible.

| Benchmark | Seshat | Base (zero-shot) | Mejor baseline listado | Diferencia |
|---|---:|---:|---:|---:|
| SWE-Bench Pro | 95,1 (evidencia oficial: 94,94 %, 694/731) | Kimi K3: 57,7 % | Claude Opus 5.5: 89,9 | +5,2 |
| DeepSWE-v1.1 | 90,3 (102/113) | GLM-5.3: 59,3 % (67/113) | no disponible | +31,0 |
| CyberGym | 80,3 | DeepSeek V4-Pro 4-Bit: 41,2 | Claude Mythos: 83,1 / GPT-5.5: 81,8 | −2,8 / −1,5 |
| HumanEval | 100,0 | no disponible | Claude Sonnet 5: 98,8 | +1,2 |
| StrategyQA | 82,3 | no disponible | Hy3: 70,1 | +12,2 |
| LogicBench | 86,4 | no disponible | Gemma 3 27B: 84,0 | +2,4 |
| LiveCodeBench | 49,6 | no disponible | Doubao Seed 2.0: 41,6 | +8,0 |
| ScienceQA | 98,0 | no disponible | Doubao Seed 2.0: 97,3 | +0,7 |
| SciCode | 21,2 | no disponible | Claude Sonnet 5: 18,8 | +2,4 |
| PatentMatch | 76,6 | no disponible | Qwen3.5 27B: 74,1 | +2,5 |

Nota: la model card indica que Seshat aparece como "MetaEvo" en la figura de benchmarks multi-dominio. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La información proporcionada no incluye tamaño de parámetros ni cuantizaciones, por lo que no es posible estimar el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica library_name transformers y pipeline_tag text-generation, por lo que el despliegue esperado es vía la librería transformers. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible no permite comparar arquitecturas ni parámetros, ya que no se publican. La comparativa se limita a los baselines citados en los benchmarks de la model card.

| Modelo / sistema | Benchmark principal | Puntuación | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Seshat-agent-pro | SWE-Bench Pro | 94,94 % (694/731) | apache-2.0 | Hugging Face (PCL-RSI-lab) |
| Kimi K3 (base) | SWE-Bench Pro | 57,7 % | no disponible | no disponible |
| Claude Opus 5.5 | SWE-Bench Pro | 89,9 | no disponible | no disponible |
| GLM-5.3 (base) | DeepSWE-v1.1 | 59,3 % (67/113) | no disponible | no disponible |
| Claude Sonnet 5 | HumanEval / SciCode | 98,8 / 18,8 | no disponible | no disponible |
| Doubao Seed 2.0 | LiveCodeBench / ScienceQA | 41,6 / 97,3 | no disponible | no disponible |
| Qwen3.5 27B | PatentMatch | 74,1 | no disponible | no disponible |
| Gemma 3 27B | LogicBench | 84,0 | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados más allá de lo indicado.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- No se especifican limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La licencia es Apache 2.0, por lo que el uso comercial está permitido con las obligaciones habituales de atribución y aviso de cambios; no obstante, la model card no detalla restricciones adicionales.
- Las puntuaciones de SWE-Bench Pro y DeepSWE-v1.1 cuentan con datasets de evidencia enlazados, pero el resto de benchmarks (HumanEval, StrategyQA, LogicBench, LiveCodeBench, ScienceQA, SciCode, PatentMatch, CyberGym) provienen de una figura sin evidencia por instancia en la información disponible.
- La model card anuncia que las versiones Seshat-agent-pro-v1 y Seshat-agent-mini-v1 se publicarían oficialmente el 12/10/2026; el repositorio consultado tiene fecha de creación 2026-10-28 y actualización 2026-12-02, por lo que conviene verificar qué versión corresponde exactamente a este repositorio.
- El modelo depende de agentes base de terceros (Kimi K3, GLM-5.3, DeepSeek V4-Pro) para obtener los resultados reportados; no se aclara si el repositorio contiene pesos autónomos o únicamente artefactos de configuración del agente.
- No se documenta el coste computacional del proceso de evolución RSI, que puede ser elevado en producción.
- No hay información sobre latencia, throughput ni requisitos de hardware, lo que dificulta la planificación de despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PCL-RSI-lab/Seshat-agent-pro
- Organización: https://huggingface.co/PCL-RSI-lab
- Evidencia de evaluación SWE-Bench Pro: https://huggingface.co/datasets/PCL-RSI-lab/SWE-Bench-Pro-Evaluation-Evidence
- Evidencia de evaluación DeepSWE-v1.1: https://huggingface.co/datasets/PCL-RSI-lab/DeepSWE-v1.1-Evaluation-Evidence
- Contacto: seshat.ai2026@gmail.com
