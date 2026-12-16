# PCL-RSI-lab/Seshat-agent-mini

## Resumen

Seshat Agent Mini es una variante ligera de Seshat Agent, desarrollada por PCL-RSI Lab y construida sobre el modelo base Qwen3.8-27B. El modelo se presenta como un agente orientado a ingenieria de software, programacion y razonamiento, impulsado por MetaEvo, el framework de Recursive Self-Improvement (RSI) del laboratorio. Segun la model card, no se ha realizado entrenamiento adicional ni actualizacion de pesos: las mejoras provienen del framework MetaEvo aplicado sobre el modelo base.

La relevancia del modelo radica en la mejora reportada sobre DeepSWE v1.1, donde pasa del 31,9% del modelo base en modo 0-shot al 86,7%, un incremento de 54,8 puntos porcentuales (aproximadamente 2,72 veces la tasa de exito original). El autor lo presenta como evidencia de que el enfoque RSI puede mejorar capacidades agenticas en modelos de menor escala.

La informacion publicada es muy limitada: no se detallan la arquitectura interna, el numero de parametros, la longitud de contexto, los idiomas soportados ni la licencia. El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, y la model card anuncia un lanzamiento oficial de las versiones Seshat-agent-pro-v1 y Seshat-agent-mini-v1 para el 12/10/2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (construido sobre Qwen3.8-27B; arquitectura del base no detallada) |
| Parametros totales | No disponible (el nombre del base sugiere 27B, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La model card indica que Seshat Agent Mini se construye sobre Qwen3.8-27B y que esta impulsado por MetaEvo, un framework de Recursive Self-Improvement (RSI) del propio laboratorio. No se especifica si MetaEvo implica modificaciones en la arquitectura, en el prompt del sistema, en un bucle de auto-mejora en inferencia o en otra capa del pipeline agentico.

El dato mas relevante es que, segun el autor, no hubo entrenamiento adicional ni actualizacion de pesos. Esto sugiere que las mejoras reportadas en DeepSWE v1.1 provienen de la aplicacion del framework MetaEvo sobre el modelo base, no de un fine-tuning clasico. No se proporcionan detalles sobre datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento, orientado principalmente a tareas de ingenieria de software y programacion.
- Capacidades agenticas: el modelo se presenta como un agente, con mejora sustancial en el benchmark DeepSWE v1.1, orientado a tareas de resolucion de problemas de software.
- Razonamiento multi-paso: implícito en el enfoque agentico y en el framework RSI, aunque no se detallan mecanismos concretos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Resolucion automatizada de issues en repositorios: el modelo puede emplearse como agente que interpreta una issue, navega el codigo y propone un parche. La mejora reportada en DeepSWE v1.1 (86,7% frente a 31,9% del base) lo hace adecuado para tareas de software engineering agentico.
- Generacion y refactorizacion de codigo en pipelines de desarrollo: integrable como componente de un flujo CI/CD para sugerir cambios o corregir fallos detectados por tests, aprovechando su orientacion a programacion.
- Asistente de depuracion multi-paso: el enfoque agentico permite encadenar pasos de diagnostico (leer logs, inspeccionar ficheros, proponer hipotesis) en lugar de responder en un unico turno.
- Evaluacion comparativa de frameworks RSI: util para investigadores que quieran reproducir o contrastar el efecto de MetaEvo sobre un modelo base de escala media, dado que el autor reporta la linea base 0-shot.
- Prototipado de agentes de codigo en entornos con recursos limitados: al ser una variante "mini" sobre un modelo de 27B (segun el nombre del base), puede desplegarse en infraestructura mas modesta que variantes mayores como Seshat Agent.
- Generacion de tests y documentacion tecnica: tareas auxiliares de ingenieria de software que se benefician de un modelo afinado hacia codigo y razonamiento.

## Benchmarks y rendimiento

| Benchmark | Base Model (0-shot) | Seshat Agent Mini | Mejora |
|---|---:|---:|---:|
| DeepSWE v1.1 | 31,9% | 86,7% | +54,8 pp |

El autor indica que la tasa de exito se multiplica por aproximadamente 2,72 respecto al modelo base. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El nombre del modelo base (Qwen3.8-27B) sugiere un orden de magnitud de decenas de GB en precision completa, pero no se confirma el tamano real ni los formatos de cuantizacion soportados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seshat Agent Mini | No disponible (base Qwen3.8-27B) | No disponible | DeepSWE v1.1: 86,7% | No disponible | Hugging Face (PCL-RSI-lab) |
| Seshat Agent | No disponible | No disponible | No disponible | No disponible | Hugging Face (PCL-RSI-lab) |
| Qwen3.8-27B (base) | ~27B (segun nombre) | No disponible | DeepSWE v1.1: 31,9% (0-shot) | No disponible | No disponible |

La unica comparativa con datos numericos es frente al modelo base Qwen3.8-27B en DeepSWE v1.1. No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (mismo tamano o misma tarea agentica de software).

## Limitaciones y advertencias

- Informacion muy escasa: no se publican arquitectura, parametros, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Un unico benchmark: la mejora se reporta solo en DeepSWE v1.1; no hay evidencia de generalizacion a otras tareas de codigo o razonamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de codigo y agenticas el riesgo es relevante y no hay datos al respecto.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Estado del lanzamiento: la model card anuncia un lanzamiento oficial de las versiones pro-v1 y mini-v1 para el 12/10/2026, por lo que el repositorio actual puede corresponder a una version preliminar.
- Repositorio con 0 descargas y 5 likes: no hay evidencia de uso comunitario ni validacion independiente de los resultados.
- Dependencia de MetaEvo: al no haber entrenamiento adicional, el comportamiento depende del framework RSI; no se detalla como se aplica ni si requiere infraestructura adicional en inferencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/PCL-RSI-lab/Seshat-agent-mini
- Seshat Agent (variante mayor): https://huggingface.co/PCL-RSI-lab/Seshat-agent
- Organizacion PCL-RSI Lab: https://huggingface.co/PCL-RSI-lab
- Contacto: seshat.ai2026@gmail.com
