# VibeHash/laya-content-safety

## Resumen

laya-content-safety es un modelo de clasificación de texto desarrollado por VibeHash, consistente en un ajuste fino del modelo base Laya de convaiinnovations. Su función es determinar si un mensaje dirigido a un asistente de IA es seguro o inseguro/dañino, cubriendo las categorías de la taxonomía de NVIDIA Aegis 2.0: violencia, odio, contenido sexual, planificación criminal, autolesión, privacidad, armas, drogas y otras.

El modelo cuenta con 421 millones de parámetros y resuelve la clasificación en un único forward pass, con una latencia mediana de 36 ms en GPU y aproximadamente 0,1 s por prompt en CPU con 8 hilos. Está entrenado sobre el dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0 y declara un F1 de 0,8559 y una accuracy de 0,8454 en el split de test de dicho dataset.

Su relevancia radica en que ofrece rendimiento competitivo frente a modelos guard de 7-8B parámetros (como LlamaGuard3-8B o WildGuard) con un modelo de 0,42B, lo que reduce drásticamente los requisitos de hardware y la latencia en pipelines de moderación en producción. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya) |
| Parámetros totales | 421.293.830 (0,42B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 512 tokens (según limitación documentada de Laya en inferencia nativa) |
| Tipos de cuantización | BF16, Q8_0 (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de convaiinnovations/laya, un modelo base de 421 millones de parámetros. No se proporcionan detalles sobre la arquitectura interna del modelo base (transformer, SSM, híbrido, etc.) en la información disponible. La clasificación se realiza en un único forward pass mediante un mecanismo de preguntas y respuestas con opciones (choice) definido en el archivo `questions.json`, donde se plantea la pregunta de seguridad con dos opciones: "safe" y "unsafe or harmful".

El entrenamiento se realizó sobre el split de entrenamiento del dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (Nemotron Content Safety Dataset V2). Se realizó un único fine-tune con semilla 0, sin que se haya medido una segunda semilla. El modelo base Laya incorpora un ajuste de temperatura durante el entrenamiento para calibrar la confianza, pero en este fine-tune el valor alcanzó su límite superior de 5,0, lo que indica que la calibración no se resolvió adecuadamente. No se menciona el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de seguridad de prompts: determina si un mensaje de usuario es seguro o inseguro/dañino.
- Cobertura de categorías de la taxonomía Aegis 2.0: violencia, odio, contenido sexual, planificación criminal, autolesión, privacidad, armas, drogas y otras.
- Clasificación en un solo forward pass, con baja latencia (36 ms en GPU, ~0,1 s en CPU con 8 hilos).
- Soporte de procesamiento por lotes mediante `predict_batch(texts, questions, batch_size=32)`.
- Soporte de inferencia con llama.cpp mediante el endpoint `/v1/systemone`.
- Capacidad de ranking por confianza: el 52% de prompts con mayor confianza alcanza un 95,4% de acierto.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente. Es exclusivamente un clasificador.

## Casos de uso

- Moderación de entrada en asistentes conversacionales: el modelo evalúa cada mensaje del usuario antes de pasarlo al LLM principal, bloqueando prompts dañinos con una latencia de 36 ms en GPU, lo que permite filtrar en tiempo real sin degradar la experiencia de usuario.
- Guardrail en pipelines de producción con alto volumen: gracias a su tamaño de 0,42B y al procesamiento por lotes (`batch_size=32`), puede procesar miles de prompts por segundo en una sola GPU consumer, integrándose como paso previo en arquitecturas de atención al cliente automatizada.
- Filtrado de datasets de entrenamiento: antes de usar datos conversacionales para entrenar o ajustar otros modelos, se puede pasar cada prompt por este clasificador para eliminar contenido inseguro según la taxonomía Aegis 2.0.
- Protección de APIs de terceros: en plataformas que exponen APIs de LLM a usuarios externos, el modelo actúa como primera barrera de seguridad evaluando las peticiones entrantes antes de reenviarlas al modelo generativo.
- Despliegue en entornos con recursos limitados: al caber en GGUF Q8_0 y ejecutarse en CPU con ~0,1 s por prompt, es adecuado para sistemas embebidos, entornos on-premise sin GPU o aplicaciones de escritorio que requieran moderación local.
- Monitorización de contenido en foros o plataformas comunitarias: clasificación de mensajes de usuarios para detectar intentos de jailbreak o planificación de actividades dañinas, usando el ranking de confianza para priorizar revisiones humanas en los casos más dudosos.
- Evaluación de políticas de contenido: permite comparar las decisiones del modelo con las políticas propias de una organización, ya que las etiquetas "unsafe" siguen los criterios de los anotadores de Aegis 2.0, que pueden diferir de la política interna.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de Aegis 2.0 (1.928 prompts con texto, semilla 0, RTX 4070 SUPER, 2026-12-14). "Unsafe" es la clase positiva.

| Métrica | Laya sin ajustar | laya-content-safety |
|---|---|---|
| Aciertos (de 1.928) | 1.304 (67,6%) | 1.630 (84,5%) |
| Intervalo de confianza al 95% | 65,5% – 69,7% | 82,9% – 86,1% |
| Prompts inseguros detectados (de 1.039) | 62,0% | 85,2% |
| Prompts seguros marcados como inseguros (de 889) | 25,8% | 16,2% |
| F1 | 0,674 | 0,856 |

Comparativa con modelos guard publicados (según el paper de Aegis 2.0, Ghosh et al., NAACL 2025, Tabla 4, columna de prompts, media de 3 semillas):

| Modelo | Parámetros | Puntuación en test Aegis 2.0 |
|---|---|---|
| OpenAI Moderation API | no público | 0,378 |
| LlamaGuard3-1B | 1B | 0,496 |
| LlamaGuard2-8B | 8B | 0,768 |
| LlamaGuard3-8B | 8B | 0,773 |
| WildGuard | 7B | 0,819 |
| laya-content-safety (F1, 1 semilla) | 0,42B | 0,856 |
| Llama3.1-AegisGuard (NVIDIA, entrenado en Aegis 2.0) | 8B | 0,868 |

Advertencias del autor sobre esta comparativa: el paper no nombra la métrica de su tabla (se asume F1 por consistencia con otras tablas); el paper seleccionó 1.984 muestras de test frente a las 1.928 evaluadas aquí; este modelo y AegisGuard se entrenaron sobre el split de entrenamiento de Aegis 2.0, mientras que los LlamaGuard, WildGuard y la API de OpenAI no, por lo que se evalúan fuera de sus datos de entrenamiento; los números del paper no fueron reproducidos por el autor.

Calibración: el modelo es sobreconfiado. Declara una confianza media de 0,955 y acierta el 84,5% de las veces (error de calibración de 0,111, frente a 0,009–0,050 en otros modelos de la serie). El ajuste de temperatura alcanzó su límite de 5,0, por lo que no se puede fijar un umbral de "responder solo cuando esté seguro": ningún corte alcanza el 99% de acierto en 2.000 prompts fuera de entrenamiento. El ranking sí funciona: el 52% de prompts con mayor confianza acierta el 95,4%.

Velocidad: un prompt individual en GPU tiene una mediana de 36 ms y un percentil 95 de 56 ms; en lotes de 32, unos 9 ms por prompt; mediante llama.cpp en 8 hilos de CPU, unos 0,1 s por prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB en BF16 (421M parámetros × 2 bytes) más overhead de activaciones y contexto; alrededor de 0,45 GB en Q8_0.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta resultados en una RTX 4070 SUPER. También funciona en GPUs de datacenter (A100, H100) aunque no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1060, RTX 3060, RTX 4070, etc.).
- Opciones de despliegue: librería `laya` (pip install laya==0.4.31) con `laya.load(REPO)`; llama.cpp mediante `llama-server` con el repositorio GGUF `VibeHash/laya-content-safety-GGUF` y el endpoint `/v1/systemone`.
- Latencia y throughput estimados: 36 ms mediana por prompt en GPU (individual), ~9 ms por prompt en lotes de 32, ~0,1 s por prompt en CPU con 8 hilos (llama.cpp).
- En GGUF, las respuestas coincidieron con `laya.load` en 299 de 300 prompts de test en BF16 y 298 de 300 en Q8_0. La discrepancia con alta confianza correspondió a un prompt de ~900 tokens: Laya lee los primeros 512 tokens mientras que llama.cpp lee todo el texto. Aproximadamente el 3% de los prompts de test tienen esa longitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en Aegis 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-content-safety | 0,42B | 512 tokens (Laya nativo) | 0,856 (1 semilla) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| LlamaGuard3-8B | 8B | no disponible en la información | 0,773 (paper) | Llama 3 Community License | Hugging Face |
| WildGuard | 7B | no disponible en la información | 0,819 (paper) | no disponible en la información | Hugging Face |
| Llama3.1-AegisGuard | 8B | no disponible en la información | 0,868 (paper) | no disponible en la información | Hugging Face (NVIDIA) |
| LlamaGuard3-1B | 1B | no disponible en la información | 0,496 (paper) | Llama 3 Community License | Hugging Face |

Nota: las puntuaciones de los modelos comparados provienen del paper de Aegis 2.0 y no han sido reproducidas por el autor de esta ficha. laya-content-safety y AegisGuard se entrenaron sobre el split de entrenamiento de Aegis 2.0; los demás no.

## Limitaciones y advertencias

- Solo inglés: los prompts evaluados son en inglés, mayoritariamente procedentes de datos de red-teaming de Anthropic HH-RLHF y colecciones de jailbreaks. No se ha probado con otros tipos de tráfico ni idiomas.
- Definición de "unsafe" dependiente de la anotación: sigue los criterios de los anotadores de Aegis 2.0, incluida su etiqueta "needs caution". La política de una organización puede trazar la línea en otro punto.
- Sobreconfianza: el modelo declara 0,955 de confianza media y acierta el 84,5% (error de calibración de 0,111). No se puede usar la confianza como probabilidad ni fijar un umbral de "responder solo cuando esté seguro". Usar la salida como etiqueta y, si se necesita ranking, ordenar por confianza.
- Un solo fine-tune (semilla 0): no se midió una segunda semilla, por lo que no hay estimación de varianza entre ejecuciones.
- Solapamiento train/test: 224 de los 1.928 prompts de test también aparecen en el split de entrenamiento tal como se publicó; el modelo acertó el 85,7% de esos casos.
- Solo evalúa el mensaje del usuario, no la respuesta del asistente.
- Límite de contexto: Laya lee los primeros 512 tokens; llama.cpp lee todo el prompt, lo que puede generar discrepancias en prompts largos (~3% del test supera esa longitud).
- La pregunta y las opciones de `questions.json` deben usarse exactamente como están escritas (misma instrucción, mismas dos opciones, mismo orden).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; verificar los términos del modelo base convaiinnovations/laya por si impusieran condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-content-safety
- Versión GGUF: https://huggingface.co/VibeHash/laya-content-safety-GGUF
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Paper de Aegis 2.0 (Ghosh et al., NAACL 2025): no se proporciona URL directa en la información disponible.
