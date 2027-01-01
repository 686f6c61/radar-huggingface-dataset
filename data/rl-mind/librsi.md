# RL-MIND/LibRSI

## Resumen

LibRSI no es un modelo de lenguajes: es un framework de código abierto en Python para comparar métodos de mejora recursiva (recursive self-improvement, RSI) en agentes de IA bajo un protocolo de evaluación común. Lo desarrollan RL-MIND en colaboración con la Universidad de Nankín (Nanjing University) y Ant Group, y se distribuye bajo licencia Apache 2.0.

El framework fija el «driving model», las particiones de tareas y la regla de aceptación dentro de cada comparación, de modo que las diferencias observadas entre métodos se atribuyan al método evaluado y no a variaciones del modelo base o del criterio de selección. LibRSI contempla tres tipos de actualización por ronda (datos, hiperparámetros y harness del agente) con presupuestos homogéneos por tipo.

Es relevante ahora porque el interés en agentes que se auto-mejoran exige comparativas reproducibles, y LibRSI es una de las primeras propuestas públicas que integra métodos publicados en conferencias (Re-ReST, ToolGrad, LLAMBO, DynMeanBO, GEPA, ACE) bajo un mismo runtime controller que registra cada decisión, checkpoint y resultado de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (framework en Python; orquesta modelos LLM externos, con soporte mencionado para Qwen) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la distribución es código Python, no pesos) |

## Arquitectura y entrenamiento

LibRSI no entrena un modelo propio; define una arquitectura de evaluación compuesta por tres capas. Primero, la *method interface*: cada método propone un agente completo (o se abstiene) a partir de las tareas de la partición Improvement y la experiencia previa. Segundo, un *runtime controller* que enfrenta al candidato y al padre en las mismas tareas de validación y solo sustituye al padre si el candidato corrige más fallos de los que introduce. Tercero, unos servicios compartidos (herramientas de entrenamiento y adaptadores de benchmark) que registran cada decisión en un run log asociado a su checkpoint, harness y resultados de tarea.

Los métodos soportados se agrupan en dos vías. La modelo-lado (model-side) modifica los pesos con el harness fijo: Re-ReST y ToolGrad para datos de entrenamiento, y LLAMBO y DynMeanBO para búsqueda de hiperparámetros. La harness-lado modifica instrucciones, uso de herramientas, flujos de trabajo y memoria sin tocar los pesos: GEPA, un baseline externo denominado Meta-Harness y ACE. Los presupuestos por ronda son discretos y comparables: 128 ejemplos verificados (vía datos), hasta seis recetas de entrenamiento (vía hiperparámetros) y hasta 256 ejecuciones de tarea en la partición Improvement (vía harness). La partición Test se mide únicamente al inicio y tras cada versión retenida, sin participar en búsqueda ni selección.

## Capacidades

- Evaluación reproducible de métodos de self-improvement agentico bajo un protocolo único (mismo driving model, mismas particiones, misma regla de aceptación).
- Optimización de datos de entrenamiento: integración de Re-ReST y ToolGrad como métodos de generación y curación de ejemplos.
- Optimización de hiperparámetros: LLAMBO (Bayesian optimization con LLM) y DynMeanBO (BO con decaimiento dinámico de la media a partir de priors expertos).
- Optimización del harness del agente: GEPA, Meta-Harness y ACE modifican instrucciones, herramientas, flujos y memoria.
- Control de presupuesto por tipo de actualización (128 ejemplos, 6 trials, 256 ejecuciones).
- Runtime controller con criterio de aceptación y aborto controlado (abstain) del método candidato.
- Trazabilidad completa: run log que enlaza decisiones con checkpoints, harness y resultados.
- Soporte mencionado de modelos Qwen (tag `qwen`).
- Evaluación multi-benchmark con adaptadores de benchmark compartidos.

## Casos de uso

- Investigación comparativa de métodos de RSI: reconstruir una comparación justa entre Re-ReST, ToolGrad, GEPA, ACE y otros bajo el mismo driving model, eliminando la variabilidad que provoca cambiar modelo o criterio de aceptación entre rondas.
- Ingeniería de harness de agentes: iterar sobre instrucciones, definiciones de herramientas y flujos de trabajo sin reentrenar el modelo base, usando la partición Improvement con presupuesto acotado a 256 ejecuciones.
- Selección de hiperparámetros para fine-tuning de agentes: aplicar LLAMBO o DynMeanBO sobre un pool de datos fijo para elegir la receta de entrenamiento a partir de los resultados de validación.
- Curación de datasets de uso de herramienta: emplear ToolGrad para generar datos de tool-use de manera eficiente antes de incorporarlos al pool de entrenamiento.
- Auditoría de agentes auto-mejorados en producción: revisar el run log para reconstruir por qué una versión se adoptó, qué fallos corrigió y cuántos introdujo en validación.
- Reproducibilidad de investigación: digitalizar el benchmark de RSI con particiones, presupuestos y reglas explícitas, de modo que terceros puedan reproducir la curva de mejora ronda a ronda.
- Fijación de reglas de aceptación en pipelines internos: usar el runtime controller como patrón de despliegue seguro (adoptar solo si las tareas de validación regresan a menos fallos de los introducidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al tratarse de un framework de orquestación (código Python), no impone VRAM propia; los requisitos dependen del driving model escogido (por ejemplo, un modelo de la familia Qwen).
- Para el modelo base: la VRAM depende del tamaño y de la cuantización elegida, que no se especifica en la información disponible.
- No hay GPU recomendadas en la información disponible.
- No hay datos sobre capacidad en GPU de consumo en la información disponible.
- Vías de despliegue: el repositorio en GitHub (https://github.com/RL-MIND/LibRSI) y la documentación de Quickstart son las referencias; no se mencionan integraciones concretas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada; LibRSI es un framework, no un modelo, y la model card no ofrece comparativa con otros frameworks de evaluación de RSI.

## Limitaciones y advertencias

- LibRSI no es un modelo entrenado: no debe confundirse con un LLM ni evaluarse con métricas de modelo.
- El repositorio tiene 0 descargas y 5 likes en el momento de consulta; no hay evidencia pública de adopción.
- No se informa sobre sesgos del propio framework ni sobre sesgos del modelo subyacente, que dependerán del driving model elegido.
- Riesgo de alucinación: no aplica a LibRSI como código, pero sí al driving model; la regla de aceptación reduce (no elimina) el riesgo de adoptar candidatos sobreajustados a la partición de validación.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin grandes restricciones; se debe revisar la licencia de cada método soportado que se ata desde los papers y sus repositorios.
- El lenguaje de la documentación es inglés (con README en chino simplificado); no hay traducción al castellano.
- Suposición importante: la partición Test queda fuera del bucle de búsqueda, pero la generalización a dominios distintos del benchmark no está garantizada.
- No hay información sobre versionado, estabilidad de la API ni compatibilidad de versiones de Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-MIND/LibRSI
- Repositorio GitHub: https://github.com/RL-MIND/LibRSI
- README en chino simplificado: https://github.com/RL-MIND/LibRSI/blob/main/README.zh-CN.md
- Re-ReST (EMNLP 2024): https://aclanthology.org/2024.emnlp-main.861/
- ToolGrad (Findings of ACL 2026): https://aclanthology.org/2026.findings-acl.950/
- LLAMBO (ICLR 2024): https://proceedings.iclr.cc/paper_files/paper/2024/hash/84b8d9fcb4e262fcd429544697e1e720-Abstract-Conference.html
- DynMeanBO (ICLR 2026): https://proceedings.iclr.cc/paper_files/paper/2026/hash/020e313d40a7c060ed07a10cef287750-Abstract-Conference.html
- GEPA (ICLR 2026): https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html
- ACE (ICLR 2026): https://openreview.net/pdf?id=eC4ygDs02R
- Universidad de Nankín: https://www.nju.edu.cn/
- Ant Group: https://www.antgroup.com/
