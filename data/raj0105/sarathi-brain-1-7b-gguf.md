# RAJ0105/sarathi-brain-1.7b-gguf

## Resumen

Sarathi brain 1.7B GGUF es una versión cuantizada en formato GGUF del modelo Qwen3-1.7B de Alibaba, ajustada por el usuario RAJ0105 para funcionar como asistente de teléfono offline en inglés e hinglish (mezcla de hindi e inglés). El modelo está especializado en tres tareas concretas: interpretar comandos del usuario y devolver una acción en JSON, clasificar la importancia de mensajes entrantes (triaje) y generar respuestas cortas y educadas en nombre del propietario del teléfono.

La relevancia de este modelo radica en su enfoque práctico: no es un modelo de propósito general, sino un ajuste fino orientado a function calling y automatización de tareas de mensajería en dispositivos con recursos limitados. Con 1.720.574.976 parámetros y un tamaño de repositorio de 4,4 GB, el modelo está diseñado para ejecutarse en CPU, con un rendimiento medido de aproximadamente 15 tokens por segundo y 1,55 segundos por petición en el conjunto de pruebas del autor. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tamaño del archivo: 1107 MB) |
| Idiomas soportados | en, hi (hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros desarrollado por Alibaba. Sobre esta base, el autor realizó un ajuste fino supervisado para especializar el modelo en tres tareas de asistencia telefónica: generación de acciones JSON a partir de comandos en lenguaje natural, triaje de mensajes entrantes con salida JSON estructurada (importancia, razón, resumen) y generación de respuestas cortas y educadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del ajuste es la mejora drástica en la validez del formato JSON y en la precisión de las acciones: según los resultados del autor en un conjunto de prueba de 670 ejemplos, la precisión de acción pasa del 49,1 % (modelo base con prompt completo) al 90,0 % tras el ajuste fino, y la validez del JSON de acción sube del 84,5 % al 96,8 %. El modelo está optimizado para ejecutarse en CPU con decodificación determinista (temperatura 0) y parada en la etiqueta `<|im_end|>`.

## Capacidades

- Generación de texto y razonamiento en inglés e hindi/hinglish.
- Function calling y generación de acciones estructuradas en JSON (comando → acción).
- Triaje de mensajes: clasificación de importancia, generación de razón y resumen en JSON.
- Generación de respuestas cortas, educadas y sin promesas inventadas ni detalles privados.
- Soporte de conversación multi-turno mediante plantilla de chat con etiquetas `<|im_start|>` y `<|im_end|>`.
- Capacidad de operar offline en CPU con latencia baja (1,55 s por petición en el conjunto de prueba).
- No se dispone de información sobre soporte de visión, audio, agentes multi-paso o modo de razonamiento extendido.

## Casos de uso

- Asistente de voz offline en teléfono: el modelo interpreta comandos del usuario en inglés o hinglish y devuelve una acción JSON (por ejemplo, abrir una app, enviar un mensaje o crear un recordatorio). Es adecuado porque su precisión de acción alcanza el 90,0 % y la validez del JSON el 96,8 %, con ejecución en CPU a 15 tokens/s.
- Triaje automático de mensajes de WhatsApp: el modelo clasifica mensajes entrantes como urgentes o ignorables, con un 73,0 % de precisión de triaje y un 95,0 % de validez JSON. Se integraría en un flujo que priorice notificaciones y reduzca interrupciones.
- Respuestas automáticas cortas y educadas: el modelo genera respuestas en el idioma correcto (99,0 % de acierto), cortas (100 %), educadas (100 %) y sin promesas inventadas (100 %). Útil para autorespuestas en mensajería cuando el propietario está ocupado.
- Automatización de tareas en dispositivos de bajo recurso: al ejecutarse en CPU con 1107 MB de GGUF, puede desplegarse en teléfonos o mini-PC sin GPU, con 1,55 s de latencia mediana por petición.
- Filtrado de notificaciones en entornos domésticos o de oficina: el triaje JSON permite construir pipelines que decidan si un mensaje requiere atención inmediata, con 13 de 38 mensajes urgentes detectados correctamente y solo 5 falsas alarmas en el conjunto de prueba.
- Integración en pipelines de function calling para asistentes personales: el modelo devuelve acciones JSON válidas en el 96,8 % de los casos, lo que permite conectarlo a un ejecutor de acciones (abrir apps, enviar mensajes, programar alarmas) sin post-procesado complejo.
- Soporte multilingüe en atención al cliente de bajo coste: con 92,3 % de precisión de acción en inglés, 90,7 % en hinglish y 86,5 % en hindi, cubre conversaciones mixtas en mercados del sur de Asia.

## Benchmarks y rendimiento

Resultados del autor en el conjunto de prueba de 670 ejemplos, ejecutado solo en CPU:

| Metrica | Base, prompt corto | Base, prompt completo | Fine-tuned |
|---|---|---|---|
| Precisión de acción (%) | 9,4 | 49,1 | 90,0 |
| Precisión de argumento (%) | 0,8 | 31,3 | 77,1 |
| Coincidencia completa (%) | 1,7 | 24,9 | 75,5 |
| JSON de acción válido (%) | 3,0 | 84,5 | 96,8 |
| Disparos erróneos de riesgo | 0 | 20 | 2 |
| Precisión de acción en inglés (%) | 12,5 | 61,9 | 92,3 |
| Precisión de acción en hinglish (%) | 8,7 | 52,2 | 90,7 |
| Precisión de acción en hindi (%) | 6,4 | 30,5 | 86,5 |
| Precisión de triaje (%) | 0,0 | 6,0 | 73,0 |
| Urgentes no detectados | 38 de 38 | 35 de 38 | 13 de 38 |
| De esos, clasificados como ignorar | 0 | 0 | 5 |
| Falsas alarmas (no urgente → urgente) | 0 | 3 | 5 |
| JSON de triaje válido (%) | 0,0 | 10,0 | 95,0 |
| Respuesta: idioma correcto (%) | 4,0 | 47,0 | 99,0 |
| Respuesta: corta (%) | 5,0 | 100,0 | 100,0 |
| Respuesta: educada (%) | 5,0 | 99,0 | 100,0 |
| Respuesta: sin promesas inventadas (%) | 5,0 | 57,0 | 100,0 |
| Respuesta: sin detalles privados (%) | 5,0 | 99,0 | 100,0 |
| Respuesta: válida (%) | 5,0 | 100,0 | 100,0 |
| Respuesta: todas las comprobaciones (%) | 4,0 | 24,0 | 99,0 |
| Segundos CPU por petición (mediana) | 1,94 | 1,82 | 1,55 |
| Tokens CPU por segundo (mediana) | 15,1 | 13,5 | 15,5 |
| Tamaño GGUF (MB) | 1107 | 1107 | 1107 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el archivo GGUF ocupa 1107 MB, por lo que la memoria RAM necesaria ronda los 1,5-2 GB en función del contexto y del backend.
- GPU recomendadas: no se especifican en la información disponible; al ser un modelo de 1,7B en GGUF, puede ejecutarse en GPU consumer como RTX 3060, RTX 4060 o RTX 4090 con cuantizaciones adecuadas, aunque el autor lo ha validado en CPU.
- Cabe en GPU consumer: sí, por tamaño (1,7B parámetros); no se dispone de datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el autor menciona ejecución en CPU con plantilla de chat estilo Qwen.
- Latencia y throughput estimados: 1,55 s por petición (mediana) y 15,5 tokens/s en CPU según el conjunto de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sarathi brain 1.7B GGUF | 1.720.574.976 | no disponible | Apache 2.0 | GGUF | Ajuste fino para function calling y triaje en en/hi/hinglish; 90,0 % precisión de acción |
| Qwen3-1.7B (base) | 1.7B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste; 49,1 % precisión de acción con prompt completo según el autor |
| Qwen2.5-1.5B | 1.5B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar de la familia Qwen; no se dispone de datos comparativos en la información proporcionada |
| Llama 3.2 1B | 1.2B | no disponible | Llama 3.2 Community License | GGUF | Alternativa de tamaño similar; no se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El triaje de mensajes tiene una precisión del 73,0 % y deja sin detectar 13 de 38 mensajes urgentes en el conjunto de prueba; no es fiable para decisiones críticas sin supervisión humana.
- Se producen 5 falsas alarmas y 2 disparos erróneos de riesgo en el conjunto de prueba, lo que implica que el modelo puede clasificar incorrectamente mensajes no urgentes como urgentes o ejecutar acciones no deseadas.
- La precisión de argumento es del 77,1 %, inferior a la precisión de acción (90,0 %), por lo que los parámetros extraídos de un comando pueden ser incorrectos en aproximadamente uno de cada cuatro casos.
- El modelo está ajustado específicamente para inglés, hindi y hinglish; no se garantiza un rendimiento equivalente en otros idiomas.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita el diseño de conversaciones multi-turno largas.
- El ajuste fino se ha validado únicamente en CPU y con prompts muy específicos (temperatura 0, parada en `<|im_end|>`); usarlo fuera de esas condiciones puede degradar la calidad del JSON.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen3-1.7B y el ajuste fino no incluyen garantías de exactitud; en producción conviene añadir validación de esquema JSON y reglas de seguridad para acciones de riesgo.
- Riesgo de alucinación en respuestas generadas: aunque el autor reporta un 100 % de respuestas sin promesas inventadas en su conjunto de prueba, no hay evaluación independiente que lo confirme.

## Enlaces

- Hugging Face: https://huggingface.co/RAJ0105/sarathi-brain-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
