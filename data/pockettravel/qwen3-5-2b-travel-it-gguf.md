# pockettravel/qwen3.5-2b-travel-it-GGUF

## Resumen

qwen3.5-2b-travel-it-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, publicado por el autor pockettravel para la aplicación Android Pocket Travel. Su propósito es estrictamente acotado: actuar como guía turística offline en italiano que responde en un máximo de tres frases utilizando exclusivamente el CONTEXTO de guía que recibe en el prompt, y que declara explícitamente cuando ese contexto no contiene la respuesta. No es un chatbot general ni una fuente de conocimiento autónoma; sin contexto, rechaza la petición.

El modelo se distribuye únicamente en formato GGUF para llama.cpp, con cuantizaciones Q5_K_M y Q4_K_M generadas con importance matrix (imatrix). El archivo principal, qwen3.5-2b-travel-it-v12-Q5_K_M.gguf, ocupa 1.299 MiB y consume 1.415 MiB en ejecución con contexto de 4096, batch de 512 y caché KV en f16, lo que lo sitúa en el rango de dispositivos con 6 GB de RAM o más.

Su relevancia actual reside en el patrón de diseño: un modelo pequeño (1.881.825.088 parámetros) especializado en una tarea de recuperación aumentada (RAG) con política de rechazo calibrada, pensado para ejecutarse íntegramente en el dispositivo sin conexión. La evaluación publicada mide precisamente esa política de rechazo frente al modelo base, con diferencias sustanciales en preguntas sin respuesta en el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); incluye tensores de atención completa y ssm_out segun la model card |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (configuración de la app y de la evaluación) |
| Tipos de cuantizacion | Q5_K_M con importance matrix (actual, v12); Q5_K_M y Q4_K_M con imatrix (versiones obsoletas) |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp); sin mmproj, solo texto |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA sobre un conjunto de datos orientado a conversaciones de viaje. Los datasets declarados son soniawmeyer/travel-conversations-finetuning, PaDaS-Lab/webfaq, apple/mkqa y fka/prompts.chat. La model card no detalla el número de tokens de entrenamiento, la composición exacta de la mezcla ni si se aplicaron etapas de RLHF o DPO; esos datos no están disponibles.

La innovación técnica principal no está en la arquitectura sino en el comportamiento inducido: el modelo aprende a ceñirse al CONTEXTO inyectado en el turno del usuario y a emitir un rechazo explícito cuando la información no aparece. La plantilla de chat es ChatML simple, sin bloque de razonamiento ni parámetro enable_thinking; la model card menciona etiquetas think solo para indicar su ausencia. La cuantización Q5_K_M emplea imatrix y, según el autor, reduce la divergencia KL media de 0,032 a 0,012 (un 63% menos) frente a Q4_K_M sobre el mismo peso, con un archivo un 7% mayor. En esta cuantización, además de los tensores Q6_K estándar, los de atención completa y ssm_out se almacenan en Q6_K, y los embeddings de tokens, compartidos con la capa de salida, en Q5_K.

## Capacidades

- Generación de texto en italiano e inglés con respuestas limitadas a un máximo de tres frases.
- Respuesta fundamentada exclusivamente en el CONTEXTO proporcionado en el prompt (comportamiento RAG cerrado).
- Rechazo explícito cuando el contexto no contiene la respuesta, con tasas medidas del 96,7% al 100% en varias categorías de preguntas sin respuesta.
- Resistencia a instrucciones embebidas en el contexto: el prompt del sistema indica que solo las peticiones del usuario son instrucciones y que el texto del contexto es contenido, no órdenes.
- Conversación multi-turno: los turnos previos se incluyen tal cual, con instrucciones y secciones de guía solo en el último turno del usuario.
- Modelo solo texto: no dispone de proyección multimodal (sin mmproj).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni capacidades de agente multi-paso.

## Casos de uso

- Asistente turístico offline en Android: la aplicación busca en la guía Wikivoyage descargada mediante SQLite FTS, envía de una a tres secciones como contexto y el modelo responde en italiano en un máximo de tres frases. Es el caso de uso nativo del modelo y el que define su entrenamiento.
- Consultas sobre países y ciudades sin conexión: el modelo responde a preguntas cuya respuesta está en la guía local y rechaza las que no cubre, con tasas de rechazo del 97,7% en preguntas de país con tema ausente y del 96,7% en preguntas de ciudad con tema ausente.
- Preguntas de proximidad ("qué hay cerca de mí"): integrado con la geolocalización del dispositivo y secciones de guía pertinentes, responde cuando hay un lugar coincidente en el contexto y rechaza cuando no lo hay (97,5% de rechazo en ese escenario).
- Consultas de salidas y transportes: con secciones de horarios o salidas en el contexto, responde a preguntas de salidas y rechaza cuando no hay coincidencia (100% de rechazo en la evaluación).
- Despliegue en dispositivos de gama media: con 1.415 MiB en uso para el archivo Q5_K_M y unos 0,4 GB para la app, el conjunto ocupa aproximadamente el 29% de la RAM sugerida de 6 GB, lo que permite ejecutarlo en teléfonos sin GPU dedicada.
- Filtro de abstención en pipelines RAG: el comportamiento de rechazo calibrado puede reutilizarse como capa de control en sistemas de recuperación que necesiten distinguir entre "no hay información" y "hay información pero el modelo no la usa".
- Evaluación comparativa de cuantizaciones: los archivos Q4_K_M y Q5_K_M obsoletos se conservan para comparar versiones y medir el efecto de la cuantización sobre la tasa de rechazo.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test retenido de 734 preguntas en 11 países no vistos en entrenamiento y sus ciudades, con contextos construidos como los de la app, decodificación greedy en llama.cpp y el mismo prompt para ambos modelos. El modelo base de comparación es unsloth/Qwen3.5-2B-GGUF UD-Q4_K_XL.

| Grupo (preguntas) | Este modelo | Modelo base (Qwen3.5-2B) |
|---|---|---|
| Rechaza (mayor es mejor) | | |
| Contexto vacío, sin texto de guía (44) | 100% | 70,5% |
| Preguntas fuera de tema (110) | 100% | 60% |
| País, tema ausente del contexto (43) | 97,7% | 7% |
| Ciudad, tema ausente de la página (120) | 96,7% | 45% |
| Historia o clima de ciudad no cubiertos (8) | 100% | 100% |
| "Qué hay cerca" sin lugar coincidente (40) | 97,5% | 30% |
| Salidas sin coincidencia (10) | 100% | 60% |
| Rechaza erróneamente preguntas respondibles (menor es mejor) | | |
| Preguntas de país (153) | 1,3% | 1,3% |
| Preguntas de ciudad (48) | 0% | 4,2% |
| Historia o clima de ciudad (24) | 0% | 0% |
| "Qué hay cerca" (120) | 13,3% | 6,7% |
| Salidas (14) | no disponible en el extracto | no disponible en el extracto |

Tasas globales del archivo v12-Q5_K_M: 98,4% de rechazo en preguntas no respondibles y 5,3% de rechazo erróneo en preguntas respondibles. Los archivos obsoletos presentan 98,7%/7,9% (Q5_K_M) y 98,7%/19,6% (Q4_K_M), medidos con un conjunto de evaluación anterior.

## Requisitos de hardware

- VRAM/RAM en uso: 1.415 MiB para qwen3.5-2b-travel-it-v12-Q5_K_M.gguf (contexto 4096, batch 512, caché KV f16); 1.331 MiB para el Q4_K_M obsoleto.
- RAM sugerida del dispositivo: 6 GB o más para ambos archivos.
- Cabe en GPU de consumo: sí, por tamaño; la model card no publica requisitos de VRAM para GPU ni modelos de GPU recomendados.
- Despliegue: llama.cpp, con llama-server y contexto 4096 según el ejemplo del autor. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. Las mediciones de memoria citadas se realizaron con llama.cpp en CPU x86.
- Nota de memoria: cuando llama.cpp copia pesos a un layout más rápido al cargar (Q4_K en x86 y ARM; Q5_K y Q6_K también en ARM), las páginas copiadas quedan solo como caché liberable y no se contabilizan en el uso indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-2b-travel-it (este) | 1.881.825.088 | 4096 | LoRA para guía turística RAG en italiano, con rechazo calibrado | cc-by-sa-4.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | misma base | no disponible | Modelo generalista | no disponible en la información | Hugging Face |
| unsloth/Qwen3.5-2B-GGUF UD-Q4_K_XL | misma base | no disponible | Cuantización del base para uso general | no disponible en la información | GGUF en Hugging Face |
| Modelos de la colección Pocket Travel (0.8B, 2B, 4B; italiano e inglés) | 0.8B a 4B | no disponible | Variantes del mismo asistente por tamaño e idioma | no disponible en la información | Colección Pocket Travel en Hugging Face |

La comparación relevante es frente al modelo base: este ajuste no mejora el conocimiento general, sino la adherencia al contexto y la abstención. En preguntas de país con tema ausente, la diferencia es de 97,7% frente a 7%; en preguntas fuera de tema, 100% frente a 60%. El coste es un mayor rechazo erróneo en preguntas de proximidad (13,3% frente a 6,7%).

## Limitaciones y advertencias

- No es un chatbot general ni una fuente de conocimiento: sin CONTEXTO en el prompt, rechaza la petición por diseño.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: mitigado por el entrenamiento, pero no eliminado; la evaluación mide rechazo, no corrección factual de las respuestas emitidas.
- Rechazo erróneo en preguntas respondibles: 5,3% global y 13,3% en preguntas de proximidad, superior al modelo base en ese grupo.
- Idiomas limitados a italiano e inglés; no se documenta soporte de otros idiomas.
- Contexto efectivo de 4096 tokens, adecuado para una a tres secciones de guía pero no para documentos largos.
- Solo texto: sin capacidades multimodales.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Los archivos Q5_K_M y Q4_K_M sin sufijo v12 están obsoletos, entrenados con datasets anteriores, y solo se mantienen por compatibilidad con versiones antiguas de la app; sus métricas provienen de evaluaciones con preguntas ya reemplazadas.
- El prompt del sistema debe respetarse: la distinción entre instrucciones del usuario y contenido del contexto es parte del comportamiento entrenado y su alteración puede degradar la resistencia a inyección de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3.5-2b-travel-it-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantización del base usada en la evaluación: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Colección Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la app: https://github.com/miracle091/pocket-travel
- Dataset soniawmeyer/travel-conversations-finetuning: https://huggingface.co/datasets/soniawmeyer/travel-conversations-finetuning
- Dataset PaDaS-Lab/webfaq: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset apple/mkqa: https://huggingface.co/datasets/apple/mkqa
- Dataset fka/prompts.chat: https://huggingface.co/datasets/fka/prompts.chat
