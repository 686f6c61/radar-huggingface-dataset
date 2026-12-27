# RealityStudios/Cloe

## Resumen
Open Cloe es una suite de inteligencia artificial local distribuida por Reality Studios (desarrollada por Mateo Mir) que empaqueta tres modelos independientes bajo una misma plataforma. No es un modelo único, sino un ecosistema de tres "expertos" especializados que el usuario selecciona según la tarea: Cloe Chats (conversación y asistencia general), Cloe Works (productividad y automatización) y Cloe Hacks (ciberseguridad ofensiva y defensiva).

La arquitectura es de enrutamiento por selección manual: cada experto carga su propio modelo en memoria y no se mantienen simultáneamente los tres, lo que reduce los requisitos de VRAM máximos a los del modelo más grande en uso (Cloe Works, con 8B). Los pesos se distribuyen en formato GGUF para inferencia local. El repositorio de Hugging Face, con 0 descargas y 1 like en el momento de la consulta, no aporta información sobre el pipeline, licencia o idiomas soportados.

La relevancia actual radica en la propuesta de un entorno local completo sin datos saliendo del equipo, con un experto dedicado a ciberseguridad basado en Foundation-Sec-8B-Instruct. Sin embargo, la ficha del repositorio está escasamente documentada y no publica benchmarks ni datos de entrenamiento propios.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica la de cada experto) |
| Parametros totales | Hasta 8B (Cloe Works y Cloe Hacks); 3B en Cloe Chats |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato GGUF, cuantizacion concreta sin especificar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (cada modelo conserva su licencia original: IBM Granite, Meta Llama, Foundation-Sec) |
| Formato de pesos | GGUF |

Desglose por experto según la model card:
| Experto | Modelo base | Tamano | Ambito |
|---|---|---|---|
| Cloe Chats | IBM Granite 4.2 3B | 3B | Conversacion y asistencia general |
| Cloe Works | IBM Granite 4.2 8B | 8B | Productividad, automatizacion, trabajo con la computadora |
| Cloe Hacks | Foundation-Sec-8B-Instruct | 8B | Ciberseguridad, Blue Team y Red Team |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de los expertos ni datos propios de entrenamiento, tokens, composición del dataset o métodos de alineación (RLHF/DPO). Lo que describe es la arquitectura de la plataforma: tres modelos independientes encapsulados en un único entorno, con selección manual del experto y carga bajo demanda del modelo correspondiente en memoria, en lugar de mantener los tres cargados a la vez.

Los modelos base son IBM Granite 4.2 (en versiones 3B y 8B) y Foundation-Sec-8B-Instruct, este último orientado a tareas de seguridad. Toda la innovación documentada se centra en la capa de orquestación y la distribución en GGUF para ejecución local, no en componentes técnicos nuevos. No hay detalles sobre decodificación especulativa, atención lineal u otras optimizaciones dentro de los motores de inferencia.

## Capacidades
- Conversación y asistencia general multi-turno a través de Cloe Chats (Granite 4.2 3B).
- Productividad, automatización y trabajo con la computadora mediante Cloe Works (Granite 4.2 8B).
- Ciberseguridad ofensiva y defensiva con Cloe Hacks (Foundation-Sec-8B-Instruct): análisis de seguridad, tareas Blue Team y Red Team.
- Selección manual del experto y carga aislada del modelo, lo que permite alternar tareas sin mantener todos los modelos residentes.
- Ejecución completamente local sin necesidad de conexión a servicios en la nube.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües oficiales: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Asistencia conversacional local: usar Cloe Chats con Granite 4.2 3B para mantener conversaciones generales en un equipo doméstico o de desarrollo sin enviar datos a terceros y con requisitos de VRAM bajos.
- Automatización de tareas de escritorio: Cloe Works (Granite 4.2 8B) puede emplearse para generar scripts, plantillas y flujos de trabajo enfocados a productividad personal o de oficina.
- Análisis de seguridad defensiva: Cloe Hacks, apoyado en Foundation-Sec-8B-Instruct, encaja en tareas de triaje de alertas, revisión de configuraciones y redacción de informes Blue Team.
- Ejercicios Red Team en laboratorio: usar Cloe Hacks para tareas de reconocimiento y análisis de vulnerabilidades en entornos de prueba aislados, dado su enfoque específico en ciberseguridad.
- Evaluación de modelos en entorno educativo: docentes o estudiantes pueden comparar tres modelos de distinto tamaño y especialidad en una única plataforma, con la carga aislada como ventaja futura para experimentar.
- Prototipado offline para entornos restringidos: en organizaciones con redes aisladas, Open Cloe permite desplegar un asistente y un experto de seguridad en el mismo equipo sin dependencias externas.
- Sustitución de inferencia en la nube en equipos de sobremesa: la distribución GGUF facilita ejecutar los 3B y 8B en CPU o GPUs domésticas, con la fricción de cargar cada experto manualmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de rendimiento. Tampoco se documentan latencias, throughput ni tasas de acierto de los expertos.

## Requisitos de hardware
- VRAM estimada para Cloe Chats (Granite 4.2 3B, GGUF): aproximadamente 2-3 GB en cuantización Q4_K_M; ~6-7 GB en FP16/8 bits. No confirmada por el autor.
- VRAM estimada para Cloe Works y Cloe Hacks (8B, GGUF): aproximadamente 5-6 GB en Q4_K_M; ~10-16 GB en cuantizaciones superiores. No confirmada por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un equipo con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) sería suficiente para 8B en Q4; A100, H100 o RTX 4090 aportan margen para cuantizaciones mayores.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM efectivos para 8B en Q4, y 4 GB para 3B en Q4, siempre que el runtime GGUF lo soporte. Dato estimado, no confirmado.
- Opciones de despliegue: la model card indica "infraestructura compatible de Open Cloe" (propietaria). Por el formato GGUF, llama.cpp y Ollama son compatibles en teoría, pero no se confirma compatibilidad oficial. vLLM y TGI no trabajan de forma nativa con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open Cloe (Cloe Chats) | 3B (Granite 4.2) | No disponible | Conversacion general | La de Granite | Repo HF con 0 descargas |
| Open Cloe (Cloe Works) | 8B (Granite 4.2) | No disponible | Productividad | La de Granite | Repo HF con 0 descargas |
| Open Cloe (Cloe Hacks) | 8B (Foundation-Sec) | No disponible | Ciberseguridad | La de Foundation-Sec | Repo HF con 0 descargas |
| IBM Granite 4.2 3B | 3B | No disponible | General | IBM Granite | Modelo oficial de IBM |
| IBM Granite 4.2 8B | 8B | No disponible | General | IBM Granite | Modelo oficial de IBM |
| Foundation-Sec-8B-Instruct | 8B | No disponible | Ciberseguridad | Foundation-Sec | Modelo oficial en HF |

La comparativa detallada con alternativas equivalentes fuera de este ecosistema no está disponible en la información proporcionada. Los modelos base (Granite 4.2 y Foundation-Sec-8B-Instruct) son las referencias directas más cercanas.

## Limitaciones y advertencias
- Documentación insuficiente: el repositorio no indica pipeline, licencia, idiomas ni cuantizaciones concretas, lo que dificulta evaluar su idoneidad en producción.
- Repositorio sin tracción: 0 descargas y 1 like en el momento del análisis; no hay evidencia pública de uso ni mantenimiento.
- Riesgo de alucinación: aplicable a los tres modelos base; no hay datos de mitigación ni de evaluación.
- Licencias heterogéneas: cada experto conserva su licencia original (IBM Granite, Meta Llama, Foundation-Sec). Redistribuir o usar comercialmente los archivos exige revisar las condiciones de cada uno por separado.
- Cloe Hacks tiene enfoque ofensivo (Red Team); su uso en producción debe restringirse a entornos autorizados por razones legales y éticas.
- Carga manual: el usuario debe seleccionar y recargar el experto, lo que introduce fricción frente a un enrutador automático.
- No se especifican temperaturas, versiones de cuantización ni checksums; no puede verificarse reproducibilidad.
- Disponibilidad exclusiva en GGUF: sin pesos en safetensors no se puede corregir cuantización ni hacer fine-tuning estándar con torchtune o TRL.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/RealityStudios/Cloe
- Modelos base referenciados: IBM Granite 4.2 (3B y 8B), IBM; Foundation-Sec-8B-Instruct, Foundation. Enlaces directos no incluidos en la información proporcionada.
- Paper o blog del autor: no disponible.
- Demo o documentación adicional: no disponible.
