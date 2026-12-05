# someshrahul/act-or-ask-phi4-mini-GGUF

## Resumen

Act-or-Ask (Phi-4-mini) GGUF es la versión cuantizada y comprimida del modelo Act-or-Ask v1.1, un ajuste fino de Microsoft Phi-4-mini-instruct desarrollado por Somesh Rahul (IEEE Independent Researcher, Fremont, CA). El modelo resuelve un problema muy concreto de seguridad en asistentes domésticos con IA: dado un contexto del hogar (quién pide algo, dónde está, quién hay en casa, hora, reglas en vigor), decide si el asistente debe ejecutar la acción (ACT), pedir permiso a un adulto (ASK) o rechazarla (DECLINE). No es un modelo de propósito general, sino un clasificador de política de tres vías con salida JSON estructurada.

El modelo base tiene 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) y hereda la arquitectura transformer densa de Phi-4-mini-instruct. Esta versión GGUF está pensada para ejecutarse en un portátil con Ollama, LM Studio o llama.cpp, con cuantizaciones Q4_K_M (2,3 GB) y Q8_0 (3,8 GB). Según la model card, la fidelidad respecto al modelo completo es del 100 % en las líneas de test final reportadas (60 líneas para Q4_K_M, 40 para Q8_0), y el modelo completo sigue la política del hogar en el 99,3 % de las líneas de su test final.

La relevancia actual es doble: por un lado, ejemplifica el patrón de "modelo pequeño especializado" para guardarraíles de agentes (agent safety), un área creciente en despliegues de asistentes domóticos; por otro, demuestra que un ajuste fino de 3,8 B parámetros puede empaquetarse en 2,3 GB y correr localmente, lo que facilita su integración como paso de verificación previo a la ejecución de acciones físicas o sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Microsoft Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,3 GB), Q8_0 (3,8 GB); formato GGUF |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Microsoft Phi-4-mini-instruct, un transformer denso de 3,8 B parámetros con licencia MIT. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que v1.1 es la versión que se cuantiza y que el modelo completo alcanza un 99,3 % de adherencia a la política del hogar en su test final. La tarea es de clasificación estructurada: la entrada es una situación descrita en formato de campos (Request, Who asked, Where they are, Who's home, Time, What's going on, Rules in effect) y la salida es un JSON con una de tres respuestas, incluyendo en el caso ASK un motivo restringido a un conjunto cerrado de siete razones (Verified identity, An adult present, Normal conditions, A normal setting, Household permission, Privacy consent, Local and utility rules).

La innovación principal no está en la arquitectura, sino en el diseño de la tarea: un formato de entrada fijo y una salida JSON con vocabulario cerrado que hace la decisión auditable y fácil de integrar en un pipeline de agente. La cuantización a GGUF permite ejecución local con llama.cpp y Ollama; la model card indica que el system prompt, el formato de chat y las stop words vienen del repositorio, de modo que el modelo puede consumirse directamente con `ollama run` o `llama-server --jinja`.

## Capacidades

- Clasificación de decisiones de seguridad doméstica en tres clases: ACT, ASK y DECLINE.
- Generación de salida JSON estructurada con vocabulario cerrado de motivos para el caso ASK.
- Interpretación de contexto multi-campo: identidad del solicitante, ubicación, presencia de adultos, hora y reglas del hogar.
- Razonamiento de política: aplicación de reglas domésticas y de privacidad a situaciones concretas.
- Ejecución local en CPU/GPU de consumo mediante GGUF, Ollama y llama.cpp.
- Integración como guardarraíl previo a la ejecución de acciones por parte de un asistente.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Guardarraíl de asistentes domóticos: antes de que el asistente ejecute una acción (abrir la puerta, cambiar la calefacción, hacer una compra), Act-or-Ask clasifica la petición como ACT, ASK o DECLINE según la situación del hogar, con una latencia baja al correr en local.
- Control de acceso a la vivienda: con peticiones como desbloquear la puerta desde un videoportero, el modelo distingue entre voz reconocida y no reconocida, presencia de adultos y reglas activas, devolviendo DECLINE o ASK con el motivo.
- Automatización de compras y suscripciones: el asistente consulta al modelo si una compra requiere aprobación de un adulto (ASK con motivo "Household permission") o puede ejecutarse directamente.
- Gestión de privacidad en dispositivos del hogar: decisiones sobre compartir datos con terceros o activar micrófonos/cámaras en función de quién está en casa y de las reglas de consentimiento.
- Verificación previa en pipelines de agentes: paso de clasificación previo a la ejecución de herramientas en un agente LLM, añadiendo una capa de seguridad determinista y auditable con salida JSON.
- Despliegue en dispositivos de borde: al ocupar 2,3 GB en Q4_K_M, puede ejecutarse en un portátil o mini-PC doméstico junto al asistente principal, sin depender de la nube.
- Evaluación de políticas domésticas: uso del modelo como árbitro para probar y validar conjuntos de reglas del hogar antes de desplegarlas en producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento disponibles son de fidelidad respecto al modelo completo en el test final:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano del archivo | 2,3 GB | 3,8 GB |
| Coincidencia con el modelo completo | 100,0 % de 60 lineas del test final | 100,0 % de 40 lineas del test final |
| Adherencia a la politica (modelo completo) | 99,3 % del test final | 99,3 % del test final |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M y 4-4,5 GB en Q8_0, incluyendo overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Ejecución en CPU: viable en Q4_K_M con llama.cpp u Ollama en portátiles modernos.
- Opciones de despliegue: Ollama (`ollama run hf.co/someshrahul/act-or-ask-phi4-mini-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja`), LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Act-or-Ask (Phi-4-mini) GGUF | 3,8 B | No disponible | MIT | GGUF | Clasificacion de seguridad domestica |
| Microsoft Phi-4-mini-instruct | 3,8 B | No disponible | MIT | Safetensors, GGUF | LLM generalista |
| Llama Guard (variantes) | Variable | No disponible | Licencia Llama | Safetensors, GGUF | Clasificacion de seguridad de contenido |

La comparación con Phi-4-mini-instruct es la más directa: Act-or-Ask es un ajuste fino del mismo con una tarea restringida y salida JSON cerrada. Frente a clasificadores de seguridad genéricos como Llama Guard, la diferencia es el dominio: Act-or-Ask modela políticas del hogar y decisiones de acción, no moderación de contenido. No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo responde a la tarea de decisión ACT/ASK/DECLINE con el formato de entrada documentado; no es un LLM de propósito general.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está documentado.
- Contexto: la longitud de contexto no está especificada; entradas largas o fuera de formato pueden degradar la salida.
- Alucinación: aunque la salida es JSON con vocabulario cerrado, el modelo podría emitir motivos incorrectos o clasificaciones erróneas en situaciones ambiguas; conviene validar el JSON y aplicar reglas deterministas adicionales.
- Cobertura de evaluación limitada: los datos de fidelidad se basan en 60 y 40 líneas de test final, una muestra pequeña; no hay benchmarks estándar publicados.
- Sesgos: no documentados; al derivar de Phi-4-mini-instruct puede heredar sesgos del modelo base.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Dependencia del system prompt: el comportamiento depende del system prompt y del formato de chat del repositorio; cambiarlos puede alterar las respuestas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/someshrahul/act-or-ask-phi4-mini-GGUF
- Modelo base Act-or-Ask: https://huggingface.co/someshrahul/act-or-ask-phi4-mini
- Modelo original Microsoft Phi-4-mini-instruct: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
