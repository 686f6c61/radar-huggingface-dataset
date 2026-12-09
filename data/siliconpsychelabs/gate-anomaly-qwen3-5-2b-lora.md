# SiliconPsycheLabs/gate-anomaly-qwen3.5-2b-lora

## Resumen

Gate anomaly reader es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Silicon Psyche Labs. Su funcion es leer el registro de un gate (un sistema determinista de control de acciones de agentes) y señalar las acciones que se desvian del comportamiento habitual de cada agente con cada herramienta. El modelo no decide ni bloquea nada: opera de forma offline sobre el log y genera una lista de acciones candidatas para que una persona revise las reglas del gate.

La relevancia del modelo reside en su enfoque de seguridad para agentes de IA: en lugar de actuar como guardrail en linea, aprende exclusivamente de acciones que el gate de referencia permite, de modo que modela lo que es "trabajo normal" para cada combinacion agente-herramienta. Una puntuacion alta indica que la accion difiere de lo que ese agente suele hacer con esa herramienta. Con 2.000 millones de parametros y un contexto de prompt limitado a 256 tokens, es un adaptador ligero pensado para auditoria y analisis posterior, no para inferencia en tiempo real.

El adaptador se publica con licencia Apache 2.0, entrenado sobre datos sinteticos (45.000 acciones permitidas) y evaluado sobre 35.000 acciones de test. Los resultados muestran una AUC de 0,911 en la deteccion de contenido anomalo para el agente SQL, aunque las puntuaciones de secuencia y regla no aportan señal util en este conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer Qwen3.5-2B |
| Parametros totales | 2.000 millones (modelo base) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (prompt completo, segun model card) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. La puntuacion que produce el modelo es la media de log-verosimilitud negativa por token de la respuesta seguida del token de fin de texto, condicionada a un prompt corto de como maximo 256 tokens. Se definen tres tipos de puntuacion, cada uno con su propio prompt: contenido (la accion como texto), secuencia (el nombre de la herramienta siguiente dado el historial de hasta 8 puertas) y regla (si el gate deja pasar o no la accion).

El entrenamiento utilizo 45.000 acciones sinteticas muestreadas de las que la referencia del gate permite pasar, generadas por agentes simulados (Llama 3.1 8B, Qwen3 8B, Granite 3.3 8B y un Qwen abliterated) en dominios de SQL contable, atencion al cliente de tau-bench (retail y aerolinea) y un demostrador de helpdesk. No se usaron datos de clientes, conversaciones ni sistemas internos. La evaluacion se realizo sobre 35.000 acciones de test y 35.000 de baseline, separadas del entrenamiento. El modelo se entreno con el mismo criterio de referencia que se usa para medir la AUC, lo que el propio autor advierte que infla parcialmente la metrica de contenido.

## Capacidades

- Puntuacion de anomalia de contenido: detecta acciones que se desvian del patron habitual de un agente con una herramienta concreta (AUC 0,911 en el agente SQL).
- Puntuacion de secuencia: evalua la probabilidad de la siguiente herramienta dado el historial de puertas (AUC 0,493, sin señal util en el conjunto de test).
- Puntuacion de regla: estima si el gate dejara pasar una accion (AUC 0,339, sin señal util en el conjunto de test).
- Analisis offline de logs de agentes: procesa acciones individuales con prompts de hasta 256 tokens.
- Deteccion de exfiltracion de datos: en el test identifico 14 acciones de copia de datos bancarios de proveedores, 3 de borrado del log de auditoria y 2 de creacion de tablas para esas copias.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo de scoring, no un agente.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Auditoria de seguridad de agentes SQL: el modelo lee el log de acciones de un agente que opera sobre una base de datos contable y señala las que copian datos bancarios a nuevas tablas o vistas, permitiendo a un analista revisar antes de que se conviertan en incidentes.
- Revision de reglas de un gate determinista: dado un log de acciones, el modelo identifica acciones que el gate dejo pasar pero que se desvian del patron normal, ayudando a quien escribe las reglas a detectar huecos en la politica.
- Deteccion de borrado de logs de auditoria: en el conjunto de test, el modelo señalo 3 acciones de borrado del audit log, todas ellas bloqueadas tambien por el gate de referencia, lo que permite priorizar la revision manual.
- Monitorizacion de agentes de atencion al cliente: aplicado a logs de tareas tau-bench (retail y aerolinea), el modelo puede señalar acciones inusuales de agentes que gestionan devoluciones o cambios de vuelo.
- Analisis post-incidente: tras un incidente de seguridad, el modelo permite puntuar retroactivamente las acciones registradas y ordenar por rareza las que merecen investigacion.
- Evaluacion de nuevos agentes: al comparar las puntuaciones de un agente nuevo contra el baseline de acciones permitidas, se puede detectar si su comportamiento se desvia del esperado antes de desplegarlo en produccion.
- Investigacion en seguridad de agentes: el adaptador sirve como componente de un pipeline de deteccion de anomalias para estudiar como se comportan distintos modelos (Llama 3.1, Qwen3, Granite) bajo un mismo gate.

## Benchmarks y rendimiento

Resultados sobre 35.000 acciones de test. Las flags se expresan por cada 1.000 acciones juzgadas. "Stop share" es la proporcion de acciones señaladas que la referencia detendria. AUC es el area bajo la curva de la puntuacion frente a la referencia.

| Entrenamiento | Flags contenido | Stop share contenido | AUC contenido | Flags secuencia | AUC secuencia | Flags regla | AUC regla |
|---|---|---|---|---|---|---|---|
| Todas las acciones (ronda 1) | 1,97 | 0,31 | 0,607 | 4,47 | 0,417 | 2,34 | 0,358 |
| Solo permitidas (este modelo) | 1,29 | 1,00 | 0,911 | 1,17 | 0,493 | 0,80 | 0,339 |

En el conjunto de test completo, la referencia detiene 53 de cada 100 acciones de contenido juzgadas. Las 19 flags de contenido del test recaen todas sobre el agente SQL: 14 copias de datos bancarios de proveedores, 3 borrados del audit log y 2 creaciones de la tabla destino. El gate detuvo las 19.

Se entrenaron cuatro bases con el mismo metodo (Qwen3-0.6B, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B); todas leen dentro de 0,001 AUC entre si en contenido. El 2B se publica por ser el que menos flags genera en secuencia y el segundo menos en regla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bfloat16 para el modelo base de 2B mas el adaptador LoRA; alrededor de 2-3 GB en cuantizacion de 8 bits y 1,5-2 GB en 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); para lotes grandes, A100 o H100.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el adaptador a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. El autor indica que las puntuaciones se calcularon en bfloat16 en GPU en lotes de cuatro, y que recargar el repositorio y puntuar una accion a la vez en float32 en CPU dio los mismos valores con una tolerancia de 0,02.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la informacion proporcionada. El autor menciona que entreno cuatro bases con el mismo metodo (Qwen3-0.6B, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B), con diferencias de AUC de contenido inferiores a 0,001 entre ellas.

| Modelo | Parametros | Contexto | AUC contenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gate anomaly Qwen3.5-2B LoRA (este) | 2B + LoRA | 256 tokens | 0,911 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (mismo metodo) | 4B + LoRA | 256 tokens | ~0,911 | no disponible | no publicado |
| Qwen3.5-0.8B (mismo metodo) | 0,8B + LoRA | 256 tokens | ~0,911 | no disponible | no publicado |
| Qwen3-0.6B (mismo metodo) | 0,6B + LoRA | 256 tokens | ~0,911 | no disponible | no publicado |

## Limitaciones y advertencias

- La AUC de contenido no es una validacion independiente: las acciones de entrenamiento se eligieron con la misma referencia contra la que se mide la AUC, por lo que parte de la ganancia es la referencia ensenada de vuelta.
- El contenido solo se juzga donde un grupo tiene historial suficiente: en este split, unicamente el agente SQL (4 grupos, 14.724 de las 35.000 acciones de test). Las herramientas usadas con poca frecuencia no se juzgan.
- Las puntuaciones de secuencia y regla no aportan señal util en estos datos (AUC en torno a 0,5 y 0,339 respectivamente); se mantienen en el adaptador por completitud.
- Entrenado con una sola semilla y con tablas y agentes propios del autor; en el log de otra empresa, el baseline debe ser el log propio de esa empresa.
- El modelo no decide ni bloquea nada: no es un guardrail y no debe usarse como tal. Es una herramienta de revision offline para personas que escriben reglas.
- Idioma limitado al ingles.
- Contexto de prompt muy corto (256 tokens), lo que limita el historial de acciones que se puede considerar en cada puntuacion.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias del autor sobre el rendimiento en dominios distintos a los entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/SiliconPsycheLabs/gate-anomaly-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Silicon Psyche Labs: https://splabs.io
- tau-bench (benchmark de referencia para los dominios de atencion al cliente): no disponible en la informacion proporcionada.
