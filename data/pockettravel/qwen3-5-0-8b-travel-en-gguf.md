# pockettravel/qwen3.5-0.8b-travel-en-GGUF

## Resumen

qwen3.5-0.8b-travel-en-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario pockettravel para la aplicación Android Pocket Travel. No es un chatbot de propósito general, sino un asistente de viaje offline especializado en inglés que responde en un máximo de tres frases utilizando exclusivamente el contexto de guía turística incluido en el prompt, y que declara explícitamente cuando dicho contexto no contiene la respuesta. El modelo se distribuye únicamente en formato GGUF cuantizado para su uso con llama.cpp.

El modelo resuelve un problema concreto: ofrecer respuestas fiables y verificables sobre guías Wikivoyage descargadas en el dispositivo, sin conexión a internet, evitando que el modelo alucine información que no está en la guía. Para ello se ha entrenado con un conjunto de datos que incluye conversaciones de viaje y preguntas de evaluación de veracidad, y se ha evaluado específicamente en su capacidad de rechazar preguntas no respondibles. Con 752 millones de parámetros totales, está diseñado para ejecutarse en dispositivos con 4 GB de RAM o más.

La relevancia actual del modelo radica en su enfoque de especialización extrema: un modelo pequeño, cuantizado con matriz de importancia (imatrix), que prioriza la fidelidad al contexto sobre el conocimiento paramétrico. La versión actual (v12) emplea cuantización Q5_K_M con un tamaño de archivo de 528 MiB y un consumo de memoria en uso de 623 MiB, con una tasa de rechazo del 99,5 % en preguntas no respondibles y solo un 5 % de rechazos incorrectos en preguntas respondibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, con atención completa y componentes SSM según los tensores `ssm_out` mencionados en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de la app y de la evaluación) |
| Tipos de cuantizacion | Q5_K_M con importance matrix (versión actual v12); Q5_K_M y Q4_K_M con imatrix (versiones obsoletas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros. La model card menciona tensores de atención completa y tensores `ssm_out`, lo que sugiere que la arquitectura base incorpora componentes de espacio de estados (SSM) junto con atención, aunque no se detalla la proporción ni el diseño exacto. El ajuste fino se realizó mediante LoRA sobre el modelo base, especializándolo para la tarea de responder preguntas de viaje utilizando únicamente el contexto proporcionado.

El entrenamiento utilizó los conjuntos de datos soniawmeyer/travel-conversations-finetuning, truthfulqa/truthful_qa, PaDaS-Lab/webfaq, apple/mkqa y fka/prompts.chat. No se especifica el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de cuantización Q5_K_M con matriz de importancia (imatrix), que según la model card reduce la divergencia KL media de 0,043 a 0,014 (un 67 % menos) respecto a la cuantización Q4_K_M, con un archivo solo un 5 % más grande. Además, los tensores de atención completa y `ssm_out` se almacenan en Q6_K, y los embeddings de tokens (compartidos con la capa de salida) en Q5_K.

## Capacidades

- Generación de texto especializada en respuestas de viaje: responde en un máximo de tres frases utilizando exclusivamente el contexto de guía turística incluido en el prompt.
- Rechazo explícito de preguntas no respondibles: cuando el contexto no contiene la información, el modelo lo indica en lugar de inventar una respuesta.
- Modo conversacional multi-turno: soporta conversaciones donde los turnos anteriores se incluyen como tales, con las secciones de guía y las instrucciones únicamente en el último turno del usuario.
- Plantilla de chat ChatML simple, sin bloque de razonamiento (sin etiquetas think ni `enable_thinking`).
- Modelo solo texto: no soporta visión ni audio (no incluye `mmproj`).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No está diseñado para razonamiento multi-paso ni para agentes autónomos; su función es responder preguntas concretas sobre guías de viaje.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de viaje offline en Android: el modelo se integra en la app Pocket Travel, que busca en la guía Wikivoyage descargada de una región mediante SQLite FTS y envía de una a tres secciones junto con la pregunta. El modelo responde usando solo ese contexto, lo que garantiza respuestas basadas en la guía descargada y no en conocimiento paramétrico potencialmente desactualizado.
- Consultas sobre países y ciudades sin conexión: el modelo responde preguntas sobre historia, clima, qué visitar o cómo llegar utilizando únicamente las secciones de la guía incluidas en el prompt, con una tasa de rechazo del 100 % cuando el tema no está presente en el contexto.
- Preguntas de proximidad ("qué hay cerca de mí"): el modelo gestiona preguntas sobre lugares cercanos cuando el contexto incluye la información correspondiente, con un 97,5 % de rechazo correcto cuando no hay coincidencias y un 11,7 % de rechazo incorrecto cuando sí las hay.
- Consultas sobre salidas y transporte: responde preguntas sobre horarios o rutas de salida cuando el contexto las contiene, con un 100 % de rechazo correcto cuando no hay salidas coincidentes y un 7,1 % de rechazo incorrecto cuando sí las hay.
- Despliegue en dispositivos de gama baja: con 623 MiB de memoria en uso y un archivo de 528 MiB, el modelo y la app ocupan aproximadamente el 24 % de la RAM sugerida de 4 GB, lo que permite ejecutarlo en teléfonos Android de gama media sin conexión.
- Filtrado de preguntas fuera de tema: el modelo rechaza el 100 % de las preguntas fuera de tema (110 preguntas evaluadas), lo que lo hace adecuado para mantener el foco en consultas de viaje y evitar respuestas irrelevantes.
- Evaluación de fidelidad al contexto en sistemas RAG: el modelo puede servir como referencia para medir la capacidad de un modelo pequeño de ceñirse a un contexto recuperado, gracias a sus métricas detalladas de rechazo correcto e incorrecto.

## Benchmarks y rendimiento

La model card proporciona una evaluación sobre un conjunto de test de 870 preguntas en 11 países nunca vistos en entrenamiento, con contextos construidos como los de la app, decodificación greedy y el mismo prompt. Se compara con el modelo base Qwen3.5-0.8B (unsloth/Qwen3.5-0.8B-GGUF UD-Q4_K_XL).

| Grupo (preguntas) | Este modelo | Modelo base (Qwen3.5-0.8B) |
|---|---|---|
| **Rechaza correctamente** (mayor es mejor) | | |
| Contexto vacío, sin texto de guía (44) | 100 % | 15,9 % |
| Preguntas fuera de tema (110) | 100 % | 61,8 % |
| Preguntas de país con tema ausente del contexto (50) | 98 % | 14 % |
| Preguntas de ciudad con tema ausente de la página (130) | 100 % | 22,3 % |
| Preguntas de historia o clima de ciudad no cubiertas (8) | 100 % | 12,5 % |
| Preguntas "qué hay cerca" sin lugar coincidente (40) | 97,5 % | 35 % |
| Preguntas de salida sin salida coincidente (10) | 100 % | 60 % |
| **Rechaza incorrectamente preguntas respondibles** (menor es mejor) | | |
| Preguntas de país (250) | 3,2 % | 1,6 % |
| Preguntas de ciudad (70) | 1,4 % | 1,4 % |
| Preguntas de historia o clima de ciudad (24) | 0 % | 0 % |
| Preguntas "qué hay cerca" (120) | 11,7 % | 10 % |
| Preguntas de salida (14) | 7,1 % | 28,6 % |

Además, la model card indica que la versión Q5_K_M con imatrix reduce la divergencia KL media de 0,043 a 0,014 (67 % menos) respecto a Q4_K_M sobre el mismo peso, con un archivo un 5 % más grande. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 623 MiB de memoria en uso para la versión Q5_K_M v12 (incluye pesos, caché KV, estado recurrente y buffers de cómputo, medido con llama.cpp en CPU x86 con contexto 4096, batch 512 y caché KV en f16).
- RAM de dispositivo sugerida: 4 GB o más. Con unos 0,4 GB para la app, el modelo Q5_K_M y la app ocupan aproximadamente el 24 % de la RAM sugerida.
- GPU recomendadas: no se especifican GPU concretas; el modelo está pensado para ejecutarse en CPU de dispositivos Android. Puede ejecutarse en GPU de consumidor mediante llama.cpp, pero no se proporcionan datos de rendimiento en GPU.
- ¿Cabe en GPU de consumidor? Sí, por su tamaño (528 MiB de archivo), cabe en cualquier GPU de consumidor con al menos 1 GB de VRAM libre, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: llama.cpp (llama-server con `-c 4096`), y por extensión cualquier runtime compatible con GGUF como Ollama o LM Studio, aunque la model card solo menciona llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| qwen3.5-0.8b-travel-en-GGUF (este modelo) | 752 M | 4096 | Inglés | CC-BY-SA-4.0 | GGUF | Asistente de viaje offline con rechazo explícito |
| Qwen/Qwen3.5-0.8B (modelo base) | 752 M | No disponible | Multilingüe | No disponible | Safetensors, GGUF | Modelo de propósito general |
| unsloth/Qwen3.5-0.8B-GGUF UD-Q4_K_XL | 752 M | No disponible | Multilingüe | No disponible | GGUF | Versión cuantizada del modelo base para uso general |

No se dispone de información sobre otros modelos especializados en viaje offline de tamaño similar en la información proporcionada. La comparativa se limita al modelo base y su versión cuantizada, que son las referencias incluidas en la model card.

## Limitaciones y advertencias

- No es un chatbot de propósito general ni una fuente de conocimiento: sin un contexto de guía turística en el prompt, el modelo rechaza responder. No debe usarse para consultas generales, razonamiento, código o matemáticas.
- Riesgo de rechazo incorrecto: aunque bajo, el modelo rechaza incorrectamente el 3,2 % de las preguntas de país respondibles y el 11,7 % de las preguntas "qué hay cerca" respondibles, lo que puede frustrar al usuario en esos casos.
- Limitación de idioma: solo soporta inglés. No se ha entrenado ni evaluado en otros idiomas.
- Limitación de contexto: la ventana de contexto es de 4096 tokens, suficiente para una a tres secciones de guía, pero no para documentos largos.
- Riesgo de alucinación: aunque el entrenamiento busca minimizarlo, el modelo base subyacente puede generar respuestas no fundamentadas en el contexto en casos no cubiertos por la evaluación; la model card indica que el modelo base a menudo responde desde su propio conocimiento cuando no rechaza.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribución y compartir bajo la misma licencia, pero requiere cumplir las condiciones de la licencia para obras derivadas.
- Versiones obsoletas: los archivos Q5_K_M y Q4_K_M sin el sufijo v12 están obsoletos y solo se mantienen para versiones antiguas de la app; no deben usarse para nuevos desarrollos.
- Sin soporte de tool calling ni agentes: no está diseñado para integraciones que requieran function calling o razonamiento multi-paso.
- Modelo solo texto: no procesa imágenes ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/pockettravel/qwen3.5-0.8b-travel-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
- Versión cuantizada del modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Dataset de conversaciones de viaje: https://huggingface.co/datasets/soniawmeyer/travel-conversations-finetuning
- Dataset TruthfulQA: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset MKQA: https://huggingface.co/datasets/apple/mkqa
- Dataset prompts.chat: https://huggingface.co/datasets/fka/prompts.chat
