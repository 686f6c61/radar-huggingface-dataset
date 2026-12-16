# waddie/cloudmini-3.3

## Resumen

Cloudmini 3.3 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario waddie, derivado mediante ajuste fino de Cloudmini 3.2, que a su vez se construye sobre la arquitectura Gemma 4 E4B. El modelo está orientado a conversaciones grupales (group-chat) con marcas temporales no secuenciales nativas, llamada a herramientas (tool calling) y capacidad de visión con grounding visual. Su pipeline declarado en Hugging Face es image-text-to-text y su licencia es la licencia Gemma.

El modelo cuenta con 7.941.100.874 parámetros en pesos completos según los metadatos del Hub, y el repositorio ocupa 15,9 GB, lo que corresponde a pesos en BF16. La versión 3.3 introduce mejoras centradas en coherencia multi-turno, auto-reacciones calibradas, auto-edición de mensajes propios y visión anclada dentro de líneas temporales de chat grupal.

Es relevante porque aborda un nicho poco cubierto: modelos capaces de gestionar conversaciones grupales con múltiples participantes, tiempos de turno no secuenciales y herramientas activas, algo que la mayoría de modelos conversacionales estándar no contemplan de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 E4B (group-chat con marcas temporales no secuenciales) |
| Parametros totales | 7.941.100.874 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B y se presenta como un ajuste fino de waddie/cloudmini-3.2 hacia la versión 3.3. La arquitectura es multimodal de tipo imagen-texto-a-texto, con un diseño específico para conversaciones grupales: incorpora marcas temporales no secuenciales nativas (del tipo `[+Xs] [mK]`) que permiten modelar turnos de varios participantes con desplazamientos temporales y recuperación de contexto tras historiales irregulares. Incluye además herramientas nativas de llamada a funciones: `react`, `edit_message` e `ignore`.

El entrenamiento de la versión 3.3 se centró en cuatro frentes según la model card: conversaciones multi-turno de 6 a 12 turnos con cambios de tema y recuperación de historial irregular; auto-reacciones calibradas (reacciones orgánicas inmediatas `[+1s]`/`[+2s]` y reacciones provocadas sobre el propio mensaje); auto-edición de mensajes propios mediante `edit_message(message_id="self", ...)`; y visión multimodal anclada dentro de líneas temporales de chat grupal con herramientas activas e historial distractor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con coherencia multi-turno (6-12 turnos) y recuperación tras cambios de tema o historiales irregulares.
- Capacidad multimodal de visión: procesamiento de imágenes dentro de turnos de chat grupal con grounding visual y OCR preservado.
- Llamada a herramientas (tool calling) nativa con tres herramientas declaradas: `react`, `edit_message` e `ignore`.
- Auto-reacciones calibradas: el modelo puede reaccionar a mensajes propios o ajenos con emojis, incluyendo reacciones inmediatas orgánicas.
- Auto-edición de mensajes propios: corrección de erratas, edición de remates y correcciones señaladas por el usuario.
- Gestión de conversaciones grupales con marcas temporales no secuenciales y múltiples participantes.
- Modo de razonamiento desactivable (`enable_thinking=False` en la configuración de muestreo recomendada).
- Capacidad de ignorar conversaciones secundarias (side conversations) y detener turnos terminales mediante la herramienta `ignore`.

## Casos de uso

- Simulación de chats grupales para investigación de interacción multiagente: el modelo puede generar turnos de varios participantes con marcas temporales no secuenciales, lo que permite estudiar dinámicas de conversación grupal, cambios de tema y recuperación de contexto en entornos controlados.
- Moderación y soporte en comunidades de mensajería: gracias a las herramientas `ignore` y `react`, el modelo puede decidir cuándo intervenir, reaccionar o ignorar conversaciones secundarias en canales con múltiples hilos activos.
- Asistentes conversacionales con visión en contextos grupales: el modelo puede interpretar imágenes compartidas dentro de un chat (capturas, fotos, documentos escaneados con OCR) y responder en el hilo temporal correcto.
- Corrección automática de mensajes en plataformas de mensajería: la herramienta `edit_message(message_id="self", ...)` permite corregir erratas o reformular mensajes propios antes de que el usuario los envíe o tras una corrección indicada.
- Investigación en coherencia multi-turno: el modelo está entrenado específicamente para recuperar información del primer turno tras 6-12 turnos con cambios de tema (recall turn-1 de 10/12 según la model card), útil para evaluar y mejorar sistemas conversacionales de largo alcance.
- Prototipado de agentes conversacionales con tool calling restringido: las tres herramientas nativas (`react`, `edit_message`, `ignore`) permiten construir agentes con un espacio de acciones acotado y verificable, con cero herramientas malformadas reportadas en el benchmark del autor.
- Evaluación de modelos multimodales en entornos de chat grupal: el modelo sirve como referencia para comparar grounding visual y gestión temporal en conversaciones con múltiples participantes e historial distractor.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks internos ("sealed benchmark summary") que compara la versión 3.3 con la 3.2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | 3.2 | 3.3 |
|---|---|---|
| Held-out IQ PPL (menor es mejor) | 4.303 | 3.855 |
| Held-out Multi-Turn Anti-Degradation | 9/12 | 10/12 |
| Held-out Self-Skull (`self`, emoji calavera) | 12/16 | 15/16 |
| Held-out `edit_message("self")` | 0/18 | 11/18 |
| Held-out Multimodal Grounded Vision | 5/12 | 9/12 |
| Terminal Stop (`ignore`) | 6/12 | 12/12 |
| Side Convo Ignore | 2/16 | 16/16 |
| Malformed Tools | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 7.941.100.874 parámetros en BF16, los pesos ocupan aproximadamente 15,9 GB, por lo que la inferencia en BF16 requiere al menos 16 GB de VRAM solo para pesos, más memoria para el contexto y el procesamiento de imagen.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cabría esperar viabilidad en GPU con 24 GB o más en BF16 (por ejemplo, RTX 4090, A100 40/80 GB, H100), pero no hay confirmación del autor.
- Cabe en GPU de consumo: no confirmado; en BF16 no cabe en GPU de menos de 16 GB. No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir el requisito.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras herramientas en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo se basa en Gemma 4 E4B y comparte licencia Gemma, pero no hay datos de parámetros, contexto ni rendimiento de alternativas en la documentación suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| waddie/cloudmini-3.3 | 7.941.100.874 | no disponible | gemma | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; los benchmarks del autor son internos y específicos de tareas de chat grupal.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas soportados figuran como no disponibles en los metadatos del Hub. La model card está redactada en inglés y el entrenamiento parece orientado a conversaciones en inglés, aunque esto no se confirma.
- Restricciones de licencia: la licencia es Gemma, que impone condiciones específicas de uso (incluida una política de uso prohibido y obligaciones de atribución). Es necesario revisar los términos de la licencia Gemma antes de cualquier uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad. Los benchmarks presentados son internos del autor ("sealed") y no han sido verificados de forma independiente. No se han publicado cuantizaciones ni guías de despliegue, lo que dificulta su integración en producción.
- El modelo está especializado en un formato de conversación grupal con marcas temporales no secuenciales; su comportamiento fuera de ese formato no está documentado.
- La configuración de muestreo recomendada desactiva el modo de razonamiento (`enable_thinking=False`), lo que sugiere que el modo thinking no está validado en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.3
- Modelo base: https://huggingface.co/waddie/cloudmini-3.2
- Licencia Gemma: no se proporciona enlace directo en la información disponible.
