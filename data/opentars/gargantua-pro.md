# OpenTARS/Gargantua-Pro

## Resumen

Gargantua-Pro es un modelo de lenguaje de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por OpenTARS/MastLLM, una empresa brasileña de ingeniería e inteligencia artificial. Se trata de un ajuste fino (fine-tune) del modelo base google/gemma-4-12b-it, orientado específicamente a tareas de agente: planificación de pasos, invocación de herramientas, verificación de resultados y ejecución iterativa hasta completar un objetivo. Forma parte del asistente openTARS y se distribuye principalmente como archivo GGUF cuantizado Q4_K_M (7,4 GB) para su ejecución local con llama.cpp y Ollama.

El modelo hereda la arquitectura y el conocimiento del Gemma 4 12B de Google, sobre el que MastLLM ha aplicado un ajuste fino con datos propios de uso de herramientas (tool-use). Mantiene las 19 herramientas del modelo Gargantua 2, pero sobre una base de mayor tamaño, lo que lo hace adecuado para tareas más largas y complejas. Su licencia Apache-2.0 y su formato GGUF lo convierten en una opción interesante para despliegues locales con requisitos de privacidad y hardware moderados (unos 8 GB de VRAM según el autor).

La relevancia actual del modelo radica en su enfoque en agentes locales con tool calling estandarizado a través de la API de Ollama, sin depender de servicios en la nube. No obstante, se trata de una primera versión sin benchmarks publicados, con solo 483 descargas y 1 like en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B, según modelo base) |
| Parametros totales | 11.907.350.576 (datos de safetensors) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (7,4 GB) como formato principal distribuido; otras cuantizaciones no disponibles |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors reportado en metadatos |
| Modelo base | google/gemma-4-12b-it |
| Tamaño del repo | 7,6 GB |
| Librería | llama.cpp |
| Pipeline | no disponible |
| Fecha de creación | 2026-11-06 |
| Última actualización | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-12b-it, un transformer decoder-only de aproximadamente 12B parámetros. MastLLM ha realizado un ajuste fino supervisado sobre datos propios de uso de herramientas (tool-use), con el objetivo de que el modelo sea capaz de planificar pasos, invocar herramientas mediante la API estándar de tool calling de Ollama, comprobar resultados y continuar la ejecución hasta completar la tarea. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal respecto al modelo base es la especialización en comportamiento agéntico sobre las 19 herramientas del ecosistema openTARS, junto con la integración de los renderer y parser `gemma4` en Ollama para gestionar el formato de llamadas a herramientas. No se documentan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, SSM, etc.) más allá de las que aporte el propio Gemma 4.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Razonamiento multi-paso orientado a agentes: planificar, ejecutar, verificar y continuar.
- Tool calling / function calling mediante la API estándar de Ollama, con 19 herramientas del ecosistema openTARS.
- Ejecución de tareas largas con verificación intermedia de resultados.
- Integración con llama.cpp y Ollama (renderer y parser `gemma4` integrados).
- Ejecución local en hardware de consumo (aproximadamente 8 GB de VRAM según el autor).
- Capacidades de visión, audio o modo thinking: no disponibles según la información proporcionada.

## Casos de uso

- Asistente personal local con herramientas: el modelo puede planificar y ejecutar tareas del día a día (consultas, recordatorios, búsquedas) invocando las 19 herramientas de openTARS a través de la API de Ollama, manteniendo los datos en local.
- Automatización de flujos de trabajo multi-paso: adecuado para pipelines donde el modelo debe encadenar llamadas a herramientas, comprobar el resultado de cada paso y decidir el siguiente hasta completar el objetivo.
- Agente de soporte técnico en portugués: su especialización en portugués y su capacidad de tool calling permiten gestionar conversaciones con acceso a herramientas internas (consultas a bases de datos, tickets, estado de servicios).
- Prototipado de agentes en local: con 7,4 GB en Q4_K_M y unos 8 GB de VRAM, sirve para desarrollar y probar agentes sin costes de API ni dependencia de la nube.
- Integración en aplicaciones de escritorio o edge: al ejecutarse con llama.cpp/Ollama en hardware de consumo, puede embeberse en aplicaciones locales que requieran privacidad de datos.
- Evaluación de tool calling en entornos controlados: útil para investigadores que quieran comparar el comportamiento agéntico de un fine-tune de 12B frente a modelos mayores en tareas de invocación de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que es la primera versión y que aún no han publicado números de benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para el archivo Q4_K_M de 7,4 GB, según el autor.
- GPU recomendadas: no se especifican modelos concretos; el autor indica "una tarjeta gráfica de unos 8 GB" o suficiente RAM para ejecución en CPU.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM (por ejemplo, gama RTX xx60/xx70 con 8 GB); en GPUs con menos VRAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp y Ollama (renderer y parser `gemma4` integrados). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua-Pro | ~12B | no disponible | Apache-2.0 | Agente / tool-use local (19 herramientas) | GGUF en Hugging Face |
| google/gemma-4-12b-it (base) | ~12B | no disponible | Apache-2.0 (según modelo base) | Modelo generalista instruct | Hugging Face |
| Gargantua 2 | no disponible | no disponible | no disponible | Agente / tool-use (19 herramientas) | Ecosistema openTARS |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Primera versión sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Idiomas limitados a portugués e inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Adopción muy baja (483 descargas, 1 like), lo que reduce la validación comunitaria y el soporte disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas agénticas donde una llamada incorrecta a una herramienta puede propagar errores.
- Dependencia del ecosistema openTARS: las 19 herramientas están diseñadas para su aplicación, por lo que su uso fuera de ese entorno requiere adaptación.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con historiales largos.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Gemma 4 y de los datos de ajuste fino antes de un uso comercial.
- No se documentan sesgos específicos; al derivar de Gemma 4, puede heredar los sesgos del modelo base y de los datos de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTARS/Gargantua-Pro
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Organización MastLLM en Hugging Face: https://huggingface.co/Mast-LLM
- Sitio de MastLLM: https://mastllm.com
