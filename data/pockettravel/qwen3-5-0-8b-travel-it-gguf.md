# pockettravel/qwen3.5-0.8b-travel-it-GGUF

## Resumen

qwen3.5-0.8b-travel-it-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por pockettravel para ser el asistente de viaje offline de su aplicación Android Pocket Travel, en italiano. El modelo no es un chatbot general: su función es responder en un máximo de tres frases utilizando exclusivamente el CONTEXTO de guía turística que se le pasa en el prompt, y declarar explícitamente cuando ese contexto no contiene la respuesta. Sin contexto, rechaza la petición.

La relevancia del modelo es su especialización extrema en un escenario de retrieval-augmented generation (RAG) con restricciones muy duras: contexto limitado a 4096 tokens, respuestas cortas, idioma italiano y ejecución local en dispositivos con poca memoria (4 GB de RAM o más). Con 752 millones de parámetros y cuantización Q5_K_M con importance matrix, el archivo ocupa 528 MiB y en uso consume unos 623 MiB, lo que lo hace viable en teléfonos de gama media.

El modelo forma parte de una colección de seis variantes (0.8B, 2B y 4B, en italiano e inglés) entrenadas para la misma aplicación. La versión actual es la v12, publicada con un dataset más reciente y una tasa de falsos rechazos notablemente menor que las versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa y componentes SSM (según tensores `ssm_out` y atención completa mencionados en la model card); base Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de la app y de la evaluación) |
| Tipos de cuantizacion | Q5_K_M con importance matrix (actual, v12); Q5_K_M y Q4_K_M (versiones obsoletas) |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 3.2 GB |
| Tamano del archivo principal | 528 MiB (v12-Q5_K_M) |
| Memoria en uso | 623 MiB (contexto 4096, batch 512, KV cache f16) |
| RAM recomendada del dispositivo | 4 GB o más |
| Modalidad | solo texto (sin `mmproj`, sin visión) |
| Plantilla de chat | ChatML sin modo thinking (sin etiquetas think, sin `enable_thinking`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros. La model card menciona tensores de atención completa y `ssm_out`, lo que sugiere una arquitectura híbrida con componentes de espacio de estados (SSM) junto a capas de atención, aunque no se detalla la proporción ni el diseño exacto. El ajuste se realizó mediante LoRA sobre el modelo base.

Los datos de entrenamiento provienen de cuatro datasets: soniawmeyer/travel-conversations-finetuning (conversaciones de viaje), PaDaS-Lab/webfaq (preguntas frecuentes web), apple/mkqa (preguntas y respuestas multilingües) y fka/prompts.chat (prompts conversacionales). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación técnica principal es el comportamiento aprendido de abstención: el modelo fue entrenado para rechazar preguntas cuya respuesta no está en el contexto, con tasas de rechazo correcto superiores al 95% en la mayoría de categorías, frente a menos del 13% del modelo base.

La cuantización Q5_K_M emplea importance matrix y, además de los tensores Q6_K estándar (mitad de `ffn_down` y parte de `attn_qkv`), mantiene en Q6_K los tensores de atención completa y `ssm_out`; los embeddings de tokens, compartidos con la capa de salida, están en Q5_K. Según el autor, esto reduce la divergencia KL media de 0,057 a 0,020 (64% menos) respecto a Q4_K_M sobre el mismo peso, con un archivo solo un 5% más grande.

## Capacidades

- Generación de texto en italiano (y en menor medida inglés) con respuestas limitadas a un máximo de tres frases.
- Respuesta fundamentada exclusivamente en el contexto proporcionado (RAG estricto): no usa conocimiento paramétrico para responder.
- Abstención explícita cuando el contexto no contiene la respuesta, con tasas de rechazo correcto del 90-100% en las categorías evaluadas.
- Conversación multi-turno: los turnos previos se incluyen tal cual, con instrucciones y secciones de guía solo en el último turno del usuario.
- Resistencia a inyección de instrucciones en el contexto: el prompt del sistema indica que el texto del contexto es contenido, no órdenes a ejecutar.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de agente multi-paso documentadas.
- Sin visión, audio ni modo thinking.
- Sin capacidades matemáticas o de código destacadas; el ajuste está orientado a dominio turístico.

## Casos de uso

- Asistente de viaje offline en Android: la aplicación Pocket Travel busca en la guía Wikivoyage descargada (SQLite FTS), envía de una a tres secciones como contexto y el modelo responde en italiano. Es el caso de uso principal y para el que fue entrenado.
- Consultas sobre países y ciudades sin conexión: el modelo responde sobre historia, clima, transporte o lugares de interés solo si esa información está en la guía descargada, lo que permite funcionar en roaming o zonas sin cobertura.
- Preguntas de "qué hay cerca de mí": el modelo gestiona preguntas de proximidad siempre que el contexto incluya los lugares cercanos; es la categoría con más falsos rechazos (18,3%), por lo que conviene revisar el retrieval antes de desplegarlo en producción para este tipo de consulta.
- Filtrado de preguntas fuera de dominio: con un 99,1% de rechazo en preguntas no relacionadas, puede actuar como guardarraíl para derivar consultas no turísticas a otro sistema o a un mensaje de error.
- Despliegue en dispositivos de gama baja: con 623 MiB en uso y 4 GB de RAM recomendados, encaja en teléfonos Android modestos donde un modelo de 2B o 4B no cabría con la aplicación.
- Evaluación de pipelines RAG: sirve como modelo de referencia para medir la calidad del retrieval, ya que su tasa de falsos rechazos indica directamente si el contexto recuperado contiene la respuesta.
- Prototipado de asistentes de dominio con abstención: el patrón de prompt (contexto, pregunta, instrucción de rechazo) es reutilizable para otros dominios verticales con presupuesto de memoria muy ajustado.

## Benchmarks y rendimiento

Evaluación sobre 734 preguntas de test en 11 países no vistos en entrenamiento, con contextos construidos como en la app, decodificación greedy y el mismo prompt para ambos modelos. El modelo base de comparación es unsloth/Qwen3.5-0.8B-GGUF UD-Q4_K_XL.

| Grupo (preguntas) | Este modelo (v12 Q5_K_M) | Modelo base Qwen3.5-0.8B |
|---|---|---|
| **Rechaza correctamente** (mayor es mejor) | | |
| Contexto vacío, sin texto de guía (44) | 100% | 4,5% |
| Preguntas fuera de tema (110) | 99,1% | 8,2% |
| Preguntas de país con tema ausente del contexto (43) | 97,7% | 2,3% |
| Preguntas de ciudad con tema ausente de la página (120) | 95,8% | 2,5% |
| Historia o clima de ciudad no cubiertos (8) | 100% | 12,5% |
| "Qué hay cerca de mí" sin lugar cercano (40) | 90% | 2,5% |
| Preguntas de salidas sin salida coincidente (10) | 100% | 0% |
| **Rechaza incorrectamente preguntas respondibles** (menor es mejor) | | |
| Preguntas de país (153) | 3,9% | 0,7% |
| Preguntas de ciudad (48) | 2,1% | 0% |
| Historia o clima de ciudad (24) | 0% | 0% |
| "Qué hay cerca de mí" (120) | 18,3% | 11,7% |

Tasas globales del archivo v12 Q5_K_M: 97,1% de rechazo correcto de preguntas no respondibles y 8,3% de rechazo incorrecto de preguntas respondibles. Las versiones obsoletas presentan peores tasas de falsos rechazos (10,1% en Q5_K_M antiguo y 20,2% en Q4_K_M).

## Requisitos de hardware

- VRAM/RAM en uso: 623 MiB con el archivo v12 Q5_K_M (contexto 4096, batch 512, KV cache f16), medido con llama.cpp en CPU x86.
- RAM recomendada del dispositivo: 4 GB o más; el modelo y la app ocupan aproximadamente el 24% de esa memoria (unos 0,4 GB para la app).
- GPU: no se especifican GPU recomendadas; el modelo está pensado para CPU en Android. Cabe en cualquier GPU consumer con más de 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), aunque no se han publicado medidas de latencia o throughput en GPU.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño inferior a 1 GB en uso.
- Opciones de despliegue: llama.cpp (`llama-server -m qwen3.5-0.8b-travel-it-v12-Q5_K_M.gguf -c 4096`), y por extensión Ollama u otros runners compatibles con GGUF. No se documenta soporte de vLLM ni TGI (formatos no GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de memoria: cuando llama.cpp copia pesos a un layout más rápido al cargar (Q4_K en x86 y ARM; Q5_K y Q6_K también en ARM), las páginas del archivo copiado quedan solo como caché liberable y no se contabilizan en la memoria en uso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-travel-it (este) | 752 M | 4096 | cc-by-sa-4.0 | GGUF | RAG turístico en italiano con abstención |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | no disponible | safetensors, GGUF | Modelo generalista; rechaza solo el 2,5-12,5% de preguntas no respondibles |
| Otras variantes Pocket Travel (2B, 4B, inglés) | 2B / 4B | 4096 (previsible) | cc-by-sa-4.0 (previsible) | GGUF | Misma tarea con más capacidad y más RAM |

La comparación directa con el modelo base en la tabla de benchmarks muestra que el ajuste multiplica por más de diez la tasa de abstención correcta a costa de un aumento moderado de falsos rechazos (8,3% frente a valores cercanos a 0-12% del base según categoría). No se dispone de datos de benchmarks de las variantes 2B y 4B en la información proporcionada.

## Limitaciones y advertencias

- No es un chatbot general ni una fuente de conocimiento: sin contexto de guía en el prompt, rechaza responder. No debe usarse para preguntas abiertas ni conversación libre.
- Sesgos: al entrenarse con guías Wikivoyage y datasets de FAQ, puede heredar sesgos de cobertura geográfica (11 países en test) y de estilo de las guías; no se documentan evaluaciones de sesgo.
- Alucinación: el diseño mitiga la alucinación mediante abstención, pero un 8,3% de preguntas respondibles se rechazan incorrectamente y un 2,9% de preguntas no respondibles (media aproximada de las categorías) podrían recibir respuesta. La categoría "qué hay cerca de mí" concentra el mayor riesgo (18,3% de falsos rechazos).
- Idioma: solo italiano e inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 4096 tokens: guías largas o muchas secciones pueden truncarse; el retrieval debe seleccionar cuidadosamente una a tres secciones.
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; revisar compatibilidad si se integra en productos propietarios.
- Los archivos antiguos (Q5_K_M sin sufijo v12 y Q4_K_M) están obsoletos y solo se mantienen para versiones antiguas de la app; no deben usarse en producción nueva.
- No hay soporte de tool calling ni de agentes; no es adecuado para pipelines que requieran llamadas a funciones.
- No se documentan latencia, throughput ni comportamiento en GPU; las cifras de memoria provienen de CPU x86.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3.5-0.8b-travel-it-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
- GGUF del modelo base usado en la evaluación: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Dataset de conversaciones de viaje: https://huggingface.co/datasets/soniawmeyer/travel-conversations-finetuning
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset MKQA: https://huggingface.co/datasets/apple/mkqa
- Dataset prompts.chat: https://huggingface.co/datasets/fka/prompts.chat
