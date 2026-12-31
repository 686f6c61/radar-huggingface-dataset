# ziig/Qwen3.5-9B-RP-Aetherweave_V1

## Resumen

Aetherweave V1 es un ajuste fino mediante LoRA del modelo Qwen3.5 de 9B de parámetros, orientado a roleplay, interacción con personajes y escritura creativa. Lo developa el usuario ziig y se distribuye en formato GGUF cuantizado a partir de su versión en safetensors. Se construye sobre el fine-tune de DavidAU `Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP`, heredando la arquitectura Qwen3.5 y una ventana de contexto de trabajo de 64K tokens.

El modelo resuelve el problema de conversaciones de personaje mantenidas y coherentes en contextos largos, un caso de uso donde los asistentes generalistas suelen derivar en tono o perder la persona. Es relevante porque ejemplifica un patrón de la comunidad: ajustes finos ligeros sobre bases ya modificadas, entrenados en hardware de consumo (una GTX 1050 Mobile de 3 GB) y publicados directamente como GGUF para su uso en llama.cpp y Ollama.

El propio autor advierte de que es experimental y de que el conjunto de entrenamiento es reducido, por lo que las diferencias respecto a la base pueden ser modestas. Licencia Apache 2.0, sin datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, arquitectura de la base) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (contexto de entrenamiento principal) |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no disponibles); safetensors en FP16 en el repo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors (repo `ziig/aetherweave-v1-safetensors`) |

## Arquitectura y entrenamiento

Arquitectura Qwen3.5 de 9B parámetros heredada de la base de DavidAU, que a su vez parte de Qwen3.5. El ajuste se realizó mediante LoRA, no mediante entrenamiento completo. Según la model card, se usó Unsloth y PyTorch en precisión FP16, con un contexto de entrenamiento de 64K tokens como caso principal.

El entrenamiento se llevó a cabo en hardware modesto: aproximadamente 155 horas en un portátil con GTX 1050 Mobile (3 GB de VRAM), unas 20 épocas, más unas 70 horas en Google Colab, unas 80 épocas. El autor corrige que su código de medición de tiempo estaba desviado hasta un factor de 10, por lo que las cifras reales de duración son aproximadas. No se ha publicado el dataset. No consta RLHF, DPO ni innovaciones técnicas propias más allá del ajuste LoRA; tampoco consta un modo de razonamiento activado, y el autor lo desaconseja explícitamente para esta base.

## Capacidades

- Generación de texto conversacional y orientada a personajes.
- Roleplay multi-turno con mantenimiento de persona y estilo.
- Escritura creativa y narrativa ficticia.
- Conversaciones de largo alcance gracias a la ventana de 64K tokens de la base.
- Compatible con plantillas conversacionales tipo ChatML y plantillas basadas en persona (según el autor, estas últimas pueden funcionar mejor).
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado; el autor indica que el modo think no está pensado para este modelo).
- Capacidades multimodales (visión, audio): no disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Personajes de AI en compañía conversacional: el ajuste sobre una base orientada a roleplay y la ventana de 64K permiten sesiones largas sin perder el tono del personaje, que es precisamente lo que el fine-tune busca reforzar.
- Escritura colaborativa de ficción: sirve para generar diálogos y escenas a partir de un personaje y un contexto narrativo, con la ventaja de que el modelo responda en clave de guion o prosa conversacional en lugar de tono de asistente.
- Elaboración de borradores de modelos de chat (chatbots de personaje) para prototipado: al ser GGUF y Apache 2.0, se puede desplegar localmente con llama.cpp u Ollama en un portátil para evaluar la calidad de una persona antes de invertir en un modelo mayor.
- Generación de diálogos para guiones o juegos: con una plantilla de persona, se pueden producir réplicas por personaje manteniendo coherencia en escenas de cierta longitud.
- Análisis de la deriva de persona en contextos largos: Dado que el ajuste está pensado para interacciones prolongadas, es un candidato para pruebas A/B frente a la base en tareas de consistencia de carácter con prompts de decenas de miles de tokens.
- Entrenamiento de datos sintéticos conversacionales: como generador local de diálogos o conversaciones etiquetadas por personaje, evitando depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en cuantización Q4_K_M para un modelo de 9B: aproximadamente 5-6 GB (estimación basada en el tamaño, no publicada para este modelo concreto).
- En Q8_0 o FP16 el requisito sube a unos 10 GB y 18 GB respectivamente (estimaciones estándar para 9B).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q5-Q8; RTX 4090, A100 o H100 para FP16 y contexto completo de 64K.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o más con cuantizaciones Q4; en 3 GB como la GTX 1050 que se usó para entrenar no cabe para inferencia a contexto completo con calidad razonable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y vLLM según la model card, siempre que soporten la arquitectura Qwen3.5; el autor indica que "deberían" funcionar, sin confirmarlo exhaustivamente.
- Latencia y throughput: no disponibles; el repo ocupa 48,3 GB, lo que indica múltiples cuantizaciones GGUF publicadas sin documentación de niveles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ziig/Qwen3.5-9B-RP-Aetherweave_V1 | 9B | 64K | Roleplay, escritura creativa | Apache 2.0 | GGUF + safetensors |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (base) | 9B | no disponible | Fine-tune generalista sin censura | no disponible | safetensors / GGUF |
| Qwen3.5 9B original (base del árbol) | 9B | no disponible | Asistente generalista | no disponible | safetensors |
| Otras alternativas 9B de roleplay | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita, por tanto, a la cadena de la que parte el modelo: el ajuste aporta un sesgo hacia roleplay y escritura creativa sobre la base de DavidAU, pero no hay números públicos que cuantifiquen la mejora.

## Limitaciones y advertencias

- Experimento declarado por el autor con poco volumen de datos, por lo que la diferencia frente a la base puede ser pequeña.
- La base es un fine-tune sin censura de DavidAU; aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones de la base original de Qwen y de DavidAU antes de usarlo en producción.
- Sin dataset publicado: no hay forma de auditar sesgos ni la composición de los datos de entrenamiento.
- Riesgo de alucinación esperado, acorde a un modelo de 9B y a su propósito creativo (no es una limitación documentada explícitamente por el autor).
- El modo de razonamiento (etiquetas think) no está pensado para esta variante; el autor dice que, aunque puede mejorar el seguimiento de la persona, no es el uso previsto.
- Idiomas soportados no documentados; no hay garantía de comportamiento en castellano ni en otros idiomas distintos del inglés.
- La model card no confirma compatibilidad con todas las runtimes; lo plantea como probable ("should").
- Calidad de las cuantizaciones GGUF no verificada; el repo incluye 48,3 GB de archivos sin desglose documentado.
- Uso responsable: el autor recuerda que el contenido generado no refleja sus opiniones y que el usuario debe cumplir la legislación aplicable.

## Enlaces

- Repo GGUF: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1
- Safetensors: https://huggingface.co/ziig/aetherweave-v1-safetensors
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Paper, blog o demo oficial: no disponible
