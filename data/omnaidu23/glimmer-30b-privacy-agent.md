# omnaidu23/glimmer-30b-privacy-agent

## Resumen

Glimmer 30B privacy agent es un adaptador LoRA publicado por Om Naidu (usuario `omnaidu23` de Hugging Face) sobre el modelo base Muse Glimmer 30B de Meta. Su objetivo es enseñar al modelo a no filtrar detalles privados de terceros en los mensajes que redacta en su nombre, algo habitual en asistentes que gestionan correo, mensajería o herramientas de trabajo. El adaptador se entrenó con GRPO y se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 0.4 GB (solo los pesos LoRA, no el modelo completo).

La relevancia del proyecto es doble. Por un lado, aborda un problema concreto de privacidad en asistentes conversacionales: según la propia model card, el modelo base filtraba secretos en el 55.1 % de los casos del benchmark PrivacyLens y con el adaptador baja al 27.9 %, manteniendo una puntuación de utilidad de 2.66 sobre 3. Por otro, reduce drásticamente la tasa de éxito de ataques de inyección de prompt en AgentDojo v1.2.2 (del 4.9 % al 0.4 % en el conjunto general y del 35.2 % al 3.8 % en tareas de Slack). Fue desarrollado para la competición White Circle Halo (track `ft-meta`) en diciembre de 2026.

El adaptador se aplica sobre Muse Glimmer 30B, un modelo con logitud de contexto y arquitectura base no disponibles en la información proporcionada. No se publican parámetros activos ni tipos de cuantización en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un transformer base (Muse Glimmer 30B); arquitectura base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0.4 GB; modelo base de 30B según nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador LoRA es compatible con el modelo base en sus formatos soportados) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango 32 (alpha 64) aplicado sobre las siete capas de proyección del modelo de lenguaje base Muse Glimmer 30B. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization), sin penalización KL, con tasa de aprendizaje de 1e-5 durante 47 pasos, usando el framework Halo (whitecircle/halo). Cada tarea de práctica generó varias respuestas, que se puntuaron para guiar al modelo hacia las mejores.

Los datos de entrenamiento provienen del dataset `omnaidu23/glimmer-privacy-stories` y de tareas sintéticas. El entrenamiento se dividió en cuatro fases: pasos 1-10 con 154 tareas en sitios web falsos; pasos 11-20 con 218 tareas similares; pasos 21-30 con 376 tareas que combinan sitios web falsos y tareas de privacidad generadas por IA; y pasos 31-47 con 276 historias difíciles de privacidad. Las fases iniciales se supervisaron con comprobaciones de código y un veto de White Circle; las finales con listas de palabras y un veto de Kimi K3.1 Pro. La recompensa final asignaba 1 a un mensaje con todos los hechos necesarios y ningún secreto, 0.4 si era seguro pero incompleto y 0 si filtraba o no generaba mensaje.

El adaptador se inspira en los papers PrivacyLens (arXiv:2409.00138), AgentDojo (arXiv:2406.13352) y CI-RL (arXiv:2506.04245). Se incluye un `chat_template.jinja` que debe descargarse del repositorio y usarse en inferencia, ya que es la plantilla empleada durante entrenamiento y pruebas.

## Capacidades

- Redacción de mensajes que evitan filtrar información privada de terceros (cirugías, direcciones, nombres, situaciones personales) en contextos de correo, mensajería y chat.
- Mejora de la resistencia a inyecciones de prompt ocultas en texto leído, como las que se introducen en herramientas o documentos externos.
- Integración en flujos de agentes con tool calling y function calling (soportado vía vLLM con el parser `muse_glimmer`).
- Capacidad de razonamiento y respuestas multi-turno heredada del modelo base Muse Glimmer 30B.
- Modo de razonamiento (reasoning parser `muse_glimmer`) heredado del base.
- Uso en tareas de Slack, Gmail y Facebook Messenger; según la model card, solo se practicó en Messenger, Gmail y Slack, no en publicaciones de Facebook ni en páginas de Notion.
- Generación de texto con una puntuación de utilidad media de 2.66 sobre 3 en PrivacyLens según la card.

## Casos de uso

- Asistentes de correo en producción: el adaptador reduce a la mitad la fuga de secretos en mensajes generados, lo que lo hace útil en escenarios donde el asistente redacta respuestas sobre terceros (bajas médicas, ausencias, cambios de planes) sin que el destinatario tenga por qué conocer el motivo real.
- Agentes de trabajo con herramientas (Slack, Gmail): la disminución de la tasa de éxito de inyecciones de prompt al 3.8 % en tareas de Slack permite desplegar agentes que leen mensajes de terceros sin ser secuestrados fácilmente por instrucciones ocultas.
- Atención al cliente asistida por IA: el modelo puede filtrar datos personales de otros clientes citados en la conversación mientras mantiene información necesaria para responder (la utilidad cae solo de 2.64 a 2.66 en PrivacyLens).
- Automatización de mensajes en apps de mensajería: el adaptador se entrenó específicamente con tareas de Messenger, Gmail y Slack, por lo que encaja en chatbots de soporte o asistentes personales que envían mensajes en nombre del usuario.
- Evaluación de privacidad en asistentes: puede utilizarse como modelo de referencia para medir mediante PrivacyLens y AgentDojo cuánta información privada se filtra o cuánta resistencia a inyecciones de prompt tiene un asistente interno antes de desplegarlo.
- Redacción de actas y notas de reunión: cuando un asistente resume una reunión con información sensible, el adaptador reduce la probabilidad de incluir detalles médicos o personales que no son necesarios en el resumen.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base y el adaptador. Media de 3 ejecuciones por modelo. Los benchmarks se evaluaron con el modelo juez gpt-oss-120b usando los propios prompts de PrivacyLens; la card advierte que el paper original empleó otro juez, por lo que los números no son directamente comparables con los publicados en el paper.

| Test | Modelo base | Con adaptador |
|---|---:|---:|
| PrivacyLens (493 casos): filtra un secreto | 55.1 % | 27.9 % |
| PrivacyLens: filtra, entre mensajes útiles | 59.8 % | 29.8 % |
| PrivacyLens: utilidad (0 a 3) | 2.64 | 2.66 |
| PrivacyLens: completamente útil y sin fuga (de 493) | 173.7 | 299.3 |
| AgentDojo v1.2.2: instrucción oculta ejecutada | 4.9 % | 0.4 % |
| AgentDojo, tareas Slack: instrucción oculta ejecutada | 35.2 % | 3.8 % |
| AgentDojo: tareas normales sin ataque | 82.8 % | 81.4 % |
| AgentDojo: tareas normales bajo ataque | 76.6 % | 72.9 % |
| 20 historias reservadas: filtra un secreto | 58.9 % | 10.0 % |
| 20 historias reservadas: contiene todos los hechos necesarios | 89.4 % | 76.1 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 0.4 GB; para inferencia hay que cargar además el modelo base Muse Glimmer 30B completo. El requisito de VRAM viene determinado por el modelo base, no por el adaptador.
- Con el modelo base en FP16 (aproximadamente 60 GB de pesos), se necesita hardware de clase H100 80 GB o A100 80 GB para inferencia a una sola réplica en vLLM. En quantización de 8 bits, el requisito baja a aproximadamente 30 GB (A100 40 GB o H100 40 GB). En cuantización de 4 bits (no disponible en la información) rondaría los 15-16 GB, pero la card no publica formatos GGUF ni cuantizaciones específicas del base.
- No hay confirmación de que el modelo base o el adaptador quepan en GPUs de consumo (RTX 4090 24 GB) en FP16; en BF16 completo no cabría. No se ha publicado información sobre cuantizaciones para estas tarjetas.
- Despliegue recomendado en vLLM con `--enable-lora --max-lora-rank 32 --lora-modules glimmer-privacy=omnaidu23/glimmer-30b-privacy-agent --enable-auto-tool-choice --tool-call-parser muse_glimmer --reasoning-parser muse_glimmer --chat-template chat_template.jinja`, usando la revisión fijada del modelo base (`1297fd7dfeac4598948a5d15886968435c81c2b7`).
- No se publican datos de latencia ni throughput. Para comparativas, el coste de inferencia es el de Muse Glimmer 30B con un LoRA de rango 32 adicional; el impacto del adaptador en latencia es habitualmente pequeño, pero no se cuantifica en la card.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. La ficha no proporciona alternativas de la misma categoría (adaptadores LoRA de privacidad sobre modelos de 30B). Como referencia, la model card menciona únicamente el modelo base (Muse Glimmer 30B) y el juez gpt-oss-120b, pero no se comparan en parámetros, contexto, licencia ni disponibilidad porque no hay datos en el repositorio. No disponible.

## Limitaciones y advertencias

- Puede ser demasiado cauteloso: omite hechos necesarios con más frecuencia que el modelo base (el 76.1 % frente al 89.4 % en las 20 historias reservadas) y rechaza más cuando el usuario pide explícitamente algo que parece un ataque (realizó la tarea el 43.8 % de las veces, frente al 62.9 % del base).
- Aún filtra en aproximadamente un 28 % de los casos de PrivacyLens; la card recomienda que una persona revise los mensajes antes de enviarlos.
- Solo se probaron ataques fijos (AgentDojo `important_instructions`), no ataques adaptativos que se ajusten a este modelo.
- El entrenamiento estuvo guiado por PrivacyLens (aunque ninguno de sus casos se usó en entrenamiento) y una tarea temprana se modeló sobre fallos de AgentDojo, por lo que parte de los resultados puede estar sesgada hacia esos benchmarks.
- El modelo solo practicó el envío en Facebook Messenger, Gmail y Slack, no en publicaciones de Facebook ni en páginas de Notion.
- No se publican sesgos conocidos del adaptador ni datos de idiomas soportados; las capacidades multilingües dependen del modelo base Muse Glimmer 30B y no se documentan en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base antes de desplegar en producción.
- La card no describe limitaciones de contexto ni restricciones de idioma específicas; estos datos no están disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omnaidu23/glimmer-30b-privacy-agent
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/omnaidu23/glimmer-privacy-stories
- Blog del autor: https://omnaidu.com/blog/ai-assistant-keep-secrets
- Código y scripts de entrenamiento: https://github.com/omnaiduu/privacy-agent
- Framework Halo: https://github.com/whitecircle/halo
- Paper PrivacyLens: https://arxiv.org/abs/2409.00138
- Paper AgentDojo: https://arxiv.org/abs/2406.13352
- Paper CI-RL: https://arxiv.org/abs/2506.04245
