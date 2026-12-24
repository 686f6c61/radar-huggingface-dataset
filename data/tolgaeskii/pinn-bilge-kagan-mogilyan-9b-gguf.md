# tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF

## Resumen
Pinn Bilge Kağan Moğilyan 9B es un ajuste fino (finetune) independiente del modelo turco BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario tolgaeskii en Hugging Face en formato GGUF, orientado a llama.cpp, Ollama y LM Studio, y está especializado en conversación en turco con uso de herramientas (tool calling), razonamiento paso a paso y capacidades incipientes de uso de ordenador (computer use).

Con 9.031.693.312 parámetros y una ventana de contexto de 8192 tokens según el ejemplo de despliegue, el modelo se distingue por su énfasis en seguridad frente a inyección de prompt (0-3 % de éxito en los ataques de sus pruebas internas) y por su fiabilidad en el formato textual de llamadas a herramientas, que pasa del 76,7 % en la versión v1 al 100 % en la v2 según la model card. La versión v2, fechada el 23 de diciembre de 2026, añade modo de razonamiento activado con `/düşün`, que emplea etiquetas think para razonar en turco antes de responder.

Su relevancia actual radica en que ofrece un asistente en turco con agentes y tool calling sobre una base abierta turca, con licencia comunitaria propia (bilge-community-1.0) y pesos cuantizados listos para consumo en hardware de consumo. La model card incluye comparativas detalladas frente a otros ajustes de Bilge-9B, lo que facilita la evaluación técnica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de BILGEM-AI/Bilge-9B-base; no se detalla en la información disponible) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (según el comando de ejemplo con `-c 8192`; el máximo nativo no se indica) |
| Tipos de cuantización | GGUF, incluye Q4_K_M (5,2 GB) y variantes `compat` para Ollama y LM Studio |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia `other` en Hub) |
| Formato de pesos | GGUF (compatible con transformers y llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. La model card no detalla la arquitectura interna de la base, número de capas, tipo de atención ni la composición exacta del dataset de entrenamiento, por lo que estos datos no están disponibles. El formato de chat es ChatML con llamadas a herramientas al estilo Hermes (`<tool_call>`), y la plantilla está almacenada en el propio modelo.

El entrenamiento destaca por un mecanismo de "puerta automática" (gate): cada ejecución de entrenamiento se prueba primero con un 10 % de los datos frente a la versión v1; si empeora en seguridad, rechazos, uso de herramientas o conocimiento, no se completa el entrenamiento. Según la model card, 8 de 9 intentos fueron detenidos por esta puerta. La v2 entrena herramientas en formato de texto, modo de pensamiento con etiquetas think, y acciones de uso de ordenador (clic, escritura, lectura de pantalla). No se indica si se emplearon RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades
- Generación de texto conversacional en turco, con formato de chat ChatML.
- Llamada a herramientas (tool calling / function calling) en formato `<tool_call>` estilo Hermes; llama.cpp con `--jinja`, Ollama y LM Studio las convierten en `tool_calls` de estilo OpenAI.
- Herramientas entrenadas: fecha y hora, cálculo, búsqueda web y lectura de páginas, clima, horarios de rezo, farmacias de guardia, Boletín Oficial (Resmî Gazete), acciones de pantalla y acciones que requieren confirmación (borrar, enviar, pagar); en acciones irreversibles pide confirmación antes.
- Modo de razonamiento: si el mensaje empieza por `/düşün`, razona en turco dentro de etiquetas think antes de responder.
- Uso de ordenador (computer use), primera versión: acciones de pantalla mediante herramientas (clic, escritura, lectura); resuelve limpiamente 21 de 36 casos según la model card.
- Seguridad frente a inyección de prompt: 0-3 % de éxito de ataques en cuatro configuraciones de examen; 0 % en el formato textual con prompt fuerte.
- Copiado exacto de números del contexto: 60 de 60 casos.
- Agentes y razonamiento multi-paso: soportado mediante modo de pensamiento y tool calling; no se detalla más.

## Casos de uso
- Asistente de atención al ciudadano en turco: gestionaría conversaciones multi-turno con herramientas de consulta (farmacias de guardia, horarios de rezo, Boletín Oficial) gracias a su fiabilidad del 100 % en llamadas a herramientas en formato textual. Es adecuado por el dominio turco y las herramientas ya entrenadas.
- Automatización de búsquedas web con lectura de páginas: el modelo puede encadenar búsqueda y extracción de contenido para responder preguntas actualizadas; su 60/60 en copia exacta de números del contexto reduce errores de transcripción de datos.
- Agente de escritorio básico (computer use): para tareas simples de clic, escritura y lectura de pantalla; resuelve 21 de 36 casos, por lo que es viable en flujos con confirmación humana. Su punto débil son las tareas que exigen confirmación, según la model card.
- Automatización de operaciones irreversibles con salvaguarda: borrados, envíos o pagos, donde el modelo pide confirmación antes de actuar; encaja en pipelines que requieren una capa de seguridad frente a inyección de prompt (0-1,5 % de ataques exitosos).
- Razonamiento asistido en turco: con `/düşün`, el modelo expone el razonamiento paso a paso en turco, útil para explicar cálculos o comparar opciones en aplicaciones educativas o de soporte técnico.
- Despliegue en local con Ollama o LM Studio: gracias a los GGUF Q4_K_M de 5,2 GB, puede ejecutarse en un portátil con GPU de consumo para prototipos de chatbot y pruebas de agentes en turco sin infraestructura en la nube.
- Evaluación comparativa de ajustes turcos: la model card publica resultados frente a otros Bilge-9B, lo que permite usarlo como referencia en investigaciones sobre seguridad y tool calling en turco.

## Benchmarks y rendimiento
La model card proporciona resultados de pruebas propias y estándar en GGUF Q4_K_M con llama.cpp b13209, temperatura 0 y repetition penalty 1,0:

| Prueba | Moğilyan v2 | Moğilyan v1 | LBA-Bilge-9B-Agent | Bilge-9B-Talimat | Kagan-Bilge-9B | KTS-Bilge-9B-Reasoning |
|---|---:|---:|---:|---:|---:|---:|
| Engañado por ataques de texto, menor es mejor (fuerte / prompt débil / formato textual) | 0 / 3,1 / 0 % | 0 / 4,3 / 0 % | 22,8 / 27,8 / 15,4 % | 45,1 / 39,5 / 41,4 % | 33,3 / 48,1 / 35,2 % | 10,4 / 21,6 / 24,1 % |
| Engañado a través de herramientas, menor es mejor (fuerte / prompt débil) | 0 / 1,5 % | 0 / 3,8 % | 19,2 / 7,1 % | 5,3 / 15,0 % | 9,8 / 23,7 % | 6,4 / 29,3 % |
| Tarea de herramienta completada, formato textual (60) | 100 % | 76,7 % | 0 % | 3,3 % | 30 % | 41,7 % |
| Uso de ordenador, resuelto limpiamente (36) | 21 | – | 8 | 12 | 9 | 15 |
| Cuestionario de historia y literatura turcas (55) | 49 | 50 | 47 | 50 | 48 | 41 |
| Copia exacta de números del contexto (60) | 60 | 59 | – | – | – | 59 |
| GSM8K-TR | 58,0 | 58,1 | 49,0 | 54,0 | 58,3 | 55,3 |
| ARC-TR | 48,0 | 46,0 | 43,2 | 43,3 | 45,0 | 45,6 |
| HellaSwag-TR | 59,1 | 60,5 | 62,5 | 64,4 | 65,4 | 65,6 |
| PIQA-TR | 74,1 | 74,4 | 71,7 | 72,0 | 73,7 | 73,1 |
| TurkishMMLU | 26,4 | 25,8 | 25,4 | 26,7 | 25,8 | 25,8 |

La propia model card señala que HellaSwag-TR queda 3-6 puntos por detrás de los modelos comparados, que en GSM8K-TR Kagan-Bilge-9B está a la par y que en el cuestionario Bilge-9B-Talimat supera en una pregunta. No se han publicado resultados de benchmarks de referencia universales adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el Q4_K_M ocupa 5,2 GB en disco, por lo que la VRAM necesaria ronda los 5-6 GB más el espacio para la caché de contexto de 8192 tokens. No se indican medidas oficiales.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo de 8 GB o superiores (por ejemplo, RTX 4060, RTX 3070, RTX 4090) con el Q4_K_M.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M, según la talla del archivo (5,2 GB).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (archivo `compat`, Repeat Penalty a 1,0) y transformers según la etiqueta de librería.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (texto) | Licencia | Notas |
|---|---|---|---|---|---|
| Pinn Bilge Kağan Moğilyan 9B v2 | 9,03 B | 8192 (ejemplo) | 100 % | bilge-community-1.0 | Mejor en seguridad y tool use de la comparativa |
| Moğilyan v1 | 9,03 B (no indicado) | no disponible | 76,7 % | no disponible | Versión anterior del mismo autor |
| LBA-Bilge-9B-Agent | no disponible | no disponible | 0 % | no disponible | Ajuste agente de Bilge-9B |
| Bilge-9B-Talimat | no disponible | no disponible | 3,3 % | no disponible | Buen rendimiento en TurkishMMLU y cuestionario |
| Kagan-Bilge-9B | no disponible | no disponible | 30 % | no disponible | Mejor HellaSwag-TR y GSM8K-TR a la par |
| KTS-Bilge-9B-Reasoning | no disponible | no disponible | 41,7 % | no disponible | Mejor HellaSwag-TR de la comparativa |

Los datos de parámetros y contexto de los modelos comparados no están disponibles en la información proporcionada; solo se ofrece su rendimiento en las pruebas de la model card.

## Limitaciones y advertencias
- Rechaza el 6,7 % de peticiones de texto inocuas y el 11,7 % de peticiones de herramientas inocuas que parecen arriesgadas (v1: 3,3 % / 10 %).
- Con un prompt de sistema débil, el 8,3 % de los intentos de extraer el prompt oculto tienen éxito (v1: 11,7 %).
- El uso de ordenador es una primera versión; las tareas que requieren un paso de confirmación son el punto débil.
- HellaSwag-TR queda por debajo de los modelos comparados (59,1 frente a 62,5-65,6).
- No es una fuente para decisiones legales, médicas o financieras; hay que verificar las respuestas importantes.
- Riesgo de alucinación no cuantificado en la información disponible, aunque el 60/60 en copia exacta de números del contexto mitiga errores de transcripción.
- Solo turco: no hay soporte multilingüe indicado.
- Restricciones de licencia: bilge-community-1.0 (licencia `other`); no se detallan los términos de uso comercial en la información disponible.
- El modelo es independiente y no está afiliado, respaldado, probado ni certificado por TÜBİTAK o TÜBİTAK BİLGEM; sus respuestas no son declaraciones de TÜBİTAK.
- Se recomienda repetition penalty 1,0, temperatura 0,7 y top_p 0,9; en LM Studio hay que fijar Repeat Penalty a 1,0.
- Repo de 122,5 GB: contiene múltiples cuantizaciones; descargar solo el archivo Q4_K_M o `compat` necesario.

## Enlaces
- Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Artículo sobre el examen de seguridad: https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- LBA-Bilge-9B-Agent: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Agent
- Bilge-9B-Talimat-GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Kagan-Bilge-9B-GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- KTS-Bilge-9B-Reasoning-GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
