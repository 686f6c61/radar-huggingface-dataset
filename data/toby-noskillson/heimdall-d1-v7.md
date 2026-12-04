# Toby-NoSkillSon/heimdall-d1-v7

## Resumen

Heimdall D1 V7 es un modelo de clasificación de texto en inglés (aunque entrenado con datos multilingües) desarrollado por el usuario independiente Toby-NoSkillSon. Se trata de un fine-tune completo del modelo LiquidAI/d1-2B, de arquitectura LFM y aproximadamente 2.000 millones de parámetros, del que solo se utiliza la parte de texto. Su función es actuar como el "decisor" dentro de un asistente de voz llamado Heimdall: escucha la conversación en directo y determina, momento a momento, si el habla va dirigida al asistente.

El modelo resuelve un problema concreto de los asistentes de voz: eliminar la necesidad de una palabra de activación (wake word). Para ello clasifica cada fragmento de habla en una de tres categorías: `send` (el habla es para el asistente y está completa para actuar), `wait` (puede ser para el asistente pero el hablante aún está formando la idea) y `not_for_heimdall` (un aparte, contenido multimedia, una cita o una conversación con otra persona). Adicionalmente, en los casos `send` puede seleccionar una frase corta de acuse de recibo.

Es relevante por su enfoque especializado: en lugar de un modelo generalista, es un clasificador de turnos de conversación (turn-taking) y detección de destinatario (addressee detection) afinado sobre una base pequeña y eficiente. Los pesos publicados son únicamente la versión cuantizada a 4 bits en formato MLX (1,4 GB), pensada para ejecutarse en hardware Apple Silicon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM (LiquidAI), transformer; solo la parte de texto del modelo base |
| Parámetros totales | aproximadamente 2B (modelo base LiquidAI/d1-2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX affine, group size 64) en las capas lineales del tronco; embedding y cabeza en BF16 |
| Idiomas soportados | en, pl, de, es, fr, it, nl, pt, ru, uk |
| Licencia | LFM Open License v1.0 (lfm1.0), uso comercial permitido por debajo del límite de ingresos que fija la licencia |
| Formato de pesos | safetensors (MLX), carpeta `int4/` de 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) del modelo LiquidAI/d1-2B, de arquitectura LFM y unos 2.000 millones de parámetros, utilizando únicamente su parte de texto. El entrenamiento se realizó con MLX sobre un MacBook con chip M5 Max. No se entrena desde cero: parte de una cadena de versiones previas. La V5 se afinó desde el modelo base con 68.027 ejemplos (123 millones de tokens, 2.126 pasos, una época); la V6 continuó desde la V5 con 32.175 ejemplos (52 millones de tokens, 1.006 pasos, una época); y la V7 continuó desde la V6 con 18.697 ejemplos (26 millones de tokens, 585 pasos, una época). En total, alrededor de 201 millones de tokens de fine-tuning.

La innovación principal no es arquitectónica sino de aplicación: el modelo se entrena sobre una pregunta fija (definida en `dispatch_question.json`) que nombra al usuario "Toby" y al asistente "Heimdall", y recibe como entrada el estado de la conversación en texto plano (nombre del asistente, nombre del usuario, historial cronológico y habla pendiente desde el último `send`). La salida es un veredicto (`send`, `wait` o `not_for_heimdall`), sus probabilidades y, en caso de `send`, la opción elegida, que puede incluir una frase corta de acuse de recibo. Las probabilidades del veredicto se calibran mediante una temperatura almacenada en `int4/calibration.json`. Los datos de entrenamiento incluyen atribuciones a Amazon MASSIVE (CC BY 4.0) y Tatoeba (CC BY 2.0 FR). No se detalla si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en tres clases para detección de destinatario y gestión de turnos: `send`, `wait` y `not_for_heimdall`.
- Detección de si el habla va dirigida al asistente sin necesidad de palabra de activación.
- Distinción entre habla dirigida al asistente, apartes, contenido multimedia, citas y conversaciones con terceros.
- Selección de una frase corta de acuse de recibo (por ejemplo, "Let me check." o "On it.") cuando el veredicto es `send`.
- Salida de probabilidades calibradas por clase mediante temperatura.
- Procesamiento de estado de conversación multi-turno en formato de texto plano.
- Capacidad multilingüe declarada para diez idiomas (en, pl, de, es, fr, it, nl, pt, ru, uk), aunque el pipeline y la documentación están orientados al inglés.
- No procesa audio: requiere un sistema de reconocimiento de voz previo que transcriba el habla a texto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un clasificador, no un generador de propósito general.

## Casos de uso

- Asistentes de voz sin palabra de activación: el modelo decide en cada momento si el habla va dirigida al asistente, lo que permite activar la acción sin que el usuario tenga que pronunciar una wake word.
- Gestión de turnos en conversaciones en vivo: distingue cuándo el hablante ha terminado su petición (`send`) de cuándo aún está formando la idea (`wait`), evitando respuestas prematuras.
- Filtrado de ruido conversacional: clasifica como `not_for_heimdall` los apartes, conversaciones con terceros, contenido multimedia o citas, evitando que el asistente responda a estímulos irrelevantes.
- Acuse de recibo inmediato: en los casos `send`, selecciona una frase corta ("Let me check.", "On it.") para dar feedback al usuario mientras se procesa la petición real.
- Integración en pipelines de voz domésticos: combinado con un motor de reconocimiento de voz y un motor de MLX en Rust (como hace Heimdall), permite construir asistentes locales que no envían audio a la nube.
- Prototipado de interfaces conversacionales: sirve como componente de detección de destinatario en sistemas de diálogo multimodales o de sala, donde hay que decidir si el habla se dirige al sistema o a otras personas presentes.
- Investigación en turn-taking: útil como referencia para estudiar detección de destinatario y clasificación de turnos con modelos pequeños (2B) afinados sobre datos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados ocupan 1,4 GB en cuantización de 4 bits (MLX), por lo que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon.
- GPU recomendadas: el modelo está publicado en formato MLX y está pensado para ejecutarse en Apple Silicon (el autor lo entrenó en un MacBook con M5 Max). No se documenta soporte para GPU NVIDIA.
- ¿Cabe en GPU de consumo? El formato MLX está orientado a hardware Apple; en ese ecosistema sí cabe en equipos con memoria unificada de 8 GB o más. Para GPU NVIDIA no se proporcionan pesos en ese formato.
- Opciones de despliegue: MLX (librería `mlx` >= 0.32.4), con el script `heimdall_d1_mlx.py` incluido en el repositorio; el motor Rust MLX de Heimdall carga la carpeta `int4/`. Requiere `torch` y `transformers` en CPU para construir el prompt con el código propio de d1-2B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heimdall D1 V7 | ~2B | no disponible | Clasificación de turnos / detección de destinatario | LFM Open License v1.0 | Hugging Face, solo MLX 4-bit |
| LiquidAI/d1-2B | ~2B | no disponible | Modelo base LFM (texto) | LFM Open License v1.0 | Hugging Face |
| Heimdall D1 V6 | ~2B | no disponible | Versión previa del mismo clasificador | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (clasificadores de turn-taking y detección de destinatario) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo lee texto, no audio: depende de un sistema de reconocimiento de voz previo que transcriba el habla.
- Está entrenado sobre una pregunta fija que nombra al usuario "Toby" y al asistente "Heimdall"; para usarlo con otros nombres hay que modificar la primera línea del estado de la conversación.
- La documentación y el pipeline están orientados al inglés, aunque se declaran diez idiomas; el rendimiento real en idiomas distintos del inglés no se documenta.
- Es un clasificador especializado, no un modelo generativo de propósito general: no se documentan capacidades de tool calling, razonamiento multi-paso ni generación libre.
- Riesgo de alucinación en el sentido de clasificaciones erróneas (falsos `send` o falsos `not_for_heimdall`), especialmente en conversaciones ambiguas o con ruido de transcripción.
- Sesgos conocidos: no se documentan; los datos de entrenamiento incluyen Amazon MASSIVE y Tatoeba, con las atribuciones indicadas en NOTICE.
- Licencia LFM Open License v1.0: el uso comercial solo se permite por debajo del límite de ingresos que fija la licencia; hay que conservar la licencia y la atribución en cualquier copia.
- Solo se publican los pesos en 4 bits MLX; no hay versiones en otros formatos (GGUF, safetensors estándar) ni en otras precisiones.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un proyecto muy reciente y de nicho, sin validación externa conocida.
- No se publican los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v7
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Versión previa Heimdall D1 V6: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v6
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
- Atribuciones de datos de entrenamiento: incluidas en el repositorio (archivo NOTICE)
