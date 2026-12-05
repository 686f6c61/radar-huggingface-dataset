# rrrpromex/CORU-10M-ACT

## Resumen

CORU-10M-ACT es un modelo ligero de enrutamiento de acciones para automatización, desarrollado por RRR PRO MEX como parte de la familia CORU Automation. No se trata de un modelo conversacional de propósito general, sino de un componente especializado: interpreta una instrucción en lenguaje natural y la mapea a una acción declarada en el esquema de una aplicación, produciendo propuestas estructuradas (herramienta, acción, parámetros, estado, señal de confirmación y solicitud de aclaración) que la aplicación anfitriona valida y ejecuta si está autorizada.

Con 9.995.264 parámetros y un vocabulario de 7.680 tokens, el modelo se entrena con 1.000 millones de tokens y se declara un esquema de 55 acciones repartidas en 23 espacios de nombres. Su contexto máximo es de 512 tokens, lo que confirma su carácter de capa de interpretación puntual y no de asistente de diálogo largo. Fue entrenado en Google TPU v5e con más de 25 horas acumuladas de acelerador y un programa de desarrollo de 20 etapas secuenciales.

Su relevancia radica en el creciente interés por modelos diminutos y de dominio específico que resuelven una única tarea (intent routing y function calling) con un coste de inferencia mínimo, pudiendo ejecutarse en CPU y en entornos TPU/XLA sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (runtime nativo CORU sobre PyTorch, tipo de transformer no especificado) |
| Parametros totales | 9.995.264 (~9,995M) |
| Parametros activos | no disponible (no se declara si es MoE; todo apunta a un modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales declarados por el autor: vocabulario de 7.680 tokens, esquema de 55 acciones en 23 espacios de nombres, entrenamiento sobre 1.000 millones de tokens en Google TPU v5e (más de 25 horas de acelerador agregado), programa de desarrollo en 20 etapas.

## Arquitectura y entrenamiento

La model card no especifica la arquitectura subyacente en detalle (tipo de transformer, capas, cabezas de atención), aunque el uso de un tokenizador propio de 7.680 tokens, safetensors, PyTorch y un contexto de 512 tokens sugiere un modelo compacto de tipo transformer entrenado desde cero para la tarea de enrutamiento. La inferencia se realiza mediante un runtime nativo de CORU sobre PyTorch con el backend de dispositivo compatible, con soporte declarado para CPU y entornos TPU/XLA, lo que es distintivo frente a la mayoría de modelos que solo optimizan para CUDA.

El entrenamiento se llevó a cabo sobre 1.000 millones de tokens en Google TPU v5e, con más de 25 horas de tiempo agregado de acelerador y un programa de desarrollo estructurado en 20 etapas secuenciales. No se detalla la composición del corpus ni si se aplicaron técnicas de alineación como RLHF o DPO; dado que el modelo genera propuestas estructuradas y no texto libre, lo previsible es un entrenamiento supervisado orientado a la salida estructurada, pero la model card no lo confirma. La innovación principal no es arquitectónica sino funcional: un contrato de salida JSON estricto (tool, action, parameters, status, needs_confirmation, clarification) que convierte al modelo en una capa segura de propuesta de acciones, reservando la ejecución y la autorización a la aplicación anfitriona.

## Capacidades

- Interpretacion de intencion: identifica la operacion que el usuario solicita a partir de una instruccion en lenguaje natural.
- Seleccion de herramienta: elige un tool o namespace entre los 23 espacios de nombres declarados en el esquema.
- Seleccion de accion: escoge una de las 55 acciones declaradas dentro de la herramienta seleccionada.
- Estructuracion de parametros: prepara los argumentos de la operacion como datos estructurados listos para validacion.
- Gestion de aclaraciones: cuando falta informacion o hay ambiguedad, devuelve una pregunta de aclaracion en el campo `clarification`.
- Senalizacion de confirmacion: expone mediante `needs_confirmation` si la aplicacion debe pedir aprobacion explicita al usuario antes de ejecutar.
- Salida estructurada legible por maquina: propuestas JSON en lugar de prosa libre, pensadas para integracion programatica.
- Inferencia en CPU y TPU/XLA: no requiere GPU, con un runtime nativo compartido para ambos entornos.
- No es un modelo conversacional generalista: no esta disenado para chat abierto, razonamiento largo ni generacion de texto creativo.

## Casos de uso

- Enrutamiento de instrucciones en asistentes de productividad: una aplicacion recibe "envia un correo a Maria con el resumen del proyecto" y el modelo devuelve la propuesta `{tool: email, action: send, parameters: {...}}` para que la app valide y ejecute; adecuado porque el enrutamiento es su unica tarea y puede correr en CPU en el mismo servidor.
- Automatizacion de comunicaciones: dentro de un workflow de mensajeria o correo, clasifica cada peticion del usuario y la dirige al conector configurado (enviar, programar, responder), gracias a su esquema de acciones de comunicacion.
- Gestion de notas y documentos: interpreta peticiones de creacion, actualizacion u operacion sobre documentos y las convierte en llamadas estructuradas a los adaptadores de la aplicacion.
- Tareas, recordatorios y calendario: identifica la accion de calendario o de tareas expuesta por el host (crear recordatorio, mover evento) y prepara los parametros para validacion.
- Operaciones de ficheros y almacenamiento: enruta peticiones de ficheros a adaptadores aprobados, con la senal de confirmacion como mecanismo de seguridad antes de operaciones destructivas.
- Busqueda y recuperacion de informacion: selecciona acciones configuradas de busqueda o de servicios web cuando el usuario pide informacion, integrandose en pipelines RAG o de automatizacion.
- Capa de function calling economica en edge o dispositivos modestos: al ejecutarse en CPU con ~10M de parametros, puede servir como router de intents en aplicaciones de escritorio o IoT sin GPU.
- Validacion humana en flujos criticos: el campo `needs_confirmation` permite disenar flujos donde toda accion sensible requiere aprobacion explicita del usuario antes de ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara cifras de entrenamiento (1.000 millones de tokens, 20 etapas, mas de 25 horas en TPU v5e) pero ninguna metrica de evaluacion comparativa (MMLU, HumanEval, precision de enrutamiento, etc.).

## Requisitos de hardware

- VRAM / memoria estimada: con ~10M de parametros en pesos de precision completa (aproximadamente 40 MB en FP32), el modelo cabe con holgura en la memoria de cualquier equipo; no se requiere GPU dedicada.
- GPU recomendadas: no son necesarias; el modelo esta pensado para CPU y para entornos TPU/XLA compatibles. Si se dispone de GPU, cualquier acelerador moderno bastaria, pero no aporta ventaja relevante.
- Consumer GPU: no aplica; la inferencia en CPU es el camino previsto por el autor.
- Opciones de despliegue: runtime nativo de inferencia CORU sobre PyTorch (via principal). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado el vocabulario no estandar y el contrato de salida propio, es probable que requiera el runtime del autor.
- Latencia y throughput: no disponibles, aunque el tamano del modelo y la ejecucion en CPU sugieren latencias bajas para la tarea de enrutamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CORU-10M-ACT | 9,995M | 512 tokens | Enrutamiento de acciones / function calling con salida estructurada | Apache 2.0 | Hugging Face, runtime nativo (CPU/TPU-XLA) |
| Gemma 2 2B (function calling) | 2.600M | 8.192 tokens | LLM generalista con tool calling via prompt | Licencia Gemma | Hugging Face, vLLM, llama.cpp, Ollama |
| Qwen2.5-0.5B-Instruct | 495M | 32.768 tokens | LLM generalista, tool calling basico | Apache 2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| Phi-3-mini-4k-instruct | 3.800M | 4.096 tokens | LLM generalista con function calling via prompt | MIT | Hugging Face, vLLM, llama.cpp |

CORU se diferencia de las alternativas en que es un modelo de una sola tarea con esquema cerrado de 55 acciones y salida JSON contractual, mientras que los LLM generalistas citados son mucho mas grandes, mas flexibles y mas caros de ejecutar, pero requieren ingenieria de prompts y parsing para lograr el mismo comportamiento de enrutamiento. No hay datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Contexto muy reducido: 512 tokens limitan su uso a instrucciones cortas; no puede procesar conversaciones largas ni documentos extensos.
- Un solo idioma declarado: ingles. No hay soporte declarado para castellano ni otros idiomas; las peticiones en otros idiomas pueden degradar el enrutamiento.
- Esquema cerrado: solo puede proposer las 55 acciones declaradas en su esquema; cualquier herramienta fuera de ese conjunto esta fuera de su alcance y requiere reentrenamiento o un modelo distinto.
- No ejecuta acciones: el modelo solo propone; la validacion, autorizacion y ejecucion corresponden a la aplicacion anfitriona, que debe validar siempre los parametros antes de ejecutar.
- Riesgo de alucinacion en parametros: como en todo modelo de este tipo, los valores de parametros propuestos deben tratarse como no fiables y someterse a validacion estricta, especialmente en operaciones de escritura o borrado.
- Sin benchmarks publicos: no hay metricas independientes de precision de enrutamiento, por lo que conviene evaluarlo sobre el propio esquema antes de llevarlo a produccion.
- Ecosistema limitado: la inferencia depende del runtime nativo CORU; no hay evidencia de compatibilidad con herramientas estandar (vLLM, llama.cpp, Ollama), lo que puede dificultar la integracion.
- Proyecto de autor individual con adopcion muy temprana (117 descargas, 0 likes en el momento de la ficha): conviene extremar la revision de codigo y pesos antes de uso en produccion.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/rrrpromex/CORU-10M-ACT
- Repositorio del runtime y codigo fuente (GitHub): https://github.com/rrrpro-ai/CORU-10M-ACT
- Perfil de actualizaciones de marca (Bluesky): https://bsky.app/profile/rrrpro.bsky.social
- Contacto profesional del autor (LinkedIn): https://www.linkedin.com/in/rrrpromex
