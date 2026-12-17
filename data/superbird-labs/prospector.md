# superbird-labs/prospector

## Resumen

Prospector es un adaptador LoRA de 2B parámetros desarrollado por superbird labs sobre el modelo base Qwen/Qwen3.5-2B, especializado en responder preguntas sobre bases de datos mediante el protocolo MCP (Model Context Protocol). El modelo no ve el esquema de la base de datos de antemano: debe descubrirlo llamando a herramientas de lectura (`list_tables`, `describe_table`, `read_query`) y luego escribir la consulta SQL adecuada para dar una respuesta numérica o nominal exacta.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) durante 30 pasos en una sola GPU L40S en 55 minutos, con LoRA de rango 16 y una recompensa binaria que premia únicamente respuestas correctas sin ambigüedad. El resultado es una mejora del 48,4% al 81,5% de acierto en 184 preguntas retenidas sobre la base de datos Chinook, lo que lo convierte en un ejemplo reproducible y bien documentado de cómo aplicar RL a un modelo pequeño para tareas de agente con llamadas a herramientas.

Su relevancia actual radica en que demuestra que un modelo de 2B parámetros puede aprender a operar de forma fiable sobre bases de datos reales mediante MCP, con receta completa abierta (configuraciones, entorno, recompensa y walkthrough) bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrido: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), ancho 2048 |
| Parámetros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de entrenamiento: hasta 8 turnos de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

Prospector es un adaptador LoRA (rango 16) montado sobre Qwen/Qwen3.5-2B, un transformer híbrido que combina 18 capas de gated DeltaNet (memoria de ejecución rápida) con 6 capas de full attention en un patrón 3:1, con ancho de 2048. El modelo se entrenó con GRPO (Group Relative Policy Optimization) durante 30 pasos en una única GPU L40S, con una tasa de aprendizaje de 5e-5 con decaimiento coseno hasta una décima parte, 16 preguntas por paso con 8 rollouts cada una, y hasta 8 turnos de 512 tokens por episodio.

La innovación técnica principal es la recompensa binaria: 1 si la respuesta es correcta (en cualquier formulación, con números exactos al céntimo y nombres completos), 0 en caso contrario. Las respuestas que listan conjeturas reciben 0, lo que penaliza el hedging. El entrenamiento se realizó sobre la base de datos Chinook (MIT) a través del servidor de referencia mcp-server-sqlite con herramientas de solo lectura. El autor documenta explícitamente tres lecciones: puntuar la habilidad y no el formato (la versión inicial solo premiaba etiquetas de respuesta y daba 0% al base aunque encontrara respuestas en prosa), corregir la recompensa para que las listas cortas de conjeturas no puntuaran, y usar LR constante 1e-4 (que provocó más llamadas a herramientas hasta agotar turnos) frente a la mitad de tasa con decaimiento coseno que sí funcionó.

## Capacidades

- Respuesta a preguntas sobre bases de datos mediante llamadas a herramientas MCP (`list_tables`, `describe_table`, `read_query`).
- Descubrimiento autónomo del esquema: el modelo no recibe el esquema de antemano y debe explorarlo con las herramientas.
- Generación de consultas SQL de solo lectura sobre SQLite.
- Razonamiento multi-paso con hasta 8 turnos de 512 tokens por episodio.
- Tool calling / function calling con herramientas MCP.
- Cumplimiento de presupuesto de turnos: aprende a comprometerse con una respuesta en lugar de seguir explorando.
- Inglés como único idioma soportado.
- Modo de pensamiento desactivado (`enable_thinking=False`) en la configuración de ejecución recomendada.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Consulta en lenguaje natural sobre bases de datos propias: apuntar el modelo a un servidor MCP sobre SQLite, PostgreSQL o una API interna y reentrenar con preguntas propias; el kit está diseñado exactamente para ese intercambio de base de datos.
- Asistente de analítica auditable: cada respuesta proviene de llamadas a herramientas registrables y reproducibles, no de memoria, lo que permite registrar y reproducir el razonamiento.
- Plantilla para RL de agentes: es un ejemplo limpio y reproducible de cómo GRPO enseña a un modelo pequeño a dejar de explorar y comprometerse con una respuesta.
- Automatización de informes sobre catálogos musicales o de productos: el modelo puede calcular duraciones, contar registros o listar entidades con precisión numérica al céntimo.
- Integración en pipelines de CI/CD para validación de consultas: puede usarse como agente de solo lectura que verifica el estado de una base de datos antes de desplegar.
- Educación y prototipado de agentes MCP: al ser un adaptador LoRA pequeño (0,1 GB de repo) y con receta pública, sirve para enseñar el ciclo completo de entrenamiento con RL.
- Despliegue en dispositivo: por su tamaño de 2B y su naturaleza de adaptador, es candidato para entornos con recursos limitados (aunque no se publican requisitos de VRAM concretos).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card:

| Modelo / checkpoint | Acierto (184 preguntas retenidas) | Sin respuesta |
|---|---|---|
| Base Qwen3.5-2B | 48,4% | 0,0% |
| Paso 10 | 69,0% | 0,0% |
| Paso 20 | 78,8% | 1,1% |
| Paso 30 (Prospector) | 81,5% | 0,5% |
| Paso 40 | 77,7% | 4,9% |

Evaluación externa (servido fuera del entrenamiento, mismas 184 preguntas): base 52,7% → adaptador 89,1%; 67 respuestas fijadas, 0 rotas; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas sin respuesta por agotar turnos frente a 68. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el modelo base es de 2B parámetros; el adaptador LoRA ocupa 0,1 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única L40S.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre Qwen/Qwen3.5-2B), o `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` con el adaptador cargado en tiempo de ejecución.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prospector (superbird-labs) | 2B (adaptador LoRA sobre Qwen3.5-2B) | no disponible | 81,5% en 184 preguntas retenidas (Chinook/MCP) | Apache-2.0 | Hugging Face (62 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 48,4% en la misma evaluación | no disponible | Hugging Face |
| cetusian/octorig-2b | 2B | no disponible | no disponible | no disponible | Hugging Face (publicación alternativa del mismo modelo) |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes MCP sobre bases de datos) en la información proporcionada.

## Limitaciones y advertencias

- Una sola base de datos (Chinook, MIT) y 15 tipos de pregunta: para una base de datos nueva o preguntas nuevas hay que reentrenar.
- Los nombres deben coincidir tal cual están almacenados; una ortografía distinta se considera incorrecta.
- Una sola ejecución y una sola semilla: se esperan unos pocos puntos de variación.
- Riesgo de alucinación: aunque la recompensa penaliza el hedging, el modelo puede dar respuestas incorrectas con formulación segura; el autor documenta que la evaluación externa fija 67 respuestas y rompe 0, pero no garantiza ausencia de errores.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: el modelo se entrenó con `enable_thinking=False` y un presupuesto fijo de turnos; fuera de ese régimen (más turnos, otro prompt, otro servidor MCP) el rendimiento puede degradarse.
- El adaptador depende del modelo base Qwen/Qwen3.5-2B; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/prospector
- Demo (ejecuciones reales): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta completa: https://docs.superbirdlabs.com/models/a-02/
- Ejecución offline: https://docs.superbirdlabs.com/models/a-02/#run-it
- Todos los modelos: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Kit de ejemplo MCP: https://docs.surogate.ai/engine/examples/kits/mcp/
- Motor surogate: https://github.com/invergent-ai/surogate
- Base de datos Chinook: https://github.com/lerocha/chinook-database
- Servidor MCP SQLite: https://pypi.org/project/mcp-server-sqlite/
- Protocolo MCP: https://modelcontextprotocol.io
- Publicación alternativa: https://huggingface.co/cetusian/octorig-2b
- Modelo relacionado (Tracker): https://huggingface.co/superbird-labs/tracker
