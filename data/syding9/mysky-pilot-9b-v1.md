# syding9/MySky-Pilot-9B-v1

## Resumen

MySky-Pilot-9B-v1 es el primer checkpoint de código abierto de la familia de modelos MySky, orientada al control de escritorio en modo full-duplex. Lo publica el usuario syding9 en Hugging Face y está construido adaptando una base multimodal de 9B (identificada en la model card como Qwen3.5-9B / AURA) a un formato compacto de acciones atómicas de escritorio denominado Skydive-17, además de una estructura de turn-gating full-duplex con etiquetas silent y respond.

El modelo no pretende ser un asistente generalista, sino el componente de decisión de un agente GUI: recibe capturas de pantalla y texto, y emite acciones atómicas como mover el cursor, hacer clic, escribir, desplazar o detener la ejecución. Su relevancia radica en que propone un protocolo de salida explícito y compacto para computer-use, pensado para integrarse en un runtime de escritorio concreto (MySky) y con soporte de interrupción por voz en tiempo real.

El repositorio se creó el 22 de diciembre de 2026 y no presenta descargas ni likes en el momento de la consulta. La model card indica que v1 está orientado a tareas de escritorio simples y cotidianas, y que una versión v2 con mejor planificación multi-paso está en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen3.5-9B / AURA (detalles internos no disponibles) |
| Parametros totales | 9B (según el nombre del checkpoint) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repo: 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

La model card describe el modelo como una adaptación de una base multimodal de 9B (Qwen3.5-9B / AURA) al formato de acciones atómicas Skydive-17 y a una estructura full-duplex de control de turno con etiquetas silent y respond. El formato Skydive-17 emplea líneas de texto plano con comandos como `move X,Y`, `click`, `text ...`, `scroll`, `press` o `stop`, lo que simplifica el parsing y reduce la ambigüedad en la ejecución de acciones sobre interfaz gráfica.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card afirma que el grounding visual y las capacidades generales permanecen cercanas al modelo base upstream, lo que sugiere un ajuste fino orientado a la tarea más que un reentrenamiento desde cero. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones atómicas de escritorio en el formato Skydive-17 (`move`, `click`, `text`, `scroll`, `press`, `stop`).
- Comprensión de imágenes y texto (pipeline image-text-to-text), orientada al grounding visual de elementos de interfaz.
- Control de turno full-duplex mediante etiquetas silent y respond, que permiten al modelo decidir cuándo intervenir y cuándo permanecer en silencio.
- Soporte de interrupción y redirección por voz en tiempo real (voice barge-in / steering) cuando se integra con el runtime MySky.
- Ejecución de tareas de escritorio simples y cotidianas: búsqueda, clic, escritura y desplazamiento.
- No se documentan capacidades de tool calling genérico, razonamiento matemático, generación de código ni multilingüismo más allá de lo heredado del modelo base.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo recibe una captura de pantalla y emite secuencias de acciones atómicas (`move`, `click`, `text`) que el runtime MySky ejecuta, siendo adecuado para flujos cortos y bien definidos.
- Asistentes de escritorio con interacción por voz: la estructura full-duplex con etiquetas silent y respond permite que el agente escuche de forma continua y solo actúe cuando corresponde, con soporte de interrupción por voz.
- Rellenado de formularios y entrada de datos: la emisión de comandos `text` y `press` facilita la escritura en campos y el envío mediante teclas, reduciendo la necesidad de lógica ad hoc en el cliente.
- Navegación guiada por interfaz gráfica: el grounding visual permite localizar botones y campos sobre la pantalla y desplazarse con `scroll` en páginas y aplicaciones.
- Prototipado de agentes computer-use en investigación: el formato Skydive-17, compacto y basado en líneas, simplifica el análisis de trazas y la evaluación de políticas de acción.
- Integración en pipelines de automatización de pruebas de UI: el modelo puede generar secuencias de acciones reproducibles sobre una aplicación para validar flujos de usuario básicos.
- Demostraciones de control de escritorio en tiempo real: combinado con un backend compatible con OpenAI y `vllm-omni`, sirve para prototipos de agentes que reaccionan a eventos de pantalla y voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo de 9B, cabría esperar del orden de 18-20 GB en FP16/BF16 y aproximadamente 6-8 GB en cuantizaciones de 4 bits, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Por tamaño, un modelo de 9B en precisión completa requeriría GPUs de clase A100 40 GB, H100 o L40S; en cuantización de 4 bits podría ejecutarse en RTX 4090 o GPUs consumer con 8-12 GB de VRAM.
- Compatibilidad con GPU consumer: plausible en cuantización, no confirmada por el autor.
- Opciones de despliegue: la model card menciona un backend en tiempo real compatible con OpenAI y `vllm-omni`, junto con el cliente de escritorio MySky. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas que permitan una comparación cuantitativa rigurosa con alternativas de la misma categoría (agentes GUI de 9B). A modo cualitativo:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MySky-Pilot-9B-v1 | 9B | No disponible | Agente GUI full-duplex, formato Skydive-17 | Apache 2.0 | Hugging Face (syding9) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card limita explícitamente el alcance de v1 a tareas de escritorio simples y cotidianas; la planificación multi-paso de largo horizonte se anuncia para v2, aún en entrenamiento.
- No hay información sobre sesgos, composición del dataset de ajuste ni evaluación de alucinación.
- El formato de salida Skydive-17 es específico del runtime MySky; su uso fuera de ese ecosistema requeriría implementar un parser propio.
- El repositorio figura con tamaño 0.0 GB y sin descargas ni likes en el momento de la consulta, lo que impide verificar la disponibilidad real de los pesos.
- No se documentan idiomas soportados; el comportamiento multilingüe depende del modelo base y no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni términos de uso responsables.
- No se han publicado benchmarks que permitan estimar la fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/syding9/MySky-Pilot-9B-v1
- Repositorio del runtime y cliente de escritorio MySky: https://github.com/EricKing22/MySky
- Colección de modelos MySky en Hugging Face: https://huggingface.co/syding9
