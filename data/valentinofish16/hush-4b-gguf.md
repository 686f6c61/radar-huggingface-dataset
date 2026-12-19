# ValentinoFish16/hush-4b-GGUF

## Resumen

Hush 4B (s-v03-r4) es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, fusionado y cuantizado a Q4_K_M para su uso con llama.cpp. Lo publica el usuario ValentinoFish16 en Hugging Face bajo licencia Apache-2.0 y esta orientado a funcionar como asistente personal privado que se ejecuta integramente en el ordenador del usuario, tanto en Apple Silicon como en maquinas con GPU.

El modelo esta entrenado especificamente para el harness de Hush: guardar y recuperar hechos en forma de formularios JSON, buscar y leer correos y eventos de calendario, proponer acciones sobre correo y calendario que el usuario aprueba, planificacion y respuestas breves y fundamentadas. Es un modelo solo en ingles, con una ventana de contexto operativa de 16384 tokens segun el comando de despliegue recomendado.

Su relevancia reside en que demuestra un caso de ajuste fino muy focalizado: un modelo base generalista de 4B parametros adaptado a un conjunto cerrado de tareas de asistente con tool calling, con mejoras medibles en su propio banco de pruebas (80/81 frente a 74/81 del base) a costa de un ligero retroceso en IFEval (75,2 frente a 83,2). La publicacion tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (valor usado en el comando de despliegue recomendado) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, build b13267) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen/Qwen3.5-4B, fusionado con el modelo base y posteriormente cuantizado a Q4_K_M para llama.cpp. No se detallan en la informacion disponible la arquitectura interna del base (tipo de atencion, capas, dimensiones) ni el numero de tokens de entrenamiento del ajuste.

Los datos de entrenamiento proceden de dos fuentes. Por un lado, escenarios de Hush escritos por un modelo profesor de licencia abierta, Qwen/Qwen3-30B-A3B-Instruct-2507 (Apache-2.0), renderizados a traves del codigo real de Hush y filtrados mediante comprobaciones de codigo; no se usan datos de usuario. Por otro, prompts generales de seguimiento de instrucciones de allenai/IF_multi_constraints_upto5 (ODC-BY), con respuestas verificadas con los verificadores IFEvalG de allenai/open-instruct (Apache-2.0). El autor indica explicitamente que no se emplearon conjuntos de test de benchmarks ni salidas de modelos cerrados durante el entrenamiento. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuestas breves y fundamentadas ("short, grounded answers").
- Guardado y recuperacion de hechos del usuario en forma de formularios JSON.
- Tool calling orientado a busqueda y lectura de correo (search_email, read_email) y listado de eventos de calendario (list_events).
- Propuesta de acciones sobre correo y calendario como formularios que el usuario debe aprobar antes de ejecutarse.
- Planificacion de tareas dentro del harness de Hush.
- Seguimiento de instrucciones con restricciones multiples (evaluado con IFEval e IFBench).
- Modo de razonamiento desactivable: los resultados publicados se obtuvieron con "thinking off".
- Solo ingles; no se documentan capacidades de vision, audio ni multilingues.

## Casos de uso

- Asistente personal local: el modelo se ejecuta con llama.cpp en el propio equipo del usuario (Apple Silicon o GPU) y gestiona conversaciones con memoria de hechos almacenados como JSON, sin enviar datos a servicios externos.
- Gestion de correo electronico: mediante las herramientas search_email y read_email, el modelo localiza mensajes relevantes y resume su contenido para responder consultas del usuario.
- Organizacion de agenda: con list_events, el modelo consulta eventos de calendario y responde preguntas sobre disponibilidad o proximas citas.
- Automatizacion con aprobacion humana: el modelo redacta acciones de correo o calendario en forma de formularios que el usuario revisa y aprueba, lo que reduce el riesgo de ejecutar operaciones no deseadas.
- Planificacion de tareas: el modelo descompone peticiones en pasos dentro del harness de Hush, apoyandose en las herramientas disponibles.
- Integracion en pipelines con llama.cpp: el comando `llama-server -m hush-4b-s-v03-r4-Q4_K_M.gguf -c 16384 --jinja` permite exponer el modelo como servidor compatible con plantillas Jinja para tool calling.
- Evaluacion de ajustes finos focalizados: sirve como referencia metodologica para quien quiera adaptar un modelo de 4B a un dominio cerrado con datos generados por un profesor abierto y verificaciones automaticas.

## Benchmarks y rendimiento

| Modelo | Hush Bench (81 casos, k=3) | IFEval prompt-strict | IFBench prompt-strict |
|---|---|---|---|
| Hush 4B (este modelo) | 80/81, pass@1 100% | 75,2 | 31,7 |
| Qwen3.5-4B (base, Q4_K_M) | 74/81 | 83,2 | 28,7 |

Las mismas condiciones de harness y ajustes se aplicaron a ambas filas, con thinking desactivado y decodificacion greedy para IFEval e IFBench. El modelo mejora al base en su banco especifico (80/81 frente a 74/81) y en IFBench (31,7 frente a 28,7), pero empeora en IFEval (75,2 frente a 83,2).

Latencia publicada: mediana de respuesta de 2,4 s en una NVIDIA L4 y 1,3 s en un Apple M4 Max, con llama.cpp build b13267.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 4B en Q4_K_M se situa en el entorno de 3 GB de pesos, mas la memoria de contexto y del servidor llama.cpp.
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4 y Apple M4 Max; no se publican otras recomendaciones.
- GPU de consumo: no se indica compatibilidad concreta, pero el tamano del modelo en Q4_K_M permite su ejecucion en GPU de consumo con memoria suficiente.
- Despliegue: llama.cpp (build b13267) mediante `llama-server`; el autor indica que Hush descarga y ejecuta el modelo automaticamente.
- Latencia: mediana de 2,4 s en NVIDIA L4 y 1,3 s en Apple M4 Max. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hush Bench | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hush 4B (este modelo) | 4B | 16384 tokens (uso recomendado) | 80/81 | 75,2 | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 74/81 | 83,2 | Apache-2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales (MoE) | no disponible | no evaluado | no disponible | Apache-2.0 | Hugging Face |

El profesor Qwen3-30B-A3B-Instruct-2507 no es un competidor directo, sino el modelo que genero los datos de entrenamiento; se incluye por su papel en el proceso. No se dispone de comparativas con otros asistentes ajustados de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas no esta cubierto por el entrenamiento.
- El ajuste esta especializado en el harness de Hush: fuera de ese conjunto de herramientas y flujos, el rendimiento puede degradarse respecto al modelo base, como sugiere el descenso en IFEval.
- Riesgo de alucinacion no cuantificado; el autor enfatiza respuestas "grounded", pero no se publican tasas de error factual.
- Los resultados de Hush Bench son autoinformados por el autor, con 81 casos y un unico conjunto de evaluacion; no hay validacion independiente.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos sin cuantizar; no se publican comparativas con otras cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia de uso en produccion por terceros.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del base Qwen3.5-4B, cuyos terminos adicionales no se detallan en la informacion disponible.
- Las acciones sobre correo y calendario requieren aprobacion del usuario por diseno; integrarlas sin ese paso aumentaria el riesgo de operaciones no deseadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ValentinoFish16/hush-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de instrucciones: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Verificadores IFEvalG: https://github.com/allenai/open-instruct
