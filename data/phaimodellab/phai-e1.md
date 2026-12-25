# PhaiModelLab/Phai-E1

## Resumen

Phai-E1 es un modelo de tipo "cerebro robótico" desarrollado por PhaiModelLab sobre Qwen/Qwen3.5-4B-Instruct, entrenado mediante instruction tuning (SFT) para planificación de trayectorias y tareas de horizonte largo en robots. Actúa como capa de razonamiento y planificación: recibe entradas multimodales (texto e imagen) y emite llamadas a herramientas estructuradas que un ejecutor externo interpreta, desacoplando así planificación de control.

Su relevancia radica en el enfoque de planificador ligero (4.539 millones de parámetros, es decir, 4,5 mil millones) que puede desplegarse en el propio robot o en dispositivos de borde, con integración profunda en el framework de IA encarnada PhanthyMotus (Agent Loop, bus de datos MCP y biblioteca de habilidades). El post-entrenamiento se realizó con más de 100.000 trayectorias reales recogidas en múltiples tipos de robot y escenarios, más datos de simulación, cubriendo planificación, descomposición de tareas, llamada a herramientas y replanificación ante fallos.

La ficha se publica con licencia Apache 2.0 y soporte para chino e inglés. El modelo está etiquetado en el Hub para el pipeline `robotics` y la tarea `image-text-to-text`. La longitud de contexto no está indicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen/Qwen3.5-4B-Instruct; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 mil millones) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizaciones estándar de transformers, sin detalle en la información) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 (sujeta a los términos de la licencia del modelo base Qwen3.5-4B-Instruct) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Phai-E1 parte de Qwen/Qwen3.5-4B-Instruct, un modelo de 4,5 mil millones de parámetros con arquitectura transformer y capacidades de entrada imagen-texto, y lo somete a post-entrenamiento supervisado (SFT) para convertirlo en un planificador de tareas robóticas. El modelo se enmarca dentro del framework PhanthyMotus y se conecta a su Agent Loop, su bus de datos MCP y su sistema de habilidades, de forma que el bucle percepción-pensamiento-ejecución se cierra en robots reales.

El entrenamiento SFT emplea más de 100.000 trayectorias reales de robots recogidas en múltiples tipos de robot y escenarios, complementadas con trayectorias generadas en simulación. Los datos cubren escenarios de planificación, descomposición de tareas, llamada a herramientas y replanificación ante fallos. No se dispone de información sobre número total de tokens empleados, composición detallada del dataset, ni sobre uso de técnicas RLHF o DPO. La innovación principal es el desacoplamiento explícito entre planificación y control: el modelo genera tool calls estructurados y un ejecutor externo (planificador de movimiento, biblioteca de habilidades) los interpreta y ejecuta.

## Capacidades

- Planificación de alto nivel en tareas robóticas de horizonte largo, con descomposición en subtareas.
- Generación de llamadas a herramientas estructuradas (tool calling / function calling) como salida principal para ejecutores externos.
- Replanificación guiada por fallos: cuando el ejecutor devuelve un error o un estado inesperado, el modelo revisa el plan y emite nuevas tool calls.
- Entrada multimodal imagen-texto (VLM), lo que permite condicionar la planificación en observaciones visuales descritas o adjuntas.
- Razonamiento multi-paso orientado a agentes dentro de un bucle tipo Agent Loop (PhanthyMotus).
- Soporte de los idiomas chino e inglés.
- Integración con el bus de datos MCP y el sistema de habilidades de PhanthyMotus.
- No se documentan capacidades de audio, visión generativa ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Planificación de tareas en robots de manipulación: el modelo recibe el objetivo en lenguaje natural y la observación visual, y emite tool calls hacia el planificador de movimiento o la biblioteca de habilidades para ejecutar secuencias largas descompuestas en subtareas.
- Replanificación ante fallos en tiempo de ejecución: cuando una habilidad devuelve error (agarre fallido, obstáculo detectado), Phai-E1 revisa el plan y emite nuevas tool calls; su tamaño de 4,5 mil millones de parámetros y bajo consumo de memoria permiten la respuesta en el propio robot o en un dispositivo de borde.
- Despliegue como capa de planificación sobre un controlador VLA existente: el modelo se empareja con un VLA (por ejemplo, Pi0.5) como planificador de 4B, mejorando generalidad y robustez frente a usar solo el VLA, según la evaluación en LIBERO-Pro del autor.
- Integración en el framework PhanthyMotus: el modelo funciona directamente como cerebro de planificación dentro del Agent Loop, consumiendo el bus MCP y la biblioteca de habilidades de la plataforma para cerrar el bucle percepción-pensamiento-ejecución.
- Agente de automatización de flujos con herramientas en entornos de borde: el soporte de tool calling y la gestión de estados de error permiten usarlo como orquestador de acciones en pipelines donde las herramientas devuelven éxito o fallo y el agente debe decidir el siguiente paso.
- Prototipado e investigación en IA encarnada: su licencia Apache 2.0, tamaño reducido y formato safetensors facilitan la experimentación en laboratorio con robots y simuladores, incluyendo estudio de estrategias de planificación y replanificación frente a líneas base VLA puras.
- Asistencia en tareas de planificación multimodal con imágenes: al ser un modelo image-text-to-text, puede recibir una imagen del escenario y un objetivo textual para producir un plan accionable en forma de secuencia de tool calls.

## Benchmarks y rendimiento

El autor evalúa Phai-E1 como planificador de 4B emparejado con el VLA Pi0.5 en LIBERO-Pro, informando de forma cualitativa de una mejora significativa en la tasa de éxito media frente a una solución puramente VLA, con mayor generalidad y robustez. Los resultados se presentan en cinco gráficos de barras (subconjuntos Goal, Spatial, Object y 10, y promedio total) incluidos en la model card, sin cifras numéricas en el texto.

| Benchmark | Resultado | Comparacion |
|---|---|---|
| LIBERO-Pro (Goal / Spatial / Object / 10 / Total) | Solo gráficos en la model card; cifras numéricas no disponibles en la información textual | Mejora cualitativa del planificador 4B + Pi0.5 VLA frente a VLA puro, según el autor |

No se han publicado resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en FP16/BF16 para 4.539 millones de parámetros más overhead de activaciones y KV cache (el tamaño del repositorio es de 9,1 GB); alrededor de 5-6 GB en cuantización de 8 bits y 3-4 GB en cuantización de 4 bits, valores estimados a partir del recuento de parámetros, ya que el autor no publica cifras específicas.
- GPU recomendadas: el modelo está diseñado para despliegue en el propio robot o en dispositivos de borde; en servidor, GPU de clase A100, H100, L40S o similares sobran para esta escala; no se publican configuraciones concretas.
- GPU de consumo: cabe en GPU de consumo tipo RTX 4090 o RTX 3090 en FP16/BF16 y en tarjetas con 8-12 GB en cuantización de 4-8 bits; la estimación es propia y no está confirmada oficialmente.
- Opciones de despliegue: transformers (librería declarada en el Hub), más alternativas estándar compatibles con pesos safetensors como vLLM o TGI; el modelo está marcado como `endpoints_compatible`. El soporte específico de llama.cpp/Ollama con GGUF no está documentado en la información proporcionada.
- Latencia y throughput: no disponibles; el autor destaca "respuesta rápida" y la idoneidad para planificación en tiempo real sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phai-E1 | 4,539 mil millones | no disponible | Planificador robótico multimodal con tool calling | Apache 2.0 (con términos del base Qwen3.5-4B-Instruct) | Hugging Face: PhaiModelLab/Phai-E1 |
| Qwen/Qwen3.5-4B-Instruct | 4 mil millones (según ID del base) | no disponible | LLM multimodal de propósito general | no disponible en la información | Hugging Face |
| Pi0.5 VLA | no disponible | no disponible | Controlador de visión-lenguaje-acción | no disponible en la información | Referenciado como VLA externo usado en la evaluación del autor |

Nota: el texto de la model card menciona a Pi0.5 VLA como componente de control emparejado en la evaluación; sus características concretas no estaban en la información proporcionada.

## Limitaciones y advertencias

- Es una capa de planificación, no un controlador: genera tool calls para un ejecutor externo y no debe usarse para control directo de bajo nivel del robot.
- Especialización de dominio: está optimizado para planificación encarnada, por lo que su rendimiento en tareas de propósito general puede diferir del modelo base Qwen3.5-4B-Instruct.
- Fiabilidad de la salida: el autor advierte de que los planes y tool calls generados pueden contener errores o acciones inseguras; en despliegue real se recomienda validación humana y mecanismos de seguridad de respaldo.
- Riesgo de alucinación en la planificación y en la selección de herramientas; no se documenta ningún procedimiento de mitigación en la información disponible.
- Cobertura de idiomas limitada a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- Longitud de contexto no publicada, por lo que no puede garantizarse el manejo de historiales largos de planificación.
- Licencia: aunque el Hub declara Apache 2.0, el autor indica que el uso o distribución de los pesos requiere cumplir los términos de la licencia del base Qwen3.5-4B-Instruct, cuyo texto no estaba en la información disponible.
- Integración principal con PhanthyMotus: fuera de ese stack, las capacidades de planificación y tool calling pueden requerir adaptación.
- Recuento de descargas y likes en el Hub: 0 en el momento de la consulta (creado el 2026-12-24), lo que indica una versión recién publicada y sin validación comunitaria constatable.

## Enlaces

- Hugging Face: https://huggingface.co/PhaiModelLab/Phai-E1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Instruct
- Framework PhanthyMotus (web): https://motus.phanthy.com/en
- Framework PhanthyMotus (repositorio): https://github.com/4paradigm/phanthymotus/
- Video de demostración: https://huggingface.co/PhaiModelLab/Phai-E1/resolve/main/_demo.mp4
