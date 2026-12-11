# XingYing-stack/FocalRL-9B

## Resumen

FocalRL-9B es un agente de investigación profunda (deep research) desarrollado por XingYing-stack, construido mediante fine-tuning por aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-9B. El modelo está entrenado con la metodología FocalRL, que combina recompensas de resultado sobre la trayectoria completa con recompensas de reparación local de acciones puntuadas mediante rúbricas, con el objetivo de mejorar la asignación de crédito en trayectorias largas de búsqueda y navegación web. Resuelve el problema del crédito difuso en tareas de horizonte largo, donde una respuesta final correcta o incorrecta no permite identificar qué decisiones intermedias fueron determinantes.

El modelo cuenta con 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y se distribuye en formato Transformers con pesos safetensors, en un repositorio de 19,3 GB. Está orientado a tareas de investigación web agéntica: búsqueda, obtención de páginas, resumen de contenido y razonamiento multi-paso hasta producir una respuesta final evaluable.

Su relevancia actual radica en los resultados reportados en benchmarks de deep research: 57,9% en BrowseComp completo (1.266 tareas), frente a 31,1% de MiroThinker-v1.0-8B y 31,4% de Marco-DeepResearch-8B, además de 84,5% en GAIA-text. La licencia Apache-2.0 facilita su adopción comercial, aunque el uso está ligado al stack de agente del repositorio FocalRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se entrena con FocalRL, un algoritmo de aprendizaje por refuerzo diseñado para agentes de horizonte largo. El método recoge trayectorias completas, identifica errores consecuentes en los intentos fallidos y ramifica desde los estados previos al error. Las continuaciones cortas se puntúan contra rúbricas de reparación específicas de la tarea, y la política se optimiza de forma conjunta con recompensas de resultado sobre la trayectoria completa y recompensas de reparación local. Cada continuación local abarca como máximo cinco turnos del asistente, y las recompensas de reparación se asignan con tres niveles: 0 si se repite el error identificado, 0,5 si se evita y 1 si se evita y se aplica la corrección especificada.

El pipeline de agente utiliza búsqueda web y obtención de páginas para reunir evidencia, con resumen mediante navegador del contenido descargado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases adicionales de RLHF o DPO más allá del entrenamiento con FocalRL. La innovación técnica destacable es el esquema de asignación de crédito focal, que sustituye la señal única de recompensa final por señales locales de reparación en los puntos de decisión críticos.

## Capacidades

- Investigación web agéntica de horizonte largo: planificación de búsquedas, consulta de fuentes y síntesis de evidencia hasta una respuesta final.
- Búsqueda web y obtención de páginas con resumen de contenido mediante navegador.
- Razonamiento multi-paso y descomposición de tareas complejas en subtareas de investigación.
- Uso de herramientas (tool calling) a través del stack de agente FocalRL Deep Research.
- Capacidad de entrada image-text-to-text heredada del modelo base (según los tags del repositorio).
- Soporte multilingüe: no disponible en la información proporcionada (el benchmark BrowseComp-ZH sugiere manejo de chino, pero no se detalla la cobertura de idiomas).
- Modo de razonamiento o thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación de mercado automatizada: el agente puede lanzar búsquedas, obtener páginas de competidores y sintetizar un informe con evidencia citada, aprovechando su entrenamiento específico en trayectorias de búsqueda y navegación.
- Monitorización de fuentes y due diligence: recopilación de información dispersa en múltiples páginas web y consolidación en un resumen verificable, con capacidad de recuperarse de errores intermedios gracias a la reparación local entrenada.
- Asistentes de investigación académica: localización de papers, extracción de resultados y comparación de metodologías a partir de búsquedas web y resúmenes de páginas.
- Automatización de respuestas complejas en atención al cliente técnico: el modelo puede buscar documentación actualizada y construir respuestas multi-paso con evidencia, adecuado por su entrenamiento en tareas de búsqueda y síntesis.
- Generación de informes de inteligencia competitiva: combinación de búsqueda, fetching y resumen para producir documentos estructurados con trazabilidad de fuentes.
- Evaluación y benchmarking de agentes: uso como política de referencia en pipelines de investigación profunda, integrado con el agente FocalRL para reproducir los resultados publicados en BrowseComp y GAIA.
- Automatización de tareas de software engineering: aunque los benchmarks principales son de deep research, la model card menciona evaluación en SWE-bench Verified para la variante de 4B, lo que sugiere aplicabilidad a tareas de resolución de issues con herramientas.

## Benchmarks y rendimiento

Resultados reportados en la model card para cinco benchmarks de Deep Research, comparados con agentes de búsqueda de 8B–9B:

| Modelo | Parametros | BrowseComp | BrowseComp-ZH | xbench-2505 | xbench-2510 | GAIA-text |
|---|---:|---:|---:|---:|---:|---:|
| WebExplorer-8B-RL | 8B | 15,7 | 32,0 | 53,7 | 23,0 | 50,0 |
| Marco-DeepResearch-8B | 8B | 31,4* | 47,1* | 82,0* | 42,0* | 69,9* |
| MiroThinker-v1.0-8B | 8B | 31,1 | 40,2 | 60,6 | -- | 66,4 |
| FocalRL-9B | 9B | 57,9 | 56,1 | 82,0 | 49,0 | 84,5 |

Los asteriscos indican la estrategia discard-all, un protocolo de evaluación distinto al de un rollout por tarea. El guion doble indica resultado no reportado. BrowseComp en la figura comparativa de GRPO usa las primeras 200 tareas, mientras que la tabla de escalado de parámetros emplea el benchmark completo de 1.266 tareas, con FocalRL-4B en 41,3% y FocalRL-9B en 57,9%. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,65B parámetros en FP16 se requieren aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y ejecución de agente; L40S o RTX 6000 Ada como alternativas profesionales.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 ajustado o en cuantizaciones de 8/4 bits; en GPUs de 12-16 GB requeriría cuantización agresiva.
- Opciones de despliegue: Transformers es el formato nativo; vLLM y TGI son viables para servir el checkpoint; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El agente ejecuta múltiples turnos de búsqueda y fetching, por lo que la latencia end-to-end depende del número de pasos y de la infraestructura de navegación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BrowseComp | GAIA-text | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| FocalRL-9B | 9B | no disponible | 57,9 | 84,5 | Apache-2.0 | Hugging Face |
| MiroThinker-v1.0-8B | 8B | no disponible | 31,1 | 66,4 | no disponible | Hugging Face |
| Marco-DeepResearch-8B | 8B | no disponible | 31,4* | 69,9* | no disponible | Hugging Face |
| WebExplorer-8B-RL | 8B | no disponible | 15,7 | 50,0 | no disponible | Hugging Face |

FocalRL-9B supera a los tres comparables en BrowseComp y GAIA-text con un protocolo de un rollout por tarea. La ventaja de aproximadamente 26 puntos en BrowseComp frente a MiroThinker-v1.0-8B y Marco-DeepResearch-8B es el dato más destacado. Los resultados de Marco con asterisco corresponden a un protocolo discard-all distinto, por lo que la comparación directa debe tomarse con cautela.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3.5-9B, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: relevante en tareas de investigación web, donde el agente puede sintetizar información no respaldada por las fuentes recuperadas; se recomienda verificación de citas en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; la cobertura de idiomas no está documentada, aunque los benchmarks incluyen chino (BrowseComp-ZH).
- Dependencia del stack de agente: el uso previsto requiere el agente FocalRL Deep Research con búsqueda, fetching y resumen de navegador; no es un modelo de chat generalista autónomo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de las herramientas de navegación integradas.
- Madurez: el repositorio tiene 17 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún escasa.
- Protocolo de evaluación: parte de los resultados comparados usan discard-all, lo que puede inflar o alterar la comparabilidad; verificar siempre el protocolo antes de extraer conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XingYing-stack/FocalRL-9B
- Model card completa: https://huggingface.co/XingYing-stack/FocalRL-9B/blob/main/MODEL_CARD.md
- Repositorio FocalRL: https://github.com/microsoft/FocalRL
- Documentación de Deep Research: https://github.com/microsoft/FocalRL/blob/main/docs/deep_research.md
- Guía de entrenamiento: https://github.com/microsoft/FocalRL/blob/main/docs/training.md
- Implementación del agente: https://github.com/microsoft/FocalRL/blob/main/adaptive_branching/src/deep_research/agent.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
